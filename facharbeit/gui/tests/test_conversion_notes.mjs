// Conversion limitations must survive closing the import dialog, downloading the Markdown and checking it later.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import test from "node:test";
import { pdfToText } from "../fisi_gui/static/backend/pdftext.js";
import { withConversionNotes } from "../fisi_gui/static/backend/conversion.js";

const script = fileURLToPath(new URL("../../abschlussarbeit/scripts/check_doc.py", import.meta.url));
const report = text => {
  const dir = mkdtempSync(join(tmpdir(), "fisi-conversion-"));
  try {
    const path = join(dir, "text.md");
    writeFileSync(path, text);
    return JSON.parse(execFileSync("python3", [script, path, "--json"], { encoding: "utf8" }));
  } finally { rmSync(dir, { recursive: true, force: true }); }
};

test("a partial PDF retains the exact import limitations in later checks", async () => {
  const pdfjs = { getDocument: () => ({ promise: Promise.resolve({
    numPages: 501,
    getPage: async n => ({ getTextContent: async () => ({ items: n === 1 ? [{ str: "Synthetischer Text." }] : [] }), cleanup() {} }),
  }), destroy: async () => {} }) };
  const { text, notes } = await pdfToText(pdfjs, new Uint8Array());
  assert.equal(notes.length, 2);
  const reopened = withConversionNotes(text, notes);
  const r = report(reopened);
  for (const note of notes) assert.ok(r.quelle.warnungen.includes(note), note);
});

test("DOCX warnings are carried across the Markdown boundary without changing original findings' line numbers", () => {
  const note = "1 Bild(er) nicht übernommen; Bildbeschriftungen fehlen.";
  const text = withConversionNotes("<!-- fisi:umgewandelt DOCX -->\n# Kapitel\n\n[[OFFEN: Zahl]]\n", [note]);
  const r = report(text);
  assert.ok(r.quelle.warnungen.includes(note));
  const placeholder = r.befunde.find(b => b.regel === "platzhalter.offen");
  assert.equal(placeholder.zeile, text.split("\n").findIndex(l => l.includes("[[OFFEN")) + 1);
});
test("legacy conversions and plain Markdown without notes are unchanged", () => {
  const original = "<!-- fisi:umgewandelt PDF -->\nText.\n";
  assert.equal(withConversionNotes(original, []), original);
  assert.equal(withConversionNotes("# Normaler Text\n", ["not a conversion"]), "# Normaler Text\n");
});

test("failed PDF extraction destroys the document task", async () => {
  let destroyed = false;
  const pdfjs = { getDocument: () => ({ promise: Promise.resolve({
    numPages: 1, getPage: async () => { throw new Error("unlesbare Seite"); },
  }), destroy: async () => { destroyed = true; } }) };
  await assert.rejects(pdfToText(pdfjs, new Uint8Array()), /unlesbare Seite/);
  assert.equal(destroyed, true);
});

test("a page over the text budget does not get silently imported", async () => {
  const pdfjs = { getDocument: () => ({ promise: Promise.resolve({
    numPages: 2,
    getPage: async n => ({ getTextContent: async () => ({ items: [{ str: n === 1 ? "Erster Text" : "x".repeat(5_000_001) }] }), cleanup() {} }),
  }), destroy: async () => {} }) };
  const { text, notes } = await pdfToText(pdfjs, new Uint8Array());
  assert.ok(text.length < 100);
  assert.match(notes.join(" "), /nur die ersten 1 Seiten/);
});
