// Tests of the take-over block of an AI answer. Run: node facharbeit/gui/tests/test_akte_block.mjs
import assert from "node:assert/strict";
import { appendBlock, extractBlock } from "../fisi_gui/static/runs/akte.js";

const tests = [];
const test = (name, fn) => tests.push([name, fn]);
const LINES = "- ANGABE: Betrieb hat 25 Rechner\n- OFFEN: Stundensatz";

test("finds a heading block up to the end of the answer", () => {
  assert.equal(extractBlock(`Ergebnis.\n\n## Zum Übernehmen in projektakte.md\n\n${LINES}\n`), LINES);
});
test("stops at the next heading of the same or a higher level", () => {
  assert.equal(extractBlock(`## Zum Übernehmen in projektakte.md\n${LINES}\n\n## Nächster Schritt\nWeiter.`), LINES);
  assert.equal(extractBlock(`## Zum Übernehmen in projektakte.md\n${LINES}\n### Unterpunkt\n- KI-Einsatz: Stil\n`), `${LINES}\n### Unterpunkt\n- KI-Einsatz: Stil`);
});
test("accepts bold and plain headings, colon and the ue spelling", () => {
  assert.equal(extractBlock(`**Zum Übernehmen in projektakte.md:**\n${LINES}`), LINES);
  assert.equal(extractBlock(`Zum Uebernehmen in projektakte.md:\n${LINES}`), LINES);
  assert.equal(extractBlock(`### zum übernehmen in Projektakte.md\n${LINES}`), LINES);
});
test("accepts the file name in backticks, as real answers write it", () => {
  assert.equal(extractBlock("Text.\n\n## Zum Übernehmen in `projektakte.md`\n\n" + LINES + "\n"), LINES);
  assert.equal(extractBlock("**Zum Übernehmen in `projektakte.md`:**\n" + LINES), LINES);
});
test("recognises real project file labels without accepting running prose", () => {
  for (const label of [
    "**Zum Übernehmen in `projektakte.md`:** ",
    "**Für `projektakte.md` zum Übernehmen (Abschnitt „Offene Punkte / Nachweise“):**\n",
    "## Projektakte – Einträge zum Übernehmen\n",
    "**Projektakte ergänzen:** ",
    "## Für die Projektakte\n",
  ]) assert.equal(extractBlock(label + LINES), LINES, label);
  for (const line of ["Für die Projektakte", "**Für die Projektakte** brauche ich mehr Angaben.", "Projektakte ergänzen: bitte später.", "Hinweis: **Projektakte ergänzen:**"])
    assert.equal(extractBlock(line + "\n" + LINES), null, line);
});
test("a heading inside a code fence does not end the block", () => {
  const inner = "- ANGABE: A\n## KI-Einsatz\n- Stil geprüft";
  assert.equal(extractBlock("## Zum Übernehmen in projektakte.md\n```markdown\n" + inner + "\n```\n\n## Nächster Schritt\nWeiter."), inner);
});
test("a rule ends a block without a heading level", () => {
  assert.equal(extractBlock(`**Zum Übernehmen in projektakte.md**\n${LINES}\n\n---\nFußnote`), LINES);
});
test("takes the last block and unwraps a code fence", () => {
  assert.equal(extractBlock(`## Zum Übernehmen in projektakte.md\n- alt\n\nText\n\n## Zum Übernehmen in projektakte.md\n\`\`\`\n${LINES}\n\`\`\`\n`), LINES);
});
test("no block, empty block or other text gives null", () => {
  assert.equal(extractBlock("Nichts zu übernehmen."), null);
  assert.equal(extractBlock(""), null);
  assert.equal(extractBlock(undefined), null);
  assert.equal(extractBlock("## Zum Übernehmen in projektakte.md\n\n## Weiter\nx"), null);
  assert.equal(extractBlock("Siehe „Zum Übernehmen in projektakte.md“ unten, das gilt später."), null);
});
test("appends a dated section and keeps the file untouched", () => {
  const akte = "# Projektakte\n\n## Rahmen\n\n| a | b |\n";
  const out = appendBlock(akte, LINES, "2026-12-21");
  assert.ok(out.startsWith(akte));
  assert.equal(out.slice(akte.length), `\n## Aus dem KI-Lauf vom 2026-12-21\n\n${LINES}\n`);
});
test("adds a missing final newline and keeps CRLF", () => {
  assert.equal(appendBlock("# P\r\n\r\ntext", "- x\n- y", "2026-12-21"), "# P\r\n\r\ntext\r\n\r\n## Aus dem KI-Lauf vom 2026-12-21\r\n\r\n- x\r\n- y\r\n");
});
test("a missing or empty file gets a title", () => {
  assert.equal(appendBlock("", "- x", "2026-12-21"), "# Projektakte\n\n## Aus dem KI-Lauf vom 2026-12-21\n\n- x\n");
  assert.equal(appendBlock(null, "- x", "2026-12-21"), "# Projektakte\n\n## Aus dem KI-Lauf vom 2026-12-21\n\n- x\n");
});
test("an empty block changes nothing", () => assert.equal(appendBlock("abc\n", "  \n", "2026-12-21"), "abc\n"));
test("edited text with a heading line cannot swallow the file: headings are kept as typed", () => {
  const out = appendBlock("# P\n", "## Eigener Titel\n- x", "2026-12-21");
  assert.ok(out.endsWith("## Eigener Titel\n- x\n"));
});

let failed = 0;
for (const [name, fn] of tests) {
  try { fn(); console.log(`ok   ${name}`); }
  catch (e) { failed += 1; console.log(`FAIL ${name}\n     ${e.message}`); }
}
console.log(`${tests.length - failed}/${tests.length}`);
process.exit(failed ? 1 : 0);
