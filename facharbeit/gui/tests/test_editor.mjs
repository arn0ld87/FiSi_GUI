// Editor: findings become line marks, and the checked-in CodeMirror bundle matches the pinned versions.
// node gui/tests/test_editor.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { checkFor, createSaver, diagnostics, kindLabel } from "../fisi_gui/static/editor/view.js";

const here = dirname(fileURLToPath(import.meta.url));
const VENDOR = join(here, "../fisi_gui/static/vendor");
const SRC = join(here, "../vendor-src/codemirror");

test("the check follows the file name", () => {
  assert.equal(checkFor("ihk-projektantrag.md"), "check_antrag");
  assert.equal(checkFor("Antrag-v2.md"), "check_antrag");
  assert.equal(checkFor("projektdoku.md"), "check_doc");
});

test("the project file is its own kind and gets no check of its own", () => {
  assert.equal(checkFor("projektakte.md"), null);
  assert.equal(kindLabel("projektakte.md"), "Projektakte");
  assert.equal(kindLabel("ihk-projektantrag.md"), "Projektantrag");
  assert.equal(kindLabel("projektdoku.md"), "Dokumentation");
});

test("a role fixed in the guide wins over the file name", () => {
  const rollen = { antrag: "mein-text.md", doku: "antrag-notizen.md" };
  assert.equal(checkFor("mein-text.md", rollen), "check_antrag");
  assert.equal(kindLabel("mein-text.md", rollen), "Projektantrag");
  assert.equal(checkFor("antrag-notizen.md", rollen), "check_doc");
  assert.equal(kindLabel("antrag-notizen.md", rollen), "Dokumentation");
  assert.equal(checkFor("projektdoku.md", rollen), "check_doc");   // no role: by name as before
  assert.equal(checkFor("x.md", undefined), "check_doc");
  assert.equal(checkFor("x.md", { antrag: null, doku: null }), "check_doc");
});

test("findings become marks on their line, weight sets the severity", () => {
  const lines = ["# Titel", "Text", "[[OFFEN: x]]"];
  let pos = 0;
  const info = lines.map(t => { const r = { from: pos, to: pos + t.length }; pos += t.length + 1; return r; });
  const lineInfo = n => info[Math.min(Math.max(1, n || 1), info.length) - 1];
  const marks = diagnostics([
    { befund: "Platzhalter offen", zeile: 3, gewicht: "strict", hinweise: ["h1"] },
    { befund: "Zählt immer", zeile: 1, gewicht: "immer" },
    { befund: "Ohne Zeile", zeile: null, gewicht: "hinweis" },
    { befund: "Hinter dem Ende", zeile: 99, gewicht: "unbekannt" },
  ], lineInfo, { h1: "Platzhalter durch eigenen Text ersetzen." });
  assert.deepEqual(marks.map(m => [m.from, m.severity]), [[13, "warning"], [0, "error"], [0, "info"], [13, "info"]]);
  assert.equal(marks[0].message, "Platzhalter offen\nPlatzhalter durch eigenen Text ersetzen.");
});

test("the bundle is built from the pinned versions and carries the MIT licence", () => {
  const pkg = JSON.parse(readFileSync(join(SRC, "package.json"), "utf-8"));
  const lock = JSON.parse(readFileSync(join(SRC, "package-lock.json"), "utf-8"));
  const head = readFileSync(join(VENDOR, "codemirror.js"), "utf-8").slice(0, 600);
  for (const [name, version] of Object.entries(pkg.dependencies)) {
    assert.ok(head.includes(`${name}@${version}`), `${name}@${version} im Bündel`);
    assert.equal(lock.packages[`node_modules/${name}`].version, version, `${name} im package-lock`);
  }
  assert.match(readFileSync(join(VENDOR, "LICENSE-codemirror.txt"), "utf-8"), /^MIT License/);
});

// --- createSaver: a debounced save must only ever write its own file's text ---

const sleep = ms => new Promise(r => setTimeout(r, ms));

// Fake store: the text is read and stored when the write starts, then the call takes `latency` ms.
function fakeStore(latencyOf = () => 0) {
  const store = new Map();
  const calls = [];
  let running = 0;
  let overlaps = 0;
  const write = async (path, text) => {
    calls.push([path, text]);
    store.set(path, text);
    running += 1;
    if (running > 1) overlaps += 1;
    try { await sleep(latencyOf(calls.length)); } finally { running -= 1; }
  };
  return { store, calls, write, overlaps: () => overlaps };
}

test("saver: three quick touches lead to one write with the latest text", async () => {
  const fake = fakeStore();
  let text = "one";
  const s = createSaver({ path: "a.md", read: () => text, write: fake.write, delay: 10 });
  s.touch();
  text = "two";
  s.touch();
  text = "three";
  s.touch();
  await sleep(80);
  assert.deepEqual(fake.calls, [["a.md", "three"]]);
  assert.equal(s.dirty(), false);
});

