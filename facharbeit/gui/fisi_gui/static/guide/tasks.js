import { compareWeight } from "../findings.js";
export { chapters, findingsOf } from "../findings.js";
// Findings become tasks: bundled by chapter and kind, done only when a new check no longer finds them.

const n = (count, one, many) => `${count} ${count === 1 ? one : many}`;

// What to do, by rule or by its category. [title, why, how]
const RULES = {
  "platzhalter": [c => `${c} Platzhalter füllen`, "Hier fehlt noch Inhalt von Dir. So darf die Datei nicht abgegeben werden.",
    "Ersetze jedes [[…]] durch Deinen eigenen Text. Was Du nicht weißt, fragst Du im Betrieb nach. Nichts erfinden."],
  "leeres_feld": [c => `${n(c, "leeren Abschnitt", "leere Abschnitte")} füllen`, "Unter der Überschrift steht nichts.",
    "Schreib die fehlenden Angaben unter die Überschrift. Passt der Abschnitt nicht zu Deinem Projekt, begründe das in einem Satz."],
  "teil": [c => `${n(c, "eigenen Dokumentteil", "eigene Dokumentteile")} ergänzen`, "Kunden- oder Administratordokumentation fehlt oder ist leer. Ob Deine Kammer sie als eigene Teile verlangt, steht im Befund der Prüfung und im Merkblatt Deiner Kammer.",
    "Schreib sie ans Ende derselben Datei, unter die Überschriften „# Kundendokumentation“ und „# Administratordokumentation“. Gibt es keine Benutzer, begründe dort, warum die Kundendokumentation entfällt."],
  "kapitel": [c => `${n(c, "fehlendes Kapitel", "fehlende Kapitel")} ergänzen`, "Fazit und Quellenverzeichnis erwartet jeder Prüfer. Ohne sie wirkt die Arbeit unfertig.",
    "Leg das Kapitel mit eigener Überschrift an, zum Beispiel „Fazit“ oder „Quellenverzeichnis“. Steht es unter einem anderen Titel schon da, ist alles gut."],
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
  "quelle": [c => `${n(c, "Quelle", "Quellen")} in Ordnung bringen`, "Wer nachliest, muss jeden Verweis im Verzeichnis finden und sehen, wann Du eine Internetseite gelesen hast.",
    "Nenne die Quelle im Text oder nimm sie heraus, korrigiere falsche Nummern und ergänze das Abrufdatum, wenn Du es kennst. War es nicht notiert, ruf die Seite neu auf."],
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
  }).sort((a, b) => compareWeight(a, b));
}
