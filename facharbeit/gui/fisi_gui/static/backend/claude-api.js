// Claude (or another model) for the web version, where there is no Claude Code.
// Two wire formats: OpenAI-compatible Chat Completions and the Anthropic Messages API.
import { fingerprint } from "../history.js";
import { readAkte } from "../guide/akte.js";
import { NO_CHAMBER, OTHER_CHAMBER, isFisi, profileFor } from "../guide/profil.js";
import { slidesOf } from "../runs/prompt.js";
export const aiEnabled = () => localStorage.getItem("fisi.ai.disabled") !== "1";
export const enableAi = on => localStorage.setItem("fisi.ai.disabled", on ? "0" : "1");

// Endpoint, key and model are entered by the user and kept in this browser only (localStorage);
// the key goes to that endpoint and nowhere else. See docs/adr/0004-claude-api-own-endpoint.md.

const SETTINGS = "fisi-claude-api";
export const FORMATS = ["openai", "anthropic"];
const ANTHROPIC_DEFAULTS = { endpoint: "https://api.anthropic.com", model: "claude-opus-5-5" };
const MAX_TOKENS = 32000;            // Anthropic only; OpenAI-compatible servers use their own limit
const AKTE = "projektakte.md";
const FILE_MAX = 400_000;            // characters of one project file put into a request
const AI_TIMEOUT = 600_000;          // total wall-clock budget, including the response stream
const TEST_TIMEOUT = 30_000;
const FLUSH_MS = 400;                // how often streamed text is handed to the page
// Server-side fallback on refusals exists only on the Anthropic API and for these models.
const FALLBACK_MODELS = ["claude-opus-5-5", "claude-opus-5", "claude-sonnet-5-5", "claude-fable-5-2", "claude-fable-5-1"];

export function getSettings() {
  try {
    const s = JSON.parse(localStorage.getItem(SETTINGS) || "null");
    if (s && s.endpoint && s.key && s.model) {
      // The opaque receiver identifier is not an endpoint URL or credential. Migrate local settings
      // once; old history entries have no identifier and therefore require confirmation.
      const receiver = typeof s.receiver === "string" && /^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$/i.test(s.receiver)
        ? s.receiver : crypto.randomUUID();
      if (s.receiver !== receiver) {
        try { localStorage.setItem(SETTINGS, JSON.stringify({ ...s, receiver })); } catch { /* fail closed on resume */ }
      }
      return { format: FORMATS.includes(s.format) ? s.format : "anthropic", endpoint: s.endpoint, key: s.key, model: s.model, receiver };
    }
  } catch { /* broken entry counts as none */ }
  return null;
}

/**
 * Normalises and stores the settings; throws on an address that is not https or a missing field.
 * An empty key means "keep the stored one", and that holds only while the origin (scheme, host, port) stays
 * the same: a key was entered for one server and must never follow the endpoint to another one. Endpoint and
 * key are stored together, so the stored key always belongs to the origin of the stored endpoint.
 */
export function saveSettings({ format = "openai", endpoint, key, model }) {
  if (!FORMATS.includes(format)) throw new Error("Unbekannte Schnittstelle.");
  const clean = normalEndpoint(endpoint, format);
  key = String(key || "").trim();
  const saved = getSettings();
  if (!key) {
    if (!saved) throw new Error("Der API-Key fehlt.");
    if (new URL(saved.endpoint).origin !== new URL(clean).origin) {
      throw new Error(`Der gespeicherte API-Key gehört zu ${new URL(saved.endpoint).host}. Für ${new URL(clean).host} gib den Key bitte neu ein. Nichts wurde gespeichert oder gesendet.`);
    }
    key = saved.key;
  }
  const m = String(model || "").trim() || (format === "anthropic" ? ANTHROPIC_DEFAULTS.model : "");
  if (!m) throw new Error("Das Modell fehlt. Trag den Namen ein, den Dein Endpunkt erwartet.");
  // A changed URL (including its path/port), format or credential needs a new consent to send
  // an existing conversation. Changing only the model remains supported without a warning.
  const receiver = saved?.endpoint === clean && saved.format === format && saved.key === key ? saved.receiver : crypto.randomUUID();
  localStorage.setItem(SETTINGS, JSON.stringify({ format, endpoint: clean, key, model: m, receiver }));
  return getSettings();
}

export const clearSettings = () => localStorage.removeItem(SETTINGS);

