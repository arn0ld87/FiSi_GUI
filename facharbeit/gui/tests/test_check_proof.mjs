import assert from "node:assert/strict";
import { test } from "node:test";
import { cleanProof, freshRun, recordCheck } from "../fisi_gui/static/guide/check-proof.js";
import { exportGate } from "../fisi_gui/static/guide/plan.js";
import { cleanProgress, emptyProgress, packProject, unpackProject } from "../fisi_gui/static/guide/progress.js";

const hash = "a".repeat(64), rules = "b".repeat(64);
const context = { stamp: '["FISI","leipzig"]', profile: { beruf: "fisi", kammer: "leipzig" } };
const current = { ...context, hash, rules };
const result = (action = "check_doc") => ({ proof: { hash, rules, action, flags: ["--strict"], profile: { beruf: "fisi", kammer: "leipzig", rahmen_stunden: 40 } },
  checked_text: "# Original\n\nText", report: { befunde: [] } });

test("records the checked snapshot; a new version and missing state must be stale", () => {
  const p = emptyProgress();
  recordCheck(p, "check_doc", "doku.md", result(), context);
  assert.equal(p.laeufe.doku.hash, hash);
  assert.equal(exportGate(p, "doku.md", current), null);
  assert.equal(exportGate(p, "doku.md", { ...current, hash: "c".repeat(64) }).art, "geaendert");
  assert.equal(exportGate(p, "doku.md", null).art, "geaendert");
  assert.equal(exportGate(p, "doku.md", { ...current, rules: "d".repeat(64) }).art, "geaendert");
  assert.equal(exportGate(p, "doku.md", { ...current, stamp: '["FIAE","leipzig"]' }).art, "geaendert");
  assert.equal(freshRun(p.laeufe.doku, { ...current, flags: [] }, "check_doc"), false);
});

test("compares only with a check for the same chamber and profession", () => {
  const p = emptyProgress(), at = stamp => ({ ...context, stamp });
  assert.equal(recordCheck(p, "check_doc", "doku.md", result(), at('["FISI","koeln"]')).vorher, null, "first check");
  assert.deepEqual(recordCheck(p, "check_doc", "doku.md", result(), at('["FISI","koeln"]')).vorher, []);
  assert.equal(recordCheck(p, "check_doc", "doku.md", result(), at('["FISI","stuttgart"]')).vorher, null, "other chamber");
  assert.equal(p.laeufe.doku.vorher, null);
  assert.equal(recordCheck(p, "check_doc", "doku.md", result(), at('["FIAE","stuttgart"]')).vorher, null, "other profession");
});

test("wrong check cannot count for a role or be accepted on export", () => {
  const p = emptyProgress();
  p.rollen.antrag = "probe.md";
  assert.deepEqual(recordCheck(p, "check_doc", "probe.md", result(), context), { wrongRole: true });
  assert.equal(p.laeufe.antrag, null);
  assert.equal(p.laeufe.doku, null);
  assert.equal(exportGate(p, "probe.md", current).art, "ungeprueft");
  recordCheck(p, "check_antrag", "probe.md", result("check_antrag"), context);
  assert.equal(exportGate(p, "probe.md", current), null);
  assert.equal(exportGate(p, "probe.md", { ...current, profile: { beruf: "fiae", kammer: "leipzig" } }).art, "geaendert");
});

test("old records without proof are stale and valid proof survives project export/import", () => {
  const p = emptyProgress();
  p.rollen.doku = "probe.md";
  p.laeufe.doku = { datei: "probe.md", hash, zeit: "2026-12-25", befunde: [] };
  assert.equal(exportGate(p, "probe.md", current).art, "geaendert");
  recordCheck(p, "check_doc", "probe.md", result(), context);
  recordCheck(p, "check_doc", "andere.md", result(), context);
  const loaded = unpackProject(packProject({ files: [], progress: p, history: [] }), n => n).progress;
  assert.equal(exportGate(loaded, "probe.md", current), null);
  assert.equal(exportGate(loaded, "andere.md", current), null);
  assert.equal(cleanProof({ ...p.laeufe.doku.proof, action: "rm" }), null);
  assert.deepEqual(cleanProgress(p).laeufe.doku.proof.flags, ["--strict"]);
});
