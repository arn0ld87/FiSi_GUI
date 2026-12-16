// Editor: findings become line marks, and the checked-in CodeMirror bundle matches the pinned versions.
// node gui/tests/test_editor.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { checkFor, diagnostics } from "../fisi_gui/static/editor/view.js";

const here = dirname(fileURLToPath(import.meta.url));
const VENDOR = join(here, "../fisi_gui/static/vendor");
const SRC = join(here, "../vendor-src/codemirror");

test("the check follows the file name", () => {
  assert.equal(checkFor("ihk-projektantrag.md"), "check_antrag");
  assert.equal(checkFor("Antrag-v2.md"), "check_antrag");
  assert.equal(checkFor("projektdoku.md"), "check_doc");
});

test("findings become marks on their line, weight sets the severity", () => {
  const lines = ["# Titel", "Text", "[[OFFEN: x]]"];
  let pos = 0;
  const info = lines.map(t => { const r = { from: pos, to: pos + t.length }; pos += t.length + 1; return r; });
  const lineInfo = n => info[Math.min(Math.max(1, n || 1), info.length) - 1];
  const marks = diagnostics([
    { befund: "Platzhalter offen", zeile: 3, gewicht: "strict", hinweise: ["h1"] },
    { befund: "Zählt immer", zeile: 1, gewicht: "immer" },
    { befund: "Ohne Zeile", zeile: null, gewicht: "hinweis" },
    { befund: "Hinter dem Ende", zeile: 99, gewicht: "unbekannt" },
  ], lineInfo, { h1: "Platzhalter durch eigenen Text ersetzen." });
  assert.deepEqual(marks.map(m => [m.from, m.severity]), [[13, "warning"], [0, "error"], [0, "info"], [13, "info"]]);
  assert.equal(marks[0].message, "Platzhalter offen\nPlatzhalter durch eigenen Text ersetzen.");
});

test("the bundle is built from the pinned versions and carries the MIT licence", () => {
  const pkg = JSON.parse(readFileSync(join(SRC, "package.json"), "utf-8"));
  const lock = JSON.parse(readFileSync(join(SRC, "package-lock.json"), "utf-8"));
  const head = readFileSync(join(VENDOR, "codemirror.js"), "utf-8").slice(0, 600);
  for (const [name, version] of Object.entries(pkg.dependencies)) {
    assert.ok(head.includes(`${name}@${version}`), `${name}@${version} im Bündel`);
    assert.equal(lock.packages[`node_modules/${name}`].version, version, `${name} im package-lock`);
  }
  assert.match(readFileSync(join(VENDOR, "LICENSE-codemirror.txt"), "utf-8"), /^MIT License/);
});
