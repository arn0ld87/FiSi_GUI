// Progress of the guide and the project as one file. Facts are not kept here, they belong to projektakte.md.

const FORMAT = "fisi-projekt";
const VERSION = 1;
export const ROLES = ["antrag", "doku"];
export const STAENDE = ["", "erfuellt", "teilweise", "fehlt"];

export const emptyProgress = () => ({ gestartet: false, rollen: { antrag: "", doku: "" }, erledigt: {}, schritte: {}, phasen: {},
  ausgeblendet: {}, laeufe: { antrag: null, doku: null }, abgleich: [] });

const isObject = v => Boolean(v) && typeof v === "object" && !Array.isArray(v);
const str = (v, max = 2000) => (typeof v === "string" ? v.slice(0, max) : "");
const flags = v => Object.fromEntries(Object.entries(isObject(v) ? v : {}).filter(([k, on]) => on === true && k !== "__proto__" && k.length < 4000).map(([k]) => [k, true]));
const finding = b => (isObject(b) ? { regel: str(b.regel), befund: str(b.befund), zeile: Number.isInteger(b.zeile) && b.zeile > 0 ? b.zeile : null,
  stelle: str(b.stelle), gewicht: str(b.gewicht), stufe: str(b.stufe), abschnitt: str(b.abschnitt) } : null);
const findings = v => (Array.isArray(v) ? v.map(finding).filter(Boolean) : []);
const run = v => (isObject(v) ? { datei: str(v.datei), hash: str(v.hash), zeit: str(v.zeit), befunde: findings(v.befunde),
  vorher: v.vorher === null || v.vorher === undefined ? null : findings(v.vorher) } : null);

/** Accepts anything and returns a complete progress object; unknown parts are dropped. */
export function cleanProgress(raw) {
  const p = isObject(raw) ? raw : {};
  const rollen = isObject(p.rollen) ? p.rollen : {};
  const laeufe = isObject(p.laeufe) ? p.laeufe : {};
  return { gestartet: p.gestartet === true, rollen: { antrag: str(rollen.antrag), doku: str(rollen.doku) },
    erledigt: flags(p.erledigt), schritte: flags(p.schritte), phasen: flags(p.phasen), ausgeblendet: flags(p.ausgeblendet),
    laeufe: { antrag: run(laeufe.antrag), doku: run(laeufe.doku) },
    abgleich: (Array.isArray(p.abgleich) ? p.abgleich : []).filter(isObject)
      .map(a => ({ id: str(a.id, 100), text: str(a.text), stand: STAENDE.includes(a.stand) ? a.stand : "" })).filter(a => a.id && a.text) };
}

/** @param {{files: {path: string, text: string}[], progress: Object, history: Object[]}} project */
export const packProject = ({ files, progress, history }) =>
  JSON.stringify({ format: FORMAT, version: VERSION, dateien: files, fortschritt: progress, verlauf: history }, null, 1);

/** Reads an exported project. `checkPath` throws for names that are not allowed. */
export function unpackProject(text, checkPath) {
  let raw;
  try { raw = JSON.parse(text.replace(/^﻿/, "")); } catch { raw = null; }
  if (!isObject(raw) || raw.format !== FORMAT || !Array.isArray(raw.dateien)) throw new Error("Das ist keine Projektdatei aus dieser Oberfläche. Nichts wurde geändert.");
  if (raw.version !== VERSION) throw new Error("Die Projektdatei stammt aus einer anderen Version der Oberfläche. Nichts wurde geändert.");
  const files = raw.dateien.map(f => {
    if (!isObject(f) || typeof f.path !== "string" || typeof f.text !== "string") throw new Error("Die Projektdatei ist beschädigt. Nichts wurde geändert.");
    return { path: checkPath(f.path), text: f.text };
  });
  if (new Set(files.map(f => f.path)).size !== files.length) throw new Error("Die Projektdatei enthält einen Dateinamen doppelt. Nichts wurde geändert.");
  const history = (Array.isArray(raw.verlauf) ? raw.verlauf : [])
    .filter(e => isObject(e) && e.art === "script" && typeof e.id === "string" && typeof e.zeit === "string" && isObject(e.result)
      && ["stdout", "stderr"].every(k => e.result[k] === undefined || typeof e.result[k] === "string"));
  return { files, progress: cleanProgress(raw.fortschritt), history: [...new Map(history.map(e => [e.id, e])).values()] };
}