test("saver: a timer that fires after a file switch writes its own text, not the other editor's", async () => {
  const fake = fakeStore();
  let a = "text of A";
  let b = "text of B";
  const states = [];
  const sa = createSaver({ path: "a.md", read: () => a, write: fake.write, delay: 10, onState: s => states.push(s) });
  const sb = createSaver({ path: "b.md", read: () => b, write: fake.write, delay: 10 });
  sa.touch();
  // switch: only B is the current editor now, A's timer is still pending
  b = "text of B, edited";
  sb.touch();
  await sleep(80);
  assert.equal(fake.store.get("a.md"), "text of A");
  assert.equal(fake.store.get("b.md"), "text of B, edited");
  for (const [path, text] of fake.calls) {
    assert.equal(text.startsWith("text of A"), path === "a.md", `${path} got ${text}`);
  }
  assert.deepEqual(states, ["dirty", "saved"]);
});

test("saver: writes of one saver never overlap and the newer text wins", async () => {
  const fake = fakeStore(n => (n === 1 ? 40 : 1));
  let text = "v1";
  const s = createSaver({ path: "a.md", read: () => text, write: fake.write, delay: 5 });
  s.touch();
  await sleep(20); // first (slow) write is running now
  text = "v2";
  s.touch();
  await sleep(20); // second timer fired while the first write still runs
  assert.equal(await s.flush(), true);
  assert.equal(fake.overlaps(), 0);
  assert.equal(fake.store.get("a.md"), "v2");
  assert.deepEqual(fake.calls.map(c => c[1]), ["v1", "v2"]);
  assert.equal(s.dirty(), false);
});

test("saver: flush saves at once and the timer does not write a second time", async () => {
  const fake = fakeStore();
  const s = createSaver({ path: "a.md", read: () => "now", write: fake.write, delay: 30 });
  s.touch();
  const t0 = Date.now();
  assert.equal(await s.flush(), true);
  assert.ok(Date.now() - t0 < 25, "flush did not wait for the delay");
  assert.equal(fake.store.get("a.md"), "now");
  await sleep(80);
  assert.equal(fake.calls.length, 1);
  assert.equal(s.dirty(), false);
  assert.equal(await s.flush(), true); // nothing dirty: no write
  assert.equal(fake.calls.length, 1);
});

test("saver: a failed write keeps the text dirty and the next flush retries", async () => {
  const fake = fakeStore();
  let fail = true;
  const states = [];
  const write = async (path, text) => {
    if (fail) { fail = false; throw new Error("disk full"); }
    return fake.write(path, text);
  };
  const s = createSaver({ path: "a.md", read: () => "precious", write, delay: 5, onState: (st, err) => states.push([st, err && err.message]) });
  s.touch();
  assert.equal(await s.flush(), false);
  assert.equal(s.dirty(), true);
  assert.deepEqual(states.at(-1), ["failed", "disk full"]);
  await sleep(30); // no automatic retry
  assert.equal(fake.calls.length, 0);
  assert.equal(await s.flush(), true);
  assert.equal(fake.store.get("a.md"), "precious");
  assert.equal(s.dirty(), false);
  assert.equal(states.at(-1)[0], "saved");
});

test("saver: 100 fast A/B/A switches never mix up the files", async () => {
  let seed = 123456789;
  const rnd = () => { seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0; return seed / 4294967296; };
  const fake = fakeStore(() => Math.floor(rnd() * 9)); // 0..8 ms
  const buf = { "A.md": "", "B.md": "" };
  const lastTyped = {};
  const makeSaver = path => createSaver({ path, read: () => buf[path], write: fake.write, delay: 1 + Math.floor(rnd() * 3) });
  let cur = "A.md";
  let saver = makeSaver(cur);
  const pending = [];
  for (let i = 0; i < 100; i += 1) {
    const text = `${cur}#${i}`; // unique, names the file it was typed into
    buf[cur] = text;
    lastTyped[cur] = text;
    saver.touch();
    if (rnd() < 0.5) await sleep(Math.floor(rnd() * 4)); // sometimes let the timer fire before switching
    const old = saver;
    const flushed = old.flush();
    if (rnd() < 0.5) await flushed; else pending.push(flushed);
    cur = cur === "A.md" ? "B.md" : "A.md";
    saver = makeSaver(cur);
  }
  pending.push(saver.flush());
  const results = await Promise.all(pending);
  assert.ok(results.every(r => r === true), "every flush ended with nothing unsaved");
  for (const [path, text] of fake.calls) {
    assert.ok(text.startsWith(`${path}#`), `write to ${path} carried foreign text ${text}`);
  }
  for (const path of Object.keys(buf)) {
    assert.equal(fake.store.get(path), lastTyped[path], `${path} holds its own last text`);
  }
});
