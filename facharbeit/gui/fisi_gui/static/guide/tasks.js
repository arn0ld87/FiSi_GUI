// Findings become tasks: bundled by chapter and kind, done only when a new check no longer finds them.

const n = (count, one, many) => `${count} ${count === 1 ? one : many}`;

// What to do, by rule or by its category. [title, why, how]
const RULES = {
  "platzhalter": [c => `${c} Platzhalter füllen`, "Hier fehlt noch Inhalt von Dir. So darf die Datei nicht abgegeben werden.",
    "Ersetze jedes [[…]] durch Deinen eigenen Text. Was Du nicht weißt, fragst Du im Betrieb nach. Nichts erfinden."],
  "leeres_feld": [c => `${n(c, "leeren Abschnitt", "leere Abschnitte")} füllen`, "Unter der Überschrift steht nichts.",
    "Schreib die fehlenden Angaben unter die Überschrift. Passt der Abschnitt nicht zu Deinem Projekt, begründe das in einem Satz."],
  "rechnen": [c => `${n(c, "Rechenfehler", "Rechenfehler")} klären`, "Eine Summe passt nicht zu ihren Einzelwerten. Das fällt beim Nachrechnen sofort auf.",
    "Rechne die genannten Zahlen nach und korrigiere den Einzelwert oder die Summe."],
  "rahmen": [() => "Stunden und Zeitrahmen klären", "Die Zeitplanung ist Pflichtinhalt und hat eine feste Obergrenze.",
    "Trag für jede Phase Stunden ein und prüfe die Gesamtsumme gegen den erlaubten Rahmen."],
  "inhalt": [c => `${n(c, "fehlende Angabe", "fehlende Angaben")} ergänzen`, "Das Prüfprogramm hat zu diesem Punkt keinen Hinweis im Text gefunden.",
    "Steht es schon mit anderen Worten da, ist alles gut. Sonst ergänze ein bis zwei Sätze dazu."],
  "praesentation": [() => "Präsentationsmittel klären", "Nicht jedes Gerät ist in der Prüfung erlaubt.",
    "Nenne nur Technik, die Du selbst mitbringst und die ohne Internet funktioniert."],
  "text.doppeltes_wort": [c => `${n(c, "doppeltes Wort", "doppelte Wörter")} streichen`, "Ein Wort steht zweimal hintereinander.", "Spring zur Stelle und lösche das überzählige Wort."],
  "text": [c => `${n(c, "unklare Stelle", "unklare Stellen")} festlegen`, "Zweifel und offene Alternativen wirken, als stünde das Projekt noch nicht fest.",
    "Entscheide Dich und schreib die Entscheidung als Aussage hin."],
  "abbildung": [c => `${n(c, "Abbildung", "Abbildungen")} in Ordnung bringen`, "Jede Abbildung braucht eine Beschriftung und einen Verweis im Text.",
    "Ergänze „Abbildung X: …“ und nenne die Abbildung im Text davor."],
  "tabelle": [c => `${n(c, "Tabelle", "Tabellen")} in Ordnung bringen`, "Jede Tabelle braucht eine Beschriftung, und Verweise müssen auf eine vorhandene Tabelle zeigen.",
    "Ergänze „Tabelle X: …“ oder korrigiere die Nummer im Text."],
  "beleg": [c => `${n(c, "Stelle", "Stellen")} auf Belege prüfen`, "Zahlen, Zitate und fremde Aussagen brauchen eine Quelle oder einen eigenen Nachweis.",
    "Nenne direkt an der Stelle die Quelle oder verweise auf Deine Messung in den Anlagen."],
  "floskel": [c => `${n(c, "Formulierung", "Formulierungen")} überdenken`, "Vage Wörter und Füllsätze sagen wenig und lassen Zweifel offen.",
    "Schreib, was Du beobachtet, gemessen oder entschieden hast, oder streich das Wort."],
  "geheimnis": [c => `${n(c, "mögliches Geheimnis", "mögliche Geheimnisse")} prüfen`, "Passwörter, Schlüssel und öffentliche Adressen gehören nicht in die Arbeit.",
    "Ersetze den Wert durch einen Platzhalter wie „<Passwort>“. War er echt, muss er im Betrieb geändert werden."],
  "gliederung": [c => `${n(c, "Stelle", "Stellen")} in der Gliederung ordnen`, "Nummern und Ebenen der Überschriften passen nicht zusammen.",
    "Vergleiche die genannte Überschrift mit den Nachbarn und korrigiere Nummer oder Ebene."],
  "umfang": [() => "Umfang anpassen", "Die Länge passt nicht zu den Seitenzahlen, die Du eingetragen hast.",
    "Kürze Wiederholungen oder verschiebe Details in die Anlagen. Ist der Text zu kurz, ergänze Entscheidungen und Ergebnisse."],
};
/** ATX heading without regex backtracking: a long line of spaces stays linear (red-team 2026-12). */
function heading(line) {
  const m = line.match(/^(#{1,6})[ \t]+(.*)$/);
  if (!m) return null;
  let title = m[2].trimEnd();
  const bare = title.replace(/#+$/, "");
  if (bare !== title && (bare === "" || /[ \t]$/.test(bare))) title = bare.trimEnd();
  return title ? { level: m[1].length, title } : null;
}
const UNKNOWN = [c => `${n(c, "Befund", "Befunde")} ansehen`, "Das Prüfprogramm hat hier etwas gefunden.", "Lies den Befund und passe die Stelle an, wenn er zutrifft."];

// Own keys only: a rule id like "constructor" must not reach Object.prototype.
const rule = key => (Object.hasOwn(RULES, key) ? RULES[key] : undefined);
export const ruleText = regel => rule(regel) || rule(String(regel).split(".")[0]) || UNKNOWN;
export const isKnownRule = regel => ruleText(regel) !== UNKNOWN;

/** Short, stable fingerprint; not for security. */
export function fingerprint(text) {
  let a = 0xdeadbeef, b = 0x41c6ce57;
  for (let i = 0; i < text.length; i++) {
    const c = text.charCodeAt(i);
    a = Math.imul(a ^ c, 2654435761);
    b = Math.imul(b ^ c, 1597334677);
  }
  a = Math.imul(a ^ (a >>> 16), 2246822507) ^ Math.imul(b ^ (b >>> 13), 3266489909);
  b = Math.imul(b ^ (b >>> 16), 2246822507) ^ Math.imul(a ^ (a >>> 13), 3266489909);
  return (b >>> 0).toString(16).padStart(8, "0") + (a >>> 0).toString(16).padStart(8, "0");
}

/** Chapters are the highest heading level that occurs more than once; code blocks do not count. */
export function chapters(text) {
  const found = [];
  let fence = "";
  text.split(/\r\n|\n|\r/).forEach((line, i) => {
    const f = line.match(/^ {0,3}(`{3,}|~{3,})/);
    if (f) {
      if (!fence) fence = f[1];
      else if (f[1][0] === fence[0] && f[1].length >= fence.length) fence = "";
      return;
    }
    const m = !fence && heading(line);
    if (m) found.push({ level: m.level, title: m.title.replace(/[*_`]/g, ""), line: i + 1 });
  });
  const level = [1, 2, 3, 4, 5, 6].find(l => found.filter(x => x.level === l).length > 1);
  return found.filter(x => x.level === level);
}

function chapterAt(list, line) {
  if (!line) return "Ganzes Dokument";
  let title = "Vor dem ersten Kapitel";
  for (const c of list) { if (c.line > line) break; title = c.title; }
  return title;
}

/** Findings of a report with their chapter, reduced to what tasks need. */
export function findingsOf(report, text) {
  const list = chapters(text);
  const all = (report.befunde || []).map(b => ({ regel: b.regel || "", befund: b.befund || "", zeile: b.zeile || null,
    stelle: b.stelle || "", gewicht: b.gewicht || "hinweis", stufe: b.stufe || "" }));
  // check_antrag only counts placeholders; here they are work to do like any other.
  if (!all.some(b => b.regel === "platzhalter.offen") && Array.isArray(report.platzhalter)) {
    const lines = text.split(/\r\n|\n|\r/);
    // Older reports have no line numbers. A line may hold several identical placeholders:
    // each occurrence is used once, in reading order.
    const used = new Map();
    const free = (l, i, open) => l.split(open).length - 1 > (used.get(`${i}|${open}`) || 0);
    let from = 0;
    for (const p of report.platzhalter) {
      const open = `[[${p.typ}`;
      const fits = (l, i) => free(l, i, open) && l.includes(p.text.slice(0, 30));
      let at = Number.isInteger(p.zeile) && p.zeile > 0 && p.zeile <= lines.length
        ? p.zeile - 1 : lines.findIndex((l, i) => i >= from && fits(l, i));
      if (at < 0) at = lines.findIndex(fits);
      if (at >= 0) { from = at; used.set(`${at}|${open}`, (used.get(`${at}|${open}`) || 0) + 1); }
      all.push({ regel: "platzhalter.offen", befund: `[[${p.typ}]] ${p.text}`.trim(), zeile: at < 0 ? null : at + 1, stelle: "", gewicht: "strict", stufe: "" });
    }
  }
  return all.map(b => ({ ...b, abschnitt: chapterAt(list, b.zeile) }));
}

/**
 * What makes a finding the same one in the next check. Never the line: it moves while writing.
 * Figures only count in placeholders; elsewhere "44 Wörter" may become 40 and still be open.
 */
export const findingKey = b => [b.regel, b.stelle, b.regel.startsWith("platzhalter") ? b.befund : b.befund.replace(/\d+(?:[.,]\d+)*/g, "#")].join("|");

/** @returns {{behoben: Object[], offen: Object[], neu: Object[]}} */
export function compare(before, now) {
  const rest = [...before];
  const take = (b, sameChapter) => {
    const i = rest.findIndex(x => findingKey(x) === findingKey(b) && (!sameChapter || x.abschnitt === b.abschnitt));
    if (i >= 0) rest.splice(i, 1);
    return i >= 0;
  };
  const known = new Set();
  for (const b of now) if (take(b, true)) known.add(b);
  for (const b of now) if (!known.has(b) && take(b, false)) known.add(b);
  return { behoben: rest, offen: now.filter(b => known.has(b)), neu: now.filter(b => !known.has(b)) };
}

const WEIGHT = ["immer", "strict", "hinweis"];

/** Bundles findings; every finding ends up in exactly one task. */
export function tasksOf(findings) {
  const map = new Map();
  for (const b of findings) {
    const kind = rule(b.regel) ? b.regel : String(b.regel).split(".")[0];
    const id = fingerprint([b.abschnitt, kind, b.gewicht].join("|"));
    if (!map.has(id)) map.set(id, { id, abschnitt: b.abschnitt, kind, gewicht: b.gewicht, befunde: [] });
    map.get(id).befunde.push(b);
  }
  return [...map.values()].map(t => {
    const [title, grund, handgriff] = ruleText(t.befunde[0].regel);
    return { ...t, titel: title(t.befunde.length), grund, handgriff, hilfsweise: t.gewicht === "hinweis" };
  }).sort((a, b) => WEIGHT.indexOf(a.gewicht) - WEIGHT.indexOf(b.gewicht));
}
