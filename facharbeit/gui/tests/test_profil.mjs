// Tests of the check profile taken from the project file (issue #49). Run: node facharbeit/gui/tests/test_profil.mjs
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { blank, compose, limitFor } from "../fisi_gui/static/antrag/form.js";
import { pageRule, practiceApplies, profileFor, projectProfile } from "../fisi_gui/static/guide/profil.js";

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
const akte = (beruf, kammer) => ({ beruf: { wert: beruf }, kammer: { wert: kammer } });

test("the profession of the project file becomes its profile key", () => {
  assert.equal(profileFor(profiles, akte("Fachinformatiker/-in Fachrichtung Anwendungsentwicklung", "")).beruf, "fiae");
  assert.equal(profileFor(profiles, akte("FISI", "")).beruf, "fisi");
  assert.equal(profileFor(profiles, akte("Koch", "")).beruf, "unbekannt");
  assert.equal(profileFor(profiles, akte("FISI oder FIAE", "")).beruf, "unbekannt");
});

test("a known chamber gets its profile, any other chamber the one without chamber rules", () => {
  assert.equal(profileFor(profiles, akte("", "IHK zu Leipzig")).kammer, "leipzig");
  assert.equal(profileFor(profiles, akte("", "ihk leipzig")).kammer, "leipzig");
  assert.equal(profileFor(profiles, akte("", "IHK Halle-Dessau")).kammer, "allgemein");
  assert.equal(profileFor(profiles, akte("", "IHK Dresden")).kammer, "allgemein");
});

test("every chamber is found by its own name, and only that one", () => {
  for (const k of profiles.kammern.filter(x => x.key !== "allgemein")) assert.equal(profileFor(profiles, akte("", k.name)).kammer, k.key, k.name);
});

test("chambers are found by the names people write", () => {
  const cases = { "IHK München": "muenchen", "ihk muenchen": "muenchen", "IHK Stuttgart": "stuttgart", "IHK Koeln": "koeln", "IHK Bielefeld": "bielefeld",
    "IHK Münster": "muenster", "IHK Nord-Westfalen": "muenster", "IHK Nürnberg": "nuernberg", "IHK Augsburg": "augsburg", "IHK Mannheim": "rhein-neckar",
    "IHK Essen": "essen", "Frankfurt/Main": "frankfurt", "IHK Frankfurt a. M.": "frankfurt" };
  for (const [text, key] of Object.entries(cases)) assert.equal(profileFor(profiles, akte("", text)).kammer, key, text);
});

test("similar names, two chambers and chambers of crafts get no chamber profile", () => {
  for (const text of ["IHK Frankfurt (Oder)", "IHK Ostbrandenburg", "IHK Hessen", "IHK Bodensee-Oberschwaben", "IHK Lippe zu Detmold", "IHK Mittlerer Niederrhein",
    "IHK Köln oder Düsseldorf", "IHK Köln oder IHK zu Leipzig", "IHK Köln oder Dresden", "IHK Köln und IHK Dresden", "IHK Köln und Dresden", "IHK Köln / Dresden", "HWK Berlin", "Handwerkskammer zu Leipzig", "Handwerkskammer für München und Oberbayern"])
    assert.equal(profileFor(profiles, akte("", text)).kammer, "allgemein", text);
});

test("an older skill folder without search words still knows its chambers by name", () => {
  const old = { kammern: [{ key: "leipzig", name: "IHK zu Leipzig" }, { key: "allgemein", name: "ohne Kammerprofil" }] };
  assert.equal(profileFor(old, akte("", "ihk leipzig")).kammer, "leipzig");
  assert.equal(profileFor(old, akte("", "IHK Berlin")).kammer, "allgemein");
});

test("the page rule names its chamber and holds only for FISI", () => {
  assert.match(pageRule(profiles, { beruf: "", kammer: "muenster" }), /^IHK Nord Westfalen: höchstens 12 Seiten/);
  assert.match(pageRule(profiles, { beruf: "fisi", kammer: "leipzig" }), /15 bis 25 Seiten/);
  assert.match(pageRule(profiles, { beruf: "fisi", kammer: "dortmund" }), /^IHK zu Dortmund: 20 bis 25 Seiten/);
  assert.equal(pageRule(profiles, { beruf: "fiae", kammer: "koeln" }), "", "collected for FISI only");
  for (const kammer of ["", "allgemein", "bielefeld"]) assert.equal(pageRule(profiles, { beruf: "fisi", kammer }), "", kammer);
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
  assert.deepEqual(await projectProfile({ fileText: async () => { throw new Error("read failed"); } }, profiles), { beruf: "unbekannt", kammer: "allgemein" });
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
  const fiae = run(profileFor(profiles, akte("Fachinformatiker/-in Fachrichtung Anwendungsentwicklung", "IHK Dresden")));
  const fisi = run(profileFor(profiles, akte("", "")));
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
      const resolved = profileFor(profiles, akte(name, "IHK zu Leipzig"));
      assert.equal(resolved.beruf, p.key, name);
      assert.equal(limitFor(profiles, name).stunden, p.max_stunden, name);
      assert.equal(practiceApplies(profiles, resolved), p.key === "fisi");
      assert.equal(Boolean(pageRule(profiles, resolved)), p.key === "fisi");
    }
  }
  for (const name of ["Koch", "Nicht-FISI", "FISI oder FIAE", "FISI / Koch", "FISI (vielleicht)", "?"]) {
    const resolved = profileFor(profiles, akte(name, "IHK zu Leipzig"));
    assert.equal(resolved.beruf, "unbekannt", name);
    assert.equal(limitFor(profiles, name), null);
    assert.equal(practiceApplies(profiles, resolved), false);
    assert.equal(pageRule(profiles, resolved), "");
  }
  assert.equal(limitFor(profiles, "").stunden, raw.berufe.fisi.max_stunden);
});
