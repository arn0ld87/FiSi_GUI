// Tests of the check profile taken from the project file (issue #49). Run: node facharbeit/gui/tests/test_profil.mjs
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { blank, compose, limitFor } from "../fisi_gui/static/antrag/form.js";
import { chamberConflict, pageRule, practiceApplies, profileFor, projectProfile } from "../fisi_gui/static/guide/profil.js";

const here = dirname(fileURLToPath(import.meta.url));
const SKILL = join(here, "../../abschlussarbeit");
const raw = JSON.parse(readFileSync(join(SKILL, "profiles/profile.json"), "utf8"));
// The same reduction the GUI gets from checks.profiles().
const profiles = {
  berufe: Object.entries(raw.berufe).map(([key, v]) => ({ key, kurz: v.kurz, name: v.name, max_stunden: v.max_stunden })),
  kammern: Object.entries(raw.kammern).map(([key, v]) => ({ key, name: v.name, prueferpraxis_berufe: v.prueferpraxis_berufe,
    suchwoerter: v.suchwoerter ?? [], seiten: v.seiten ?? "" })),
  standard: raw.standard,
};
const akte = (beruf, key, name = "") => ({ beruf: { wert: beruf }, kammerprofil: { wert: key }, kammer: { wert: name } });

test("the profession of the project file becomes its profile key", () => {
  assert.equal(profileFor(profiles, akte("Fachinformatiker/-in Fachrichtung Anwendungsentwicklung", "")).beruf, "fiae");
  assert.equal(profileFor(profiles, akte("FISI", "")).beruf, "fisi");
  assert.equal(profileFor(profiles, akte("Koch", "")).beruf, "unbekannt");
  assert.equal(profileFor(profiles, akte("FISI oder FIAE", "")).beruf, "unbekannt");
});

test("the chamber is the key the learner has set, never a name, a town or a guess", () => {
  for (const k of profiles.kammern) assert.equal(profileFor(profiles, akte("", k.key)).kammer, k.key);
  assert.equal(profileFor(profiles, akte("", " `Koeln` ")).kammer, "koeln", "as Claude Code may write it");
  for (const wert of ["", "IHK zu Leipzig", "Köln", "leipzig oder koeln", "dresden"]) assert.equal(profileFor(profiles, akte("", wert)).kammer, "", wert);
  for (const k of profiles.kammern) assert.equal(profileFor(profiles, akte("", "", k.name)).kammer, "", `${k.name} is only a name`);
  assert.equal(profileFor(profiles, akte("", "koeln", "IHK zu Leipzig")).kammer, "koeln", "the name changes nothing");
});

test("another known chamber in the project file is reported, and only that", () => {
  const named = (key, text) => chamberConflict(profiles, key, text)?.key;
  const cases = { "IHK zu Leipzig": "leipzig", "ihk leipzig": "leipzig", "IHK München": "muenchen", "ihk muenchen": "muenchen", "IHK Stuttgart": "stuttgart", "IHK Bielefeld": "bielefeld",
    "IHK Münster": "muenster", "IHK Nord-Westfalen": "muenster", "IHK Nürnberg": "nuernberg", "IHK Augsburg": "augsburg", "IHK Mannheim": "rhein-neckar",
    "IHK Essen": "essen", "Frankfurt/Main": "frankfurt", "IHK Frankfurt a. M.": "frankfurt" };
  for (const [text, key] of Object.entries(cases)) {
    assert.equal(named("koeln", text), key, text);
    assert.equal(named(key, text), undefined, `${text} fits`);
    assert.equal(named("", text), undefined, "nothing set yet: that is a question, not a conflict");
  }
  for (const k of profiles.kammern.filter(x => x.key !== "allgemein")) assert.equal(named("allgemein", k.name), k.key, k.name);
  for (const text of ["", "Berufsschule", "IHK Frankfurt (Oder)", "IHK Hessen", "IHK Köln oder Düsseldorf", "IHK Köln und Dresden", "HWK Berlin", "Handwerkskammer zu Leipzig",
    "Die Server stehen in Essen", "IHK Halle-Dessau"]) assert.equal(named("hamburg", text), undefined, text);
});

