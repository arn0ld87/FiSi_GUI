// Tests of the check profile taken from the project file (issue #49). Run: node facharbeit/gui/tests/test_profil.mjs
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { blank, compose } from "../fisi_gui/static/antrag/form.js";
import { practiceApplies, profileFor, projectProfile } from "../fisi_gui/static/guide/profil.js";

const here = dirname(fileURLToPath(import.meta.url));
const SKILL = join(here, "../../abschlussarbeit");
const raw = JSON.parse(readFileSync(join(SKILL, "profiles/profile.json"), "utf8"));
// The same reduction the GUI gets from checks.profiles().
const profiles = {
  berufe: Object.entries(raw.berufe).map(([key, v]) => ({ key, kurz: v.kurz, name: v.name, max_stunden: v.max_stunden })),
  kammern: Object.entries(raw.kammern).map(([key, v]) => ({ key, name: v.name, prueferpraxis_berufe: v.prueferpraxis_berufe })),
  standard: raw.standard,
};
const akte = (beruf, kammer) => ({ beruf: { wert: beruf }, kammer: { wert: kammer } });

test("the profession of the project file becomes its profile key", () => {
  assert.equal(profileFor(profiles, akte("Fachinformatiker/-in Fachrichtung Anwendungsentwicklung", "")).beruf, "fiae");
  assert.equal(profileFor(profiles, akte("FISI", "")).beruf, "fisi");
  assert.equal(profileFor(profiles, akte("Koch", "")).beruf, "");
});

test("a known chamber gets its profile, any other chamber the one without chamber rules", () => {
  assert.equal(profileFor(profiles, akte("", "IHK zu Leipzig")).kammer, "leipzig");
  assert.equal(profileFor(profiles, akte("", "ihk leipzig")).kammer, "leipzig");
  assert.equal(profileFor(profiles, akte("", "IHK Halle-Dessau")).kammer, "allgemein");
  assert.equal(profileFor(profiles, akte("", "IHK für München und Oberbayern")).kammer, "allgemein");
});

test("without a project file or without facts the standard applies", () => {
  assert.deepEqual(profileFor(profiles, null), { beruf: "", kammer: "" });
  assert.deepEqual(profileFor(profiles, akte("", "")), { beruf: "", kammer: "" });
});

test("the examiners' practice counts only where it was collected", () => {
  assert.equal(practiceApplies(profiles, { beruf: "", kammer: "" }), true);            // standard: FISI, Leipzig
  assert.equal(practiceApplies(profiles, { beruf: "fiae", kammer: "leipzig" }), false);
  assert.equal(practiceApplies(profiles, { beruf: "fisi", kammer: "allgemein" }), false);
});

test("the profile of a project is read from its project file", async () => {
  const text = "# Projektakte\n\n## Rahmen\n\n| Feld | Wert | Status |\n|---|---|---|\n"
    + "| Ausbildungsberuf | Fachinformatiker/-in Fachrichtung Anwendungsentwicklung | ANGABE |\n| Zuständige Stelle | IHK Dresden | ANGABE |\n";
  assert.deepEqual(await projectProfile({ fileText: async () => text }, profiles), { beruf: "fiae", kammer: "allgemein" });
  assert.deepEqual(await projectProfile({ fileText: async () => null }, profiles), { beruf: "", kammer: "" });
  assert.deepEqual(await projectProfile({ fileText: async () => { throw new Error("no file"); } }, profiles), { beruf: "", kammer: "" });
  assert.deepEqual(await projectProfile({}, profiles), { beruf: "", kammer: "" });
});

// The acceptance case of the issue: the same 70-hour application, judged with the keys profileFor() yields.
test("a 70-hour plan passes for FIAE and is flagged for FISI, and the report names the profile", () => {
  const data = JSON.parse(readFileSync(join(here, "../build/web/skill/antrag.json"), "utf8"));
  const v = blank(data);
  v["5"].rows.forEach((r, n) => { r.stunden = n ? "0" : "70"; });
  const file = join(mkdtempSync(join(tmpdir(), "fisi-profil-")), "antrag.md");
  writeFileSync(file, compose(data, v).text);
  const run = profile => {
    const args = [join(SKILL, "scripts/check_antrag.py"), file, "--json"];
    if (profile.beruf) args.push("--beruf", profile.beruf);
    if (profile.kammer) args.push("--kammer", profile.kammer);
    return JSON.parse(spawnSync("python3", args, { encoding: "utf8" }).stdout);
  };
  const over = r => r.befunde.filter(b => b.regel.startsWith("rahmen."));
  const fiae = run(profileFor(profiles, akte("Fachinformatiker/-in Fachrichtung Anwendungsentwicklung", "IHK Dresden")));
  const fisi = run(profileFor(profiles, akte("", "")));
  assert.equal(fiae.gesamt_stunden, 70);
  assert.equal(over(fiae).length, 0, "FIAE: 70 of 80 hours");
  assert.ok(over(fisi).length, "FISI: 70 of 40 hours");
  assert.match(fiae.profil, /FIAE/);
  assert.match(fiae.profil, /ohne Kammerprofil/);
  assert.match(fisi.profil, /FISI, IHK zu Leipzig/);
});
