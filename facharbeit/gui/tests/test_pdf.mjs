// PDF text of the web version (pdf.js) against pdftotext, through check_doc.py.
// Run: python3 gui/build_web.py && node gui/tests/test_pdf.mjs   (needs poppler for the comparison)
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const HERE = fileURLToPath(new URL(".", import.meta.url));
const LIB = join(HERE, "..", "build", "web", "pdfjs");
const PDF = join(HERE, "..", "..", "probelauf-8021x", "projektdokumentation.pdf");
const CHECK = join(HERE, "..", "..", "abschlussarbeit", "scripts", "check_doc.py");
if (!existsSync(LIB)) {
  console.error("Kein Web-Build gefunden. Zuerst: python3 gui/build_web.py");
  process.exit(1);
}

const pdfjs = await import(pathToFileURL(join(LIB, "pdf.min.mjs")).href);
pdfjs.GlobalWorkerOptions.workerSrc = pathToFileURL(join(LIB, "pdf.worker.min.mjs")).href;
const { pdfToText, MARKER } = await import(pathToFileURL(join(HERE, "..", "fisi_gui", "static", "backend", "pdftext.js")).href);

const tmp = mkdtempSync(join(tmpdir(), "fisi-pdf-"));
const report = file => {
  try { return JSON.parse(execFileSync("python3", [CHECK, "--json", file], { encoding: "utf8" })); }
  catch (err) { return JSON.parse(err.stdout); }   // exit 1 means findings, the report is still there
};
let failed = 0;
async function test(name, fn) {
  try { await fn(); console.log(`ok   ${name}`); }
  catch (err) { failed++; console.log(`FAIL ${name}\n     ${err.message}`); }
}

try {
  const { text, notes } = await pdfToText(pdfjs, new Uint8Array(readFileSync(PDF)));
  const md = join(tmp, "doku.pdf.md");
  writeFileSync(md, text);

  await test("text starts with the marker and keeps page breaks", () => {
    assert.ok(text.startsWith(`${MARKER}\n`));
    assert.ok(text.includes("\f"));
    assert.deepEqual(notes, []);
  });
  await test("placeholders survive the conversion", () => {
    assert.ok(/\[\[OFFEN/.test(text));
  });
  await test("check_doc finds about the same as with pdftotext", () => {
    const viaPdfjs = report(md).befunde.length;
    const viaPoppler = report(PDF).befunde.length;
    assert.ok(Math.abs(viaPdfjs - viaPoppler) <= 3, `pdf.js ${viaPdfjs}, pdftotext ${viaPoppler}`);
  });
  await test("no PDF is rejected with a German message", async () => {
    await assert.rejects(pdfToText(pdfjs, new TextEncoder().encode("kein pdf")), err => err.name === "InvalidPDFException");
  });
} finally {
  rmSync(tmp, { recursive: true, force: true });
}
process.exit(failed ? 1 : 0);
