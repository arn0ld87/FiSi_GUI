// Portable history records. Shared cases with history.py live in tests/history.json.
const LIMIT = 400_000;
export const HISTORY_LIMIT = 200;  // entries in a project and its restored backup
const encoder = new TextEncoder();
const size = value => encoder.encode(JSON.stringify(value)).length;
const fields = ["id", "zeit", "art", "key", "label", "datei", "exit_code", "kurz", "kammer", "model", "host"];
export const summary = entry => Object.fromEntries(fields.filter(k => entry[k] !== undefined).map(k => [k, entry[k]]));

/** SHA-256 of a text, as hex. */
export async function fingerprint(text) {
  const digest = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return Array.from(new Uint8Array(digest), b => b.toString(16).padStart(2, "0")).join("");
}

/**
 * Whether the files a conversation started with are still the same; null for an entry without files.
 * @param {Object} entry
 * @param {Record<string, string|null>} current each path in entry.fassung with its hash as of now, null for a missing file
 * @returns {{ stand: "aktuell"|"geaendert"|"unbekannt", titel: string, sub: string, neu: boolean }|null}
 */
export function documentState(entry, current) {
  const file = entry.datei || "";
  const started = entry.fassung;
  if (entry.art !== "claude" || !(file || started)) return null;
  const paths = started && typeof started === "object" && !Array.isArray(started) ? Object.keys(started) : [];
  if (!paths.length) {
    return { stand: "unbekannt", titel: "Fassung nicht festgehalten", neu: false,
      sub: `Ob sich ${file || "das Dokument"} seit diesem Gespräch geändert hat, lässt sich nicht sagen.` };
  }
  const changed = paths.filter(path => current[path] && current[path] !== started[path]);
  const gone = paths.filter(path => !current[path]);
  if (!changed.length && !gone.length) {
    return { stand: "aktuell", titel: "Gleiche Fassung", neu: false, sub: `Seit dem Start dieses Gesprächs unverändert: ${paths.join(", ")}.` };
  }
  return { stand: "geaendert", titel: "Dieses Gespräch gehört zu einer älteren Fassung.", neu: Boolean(current[file]),
    sub: [changed.length && `Seit dem Start dieses Gesprächs geändert: ${changed.join(", ")}.`, gone.length && `Nicht mehr im Projekt: ${gone.join(", ")}.`,
      "Fragen, Antworten und Auswertung können überholte Stellen und Zahlen nennen."].filter(Boolean).join(" ") };
}

export function capped(entry) {
  if (size(entry) <= LIMIT) return entry;
  const slim = { ...entry };
  delete slim.messages;
  if (size(slim) <= LIMIT) return slim;
  if (slim.events) {
    slim.events = slim.events.map(e => e.kind === "result" && !e.is_error ? { ...e, text: "" } : e);
    if (size(slim) <= LIMIT) return slim;
  }
  slim.truncated = true;
  if (slim.result) slim.result = { ...slim.result, stdout: "", stderr: "(Rohausgabe zu groß für den Verlauf)" };
  if (size(slim) <= LIMIT) return slim;

  if (slim.result && Object.hasOwn(slim.result, "report")) {
    delete slim.result.report;
    slim.reportOmitted = true;
    if (size(slim) <= LIMIT) return slim;
  }
  const events = slim.events || [];
  const kept = slim.events = [];
  let remaining = LIMIT - size(slim);
  if (remaining < 0) throw new Error("Metadaten zu groß für den Verlauf.");
  for (let i = events.length - 1; i >= 0; i--) {
    const event = events[i];
    const cost = size(event) + Number(kept.length > 0);
    if (cost > remaining) {
      if (kept.every(e => e.kind === "result" && !e.is_error) && typeof event.text === "string") {
        remaining -= Number(kept.length > 0);
        // Search code point boundaries, never split a surrogate pair.
        const chars = Array.from(event.text);
        let lo = 0, hi = chars.length;
        while (lo < hi) {
          const mid = Math.floor((lo + hi) / 2);
          if (size({ ...event, text: chars.slice(mid).join("") }) <= remaining) hi = mid;
          else lo = mid + 1;
        }
        if (lo < chars.length) kept.push({ ...event, text: chars.slice(lo).join("") });
      }
      break;
    }
    kept.push(event);
    remaining -= cost;
  }
  kept.reverse();
  return slim;
}

const isObject = v => Boolean(v) && typeof v === "object" && !Array.isArray(v);
// History entries by kind ("art"). Only the fields below are kept, so nothing else (a key, an endpoint) can ride along in a backup.
const optional = (e, key, ok) => e[key] === undefined || ok(e[key]);
const isText = v => typeof v === "string";
const isCode = v => Number.isInteger(v);
const EVENT_KINDS = ["user", "text", "error", "log", "tool", "result"];
const ROLES_AI = ["user", "assistant"];
const eventFields = {
  block: isText, model: isText, host: isText,
  session_id: v => v === null || isText(v),
  denials: v => Array.isArray(v) && v.every(isText),
  denied_export: v => isObject(v) && isText(v.file) && isObject(v.params) && Object.values(v.params).every(p => isText(p) || typeof p === "boolean"),
  is_error: v => typeof v === "boolean",
  cost_usd: v => v === null || Number.isFinite(v),
  duration_ms: v => v === null || Number.isFinite(v),
  akteSaved: v => typeof v === "boolean",
};
const textEvent = ev => isObject(ev) && EVENT_KINDS.includes(ev.kind) && isText(ev.text)
  && Object.entries(eventFields).every(([key, valid]) => optional(ev, key, valid));
const message = m => isObject(m) && ROLES_AI.includes(m.role) && isText(m.content);
const copy = (e, keys) => Object.fromEntries(keys.filter(k => e[k] !== undefined).map(k => [k, e[k]]));
const BASE = [...fields, "truncated"];
const baseOk = e => isObject(e) && isText(e.id) && e.id && isText(e.zeit) && ["key", "label", "datei", "kurz", "kammer", "model", "host"].every(k => optional(e, k, isText)) && optional(e, "exit_code", isCode) && optional(e, "truncated", v => typeof v === "boolean");

const ENTRY_KINDS = {
  // Output of a local check: params and result are kept as they are, the output must be text.
  script: e => baseOk(e) && optional(e, "reportOmitted", v => typeof v === "boolean") && optional(e, "params", isObject) && isObject(e.result) && ["stdout", "stderr"].every(k => e.result[k] === undefined || isText(e.result[k]))
    && copy(e, [...BASE, "reportOmitted", "params", "result"]),
  // Conversation with Claude: what was said (events) and what a follow-up needs (messages, session_id).
  claude: e => baseOk(e) && Array.isArray(e.events) && e.events.every(textEvent) && optional(e, "messages", m => Array.isArray(m) && m.every(message))
    && optional(e, "permission", isText)
    && optional(e, "receiver", v => typeof v === "string" && /^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$/i.test(v))
    && optional(e, "session_id", v => v === null || isText(v))
    && optional(e, "fassung", v => isObject(v) && Object.values(v).every(isText))
    && { ...copy(e, [...BASE, "permission", "session_id", "messages", "receiver", "fassung"]), events: e.events.map(ev => copy(ev, ["kind", "text", ...Object.keys(eventFields)])) },
};

/** @returns {Object|null} the cleaned entry, or null if its kind is unknown or it is damaged */
export const cleanEntry = e => (isObject(e) && Object.hasOwn(ENTRY_KINDS, e.art) ? ENTRY_KINDS[e.art](e) || null : null);
