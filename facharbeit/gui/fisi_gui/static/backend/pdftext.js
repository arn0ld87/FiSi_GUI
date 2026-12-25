// PDF to plain text with pdf.js, for the web version. Only the text layer is read:
// no layout, no fonts, no pictures. Each page ends with a form feed, like pdftotext,
// so a reader can still tell where a page ended.

export const MARKER = "<!-- fisi:umgewandelt PDF -->";
const MAX_PAGES = 500;
const MAX_TEXT_BYTES = 4_950_000;  // leave room for conversion notes and separators under FILE_MAX

/** Lines of one page: a new line where pdf.js says so or where the baseline moves. */
function pageLines(items) {
  const lines = [];
  let line = "";
  let lastY = null;
  for (const it of items) {
    if (typeof it.str !== "string") continue;
    const y = it.transform ? Math.round(it.transform[5]) : lastY;
    if (lastY !== null && y !== null && Math.abs(y - lastY) > 2 && line) {
      lines.push(line.trimEnd());
      line = "";
    }
    line += it.str;
    if (it.hasEOL) { lines.push(line.trimEnd()); line = ""; }
    lastY = y;
  }
  if (line) lines.push(line.trimEnd());
  return lines;
}

/**
 * @param {object} pdfjs  the loaded pdf.js module
 * @param {Uint8Array} data
 * @returns {Promise<{text: string, notes: string[]}>}
 */
export async function pdfToText(pdfjs, data) {
  const task = pdfjs.getDocument({ data, isEvalSupported: false, useSystemFonts: false, disableFontFace: true });
  try {
    const doc = await task.promise;
    const notes = [];
    const pages = Math.min(doc.numPages, MAX_PAGES);
    if (doc.numPages > MAX_PAGES) notes.push(`Gelesen wurden nur die ersten ${MAX_PAGES} von ${doc.numPages} Seiten.`);
    const out = [];
    const encoder = new TextEncoder();
    let empty = 0, bytes = 0, read = 0;
    for (let n = 1; n <= pages; n++) {
      const page = await doc.getPage(n);
      try {
        const content = await page.getTextContent();
        const lines = pageLines(content.items);
        const text = lines.join("\n");
        const cost = encoder.encode(text).length + 3;
        if (bytes + cost > MAX_TEXT_BYTES) {
          if (empty === read) throw new Error("Die PDF enthält zu viel Text auf den ersten Seiten. Bitte aufteilen; nichts wurde umgewandelt.");
          notes.push(`Die PDF enthält sehr viel Text. Gelesen wurden nur die ersten ${read} Seiten.`);
          break;
        }
        if (!text.trim()) empty++;
        out.push(text);
        bytes += cost;
        read = n;
      } finally { page.cleanup(); }
    }
    if (empty === read) throw new Error("In dieser PDF steht kein lesbarer Text, vermutlich ist sie gescannt. Es wurde nichts umgewandelt.");
    if (empty) notes.push(`${empty} Seite(n) ohne lesbaren Text, z. B. gescannte Seiten oder reine Bilder.`);
    return { text: `${MARKER}\n${out.join("\n\f\n")}\n`, notes };
  } finally { await task.destroy().catch(() => {}); }
}
