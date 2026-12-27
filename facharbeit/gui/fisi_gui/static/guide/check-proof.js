// A result is evidence about its immutable input and rule set, not about the next file version.
import { readAkte } from "./akte.js";
import { findingKey, findingsOf } from "./tasks.js";
import { chamberOf, profileFor } from "./profil.js";

const actions = { antrag: "check_antrag", doku: "check_doc" };
const isAction = a => Object.values(actions).includes(a);
const digest = s => typeof s === "string" && /^[a-f0-9]{64}$/.test(s);
export function optionStamp(action, params = {}) {
  const keys = action === "check_antrag" ? ["beruf", "kammer", "max_stunden"] : ["min_pages", "max_pages"];
  return JSON.stringify([Boolean(params.strict), ...keys.map(k => String(params[k] ?? "").trim())]);
}
export const profileStamp = facts => JSON.stringify([facts.beruf.wert, chamberOf(facts)]);
export const profileContext = (text, profiles) => {
  const facts = readAkte(text);
  return { stamp: profileStamp(facts), profile: profileFor(profiles, facts) };
};

export function cleanProof(p) {
  if (!p || !digest(p.hash) || !digest(p.rules) || !isAction(p.action) ||
      !Array.isArray(p.flags) || p.flags.length > 10 || !p.flags.every(f => typeof f === "string" && f.length <= 100)) return null;
  const profile = {};
  for (const k of ["beruf", "kammer"]) if (typeof p.profile?.[k] === "string") profile[k] = p.profile[k].slice(0, 100);
  if (Number.isFinite(p.profile?.rahmen_stunden)) profile.rahmen_stunden = p.profile.rahmen_stunden;
  return { hash: p.hash, rules: p.rules, action: p.action, flags: [...p.flags], profile,
    ...(typeof p.context === "string" && p.context.length < 4000 ? { context: p.context } : {}),
    ...(typeof p.options === "string" && p.options.length < 1000 ? { options: p.options } : {}) };
}

/** A missing proof, read error, changed rules or wrong profile requires a new check. */
export function freshRun(run, current, action) {
  const p = cleanProof(run?.proof);
  if (!p || !current || p.hash !== current.hash || p.rules !== current.rules || p.action !== action ||
      typeof p.context !== "string" || p.context !== current.stamp) return false;
  if (action === "check_antrag") {
    for (const k of ["beruf", "kammer"]) if (current.profile?.[k] && p.profile[k] !== current.profile[k]) return false;
  }
  // An explicit new choice of check options invalidates its previous evidence.
  if (current.flags && JSON.stringify(current.flags) !== JSON.stringify(p.flags)) return false;
  const options = current.optionStamps?.[action];
  if (typeof options === "string" && options !== p.options) return false;
  return true;
}

/** Shared by the browser and the native bridge. Does not reread the checked file. */
export function recordCheck(progress, action, file, result, context, zeit = new Date().toISOString()) {
  const p = cleanProof(result?.proof);
  if (!p || p.action !== action || !file || !Array.isArray(result?.report?.befunde) || !context || typeof context.stamp !== "string") return null;
  p.context = context.stamp;
  if (typeof context.options === "string") p.options = context.options;
  const role = action === actions.antrag ? "antrag" : "doku";
  const assigned = Object.keys(actions).find(r => progress.rollen[r] === file);
  if (assigned && assigned !== role) return { wrongRole: true };
  const befunde = findingsOf(result.report, result.checked_text || "");
  if (!assigned && progress.rollen[role]) {
    const hinweise = befunde.filter(b => b.gewicht === "hinweis").map(findingKey);
    progress.weitere = { ...progress.weitere, [file]: { hash: p.hash, proof: p, zeit, anzahl: befunde.length,
      ...(hinweise.length ? { hinweise } : {}), pruefung: action } };
    return { role: null };
  }
  progress.rollen[role] = file;
  const old = progress.laeufe[role];
  // Another chamber or profession checks by other rules: its findings are no earlier state of this one.
  const vorher = old && old.datei === file && old.proof?.context === p.context ? old.befunde : null;
  progress.laeufe[role] = { datei: file, hash: p.hash, proof: p, zeit, befunde, vorher };
  return { role, vorher, befunde };
}
