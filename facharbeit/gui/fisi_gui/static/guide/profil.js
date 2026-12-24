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

function berufKey(profiles, text) {
  const b = norm(text);
  if (!b) return "";
  const hits = (profiles?.berufe || []).filter(p => b.includes(norm(p.kurz)) || b.includes(norm(p.name)));
  return hits.length === 1 ? hits[0].key : "";
}

// `suchwoerter` of profile.json: one entry has to occur with all its words ("frankfurt main", not Frankfurt (Oder)).
// An older skill folder has none: then all telling words of the name count.
const needles = k => (k.suchwoerter?.length ? k.suchwoerter.map(s => fold(s).split(" "))
  : [fold(k.name).split(" ").filter(w => w && !FILLER.has(w))]).filter(words => words.length);

function kammerKey(profiles, text) {
  const tokens = fold(text).split(" ").filter(Boolean);
  const words = new Set(tokens);
  if (!words.size) return "";
  const list = profiles?.kammern || [];
  // An explicit choice or two IHK names is ambiguous even if one of them has no profile.
  const ambiguous = words.has("oder") || tokens.filter(w => w === "ihk").length > 1;
  const hits = ambiguous || CRAFTS.some(w => words.has(w)) ? [] : list.filter(k => k.key !== NO_PROFILE
    && needles(k).some(own => own.every(w => words.has(w))));
  // A chamber the program has no profile for, or a text naming two, must not be checked by another chamber's rules.
  return hits.length === 1 ? hits[0].key : list.some(k => k.key === NO_PROFILE) ? NO_PROFILE : "";
}

/**
 * Profile keys for the facts of the project file. "" means the file says nothing (or nothing known)
 * there: the standard of profile.json applies and the report names it.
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
  const text = await backend.fileText(AKTE).catch(() => null);
  return profileFor(profiles, text ? readAkte(text) : null);
}
