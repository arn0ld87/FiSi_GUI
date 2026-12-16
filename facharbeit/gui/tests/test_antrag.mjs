// Guided application form: fields from the skill, Markdown round trip, sum, and check_antrag on the result.
// python3 gui/build_web.py && node gui/tests/test_antrag.mjs
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { EMPTY, blank, compose, findingsByField, hours, limitFor, parse, sumPlan } from "../fisi_gui/static/antrag/form.js";

const here = dirname(fileURLToPath(import.meta.url));
const data = JSON.parse(readFileSync(join(here, "../build/web/skill/antrag.json"), "utf-8"));
const SCRIPT = join(here, "../../abschlussarbeit/scripts/check_antrag.py");
const tmp = mkdtempSync(join(tmpdir(), "antrag-"));

function checkAntrag(text) {
  const file = join(tmp, "antrag.md");
  writeFileSync(file, text);
  const r = spawnSync("python3", [SCRIPT, file, "--json"], { encoding: "utf-8" });
  return JSON.parse(r.stdout);
}

test("every section of the template becomes a field; help sits on the top-level section", () => {
  const nrs = data.felder.map(f => f.nr);
  for (const n of ["1", "2", "3", "3.1", "4", "4.5", "5", "6", "7", "8"]) assert.ok(nrs.includes(n), n);
  const plan = data.felder.find(f => f.nr === "5");
  assert.ok(plan.zeitplan.length >= 6 && plan.zeitplan.some(p => p.phase === "Puffer"));
  for (const f of data.felder) {
    if (f.nr.includes(".")) assert.equal(f.beispiel, "", `${f.nr}: kein eigenes Beispiel`);
    if (!f.gruppe) assert.ok(f.erwartung.length, `${f.nr}: Erwartung aus der Vorlage`);
  }
  assert.ok(data.felder.find(f => f.nr === "3").beanstandungen.length > 3);
  assert.ok(data.felder.find(f => f.nr === "1").beispiel.length > 20);
});

test("compose and parse are inverse; hand-edited whitespace does not break it", () => {
  const v = blank(data);
  v["1"] = "Einführung einer zentralen Protokollierung";
  v["3.2"] = "Zeile 1\n\nZeile 2 mit | Strich";
  v["5"].rows[0].stunden = "4,5";
  const { text } = compose(data, v);
  const back = parse(data, text);
  assert.equal(back.known, data.felder.length);
  assert.deepEqual(back.values, v);
  assert.equal(compose(data, back.values).text, text);
  assert.equal(parse(data, text.replace(/\n/g, "\r\n")).values["3.2"], v["3.2"]);
});

test("every line knows its field, so a placeholder is shown where it is", () => {
  const { text, lines } = compose(data, blank(data));
  const rows = text.split("\n");
  assert.ok(lines.length >= rows.length - 1);
  rows.forEach((l, i) => {
    const m = l.match(/^#{2,3} (\d+(?:\.\d+)?)/);
    if (m) assert.equal(lines[i], m[1], `Zeile ${i + 1}`);
  });
  assert.equal(lines[rows.findIndex(l => l.startsWith("## 1."))+ 2], "1");
});

test("a file in another structure is recognised as such", () => {
  assert.ok(parse(data, "# Mein Antrag\n\nFreier Text.\n").known < 3);
});

test("hours and sum accept the German comma and name rows without a number", () => {
  assert.equal(hours("4,5"), 4.5);
  assert.equal(hours("6 h"), 6);
  assert.equal(hours("-3"), null);
  assert.equal(hours("3*4"), null);
  assert.deepEqual(sumPlan([{ stunden: "4,5" }, { stunden: "" }, { stunden: "3.5" }]), { sum: 8, missing: [1] });
});

test("the hour limit follows the profession in the project file, FISI otherwise", () => {
  const profiles = { berufe: [{ key: "fisi", kurz: "FISI", name: "Fachinformatiker/-in Fachrichtung Systemintegration", max_stunden: 40, fundstelle: "§ 20" },
    { key: "fiae", kurz: "FIAE", name: "Fachinformatiker/-in Fachrichtung Anwendungsentwicklung", max_stunden: 80, fundstelle: "§ 12" }] };
  assert.equal(limitFor(profiles, "FIAE").stunden, 80);
  assert.equal(limitFor(profiles, "Fachinformatiker/-in Fachrichtung Anwendungsentwicklung").stunden, 80);
  assert.equal(limitFor(profiles, "").stunden, 40);
});

test("an empty form is all open placeholders, and check_antrag reads it", () => {
  const { text } = compose(data, blank(data));
  assert.ok(text.split(EMPTY).length > 15);
  const r = checkAntrag(text);
  assert.notEqual(r.exit_code, 2, "nichts geprüft");
});

test("a plan over the limit is flagged and lands at the plan field", () => {
  const v = blank(data);
  v["5"].rows.forEach(r => { r.stunden = "6"; });
  const { text, lines } = compose(data, v);
  const r = checkAntrag(text);
  const over = r.befunde.filter(b => b.regel.startsWith("rahmen."));
  assert.ok(over.length, "Rahmen überschritten");
  assert.ok(findingsByField(over, lines)["5"]?.length);
});

test("the example is offered only as fictitious and the learner writes the text", () => {
  const view = readFileSync(join(here, "../fisi_gui/static/antrag/view.js"), "utf-8");
  assert.match(view, /Fiktives Beispiel/);
  assert.match(view, /nicht abschreiben/);
  assert.doesNotMatch(view, /values\[[^\]]+\]\s*=\s*f\.beispiel/);
});
