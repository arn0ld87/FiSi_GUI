// The check profile (profession, chamber) of a project. The project file names both in words;
// the check scripts want the keys of profiles/profile.json. Every check takes its profile from here,
// so the form, the editor and the single check judge the same file alike.
import { AKTE, readAkte } from "./akte.js";

const norm = s => String(s || "").toLowerCase().replace(/[^a-zäöüß0-9]+/g, " ").trim();
// "Koeln" and "Köln" are the same place.
const fold = s => norm(s).replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss");
// A chamber of crafts shares its town with an IHK, but not its rules.
const CRAFTS = ["hwk", "handwerkskammer"];
// Words of a chamber's name that say nothing about which one is meant.
const FILLER = new Set(["ihk", "zu", "der", "die", "fuer", "und", "industrie", "handelskammer", "kammer"]);
export const NO_PROFILE = "allgemein";   // the chamber entry for "only the regulation applies"

// A non-empty sentinel never means "use the default". The server rejects it until a
// supported profession has been selected; no guessed hour limits or chamber practice.
export const UNKNOWN_PROFESSION = "unbekannt";

export const NO_CHAMBER = "Lege zuerst Deine Kammer fest. Das Programm rät sie nicht, weil Fristen, Umfang und Regeln je Kammer verschieden sind.";
export const OTHER_CHAMBER = "Dieses Gespräch lief mit einer anderen oder ohne festgelegte Kammer. Starte ein neues, damit sich die Regeln nicht vermischen.";

export function berufKey(profiles, text) {
  if (!String(text || "").trim()) return "";
  if (String(text).includes("?")) return UNKNOWN_PROFESSION;
  const b = norm(text);
  // Match a whole known name or abbreviation (including the usual short/long combinations).
  // A free-text alternative, e.g. "FISI oder Koch", is not a choice yet.
  const hits = (profiles?.berufe || []).filter(p => {
    const name = norm(p.name), kurz = norm(p.kurz);
    const subject = name.split("fachrichtung ").at(-1);
    const aliases = [kurz, name, subject, `fachrichtung ${subject}`,
      `fachinformatiker fachrichtung ${subject}`, `fachinformatiker ${subject}`, `fachinformatiker für ${subject}`,
      `fachinformatikerin fachrichtung ${subject}`, `fachinformatikerin ${subject}`, `fachinformatikerin für ${subject}`];
    return aliases.some(alias => alias && (b === alias || b === `${alias} ${kurz}` || b === `${kurz} ${alias}`));
  });
  return hits.length === 1 ? hits[0].key : UNKNOWN_PROFESSION;
}

// Match only complete chamber names/aliases, not an arbitrary text containing a city.
// Otherwise "IHK Köln und Dresden" (one known, one unknown chamber) looks like Köln.
const chamberWords = s => fold(s).split(" ").filter(w => w && !FILLER.has(w)).join(" ");

function kammerKey(profiles, text) {
  if (!String(text || "").trim()) return "";
  const tokens = fold(text).split(" ").filter(Boolean);
  const words = new Set(tokens);
  const alias = chamberWords(text);
  const list = profiles?.kammern || [];
  const ambiguous = words.has("oder") || words.has("bzw") || String(text).includes("?") || tokens.filter(w => w === "ihk").length > 1;
  const hits = ambiguous || CRAFTS.some(w => words.has(w)) || !alias ? [] : list.filter(k => k.key !== NO_PROFILE
    && [k.name, ...(k.suchwoerter || [])].some(own => chamberWords(own) === alias));
  return hits.length === 1 ? hits[0].key : NO_PROFILE;
}

