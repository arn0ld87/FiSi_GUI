// Tests of the file preselection per phase. Run: node facharbeit/gui/tests/test_preselect.mjs
import assert from "node:assert/strict";
import { fileForPhase } from "../fisi_gui/static/guide/preselect.js";

const rollen = { antrag: "antrag.md", doku: "doku.md" };
const files = ["antrag.md", "doku.md", "notiz.md"];
const pick = (phase, extra = {}) => fileForPhase({ phase, rollen, files, manual: false, ...extra });
const tests = [];
const test = (name, fn) => tests.push([name, fn]);

test("application phase selects the application", () => assert.equal(pick("antrag"), "antrag.md"));
test("documentation, check and submission select the documentation", () => {
  for (const phase of ["doku", "pruefen", "abgabe"]) assert.equal(pick(phase), "doku.md", phase);
});
test("phases without a role leave the selection alone", () => assert.equal(pick("fachgespraech"), null));
test("no fixed file leaves the selection alone", () => assert.equal(pick("pruefen", { rollen: { antrag: "", doku: "" } }), null));
test("a deleted fixed file is not selected", () => assert.equal(pick("antrag", { files: ["doku.md"] }), null));
test("a preselected file of the other role is cleared when the phase has no fixed file", () => {
  assert.equal(pick("antrag", { rollen: { antrag: "", doku: "doku.md" }, auto: true }), "");
  assert.equal(pick("antrag", { rollen: { antrag: "", doku: "doku.md" }, auto: false }), null);   // picked by hand: stays
  assert.equal(pick("fachgespraech", { auto: true }), null);                                       // no role: stays
});
test("a file picked by hand stays", () => assert.equal(pick("doku", { manual: true }), null));

let failed = 0;
for (const [name, fn] of tests) {
  try { fn(); console.log(`ok   ${name}`); } catch (e) { failed++; console.log(`FAIL ${name}\n${e.message}`); }
}
console.log(`${tests.length - failed} of ${tests.length} passed`);
process.exit(failed ? 1 : 0);
