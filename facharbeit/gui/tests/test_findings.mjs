import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { findingsOf, interpret, normalize, rulesOf, statusText } from "../fisi_gui/static/findings.js";

// Saved fields from check_doc.py and check_antrag.py --strict --json on probelauf-8021x.
for (const [action, file, count, state] of [["doc", "projektdokumentation", 135, "strict"], ["antrag", "projektantrag", 12, "ok"]]) {
  test("802.1X " + action, () => {
    const report = JSON.parse(readFileSync(new URL("./fixtures/8021x-" + action + ".json", import.meta.url)));
    const text = readFileSync(new URL("../../probelauf-8021x/" + file + ".md", import.meta.url), "utf8");
    const found = findingsOf(report, text);
    assert.equal(found.length, count);
    assert.ok(found.every(b => b.abschnitt));
    assert.equal(interpret(report).stateKey, state);
    assert.match(statusText(count, "", action === "antrag"), /nie „bestanden“/);
  });
}
test("highest weight wins on shared lines, unknown weights stay advisory", () => {
  const befunde = normalize(["constructor", "strict", "immer"].map(gewicht => ({ gewicht, zeile: 2 })));
  const result = interpret({ befunde }, 1);
  assert.deepEqual(result.sorted.map(b => b.gewicht), ["immer", "strict", "hinweis"]);
  assert.equal(result.markers.get(2), "immer");
  assert.equal(result.stateKey, "immer");
  assert.match(statusText(0), /nicht „bestanden“/);
  assert.match(statusText(1), /^1 Befund\./);
  assert.match(statusText(2), /^2 Befunde\./);
});
test("a result names the rules it was made with, never the installed ones", () => {
  const regelstand = { datum: "2026-12-26", sha256: "0123456789abcdef".repeat(4) };
  assert.equal(rulesOf({ action: "check_doc", report: { regelstand } }), "2026-12-26, 0123456789abcdef");
  assert.equal(rulesOf({ action: "wirtschaftlichkeit", stderr: "Regelstand: 2026-12-26, sha256 0123456789abcdef\n" }), "2026-12-26, 0123456789abcdef");
  assert.equal(rulesOf({ action: "check_doc", report: { befunde: [] } }), "nicht festgehalten");
  assert.equal(rulesOf({ action: "export" }), "–");
});
