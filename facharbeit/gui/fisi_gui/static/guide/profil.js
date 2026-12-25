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
const NO_PROFILE = "allgemein";   // the chamber entry for "only the regulation applies"

// A non-empty sentinel never means "use the default". The server rejects it until a
// supported profession has been selected; no guessed hour limits or chamber practice.
export const UNKNOWN_PROFESSION = "unbekannt";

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

// Only the unambiguous Leipzig aliases qualify for a sourced calendar suggestion.
// The guide does not need the whole profile catalogue to recognise this one chamber.
export const isLeipzig = kammer => kammerKey({ kammern: [{ key: "leipzig", name: "IHK zu Leipzig", suchwoerter: ["leipzig"] }] }, kammer) === "leipzig";

/**
 * Profile keys for the facts of the project file. "" means there is no entry:
 * the standard of profile.json applies and the report names it. An explicit but unrecognised
 * profession is UNKNOWN_PROFESSION; an unrecognised/ambiguous chamber uses the general profile.
 * @param {{berufe: Object[], kammern: Object[], standard: Object}} profiles
 * @param {Object<string, {wert: string}>|null} akte  readAkte() of the project file
 * @returns {{beruf: string, kammer: string}}
 */
export function profileFor(profiles, akte) {
  return { beruf: berufKey(profiles, akte?.beruf?.wert), kammer: kammerKey(profiles, akte?.kammer?.wert) };
}

/** False when the examiners' practice in the program was not collected for this profession and chamber. */
export function practiceApplies(profiles, profile) {
  const beruf = profile?.beruf || profiles?.standard?.beruf;
  const kammer = profile?.kammer || profiles?.standard?.kammer;
  return Boolean((profiles?.kammern || []).find(k => k.key === kammer)?.prueferpraxis_berufe?.includes(beruf));
}

/**
 * What the chamber says about the length of the documentation, "" when unknown. The values were collected for FISI only.
 * @returns {string}
 */
export function pageRule(profiles, profile) {
  const k = (profiles?.kammern || []).find(x => x.key === profile?.kammer);
  return k?.seiten && (profile.beruf || profiles?.standard?.beruf) === "fisi" ? `${k.name}: ${k.seiten}.` : "";
}

/** The profile of the open project, read from its project file; the standard without one. */
export async function projectProfile(backend, profiles) {
  if (!backend.fileText) return profileFor(profiles, null);
  try {
    if (backend.listFiles && !(await backend.listFiles()).includes(AKTE)) return profileFor(profiles, null);
    const text = await backend.fileText(AKTE);
    return profileFor(profiles, text ? readAkte(text) : null);
  } catch {
    // A read failure is not evidence that the file is absent.
    return { beruf: UNKNOWN_PROFESSION, kammer: NO_PROFILE };
  }
}
