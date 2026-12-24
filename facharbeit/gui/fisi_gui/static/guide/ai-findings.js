export const reviews = new Map([
  ["ihk", "IHK-Vorgaben prüfen"], ["techcheck", "Technik prüfen"], ["review", "Review"],
  ["redteam", "Kritischer Prüfer"], ["check", "Abschlusskontrolle"], ["sources", "Quellen prüfen"],
]);

/** Whether a new run ends with findings for the plan. If the AI may change files, a problem it just fixed would show up as open (ADR 0008). */
export const asksForFindings = ({ mode, file, permission }) => Boolean(file) && reviews.has(mode) && permission !== "edit";

export const instruction = `Antworte wie gewohnt in lesbarem Deutsch. Ergänze am Ende genau einen Block
\`\`\`befunde
[{"kapitel":"Überschrift ohne #","zitat":"wörtlicher Ausschnitt","zeile":1,"befund":"Problem","hinweis":"konkreter Handgriff","prioritaet":"hoch"}]
\`\`\`
Nur konkrete Probleme der gewählten Datei, keine Ersatztexte. Priorität hoch, mittel oder niedrig.
Fehlende Überschrift oder fehlendes Zitat als leere Zeichenfolge, unbekannte Zeile als null. Ohne Befunde [].`;

function item(b) {
  if (!b || !["hoch", "mittel", "niedrig"].includes(b.prioritaet)) return null;
  const result = { prioritaet: b.prioritaet, zeile: Number.isSafeInteger(b.zeile) && b.zeile > 0 ? b.zeile : null };
  for (const field of ["kapitel", "zitat", "befund", "hinweis"]) {
    if (typeof b[field] !== "string" || b[field].length > 4000) return null;
    result[field] = b[field].trim();
  }
  return result.befund && result.hinweis ? result : null;
}

const BLOCK = /(?:^|\n)```befunde\s*([\s\S]*?)\n```\s*$/;

/** What the learner sees of an answer: without the technical block. A block that cannot be read stays, nothing gets lost. */
export function prose(text, partial = false) {
  const rows = parseAnswer(text);
  if (rows) return text.slice(0, BLOCK.exec(text).index).trimEnd() || rows.map(b => `${b.befund} – ${b.hinweis}`).join("\n\n") || "Keine Befunde.";
  return partial ? text.replace(/(?:^|\n)```befunde[\s\S]*$/, "") : text;
}

export function parseAnswer(answer) {
  const match = BLOCK.exec(answer);
  if (!match) return null;
  try {
    const raw = JSON.parse(match[1]);
    if (!Array.isArray(raw) || raw.length > 200) return null;
    const rows = raw.map(item);
    return rows.every(Boolean) ? rows : null;
  } catch { return null; }
}

export function restoreFindings(list) {
  if (!Array.isArray(list)) return [];
  return list.flatMap(b => {
    const row = item(b);
    if (!row || !reviews.has(b.modus) || typeof b.datei !== "string" || !b.datei) return [];
    return [{ ...row, datei: b.datei, modus: b.modus,
      status: ["erledigt", "verworfen"].includes(b.status) ? b.status : "offen" }];
  });
}

const key = b => JSON.stringify([b.datei, b.kapitel, b.zitat, b.befund]);
export function mergeFindings(previous, rows, datei, modus) {
  const byKey = new Map(previous.map(b => [key(b), b]));
  for (const row of rows) {
    const b = { ...row, datei, modus };
    byKey.set(key(b), { ...b, status: byKey.get(key(b))?.status || "offen" });
  }
  return [...byKey.values()];
}

export function locate(text, { kapitel, zitat }) {
  const lines = text.replace(/\r\n?/g, "\n").split("\n");
  const headings = lines.map(s => /^#{1,6}\s+(.+)$/.exec(s)?.[1].trim());
  const i = headings.indexOf(kapitel);
  const chapter = i >= 0 && headings.lastIndexOf(kapitel) === i ? i : -1;
  function unique(start, end) {
    const part = lines.slice(start, end).join("\n");
    const pos = part.indexOf(zitat);
    if (!zitat || pos < 0 || pos !== part.lastIndexOf(zitat)) return 0;
    return start + part.slice(0, pos).split("\n").length;
  }
  const next = headings.findIndex((h, j) => j > chapter && h);
  const line = unique(0) || (chapter >= 0 && unique(chapter, next < 0 ? undefined : next));
  return { line: line || chapter + 1, exact: !!line };
}