test("the page rule names its chamber and holds only for FISI", () => {
  assert.match(pageRule(profiles, { beruf: "", kammer: "muenster" }), /^IHK Nord Westfalen: höchstens 12 Seiten/);
  assert.match(pageRule(profiles, { beruf: "fisi", kammer: "leipzig" }), /15 bis 25 Seiten/);
  assert.match(pageRule(profiles, { beruf: "fisi", kammer: "dortmund" }), /^IHK zu Dortmund: 20 bis 25 Seiten/);
  assert.equal(pageRule(profiles, { beruf: "fiae", kammer: "koeln" }), "", "collected for FISI only");
  for (const kammer of ["", "allgemein", "bielefeld"]) assert.equal(pageRule(profiles, { beruf: "fisi", kammer }), "", kammer);
});

test("without a project file or without facts the standard profession applies and no chamber", () => {
  assert.deepEqual(profileFor(profiles, null), { beruf: "", kammer: "" });
  assert.deepEqual(profileFor(profiles, akte("", "")), { beruf: "", kammer: "" });
});

test("the examiners' practice counts only where it was collected", () => {
  assert.equal(practiceApplies(profiles, { beruf: "", kammer: "leipzig" }), true);   // standard: FISI
  assert.equal(practiceApplies(profiles, { beruf: "fisi", kammer: "" }), false);
  assert.equal(practiceApplies(profiles, { beruf: "fiae", kammer: "leipzig" }), false);
  assert.equal(practiceApplies(profiles, { beruf: "fisi", kammer: "allgemein" }), false);
});

test("the profile of a project is read from its project file", async () => {
  const text = "# Projektakte\n\n## Rahmen\n\n| Feld | Wert | Status |\n|---|---|---|\n"
    + "| Ausbildungsberuf | Fachinformatiker/-in Fachrichtung Anwendungsentwicklung | ANGABE |\n| Zuständige Stelle | IHK Dresden | ANGABE |\n| Kammerprofil (Schlüssel) | allgemein | ANGABE |\n";
  assert.deepEqual(await projectProfile({ fileText: async () => text }, profiles), { beruf: "fiae", kammer: "allgemein" });
  assert.deepEqual(await projectProfile({ fileText: async () => null }, profiles), { beruf: "", kammer: "" });
  assert.deepEqual(await projectProfile({ fileText: async () => { throw new Error("read failed"); } }, profiles), { beruf: "unbekannt", kammer: "" });
  assert.deepEqual(await projectProfile({ listFiles: async () => [], fileText: async () => { throw new Error("not found"); } }, profiles), { beruf: "", kammer: "" });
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
  const fiae = run(profileFor(profiles, akte("Fachinformatiker/-in Fachrichtung Anwendungsentwicklung", "allgemein")));
  const fisi = run(profileFor(profiles, akte("", "leipzig")));
  assert.equal(fiae.gesamt_stunden, 70);
  assert.equal(over(fiae).length, 0, "FIAE: 70 of 80 hours");
  assert.ok(over(fisi).length, "FISI: 70 of 40 hours");
  assert.match(fiae.profil, /FIAE/);
  assert.match(fiae.profil, /ohne Kammerprofil/);
  assert.match(fisi.profil, /FISI, IHK zu Leipzig/);
});

test("known professions use their own hours and explicit uncertainty has no FISI limit or chamber practice", () => {
  for (const p of profiles.berufe) {
    for (const name of [p.kurz, p.name, `${p.name} (${p.kurz})`]) {
      const resolved = profileFor(profiles, akte(name, "leipzig"));
      assert.equal(resolved.beruf, p.key, name);
      assert.equal(limitFor(profiles, name).stunden, p.max_stunden, name);
      assert.equal(practiceApplies(profiles, resolved), p.key === "fisi");
      assert.equal(Boolean(pageRule(profiles, resolved)), p.key === "fisi");
    }
  }
  for (const name of ["Koch", "Nicht-FISI", "FISI oder FIAE", "FISI / Koch", "FISI (vielleicht)", "?"]) {
    const resolved = profileFor(profiles, akte(name, "leipzig"));
    assert.equal(resolved.beruf, "unbekannt", name);
    assert.equal(limitFor(profiles, name), null);
    assert.equal(practiceApplies(profiles, resolved), false);
    assert.equal(pageRule(profiles, resolved), "");
  }
  assert.equal(limitFor(profiles, "").stunden, raw.berufe.fisi.max_stunden);
});
