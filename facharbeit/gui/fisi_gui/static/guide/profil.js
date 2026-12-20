// The check profile (profession, chamber) of a project. The project file names both in words;
// the check scripts want the keys of profiles/profile.json. Every check takes its profile from here,
// so the form, the editor and the single check judge the same file alike.
import { AKTE, readAkte } from "./akte.js";

const norm = s => String(s || "").toLowerCase().replace(/[^a-zäöüß0-9]+/g, " ").trim();
// Words that say nothing about which chamber is meant.
const FILLER = new Set(["ihk", "hwk", "zu", "der", "die", "für", "und", "industrie", "handelskammer", "handwerkskammer", "kammer"]);
const NO_PROFILE = "allgemein";   // the chamber entry for "only the regulation applies"

function berufKey(profiles, text) {
  const b = norm(text);
  if (!b) return "";
  return (profiles?.berufe || []).find(p => b.includes(norm(p.kurz)) || b.includes(norm(p.name)))?.key || "";
}

function kammerKey(profiles, text) {
  const words = new Set(norm(text).split(" ").filter(Boolean));
  if (!words.size) return "";
  const list = profiles?.kammern || [];
  const hit = list.find(k => {
    if (k.key === NO_PROFILE) return false;
    const own = norm(k.name).split(" ").filter(w => w && !FILLER.has(w));
    return own.length > 0 && own.every(w => words.has(w));
  });
  // A chamber the program has no profile for must not be checked by another chamber's rules.
  return hit?.key || (list.some(k => k.key === NO_PROFILE) ? NO_PROFILE : "");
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

/** The profile of the open project, read from its project file; the standard without one. */
export async function projectProfile(backend, profiles) {
  if (!backend.fileText) return profileFor(profiles, null);
  const text = await backend.fileText(AKTE).catch(() => null);
  return profileFor(profiles, text ? readAkte(text) : null);
}
