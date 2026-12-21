// The block at the end of an AI answer ("Zum Übernehmen in projektakte.md") and how it joins the project file.
// No DOM access: the view reads and writes through the backend.
export { AKTE } from "../guide/akte.js";

const ATX = /^\s{0,3}(#{1,6})\s/;
const FENCE = /^\s*(```|~~~)/;
const CANONICAL = /^zum (übernehmen|uebernehmen) in (die )?projektakte(\.md)?$/i;
const ALTERNATIVES = [
  /^für (die )?projektakte(\.md)?( zum übernehmen( \(abschnitt [^()]+\))?)?$/i,
  /^projektakte [–—-] einträge zum übernehmen$/i,
  /^projektakte ergänzen$/i,
];

// Only an explicit heading or a bold label qualifies for the shorter phrases.
function heading(line) {
  const marker = line.match(ATX);
  const title = line.replace(ATX, "").trim();
  const bold = title.match(/^(\*\*|__)(.+?)\1(:?)(?:\s+(.*))?$/);
  if (bold?.[4] && !bold[2].endsWith(":") && !bold[3]) return null;
  const label = (bold ? bold[2] : title).replaceAll("`", "").replace(/:$/, "").trim().replace(/\s+/g, " ");
  if (!CANONICAL.test(label) && !((marker || bold) && ALTERNATIVES.some(re => re.test(label)))) return null;
  return { level: marker?.[1].length || 6, inline: bold?.[4] || "" };
}

/** @returns {string|null} lines under the last such heading; null without a heading or without content */
export function extractBlock(answer) {
  const lines = String(answer ?? "").normalize("NFC").split(/\r?\n/);
  let start = lines.length - 1;
  let match;
  while (start >= 0 && !(match = heading(lines[start]))) start--;
  if (!match) return null;
  const { level, inline } = match;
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
  if (inline) body.unshift(inline);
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
