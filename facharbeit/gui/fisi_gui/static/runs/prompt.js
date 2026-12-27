// The prompt of a run, built once for both backends (ADR 0008).
import { AKTE } from "./akte.js";
import { NO_CHAMBER } from "../guide/profil.js";

/**
 * What a run is started with.
 * @typedef {Object} RunRequest
 * @property {string} mode
 * @property {string} [kammer]     key of the chamber the learner has set
 * @property {string} [file]
 * @property {string} [request]    what the learner wrote
 * @property {string} [folien]     slides, presentation mode only
 * @property {string} [rolle]      examiner role, oral exam only
 * @property {string} [ausschuss]  role of the committee, oral exam only
 */

/** The slides of a presentation run, "" without any. The mode compares them with the documentation, so the same file is an error. */
export function slidesOf({ mode, file, folien }) {
  if (mode !== "praesentation" || !folien) return "";
  if (folien === file) throw new Error("Dokumentation und Folien sind dieselbe Datei. Wähle für die Folien eine andere Datei.");
  if (folien === AKTE) throw new Error("Die Projektakte enthält keine Folien. Wähle für die Folien eine andere Datei.");
  return folien;
}

function role(known, key, message) {
  if (!key) return "";
  if (!Object.hasOwn(known, key)) throw new Error(message);
  return known[key];
}

/**
 * @param {import("../backend/backend.js").Prompts} prompts
 * @param {RunRequest} req
 * @returns {string}
 */
export function buildPrompt({ commands, rollen, ausschuss, ohne_kammer = [] }, req) {
  if (!Object.hasOwn(commands, req.mode || "")) throw new Error(`Unbekannter Modus: ${req.mode || ""}. Die Datei commands/fisi-${req.mode || ""}.md fehlt im Skill-Ordner.`);
  if (!req.kammer && !ohne_kammer.includes(req.mode)) throw new Error(NO_CHAMBER);
  const examiner = role(rollen, req.rolle, "Unbekannte Prüferrolle.");
  const committee = role(ausschuss, req.ausschuss, "Unbekannte Rolle des Ausschusses.");
  const slides = slidesOf(req);
  const oral = req.mode === "fachgespraech";
  const own = [
    req.file && `Datei: ${req.file}`,
    slides && `Folien: ${slides}`,
    oral && committee && `Rolle des Ausschusses: ${committee}`,
    oral && examiner && `Prüferrolle: ${examiner}`,
    String(req.request || "").trim(),
  ].filter(Boolean).join("\n") || "(kein Anliegen angegeben – frag nach, was fehlt)";
  const args = req.kammer ? `Kammerprofil: ${req.kammer}\n${own}` : own;
  const command = commands[req.mode];
  // A function as replacement: "$&" in the text of the learner stays as it is.
  return command.includes("$ARGUMENTS") ? command.replace("$ARGUMENTS", () => args) : `${command}\n\nAnliegen/Datei: ${args}`;
}
