// The prompt of a run, the same for both backends (ADR 0008). node gui/tests/test_prompt.mjs
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { dirname, join } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { buildPrompt } from "../fisi_gui/static/runs/prompt.js";

const here = dirname(fileURLToPath(import.meta.url));
const prompts = JSON.parse(execFileSync("python3", ["-c",
  "import json,sys; sys.path.insert(0, sys.argv[1]); from pathlib import Path; from fisi_gui import modes; "
  + "print(json.dumps(modes.prompt_material(Path(sys.argv[2]))))", join(here, ".."), join(here, "../../abschlussarbeit")], { encoding: "utf-8" }));
const build = req => buildPrompt(prompts, { kammer: "koeln", ...req });

test("file and request fill the command of the mode", () => {
  const p = build({ mode: "review", file: "doku.md", request: "  Kapitel 3 prüfen " });
  assert.match(p, /Modus `\/fisi-review`/);
  assert.match(p, /Datei: doku\.md\nKapitel 3 prüfen/);
  assert.doesNotMatch(p, /\$ARGUMENTS/);
  assert.doesNotMatch(p, /^---/);
});

test("the chamber key goes along, and without one only language and export start", () => {
  assert.match(build({ mode: "review", file: "doku.md" }), /Kammerprofil: koeln\nDatei: doku\.md/);
  const started = Object.keys(prompts.commands).filter(mode => { try { return build({ mode, kammer: "", request: "IHK Essen" }); } catch (e) { assert.match(e.message, /Lege zuerst Deine Kammer fest/); return false; } });
  assert.deepEqual(started, ["style", "export"]);
  assert.doesNotMatch(build({ mode: "style", kammer: "" }), /Kammerprofil:/);
});

test("text of the learner is taken literally, also with replacement patterns", () => {
  assert.ok(build({ mode: "plan", request: "Kosten: $& und $1" }).includes("Kosten: $& und $1"));
});

test("without file and request the prompt says so", () => {
  assert.match(build({ mode: "plan" }), /kein Anliegen angegeben/);
});

test("roles belong to the oral exam only", () => {
  const p = build({ mode: "fachgespraech", file: "doku.md", rolle: "kritisch", ausschuss: "kunde" });
  assert.match(p, /Datei: doku\.md\nRolle des Ausschusses: Kunde\nPrüferrolle: kritisch nachhakend/);
  assert.match(build({ mode: "fachgespraech", rolle: "gemischt", ausschuss: "keine" }), /Rolle des Ausschusses: keine besondere Rolle/);
  assert.doesNotMatch(build({ mode: "fachgespraech", rolle: "vorschlagen" }), /Prüferrolle:|Rolle des Ausschusses:/);
  assert.doesNotMatch(build({ mode: "review", rolle: "kritisch", ausschuss: "kunde" }), /Prüferrolle:|Rolle des Ausschusses:/);
});

test("unknown modes and roles are errors", () => {
  for (const mode of ["hack", "toString", "", undefined]) assert.throws(() => build({ mode }), /Unbekannter Modus/);
  assert.match(build({ mode: "fachgespraech", rolle: "kurz_wirtschaft" }), /Prüferrolle: Kurzrunde Wirtschaftlichkeit/);
  assert.throws(() => build({ mode: "fachgespraech", rolle: "quatsch" }), /Unbekannte Prüferrolle/);
  assert.throws(() => build({ mode: "fachgespraech", ausschuss: "toString" }), /Unbekannte Rolle des Ausschusses/);
});

test("a mode without a command in the skill says what is missing, the others still work", () => {
  const { praesentation: _, ...commands } = prompts.commands;
  assert.throws(() => buildPrompt({ ...prompts, commands }, { mode: "praesentation", kammer: "koeln" }), /fisi-praesentation\.md fehlt im Skill-Ordner/);
  assert.match(buildPrompt({ ...prompts, commands }, { mode: "review", kammer: "koeln" }), /fisi-review/);
});

test("slides go to the presentation mode only", () => {
  assert.match(build({ mode: "praesentation", file: "doku.md", folien: "folien.pdf" }), /Datei: doku\.md\nFolien: folien\.pdf/);
  assert.doesNotMatch(build({ mode: "review", file: "doku.md", folien: "folien.pdf" }), /Folien:/);
});

test("slides must be a file of their own", () => {
  assert.throws(() => build({ mode: "praesentation", file: "doku.md", folien: "doku.md" }), /andere Datei/);
  assert.throws(() => build({ mode: "praesentation", file: "doku.md", folien: "projektakte.md" }), /andere Datei/);
});
