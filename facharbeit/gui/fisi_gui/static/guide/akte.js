// The project file (projektakte.md) is the only place for facts. Writing touches
// the value and the status of one row and leaves every other character alone.

export const AKTE = "projektakte.md";

/** Facts the guide asks for: section and row label in the project file. */
export const FELDER = {
  beruf: ["Rahmen", "Ausbildungsberuf"],
  kammer: ["Rahmen", "Zuständige Stelle"],
  kammerprofil: ["Rahmen", "Kammerprofil"],
  pruefung: ["Rahmen", "Prüfungstermin"],
  antragsfrist: ["Rahmen", "Antragsfrist"],
  abgabe: ["Rahmen", "Abgabetag laut Genehmigungsbescheid"],
  fachgespraech: ["Rahmen", "Termin Präsentation und Fachgespräch"],
  thema: ["Rahmen", "Titel / Thema"],
  betrieb: ["Betrieb und Auftrag", "Betrieb / Abteilung"],
};

const splitLines = text => text.split(/(?<=\n)/);
const bare = line => line.replace(/\r?\n$/, "");
const isRow = line => /^\s*\|/.test(line);
const cellsOf = line => bare(line).trim().replace(/^\|/, "").replace(/(?<!\\)\|$/, "").split(/(?<!\\)\|/);
const plain = cell => cell.replace(/\\\|/g, "|").trim();
// Match the complete label before any parenthetical or slash-separated suffix.
function sameLabel(cell, label) {
  const name = plain(cell);
  return name === label || name.startsWith(`${label} (`) || name.startsWith(`${label} / `);
}

function findSection(lines, name) {
  const start = lines.findIndex(l => bare(l).trim() === `## ${name}`);
  if (start < 0) return null;
  const next = lines.findIndex((l, i) => i > start && /^#{1,2} /.test(l));
  return { start, end: next < 0 ? lines.length : next };
}

function findRow(lines, section, label) {
  const range = findSection(lines, section);
  if (!range) return -1;
  for (let i = range.start; i < range.end; i++) if (isRow(lines[i]) && sameLabel(cellsOf(lines[i])[0], label)) return i;
  return -1;
}

/** @returns {Object<string, {wert: string, status: string}>} every known field, empty when missing */
export function readAkte(text) {
  const lines = splitLines(text || "");
  return Object.fromEntries(Object.entries(FELDER).map(([key, [section, label]]) => {
    const i = findRow(lines, section, label);
    const cells = i < 0 ? [] : cellsOf(lines[i]);
    return [key, { wert: plain(cells[1] || ""), status: plain(cells[2] || "") }];
  }));
}

/** Sets one fact. An unchanged value keeps its status, so BELEGT is never lost or set here. */
export function writeFeld(text, key, value) {
  const [section, label] = FELDER[key];
  const wert = String(value ?? "").replace(/\s+/g, " ").trim();
  if (readAkte(text)[key].wert === wert) return text;
  const cell = wert.replace(/\|/g, "\\|");
  const eol = /\r\n/.test(text) ? "\r\n" : "\n";
  const status = wert ? "ANGABE" : "OFFEN";
  const lines = splitLines(text);
  const i = findRow(lines, section, label);
  if (i >= 0) {
    const end = lines[i].slice(bare(lines[i]).length);
    const cells = cellsOf(lines[i]);
    cells[1] = ` ${cell} `;
    cells[2] = ` ${status} `;
    lines[i] = `|${cells.join("|")}|${end}`;
    return lines.join("");
  }
  const row = `| ${label} | ${cell} | ${status} |`;
  const range = findSection(lines, section);
  let last = -1;
  if (range) for (let n = range.start; n < range.end; n++) { if (isRow(lines[n])) last = n; else if (last >= 0) break; }
  if (last >= 0) {
    const open = !lines[last].endsWith("\n");
    lines.splice(last, 1, open ? lines[last] + eol : lines[last], open ? row : row + eol);
    return lines.join("");
  }
  const table = ["| Feld | Wert | Status |", "|---|---|---|", row].join(eol) + eol;
  if (range) { lines.splice(range.start + 1, 0, eol + table); return lines.join(""); }
  return `${text}${!text || text.endsWith("\n") ? "" : eol}${eol}## ${section}${eol}${eol}${table}`;
}
