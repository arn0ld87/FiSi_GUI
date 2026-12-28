import test from "node:test";
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { capped, documentState, fingerprint, summary } from "../fisi_gui/static/history.js";
import { packProject, unpackProject } from "../fisi_gui/static/guide/progress.js";

const size = value => Buffer.byteLength(JSON.stringify(value));
const base = { art: "claude", id: "1", zeit: "now" };
const last = { kind: "text", text: "Ende" };
for (const { bytes, char, cut } of JSON.parse(readFileSync(new URL("history.json", import.meta.url)))) {
  test("history at " + bytes + " bytes", () => {
    const first = { kind: "user", text: "" };
    const entry = { ...base, events: [first, last] };
    const gap = bytes - size(entry), width = size(char) - 2;
    first.text = char.repeat(Math.floor(gap / width)) + "x".repeat(gap % width);
    assert.equal(size(entry), bytes);
    const saved = capped(entry);
    assert.deepEqual(saved, cut ? { ...base, truncated: true, events: [last] } : entry);
    assert.deepEqual(summary(saved), base);
    assert.deepEqual(capped(saved), saved);
  });
}
test("a single oversized event retains its Unicode suffix", () => {
  const saved = capped({ ...base, events: [{ kind: "text", text: "😀".repeat(110000) + "Ende" }] });
  assert.ok(size(saved) <= 400000);
  assert.match(saved.events[0].text, /^(😀)+Ende$/u);
  assert.equal(saved.truncated, true);
});
test("local events survive web import", () => {
  const history = [{ ...base, truncated: true, permission: "read", events: [
    { kind: "tool", text: "Lesen" }, last, { kind: "result", text: "Ende", is_error: false, cost_usd: 0.1, duration_ms: 12, denials: ["Bash"], denied_export: { file: "doku.md", params: { toc: "0", lof: true, format: "pdf" } }, session_id: null },
  ] }];
  const raw = packProject({ files: [], progress: {}, history });
  assert.deepEqual(unpackProject(raw, p => p).history.map(capped), history);
});
test("successful CLI metadata cannot crowd out the visible answer", () => {
  const text = "a".repeat(450000) + "Ende";
  const saved = capped({ ...base, events: [{ kind: "text", text }, { kind: "result", text, cost_usd: 1.0 }] });
  assert.equal(size(saved), 400000);
  assert.ok(saved.events[0].text.endsWith("Ende"));
  assert.equal(saved.events[1].text, "");
});
test("dropping stored context alone does not claim visible messages are missing", () => {
  const entry = { ...base, events: [last] };
  assert.deepEqual(capped({ ...entry, messages: [{ role: "user", content: "x".repeat(400000) }] }), entry);
});
for (const { name, entry, current, stand, sub, neu } of JSON.parse(readFileSync(new URL("document-state.json", import.meta.url)))) {
  test("state of the document: " + name, () => {
    const found = documentState(entry, current);
    if (stand === null) assert.equal(found, null);
    else assert.deepEqual([found.stand, found.sub, found.neu], [stand, sub, neu]);
  });
}
test("the state of the document survives a backup, a damaged one drops the entry", () => {
  const entry = { ...base, datei: "doku.md", events: [last], fassung: { "doku.md": "ab" } };
  assert.deepEqual(unpackProject(packProject({ files: [], progress: {}, history: [entry] }), p => p).history, [entry]);
  const damaged = { ...entry, fassung: { "doku.md": 1 } };
  assert.equal(unpackProject(packProject({ files: [], progress: {}, history: [damaged] }), p => p).history.length, 0);
});
test("fingerprint is SHA-256 of the UTF-8 text", async () => {
  assert.equal(await fingerprint("ä"), createHash("sha256").update("ä").digest("hex"));
});
