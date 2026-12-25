// Project switch in the local version: progress of the old project must neither be shown nor saved in the new one.
// Run: node facharbeit/gui/tests/test_project_switch.mjs
import assert from "node:assert/strict";
import { createBackend } from "../fisi_gui/static/backend/http.js";
import { createGuide } from "../fisi_gui/static/guide/view.js";

globalThis.location = { hash: "", pathname: "/", search: "" };
globalThis.history = { replaceState() {} };
globalThis.sessionStorage = { getItem: () => "tok", setItem() {} };

// Fake server: one progress per project, like server.py (a save names its project and is dropped when it no longer matches).
function fakeServer() {
  const store = { A: null, B: null };
  const s = { current: "A", store, holdReads: null };
  globalThis.fetch = async (path, opts = {}) => {
    const body = opts.body ? JSON.parse(opts.body) : {};
    let data;
    if (path === "/api/project") { s.current = body.path; data = {}; }
    else if (path === "/api/progress" && !opts.body) {
      const snapshot = { progress: store[s.current], project: s.current };
      if (s.holdReads) await s.holdReads;
      data = snapshot;
    } else if (path === "/api/progress") {
      if (s.holdWrites) await s.holdWrites;
      const ok2 = body.project === s.current;
      if (ok2) store[s.current] = body.progress;
      data = { ok: ok2, stale: !ok2 };
    } else data = {};
    return { ok: true, status: 200, json: async () => data };
  };
  return s;
}

const tests = [];
const test = (name, fn) => tests.push([name, fn]);
const gate = () => { let open; const p = new Promise(r => { open = r; }); return { p, open }; };

test("a save started for A and arriving after the switch does not land in B", async () => {
  const srv = fakeServer();
  const backend = createBackend();
  await backend.progress();
  const g = gate();
  srv.holdWrites = g.p;
  const late = backend.saveProgress({ erledigt: { a1: true } });   // started for A, still on its way
  await backend.setProject("B");
  g.open();
  // The server refuses it, and the caller hears about it: a dropped save must not look like a saved one.
  await assert.rejects(late, /Nicht gespeichert/);
  assert.equal(srv.store.B, null);
  assert.equal(srv.store.A, null);
});

test("a read that was started for A and answers after the switch is not kept by the guide", async () => {
  const srv = fakeServer();
  srv.store.A = { erledigt: { a1: true } };
  srv.store.B = { erledigt: { b1: true } };
  const backend = createBackend();
  const el = () => { const e = { append() {}, setAttribute() {}, addEventListener() {}, dataset: {}, firstChild: null }; e.firstChild = { lastChild: e }; return e; };
  globalThis.document = { createElement: el, createElementNS: el, querySelector: el };
  const guide = createGuide({ backend, state: { files: [] } });
  backend.guide = async () => ({});
  const g = gate();
  srv.holdReads = g.p;
  const loading = guide.load();            // reads A, answer held back
  await new Promise(r => setTimeout(r, 10));
  await backend.setProject("B");
  guide.reset();
  srv.holdReads = null;
  g.open();
  await loading;
  await guide.afterRun("check_doc", "x.md", { report: { befunde: [] }, proof: { hash: "a".repeat(64), rules: "b".repeat(64), action: "check_doc", flags: [], profile: {} }, checked_text: "" }, { stamp: "[]" });   // changes what the guide holds and saves it
  assert.deepEqual(srv.store.B.erledigt, { b1: true });
  assert.equal(srv.store.B.rollen.doku, "x.md");          // the guide worked on B's progress and saved it for B
  assert.deepEqual(srv.store.A.erledigt, { a1: true });
  assert.equal(srv.store.A.rollen, undefined);
});

test("A and B keep their own items across switches", async () => {
  const srv = fakeServer();
  const backend = createBackend();
  await backend.progress();
  await backend.saveProgress({ erledigt: { a1: true } });
  await backend.setProject("B");
  assert.equal((await backend.progress()).erledigt.a1, undefined);
  await backend.saveProgress({ erledigt: { b1: true } });
  await backend.setProject("A");
  assert.deepEqual((await backend.progress()).erledigt, { a1: true });
  assert.deepEqual(srv.store.B.erledigt, { b1: true });
});

let failed = 0;
for (const [name, fn] of tests) {
  try { await fn(); console.log(`ok   ${name}`); }
  catch (e) { failed += 1; console.log(`FAIL ${name}\n     ${e.message}`); }
}
console.log(`${tests.length - failed}/${tests.length}`);
process.exit(failed ? 1 : 0);
