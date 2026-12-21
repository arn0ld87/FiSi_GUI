// The block at the end of an AI answer ("Zum Übernehmen in projektakte.md") and how it joins the project file.
// No DOM access: the view reads and writes through the backend.
export { AKTE } from "../guide/akte.js";

const HEADING = /^\s{0,3}(#{1,6}\s+)?(\*\*|__)?\s*Zum\s+(Übernehmen|Uebernehmen)\s+in\s+(die\s+)?`?projektakte(\.md)?`?\s*:?\s*(\*\*|__)?\s*:?\s*$/i;
const ATX = /^\s{0,3}(#{1,6})\s/;
const FENCE = /^\s*(```|~~~)/;

/** @returns {string|null} lines under the last such heading; null without a heading or without content */
export function extractBlock(answer) {
  const lines = String(answer ?? "").normalize("NFC").split(/\r?\n/);
  let start = -1;
  for (let i = lines.length - 1; i >= 0; i--) if (HEADING.test(lines[i])) { start = i; break; }
  if (start < 0) return null;
  const level = (lines[start].match(ATX) || [])[1]?.length || 6;
  let end = lines.length;
  let fenced = false;
  for (let i = start + 1; i < lines.length; i++) {
    // Headings and rules inside a code fence belong to the block.
    if (FENCE.test(lines[i])) { fenced = !fenced; continue; }
    if (fenced) continue;
    const m = lines[i].match(ATX);
    if ((m && m[1].length <= level) || /^\s{0,3}(-{3,}|\*{3,}|_{3,})\s*$/.test(lines[i])) { end = i; break; }
  }
  let body = lines.slice(start + 1, end);
  while (body.length && !body[0].trim()) body.shift();
  while (body.length && !body[body.length - 1].trim()) body.pop();
  if (body.length > 1 && FENCE.test(body[0]) && FENCE.test(body[body.length - 1])) body = body.slice(1, -1);
  const text = body.join("\n").trim();
  return text || null;
}

/** Appends the block as a new dated section at the end; the existing text stays as it is. */
export function appendBlock(current, block, date) {
  const text = String(block ?? "").replace(/\r\n/g, "\n").trim();
  const old = String(current ?? "");
  if (!text) return old;
  const eol = /\r\n/.test(old) ? "\r\n" : "\n";
  const section = `## Aus dem KI-Lauf vom ${date}${eol}${eol}${text.replace(/\n/g, eol)}${eol}`;
  if (!old.trim()) return `# Projektakte${eol}${eol}${section}`;
  return `${old}${old.endsWith("\n") ? "" : eol}${eol}${section}`;
}
