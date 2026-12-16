// Calculators: what the sliders send must be valid script input, and the chart must show the
// script's own figures. node gui/tests/test_calc.mjs
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { chartData, de, euro, nwaCsv, postenLines, tableText } from "../fisi_gui/static/calc/view.js";

const here = dirname(fileURLToPath(import.meta.url));
const SCRIPT = join(here, "../../abschlussarbeit/scripts/wirtschaftlichkeit.py");
const run = (...args) => execFileSync("python3", [SCRIPT, ...args], { encoding: "utf-8" });

test("German numbers and euro cells", () => {
  assert.equal(de(0.32), "0,32");
  assert.equal(de(3710), "3710");
  assert.equal(euro("-1.234,56 €"), -1234.56);
  assert.equal(euro("**4.230,00 €**"), 4230);
  assert.equal(euro("Betrag"), null);
});

test("amortisation chart shows the balance from the script table", () => {
  const out = run("amort", "--investition", de(3710), "--einsparung", de(385), "--laufend", de(14.02));
  const data = chartData("amort", out);
  assert.equal(data[0].value, -3710);
  assert.ok(data.at(-1).value > 0, "last period is positive");
  assert.equal(data.length, Math.ceil(3710 / (385 - 14.02)) + 2);
});

test("cost rows become script posten, the chart leaves out the sum", () => {
  const posten = postenLines([
    { name: "Prüfling", art: "stunden", menge: 40, satz: 15.5, betrag: 0 },
    { name: "Hard:ware", art: "betrag", menge: 0, satz: 0, betrag: 1890 },
    { name: "  ", art: "betrag", menge: 0, satz: 0, betrag: 99 },
  ]);
  assert.deepEqual(posten, ["Prüfling:40h*15,5", "Hard ware:1890"]);
  const out = run("kosten", "--posten", ...posten);
  assert.deepEqual(chartData("kosten", out).map(d => d.value), [620, 1890]);
  assert.match(tableText(out), /\*\*2\.510,00 €\*\*/);
});

test("NWA grid becomes a CSV the script reads, totals reach the chart", () => {
  const csv = nwaCsv(["A; x", "B"], [{ name: "Kosten", gewicht: 60, punkte: [6, 8] }, { name: "Sicherheit", gewicht: 40, punkte: [9.5, 6] }]);
  const dir = mkdtempSync(join(tmpdir(), "calc-"));
  writeFileSync(join(dir, "nwa.csv"), csv);
  const out = run("nwa", join(dir, "nwa.csv"));
  assert.deepEqual(chartData("nwa", out), [{ label: "A  x", value: 7.4 }, { label: "B", value: 7.2 }]);
});