/** The chamber key as it stands in the project file, "" without one. Not checked against the catalogue. */
export const chamberOf = akte => String(akte?.kammerprofil?.wert || "").replace(/`/g, "").trim().toLowerCase();
const entry = (profiles, key) => (profiles?.kammern || []).find(k => k.key === key);
export const chamberName = (profiles, key) => (key === NO_PROFILE ? "Andere Kammer" : entry(profiles, key)?.name || "");

/** The chamber the learner has set, "" without one or with a key that does not exist. Never derived from a name, a town or a text. */
export const chosenChamber = (profiles, akte) => (entry(profiles, chamberOf(akte)) ? chamberOf(akte) : "");

/** The chamber the project file names in words if it is a known one other than `key`. Only for a warning: it changes nothing. */
export function chamberConflict(profiles, key, text) {
  const named = kammerKey(profiles, text);
  return key && named && named !== NO_PROFILE && named !== key ? entry(profiles, named) : null;
}

/** What to say about the chamber of the project, null when nothing is open. Web and Mac app show the same words. */
export function chamberNotice(profiles, facts) {
  const key = chosenChamber(profiles, facts), named = facts.kammer.wert;
  if (!key) return { text: NO_CHAMBER, sub: named ? `In Deiner Projektakte steht „${named}“. Bestätige selbst, welche Kammer gilt.` : "", knopf: "Kammer festlegen" };
  return chamberConflict(profiles, key, named) ? { text: `In Deiner Projektakte steht als zuständige Stelle „${named}“, festgelegt ist aber: ${chamberName(profiles, key)}.`,
    sub: "Es gilt die festgelegte Kammer. Stimmt sie nicht, ändere sie von Hand.", knopf: "Kammer prüfen" } : null;
}

/** The same while the learner chooses; `key` is the choice on the screen. */
export function choiceNotice(profiles, facts, key) {
  const stored = chosenChamber(profiles, facts), named = facts.kammer.wert;
  if (stored && key !== stored) return { text: `Bisherige Berichte, Gespräche und KI-Befunde galten für: ${chamberName(profiles, stored)}.`, sub: "Prüfe nach dem Speichern neu. Alte Gespräche lassen sich nicht fortsetzen." };
  if (chamberConflict(profiles, key, named)) return { text: `In Deiner Projektakte steht als zuständige Stelle „${named}“.`, sub: "Prüfe, ob Deine Auswahl stimmt. Beim Speichern gilt die Auswahl." };
  return !key && named ? { text: `In Deiner Projektakte steht „${named}“.`, sub: "Bestätige selbst, welche Kammer gilt." } : null;
}

/** "Zuständige Stelle" for a choice. The name follows it, but only over an empty entry or another name of the list: words of the learner stay. */
export function chamberLabel(profiles, facts, key, typed) {
  const before = facts.kammer.wert, listed = (profiles?.kammern || []).some(k => k.name === before);
  return key === NO_PROFILE ? typed : key && (!before || listed) ? chamberName(profiles, key) : before;
}

/**
 * Profile keys for the facts of the project file. For the profession "" means there is no entry: the standard of
 * profile.json applies and the report names it; an explicit but unrecognised one is UNKNOWN_PROFESSION.
 * For the chamber "" means that the learner has not set one yet: nothing that depends on it may start.
 * @param {{berufe: Object[], kammern: Object[], standard: Object}} profiles
 * @param {Object<string, {wert: string}>|null} akte  readAkte() of the project file
 * @returns {{beruf: string, kammer: string}}
 */
export function profileFor(profiles, akte) {
  return { beruf: berufKey(profiles, akte?.beruf?.wert), kammer: chosenChamber(profiles, akte) };
}

/** The requirements, checklists and values in the program were collected for FISI. */
export const isFisi = (profiles, profile) => (profile?.beruf || profiles?.standard?.beruf) === "fisi";

/** False when the examiners' practice in the program was not collected for this profession and chamber. */
export function practiceApplies(profiles, profile) {
  const beruf = profile?.beruf || profiles?.standard?.beruf;
  return Boolean(entry(profiles, profile?.kammer)?.prueferpraxis_berufe?.includes(beruf));
}

/**
 * What the chamber says about the length of the documentation, "" when unknown. The values were collected for FISI only.
 * @returns {string}
 */
export function pageRule(profiles, profile) {
  const k = entry(profiles, profile?.kammer);
  return k?.seiten && isFisi(profiles, profile) ? `${k.name}: ${k.seiten}.` : "";
}

/** The profile of the open project, read from its project file; without one the chamber stays open. */
export async function projectProfile(backend, profiles) {
  if (!backend.fileText) return profileFor(profiles, null);
  try {
    if (backend.listFiles && !(await backend.listFiles()).includes(AKTE)) return profileFor(profiles, null);
    const text = await backend.fileText(AKTE);
    return profileFor(profiles, text ? readAkte(text) : null);
  } catch {
    // A read failure is not evidence that the file is absent.
    return { beruf: UNKNOWN_PROFESSION, kammer: "" };
  }
}