/**
 * Anthropic: the base address, without /v1 or /v1/messages.
 * OpenAI-compatible: the base URL as the OpenAI SDKs take it (usually ending in /v1), without /chat/completions.
 */
export function normalEndpoint(raw, format = "openai") {
  const text = String(raw || "").trim() || (format === "anthropic" ? ANTHROPIC_DEFAULTS.endpoint : "");
  if (!text) throw new Error("Der Endpunkt fehlt, zum Beispiel https://mein-server.example/v1.");
  let url;
  try { url = new URL(text); }
  catch { throw new Error("Der Endpunkt ist keine gültige Adresse, zum Beispiel https://mein-server.example/v1."); }
  if (url.protocol !== "https:") throw new Error("Der Endpunkt muss mit https:// beginnen. Unverschlüsselt schickt die App keinen Key.");
  if (url.search || url.hash || url.username || url.password) throw new Error("Der Endpunkt darf keine Parameter und keine Zugangsdaten enthalten.");
  let path = url.pathname.replace(/\/+$/, "");
  path = format === "anthropic" ? path.replace(/\/v1(\/messages)?$/, "") : path.replace(/\/chat\/completions$/, "");
  return `${url.origin}${path}`;
}

export const where = s => new URL(s.endpoint).host;
const isAnthropicHost = s => new URL(s.endpoint).host === "api.anthropic.com";

// An endpoint may repeat the key in an error or an answer. What it sends is shown, stored and exported, so the key is
// taken out first. Local servers accept any short word as key; that is no secret and may be part of normal text.
const KEY_MIN = 8;
const withoutKey = (text, s) => (s.key.length < KEY_MIN ? text : text.replaceAll(s.key, "[API-Key]"));

const aborted = signal => signal.reason || new DOMException("Abgebrochen", "AbortError");
function abortable(promise, signal) {
  // Native fetch respects AbortSignal; the outer guard also bounds a stalled body reader
  // and a proxy or test double that does not observe cancellation promptly.
  return new Promise((resolve, reject) => {
    const onAbort = () => reject(aborted(signal));
    signal.addEventListener("abort", onAbort, { once: true });
    if (signal.aborted) onAbort();
    Promise.resolve(promise).then(resolve, reject).finally(() => signal.removeEventListener("abort", onAbort));
  });
}
const timedOut = () => new DOMException("Der Endpunkt antwortet zu lange nicht. Der Lauf wurde abgebrochen.", "TimeoutError");

const incomplete = () => new Error("Die Antwort ist unvollständig. Prüfe Verbindung, Endpunkt und Schnittstelle und versuche es erneut.");

/** One SSE stream: hands every `data:` payload to `onevent`; stops at [DONE]. */
async function readSse(res, onevent) {
  if (!res.body) throw incomplete();
  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buf = "";
  try {
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      buf = (buf + decoder.decode(value, { stream: true })).replace(/\r\n/g, "\n");
      let cut;
      while ((cut = buf.indexOf("\n\n")) >= 0) {
        const raw = buf.slice(0, cut);
        buf = buf.slice(cut + 2);
        const data = raw.split("\n").filter(l => l.startsWith("data:")).map(l => l.slice(5).trim()).join("\n");
        if (!data) continue;
        if (data === "[DONE]") return true;
        let ev;
        try { ev = JSON.parse(data); } catch { throw incomplete(); }
        if (!ev || typeof ev !== "object") throw incomplete();
        onevent(ev);
      }
    }
  } finally {
    // [DONE] may precede the end of the network stream. Do not retain the reader.
    void reader.cancel().catch(() => {});
    reader.releaseLock();
  }
}

const streamError = e => new Error(`Der Endpunkt hat den Lauf abgebrochen: ${e?.message || e?.type || "unbekannter Fehler"}`);

