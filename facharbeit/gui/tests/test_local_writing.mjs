// Local backend: saves are tied to the project and the version that was opened. Run: node facharbeit/gui/tests/test_local_writing.mjs
import assert from "node:assert/strict";
import { test } from "node:test";
import { FileChangedError, FileExistsError } from "../fisi_gui/static/backend/backend.js";

globalThis.location = { hash: "#t=tok", pathname: "/", search: "" };
globalThis.history = { replaceState() {} };
const session = new Map();
globalThis.sessionStorage = { getItem: k => session.get(k) ?? null, setItem: (k, v) => session.set(k, v) };
const { createBackend } = await import("../fisi_gui/static/backend/http.js");

/** A server with one folder per project; the version of a file is its text. */
function fakeServer() {
  const disk = { A: { "a.md": "alt" }, B: {} };
  const srv = { disk, current: "A" };
  globalThis.fetch = async (url, opts) => {
    const body = opts.body && JSON.parse(opts.body);
    const answer = (status, data) => ({ ok: status < 400, status, json: async () => data });
    if (url === "/api/state") return answer(200, { project_dir: srv.current });
    if (url === "/api/project") { srv.current = body.path; return answer(200, { project_dir: srv.current }); }
    const files = disk[srv.current];
    if (url.startsWith("/api/text?") || url.startsWith("/api/file?")) {
      const text = files[decodeURIComponent(url.split("path=")[1])];
      return answer(200, { text, version: text });
    }
    if (url === "/api/text") {
      if (body.project !== srv.current) return answer(400, { error: "gewechselt" });
      const now = files[body.path] ?? null;
      if (now !== body.version) return answer(409, { error: "Konflikt", code: body.version === null ? "exists" : "changed", version: now });
      files[body.path] = body.text;
      return answer(200, { file: body.path, version: body.text });
    }
    throw new Error(url);
  };
  return srv;
}

test("a file changed by someone else is replaced only when the learner says so", async () => {
  const srv = fakeServer();
  const b = createBackend();
  await b.state();
  assert.equal(await b.openText("a.md"), "alt");
  await b.saveFile("a.md", "eins");
  await b.saveFile("a.md", "zwei");
  srv.disk.A["a.md"] = "von Claude";
  await b.fileText("a.md");   // reading for a check or the preview does not count as having seen it
  const e = await b.saveFile("a.md", "drei").catch(x => x);
  assert.ok(e instanceof FileChangedError);
  assert.equal(srv.disk.A["a.md"], "von Claude");
  assert.ok(await b.saveFile("a.md", "drei").catch(x => x) instanceof FileChangedError, "the next automatic save is refused too");
  await b.saveFile("a.md", "drei", true, e.version);
  await b.saveFile("a.md", "vier");
  assert.equal(srv.disk.A["a.md"], "vier");
});

test("a taken name asks first, and replacing means the version that was there then", async () => {
  const srv = fakeServer();
  const b = createBackend();
  await b.state();
  assert.ok(await b.saveFile("a.md", "neu", false).catch(x => x) instanceof FileExistsError);
  assert.equal(srv.disk.A["a.md"], "alt");
  await b.saveFile("a.md", "neu");
  assert.equal(srv.disk.A["a.md"], "neu");
});

test("a page that still shows project A never writes into project B", async () => {
  const srv = fakeServer();
  const b = createBackend();
  await b.state();
  srv.current = "B";          // switched in another tab
  await assert.rejects(b.saveFile("antrag.md", "x"), /gewechselt/);
  assert.deepEqual(srv.disk.B, {});
  await b.setProject("B");
  await b.saveFile("antrag.md", "x");
  assert.deepEqual(srv.disk.B, { "antrag.md": "x" });
});
