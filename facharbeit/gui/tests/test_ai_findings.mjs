import { test } from "node:test";
import assert from "node:assert/strict";
import { parseAnswer, reviews, locate, mergeFindings } from "../fisi_gui/static/guide/ai-findings.js";
import { cleanProgress, packProject, unpackProject } from "../fisi_gui/static/guide/progress.js";

const row = { kapitel: "Plan", zitat: "Kosten", befund: "Einheit fehlt", prioritaet: "mittel", hinweis: "Einheit ergänzen", zeile: 2 };
const block = value => "Antwort\n```befunde\n" + JSON.stringify(value) + "\n```";
test("only six review modes, never accept model-supplied state or paths", () => {
  assert.deepEqual([...reviews.keys()], ["ihk", "techcheck", "review", "redteam", "check", "sources"]);
  assert.deepEqual(parseAnswer(block([{ ...row, datei: "other", status: "erledigt" }])), [row]);
  for (const bad of ["Antwort", block([null]), block([{}]), "```befunde\n[\n```"]) assert.equal(parseAnswer(bad), null);
});
test("find quote after edits, fall back to chapter if ambiguous", () => {
  assert.deepEqual(locate("Kosten\n# Plan\nneu\nKosten", row), { line: 4, exact: true });
  assert.deepEqual(locate("# Plan\nKosten Kosten", row), { line: 1, exact: false });
  assert.deepEqual(locate("neu", row), { line: 0, exact: false });
});
test("repeat reviews preserve decisions across backup and restore", () => {
  const progress = cleanProgress({});
  progress.ki = mergeFindings([], [row, row], "a.md", "review");
  progress.ki[0].status = "verworfen";
  const backup = packProject({ files: [], history: [], progress });
  const restored = unpackProject(backup, () => true).progress;
  const again = mergeFindings(restored.ki, [{ ...row, zeile: 7 }], "a.md", "review");
  assert.equal(again.length, 1);
  assert.equal(again[0].status, "verworfen");
  assert.equal(mergeFindings(again, [row], "b.md", "review").length, 2);
});