const ANTHROPIC = {
  label: "Messages-API (/v1/messages)",
  url: s => `${s.endpoint}/v1/messages`,
  headers(s) {
    const h = { "content-type": "application/json", "anthropic-version": "2023-06-01",
      "x-api-key": s.key, "anthropic-dangerous-direct-browser-access": "true" };
    if (!isAnthropicHost(s)) h.authorization = `Bearer ${s.key}`;   // routers and proxies often read this one
    if (isAnthropicHost(s) && FALLBACK_MODELS.includes(s.model)) h["anthropic-beta"] = "server-side-fallback-2026-07-01";
    return h;
  },
  // One cache point after the part every mode shares and one after the part of this mode (ADR 0006).
  body(s, system, messages) {
    const body = { model: s.model, max_tokens: MAX_TOKENS, stream: true,
      system: system.map(text => ({ type: "text", text, cache_control: { type: "ephemeral" } })), messages };
    if (isAnthropicHost(s) && FALLBACK_MODELS.includes(s.model)) body.fallbacks = "default";
    return body;
  },
  testBody: s => ({ model: s.model, max_tokens: 64, messages: [{ role: "user", content: "Antworte nur mit: ok" }] }),
  hasAnswer: j => Array.isArray(j?.content) && j.content.some(b => b?.type === "text" && hasText(b.text)),
  // Calls ontext(index, piece, final) and returns the stop reason in the app's words.
  async read(res, ontext, onmodel) {
    let complete = false;
    let block = -1;
    let stop = "";
    await readSse(res, ev => {
      if (ev.type === "message_start") onmodel(ev.message?.model);
      else if (ev.type === "content_block_start" && ev.content_block?.type === "text") { block = ev.index; ontext(block, ev.content_block.text || "", false); }
      else if (ev.type === "content_block_delta" && ev.delta?.type === "text_delta") ontext(ev.index, ev.delta.text, false);
      else if (ev.type === "content_block_stop" && ev.index === block) ontext(block, "", true);
      else if (ev.type === "message_delta") stop = ev.delta?.stop_reason || stop;
      else if (ev.type === "message_stop") complete = true;
      else if (ev.type === "error") throw streamError(ev.error);
    });
    if (!complete) throw incomplete();
    return stop === "refusal" ? "refusal" : stop === "max_tokens" ? "length" : "end";
  },
};

const OPENAI = {
  hasAnswer: j => hasText(j?.choices?.[0]?.message?.content),
  label: "Chat-Completions-API (/chat/completions)",
  url: s => `${s.endpoint}/chat/completions`,
  headers: s => ({ "content-type": "application/json", authorization: `Bearer ${s.key}` }),
  body: (s, system, messages) => ({ model: s.model, stream: true, messages: [{ role: "system", content: system.join("\n\n") }, ...messages] }),
  testBody: s => ({ model: s.model, messages: [{ role: "user", content: "Antworte nur mit: ok" }] }),
  async read(res, ontext, onmodel) {
    let stop = "";
    const done = await readSse(res, ev => {
      if (ev.error) throw streamError(ev.error);
      onmodel(ev.model);
      const choice = ev.choices?.[0];
      if (!choice) return;
      if (choice.delta?.content) ontext(0, choice.delta.content, false);
      if (choice.finish_reason) stop = choice.finish_reason;
    });
    if (!done && !stop) throw incomplete();
    ontext(0, "", true);
    return stop === "content_filter" ? "refusal" : stop === "length" ? "length" : "end";
  },
};

const hasText = value => typeof value === "string" && value.trim().length > 0;
const PROVIDERS = { anthropic: ANTHROPIC, openai: OPENAI };

async function failure(res, provider, s) {
  let detail = "";
  let code = "";
  try { const j = await res.json(); detail = j?.error?.message || j?.message || j?.detail || ""; code = String(j?.error?.code ?? ""); } catch { /* no JSON */ }
  if (typeof detail !== "string") detail = JSON.stringify(detail);
  detail = withoutKey(detail, s);   // before it is cut below: a cut key would no longer be found
  // OpenAI answers an unknown model with 404 and a JSON error about the model: name the model, not the address.
  const modelMissing = res.status === 404 && s.model && (/model/i.test(code) || /\bmodel\b/i.test(detail));
  const hint = modelMissing ? `Das Modell „${s.model}“ gibt es bei diesem Anbieter nicht oder Dein Key darf es nicht nutzen. Prüfe den Modellnamen.`
    : res.status === 401 || res.status === 403 ? "Endpunkt oder API-Key stimmen nicht."
    : res.status === 404 ? `Unter diesem Endpunkt gibt es keine ${provider.label}. Prüfe Adresse und Schnittstelle.`
    : res.status === 429 ? "Zu viele Anfragen oder kein Guthaben. Später noch einmal versuchen."
    : res.status >= 500 ? "Der Server des Endpunkts hat einen Fehler gemeldet." : "Die Anfrage wurde abgelehnt.";
  return new Error(`${hint} (HTTP ${res.status}${detail ? `: ${detail.slice(0, 300)}` : ""})`);
}

const unreachable = s => new Error(`${where(s)} ist nicht erreichbar, lässt Anfragen aus der App nicht zu (CORS) oder leitet auf eine andere Adresse weiter. `
  + "Prüfe Adresse und Verbindung. Ein eigener Proxy muss Anfragen aus dem Browser erlauben; Weiterleitungen folgt die App nicht.");
// Every request that carries the key: a redirect is an error, because the browser would send the key header on to the new address.
const POST = { method: "POST", redirect: "error" };

/** One short request, to check endpoint, key and model before the first real run. */
export async function testSettings(s, timeout = TEST_TIMEOUT) {
  const P = PROVIDERS[s.format];
  const controller = new AbortController();
  const { signal } = controller;
  const timer = setTimeout(() => controller.abort(timedOut()), timeout);
  try {
    let res;
    try {
      res = await abortable(fetch(P.url(s), { ...POST, headers: P.headers(s), body: JSON.stringify(P.testBody(s)), signal }), signal);
    } catch (e) { if (signal.aborted) throw aborted(signal); throw unreachable(s); }
    if (!res.ok) throw await abortable(failure(res, P, s), signal);
    const j = await abortable(res.json().catch(() => null), signal);
    if (j?.error || !P.hasAnswer(j)) throw new Error(`Der Endpunkt liefert keine gültige Antwort der ${P.label}. Prüfe Adresse und Schnittstelle.`);
    return { model: hasText(j.model) ? withoutKey(j.model, s) : s.model };
  } finally { clearTimeout(timer); }
}

/**
 * System text of one run as blocks (ADR 0006): first the part every mode shares, then the mode with the references it names.
 * @param {{core: string, modes: Object<string, string>, references: Object<string, string>,
 *          references_by_mode: Object<string, string[]>, references_all: string[], always: string[],
 *          templates?: Object<string, string>, templates_by_mode?: Object<string, string[]>,
 *          profiles?: {berufe: Object[], kammern: Object[], standard: Object},
 *          profil?: Object, ohne_kammer?: string[],
 *          kammern?: Object<string, {profil: Object, anforderungen?: {datei: string, text: string}, antragskatalog?: {datei: string, text: string}}>}} m  contents of ai.json
 * @param {string} [akte]  text of the project file: its key names the one chamber whose files go along
 * @returns {string[]}
 */
export function systemBlocks(m, mode, akte = "") {
  if (!Object.hasOwn(m.modes || {}, mode)) throw new Error(`Unbekannter Modus: ${mode}`);
  const profile = profileFor(m.profiles, readAkte(akte));
  if (!profile.kammer && needsChamber(m, mode)) throw new Error(NO_CHAMBER);
  const refs = m.references_by_mode[mode] || [];
  const given = [...m.always, ...refs];
  const templates = m.templates_by_mode?.[mode] || [];   // #126
  // One chamber or none: no other one is named, not even as "not included".
  const chamber = profile.kammer ? m.kammern[profile.kammer] : null;
  const fisi = isFisi(m.profiles, profile);   // the values of the chambers were collected for FISI
  const own = fisi ? [chamber?.anforderungen, refs.includes("antragspruefung.md") && chamber?.antragskatalog].filter(Boolean) : [];
  const list = names => names.map(n => `\`references/${n}\``).join(", ") || "keine";
  const vorlagen = templates.length ? `, die Vorlagen ${templates.map(n => `\`templates/${n}\``).join(", ")}` : "";
  const kammer = !chamber ? "Eine Kammer ist nicht festgelegt; dieser Modus braucht keine."
    : `Kammer dieses Projekts: ${chamber.profil.name} (Schlüssel \`${profile.kammer}\`), vom Prüfling festgelegt. `
      + (own.length ? `Zu ihr gehören ${own.map(f => `\`${f.datei}\``).join(" und ")}.`
        : fisi ? "Sie hat keine eigene Datei, ihre Werte sind NV." : "Ihre Werte wurden nur für FISI erhoben und liegen nicht bei: Für diesen Beruf sind sie NV.")
      + " Nenne keine Werte einer anderen Kammer.";
  const head = `===== Beigelegt für diesen Auftrag (Modus ${mode}) =====\n`
    + `Beigelegt: \`SKILL.md\`, das Profil, \`modes/${mode}.md\`${vorlagen} und die Referenzen ${list(given)}.\n${kammer}\n`
    + `Nicht beigelegt: die übrigen Modi, die übrigen Vorlagen und die Referenzen ${list(m.references_all.filter(n => !given.includes(n)))}.`;
  const profil = `===== profiles/profile.json =====\n${JSON.stringify({ ...m.profil, kammern: chamber ? { [profile.kammer]: fisi ? chamber.profil : { name: chamber.profil.name } } : {} }, null, 1)}`;
  return [m.core, [head, profil, m.modes[mode], ...refs.map(n => m.references[n]), ...own.map(f => f.text), ...templates.map(n => m.templates[n])].join("\n\n")];
}
const needsChamber = (m, mode) => !(m.ohne_kammer || []).includes(mode);

/**
 * Runs in the shape of the local server's /api/claude jobs: startRun, runStatus(id, since), cancelRun.
 * @param {{ material: () => Promise<Object>, fileText: (path: string) => Promise<string|null>,
 *           history: { add: Function, update: Function, get: Function } }} deps
 */
export function createApiRuns({ material, fileText, history, historyVersion = async () => null, runTimeout = AI_TIMEOUT }) {
  // Only the original live event may present the matching shortened receipt to saveAnswer.
  const receipts = new WeakMap();
  const answerVersions = new WeakMap();
  const jobs = new Map();
  const sessions = new Map();    // session id -> messages, receiver and storage generation
  let epoch = 0;
  const stale = () => new Error("Das Projekt oder der Verlauf wurde inzwischen geändert. Starte den Lauf neu.");
  const current = async ({ generation, started }) => {
    try { return started === epoch && generation === await historyVersion() && started === epoch; }
    catch { return false; }   // a failed generation read must not permit a stale write
  };

  function invalidate(job) {
    if (sessions.get(job.session_id)?.generation === job.generation) sessions.delete(job.session_id);
    job.invalid = true;
    job.controller.abort();
    job.events = [];
    job.answered = false;
    job.history_id = null;
    job.done = true;
    job.exit_code = 1;
  }

  function context(entry, session = entry?.session_id, generation = undefined) {
    if (entry?.session_id && session && entry.session_id !== session) return null;
    const live = sessions.get(session);
    const chosen = live && (generation === undefined || live.generation === generation)
      ? live : { messages: entry?.messages, receiver: entry?.receiver, kammer: entry?.kammer };
    return chosen.messages?.length && chosen.messages.at(-1).role === "assistant" ? chosen : null;
  }

  /** The files that go out with the first message of a run. The note at the start button uses the same list. */
  const attachments = async req => {
    const { file } = req, slides = slidesOf(req);
    const wanted = [...(file ? [[file, "Datei"]] : []), ...(slides ? [[slides, "Folien"]] : []), ...(file !== AKTE ? [[AKTE, "Projektakte (Kontext)"]] : [])];
    const read = await Promise.all(wanted.map(async ([name, label]) => ({ name, label, text: await fileText(name) })));
    return read.filter(a => a.text != null).map(a => ({ ...a, cut: a.text.length > FILE_MAX }));
  };
  const attached = ({ name, label, text, cut }) => `\n\n===== ${label}: ${name} =====\n`
    + (cut ? `${text.slice(0, FILE_MAX)}\n\n[… gekürzt: Datei länger als ${FILE_MAX} Zeichen]` : text);

  const outgoingNote = async req => {
    const s = aiEnabled() && getSettings();
    if (!s) return "";
    const parts = ["Dein Anliegen", ...(await attachments(req)).map(a => (a.name === AKTE ? "die Projektakte" : a.name) + (a.cut ? " (gekürzt)" : ""))];
    const last = parts.pop();
    return `Gesendet ${parts.length ? `werden ${parts.join(", ")} und` : "wird"} ${last} an ${where(s)}.`;
  };

  const startRun = async req => {
    const started = epoch;
    const generation = await historyVersion();
    const origin = { generation, started };
    const saved = getSettings();
    if (!aiEnabled()) throw new Error("KI-Unterstützung ist ausgeschaltet.");
    if (!saved) throw new Error("Die KI ist noch nicht eingerichtet. Trag Endpunkt und API-Key unter „Deine Dateien“ ein.");
    const s = { ...saved, model: String(req.model || "").trim() || saved.model };
    const m = await material();
    const akte = await fileText(AKTE).catch(() => null) || "";
    const kammer = profileFor(m.profiles, readAkte(akte)).kammer;
    let messages;
    let entry = null;
    let fassung = {};   // the files this conversation is about, as they were sent
    const echo = String(req.request || "").trim();
    if (req.followup) {
      if (!echo) throw new Error("Die Rückfrage ist leer.");
      entry = req.history_id ? await history.get(req.history_id) : null;
      const before = context(entry, req.session_id, generation);
      if (!before) throw new Error("Das Gespräch lässt sich nicht fortsetzen: Der Verlauf ist zu groß oder gelöscht. Starte ein neues.");
      if (needsChamber(m, String(entry?.key || req.mode || "")) && (before.kammer || "") !== kammer) throw new Error(kammer ? OTHER_CHAMBER : NO_CHAMBER);
      if (before.receiver !== saved.receiver && req.confirmReceiver !== saved.receiver) {
        const error = new Error(`Dieses Gespräch stammt von einem anderen oder nicht mehr eindeutig bekannten KI-Zugang. Soll der bisherige Gesprächskontext einschließlich der enthaltenen Projektdateien an ${where(saved)} gesendet werden?`);
        error.code = "provider-switch";
        error.receiver = saved.receiver;
        throw error;
      }
      messages = [...before.messages, { role: "user", content: echo }];
    } else {
      if (!req.prompt) throw new Error("Der Prompt fehlt.");
      const files = await attachments(req);
      const content = req.prompt + files.map(attached).join("");
      const own = files.filter(a => a.name === req.file || a.name === slidesOf(req));
      fassung = Object.fromEntries(await Promise.all(own.map(async a => [a.name, await fingerprint(a.text)])));
      messages = [{ role: "user", content }];
    }
    // A follow-up keeps the mode of its conversation, so it sends the same system text as the first round.
    const system = systemBlocks(m, String(entry?.key || req.mode || ""), akte);

    if (!req.followup && req.system) system.push(req.system);
    if ((entry?.key || req.mode) === "export") {
      system.push("Im Browser kannst Du kein PDF erstellen. Erkläre nur die Vorbereitung und den Export in der lokalen Version. Behaupte nie, eine Datei erzeugt zu haben.");
    }
    if (!await current(origin)) throw stale();
    // A settings change during preparation must also invalidate any previous confirmation.
    const now = getSettings();
    if (!aiEnabled() || now?.receiver !== saved.receiver) throw new Error("Der KI-Zugang wurde inzwischen geändert. Starte den Lauf neu.");
    const id = crypto.randomUUID();
    const session = req.followup && req.session_id ? req.session_id : crypto.randomUUID();
    const job = { events: [], done: false, session_id: session, history_id: req.history_id || null,
      answered: Boolean(req.followup), controller: new AbortController(), kammer, ...origin };
    jobs.set(id, job);
    run(job, s, system, messages, { mode: req.mode, file: req.file || "", echo, entry, fassung }).catch(e => console.error("claude", e));
    return id;
  };

  // Older entries only recorded the source of the first round, even if the user later switched models.
  function previousEvents({ events = [], model, host }) {
    if (!model && !host || events.some(e => e.model || e.host)) return events;
    const second = events.findIndex((e, i) => i > 0 && e.kind === "user");
    return events.map((e, i) => e.kind === "text" && (second < 0 || i < second) ? { ...e, model, host } : e);
  }

  async function run(job, s, system, messages, info) {
    const texts = [];
    const source = { model: s.model, host: new URL(s.endpoint).hostname };
    const { signal } = job.controller;
    const timer = setTimeout(() => job.controller.abort(timedOut()), runTimeout);
    let failed = false;
    let last = 0;
    const push = (i, final) => {
      const event = { kind: "text", block: `${job.session_id}-${messages.length}-${i}`, text: texts[i], partial: !final, ...source };
      answerVersions.set(event, job.generation);
      job.events.push(event);
    };
    try {
      const P = PROVIDERS[s.format];
      let res;
      try {
        res = await abortable(fetch(P.url(s), { ...POST, headers: P.headers(s),
          body: JSON.stringify(P.body(s, system, messages)), signal }), signal);
      } catch (e) { if (signal.aborted) throw aborted(signal); throw unreachable(s); }
      if (!res.ok) throw await abortable(failure(res, P, s), signal);
      const stop = await abortable(P.read(res, (i, t, final) => {
        if (signal.aborted) throw aborted(signal);
        if (typeof t !== "string") throw incomplete();
        texts[i] = withoutKey((texts[i] || "") + t, s);
        const now = Date.now();
        if (final || now - last > FLUSH_MS) { last = now; if (texts[i]) push(i, final); }
      }, model => {
        if (typeof model === "string" && model.trim() && !model.includes(s.key)) source.model = model.trim();
      }), signal);
      if (stop === "refusal") { failed = true; job.events.push({ kind: "error", text: "Das Modell hat diese Anfrage abgelehnt. Formuliere sie anders oder starte neu." }); }
      else if (!texts.some(hasText)) throw incomplete();
      else if (stop === "length") job.events.push({ kind: "log", text: "Die Antwort wurde an der Längengrenze abgeschnitten. Frag nach dem Rest." });
    } catch (e) {
      failed = true;
      if (!job.invalid) job.events.push(e.name === "AbortError" ? { kind: "log", text: "Abgebrochen." } : { kind: "error", text: withoutKey(e.message, s) });
    } finally { clearTimeout(timer); }
    if (job.invalid || !await current(job)) { invalidate(job); return; }
    const answer = !failed && texts.filter(Boolean).join("\n\n");
    const convo = answer ? [...messages, { role: "assistant", content: answer }] : messages.slice(0, -1);
    if (answer) {
      sessions.set(job.session_id, { messages: convo, receiver: s.receiver, generation: job.generation, kammer: job.kammer });
      job.answered = true;
    }
    job.exit_code = failed ? 1 : 0;
    // Keep only the last state of every text block for the history.
    const finals = new Map();
    for (const ev of job.events) if (ev.kind !== "text" || !ev.partial) finals.set(ev.block || finals.size + "x", ev);
    const events = [{ kind: "user", text: info.echo }, ...[...finals.values()].map(({ partial, ...ev }) => ev)];
    const kurz = failed ? "Fehler" : "Antwort liegt vor";
    try {
      let stored;
      if (info.entry) {
        stored = await history.update(info.entry.id, { ...source, events: [...previousEvents(info.entry), ...events], exit_code: job.exit_code, kurz,
          messages: convo, session_id: job.session_id, receiver: failed ? info.entry.receiver : s.receiver }, job.generation);
      } else {
        stored = await history.add({ art: "claude", key: info.mode, label: "", ...source, datei: info.file, exit_code: job.exit_code,
          kurz, session_id: answer ? job.session_id : null, messages: answer ? convo : undefined, receiver: s.receiver, ...(job.kammer ? { kammer: job.kammer } : {}), ...(Object.keys(info.fassung).length ? { fassung: info.fassung } : {}), events }, job.generation);
        job.history_id = stored?.id || null;
      }
      const live = job.events.at(-1);
      const last = stored?.events?.at(-1);
      if (stored?.truncated && live?.kind === "text" && last?.kind === "text" && live.block === last.block) {
        receipts.set(live, { id: stored.id, text: live.text, last });
      }
    } catch (e) { console.error("history", e); }
    if (job.invalid || !await current(job)) {
      if (sessions.get(job.session_id)?.generation === job.generation) sessions.delete(job.session_id);
      invalidate(job);
      return;
    }
    job.done = true;
  }

  return {
    // The composer also needs a session id to route its follow-up.
    receipt(id, answer) {
      const saved = receipts.get(answer);
      return saved && saved.id === id && saved.text === answer.text && saved.last.block === answer.block ? saved.last : answer;
    },
    answerVersion(answer) {
      if (!answerVersions.has(answer)) throw stale();
      return answerVersions.get(answer);
    },
    bindHistory(entry, generation) {
      for (const event of entry.events || []) answerVersions.set(event, generation);
    },
    canResume: entry => Boolean(entry.session_id && context(entry)),
    clearSessions: () => {
      epoch++;
      sessions.clear();
      for (const job of jobs.values()) invalidate(job);
    },
    startRun,
    runStatus: async (id, since) => {
      const job = jobs.get(id);
      if (!job) throw new Error("Lauf nicht gefunden.");
      if (!job.invalid && !await current(job)) invalidate(job);
      const snap = { events: job.events.slice(since), next: job.events.length, done: job.done,
        session_id: job.answered ? job.session_id : null, history_id: job.history_id };
      if (job.done) {
        snap.exit_code = job.exit_code;
        if (job.invalid) snap.invalidated = true;
        jobs.delete(id);
      }
      return snap;
    },
    outgoingNote,
    cancelRun: async id => { jobs.get(id)?.controller.abort(); },
  };
}
