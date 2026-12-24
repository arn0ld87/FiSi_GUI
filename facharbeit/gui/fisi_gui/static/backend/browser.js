// Backend of the web version: files and history in IndexedDB, checks in Pyodide.
// Nothing the user enters is ever part of a request, except a Claude run to the endpoint the user set up.
import { FileExistsError, SkippedEntriesError } from "./backend.js";
import * as claude from "./claude-api.js";
import { cleanProgress, packProject, unpackProject } from "../guide/progress.js";
import * as store from "./store.js";
import { AKTE, appendBlock } from "../runs/akte.js";

const SUFFIXES = [".md", ".txt", ".csv"];
const CONVERT = { ".docx": "docx", ".pdf": "pdf" };   // converted on adding, stored as Markdown with a marker
const FILE_MAX = 5_000_000;         // bytes
const CONVERT_MAX = 20_000_000;     // bytes of a Word or PDF file; pictures make them big. Same limit as the skill.
const PROJECT_MAX = 50_000_000;     // bytes of an exported project
const PREVIEW_MAX = 1_000_000;      // characters
const RUN_TIMEOUT = 120_000;        // ms for one check, without loading
const LOAD_ERROR = "Das Prüfprogramm konnte nicht geladen werden. Prüfe die Internetverbindung und versuche es noch einmal.";

const CONVERTED = {
  ".docx": "Aus Word umgewandelt. Geprüft wird der Text: Überschriften, Absätze, Listen und Tabellen. Seitenzahl, Schrift, Ränder und Layout prüft "
    + "die Web-Version nicht; Rechenbefunde bitte am Original gegenprüfen.",
  ".pdf": "Aus PDF umgewandelt. Geprüft wird nur der Text; Tabellen erscheinen als Fließtext, Überschriften sind nicht erkennbar. "
    + "Seitenformat, Fußzeilen und Layout prüft die Web-Version nicht; Rechenbefunde bitte am Original gegenprüfen.",
};

let pdfjsModule = null;
/** pdf.js only when the first PDF comes in; it brings its own worker. */
async function pdfToMarkdown(data, onstatus) {
  onstatus?.("PDF wird gelesen …");
  if (!pdfjsModule) {
    const base = new URL("../pdfjs/", import.meta.url);
    pdfjsModule = await import(new URL("pdf.min.mjs", base).href);
    pdfjsModule.GlobalWorkerOptions.workerSrc = new URL("pdf.worker.min.mjs", base).href;
  }
  const { pdfToText } = await import("./pdftext.js");
  try {
    return await pdfToText(pdfjsModule, new Uint8Array(data));
  } catch (err) {
    if (err?.name === "PasswordException") throw new Error("Die PDF ist mit einem Passwort geschützt. Es wurde nichts umgewandelt.");
    if (err?.name === "InvalidPDFException") throw new Error("Die Datei ist keine lesbare PDF. Es wurde nichts umgewandelt.");
    throw err;
  }
}

const suffixOf = name => (name.match(/\.[^./]+$/) || [""])[0].toLowerCase();

/** Relative path without tricks: no empty, hidden or parent segments. */
function cleanPath(raw) {
  // eslint-disable-next-line no-control-regex
  const parts = String(raw || "").normalize("NFC").replace(/[\u0000-\u001f\u007f]/g, "").split(/[\\/]+/).map(p => p.trim()).filter(Boolean);
  if (!parts.length) throw new Error("Der Dateiname fehlt.");
  if (parts.some(p => p.startsWith("."))) throw new Error("Datei- und Ordnernamen dürfen nicht mit einem Punkt beginnen.");
  const path = parts.join("/");
  if (path.length > 200) throw new Error("Der Dateiname ist zu lang.");
  return path;
}

/** UTF-8, or the old Windows encoding some editors still write. */
function decode(buffer) {
  try { return new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(buffer); }
  catch { return new TextDecoder("windows-1252").decode(buffer); }
}

async function getStatic(path) {
  let res;
  try { res = await fetch(new URL(`../skill/${path}`, import.meta.url)); }
  catch { throw new Error("Der Inhalt konnte nicht geladen werden. Prüfe die Internetverbindung."); }
  if (!res.ok) throw new Error(`Der Inhalt konnte nicht geladen werden (HTTP ${res.status}).`);
  return res;
}

/** One worker, one check at a time. A hanging check is ended together with its worker. */
function createPython() {
  let worker = null;
  let queue = Promise.resolve();
  let lastId = 0;
  let loaded = false;

  const stop = () => { worker?.terminate(); worker = null; loaded = false; };

  const runNow = (request, onstatus) => new Promise((resolve, reject) => {
    const what = request.convert ? "Umwandlung" : "Prüfung";
    worker ??= new Worker(new URL("./worker.js", import.meta.url), { type: "module" });
    const id = ++lastId;
    let timer;
    const fail = text => { clearTimeout(timer); stop(); reject(new Error(text)); };
    onstatus?.(loaded ? `${what} läuft …` : "Prüfprogramm wird geladen. Beim ersten Mal dauert das etwas …");
    worker.onerror = ev => { console.error("worker", ev.message); fail(LOAD_ERROR); };
    worker.onmessage = ({ data }) => {
      if (data.id !== id) return;
      if (data.running) {
        loaded = true;
        onstatus?.(`${what} läuft …`);
        timer = setTimeout(() => fail(`Die ${what} hat zu lange gedauert und wurde abgebrochen.`), RUN_TIMEOUT);
      } else if (data.failed) {
        console.error("python", data.detail);
        fail(data.failed === "load" ? LOAD_ERROR : `Die ${what} ist an einem Programmfehler gescheitert. Es wurde nichts ${request.convert ? "umgewandelt" : "geprüft"}.`);
      } else {
        clearTimeout(timer);
        if (data.answer.error) reject(new Error(data.answer.error));
        else resolve(request.convert ? data.answer : data.answer.entry);
      }
    };
    worker.postMessage({ id, request });
  });

  return (request, onstatus) => {
    const run = queue.then(() => runNow(request, onstatus));
    queue = run.catch(() => {});
    return run;
  };
}

/** @returns {import("./backend.js").Backend} */
export function createBackend() {
  const offline = !!document.querySelector('meta[name="fisi-offline"]');
  const python = createPython();

  const needFile = async path => {
    const file = await store.getFile(path);
    if (!file) throw new Error(`Datei nicht gefunden: ${path}`);
    return file;
  };
  let skillState = null;
  const appState = async () => (skillState ??= await (await getStatic("state.json")).json());
  let aiMaterial = null;
  const material = async () => (aiMaterial ??= await (await getStatic("ai.json")).json());
  const runs = claude.createApiRuns({
    material,
    fileText: async path => (await store.getFile(path))?.text ?? null,
    history: {
      add: async entry => store.addHistory({ ...entry, label: (await appState()).modes.find(m => m.key === entry.key)?.label || "KI" }),
      update: store.updateHistory,
      get: store.getHistory,
    },
  });
  const libraryDoc = async (kind, name) => ({ kind, name, text: await (await getStatic(`${encodeURIComponent(kind)}/${encodeURIComponent(name)}`)).text() });

  return {
    can: { ai: !offline, exportAdvice: !offline, aiFiles: false, projectFolder: false, guide: true, write: true, actions: ["check_antrag", "check_doc", "wirtschaftlichkeit"] },
    texts: {
      project: "Deine Dateien",
      setup: "Deine Dateien",
      setupSub: "Dateien hinzufügen, herunterladen und löschen",
      noFiles: "Noch keine Datei hinzugefügt",
      runsWhere: "Läuft in Deinem Browser. Deine Datei verlässt dieses Gerät nicht.",
      aiName: "KI",
      aiSubject: "Die KI",
      noClaude: "Die KI ist noch nicht eingerichtet: Endpunkt und API-Key unter „Deine Dateien“. Prompts lassen sich kopieren.",
      noClaudeResume: "Zum Fortsetzen muss die KI unter „Deine Dateien“ eingerichtet sein.",
      templateLede: "Vorlage zum Ausfüllen. Du arbeitest immer in einer Kopie, die Vorlage selbst bleibt unverändert.",
      templateHint: "Unter diesem Namen erscheint die Kopie bei Deinen Dateien.",
      templateCopy: "Als eigene Datei anlegen",
      templateDone: "Unter „Deine Dateien“ kannst Du sie herunterladen, in einem Texteditor ausfüllen und wieder hinzufügen.",
      historyWhere: "Jede Prüfung und jedes KI-Gespräch wird in diesem Browser gespeichert und steht nach dem Neuladen wieder hier.",
    },
    state: async () => {
      const ai = !offline && claude.getSettings();
      return { ...structuredClone(await appState()), project_dir: "In diesem Browser", claude: ai && claude.aiEnabled() ? `${ai.model} über ${claude.where(ai)}` : null, tools: {} };
    },
    ...(!offline && {
      aiSettings: claude.getSettings,
      aiEnabled: claude.aiEnabled, enableAi: claude.enableAi,
      saveAiSettings: claude.saveSettings,
      clearAiSettings: claude.clearSettings,
      testAiSettings: claude.testSettings,
      prompts: material,
      outgoingNote: runs.outgoingNote,
      startRun: runs.startRun,
      runStatus: runs.runStatus,
      cancelRun: runs.cancelRun,
    }),
    listFiles: store.listFiles,
    readFile: async path => {
      const { text } = await needFile(path);
      return { path, size: new Blob([text]).size, suffix: suffixOf(path), text: text.slice(0, PREVIEW_MAX), truncated: text.length > PREVIEW_MAX };
    },
    fileText: async path => (await needFile(path)).text,
    openText: async path => (await needFile(path)).text,
    addFile: async (file, replace = false, onstatus) => {
      let path = cleanPath(file.name);
      const suffix = suffixOf(path);
      const size = "text" in file && typeof file.text === "string" ? file.text.length : file.size;
      if (CONVERT[suffix] && typeof file.text !== "string") {
        if (size > CONVERT_MAX) throw new Error(`„${path}“ ist zu groß. Möglich sind höchstens ${CONVERT_MAX / 1e6} MB.`);
        const { text, notes } = CONVERT[suffix] === "pdf"
          ? await pdfToMarkdown(await file.arrayBuffer(), onstatus)
          : await python({ convert: CONVERT[suffix], data: await file.arrayBuffer() }, onstatus);
        path = `${path}.md`;
        if (!await store.putFile(path, text, replace)) throw new FileExistsError(`„${path}“ gibt es schon.`);
        return { path, notes: [CONVERTED[suffix], ...notes] };
      }
      if (!SUFFIXES.includes(suffix)) {
        throw new Error(`„${path}“ kann die Web-Version noch nicht lesen. Möglich sind Word-Dateien (.docx), PDF, Markdown- und Textdateien (.md, .txt) und CSV-Tabellen. `
          + "Bei anderen Formaten: Text dort markieren, kopieren und unten einfügen.");
      }
      if (size > FILE_MAX) throw new Error(`„${path}“ ist zu groß. Möglich sind höchstens ${FILE_MAX / 1e6} MB.`);
      const text = typeof file.text === "string" ? file.text : decode(await file.arrayBuffer());
      if (!text.trim()) throw new Error(`„${path}“ ist leer.`);
      if (!await store.putFile(path, text, replace)) throw new FileExistsError(`„${path}“ gibt es schon.`);
      return { path, notes: [] };
    },
    removeFile: store.removeFile,
    clearProject: async () => { await store.clearAll(); runs.clearSessions(); },
    library: async () => (await getStatic("library.json")).json(),
    libraryDoc,
    copyTemplate: async (name, target) => {
      let path = cleanPath(target || name);
      if (suffixOf(path) !== suffixOf(name)) path += suffixOf(name);
      const { text } = await libraryDoc("templates", name);
      if (!await store.putFile(path, text, false)) throw new Error(`„${path}“ gibt es schon. Wähle einen anderen Namen; nichts wurde überschrieben.`);
      return path;
    },
    runScript: async (action, params, onstatus) => {
      const files = params.file ? { [params.file]: (await needFile(params.file)).text } : {};
      const entry = await python({ action, params, files }, onstatus);
      // A full or blocked store must not take the result away from the user.
      const stored = await store.addHistory(entry).catch(e => { console.error("history", e); return null; });
      return { ...entry.result, history_id: stored?.id };
    },
    // Live calculators: same script, no history entry per slider move. `csv` stands in for the NWA file.
    calculate: async (params, csv) => {
      const files = csv === undefined ? {} : { "nutzwertanalyse.csv": csv };
      const p = csv === undefined ? params : { ...params, file: "nutzwertanalyse.csv" };
      return (await python({ action: "wirtschaftlichkeit", params: p, files })).result;
    },
    // Editor: check the unsaved text; no history entry per pause in typing.
    checkText: async (action, text, profile = {}) => {
      if (!["check_antrag", "check_doc"].includes(action)) throw new Error("Diese Prüfung gibt es im Editor nicht.");
      const params = { file: "entwurf.md" };
      // Only the application check knows professions and chambers; "" leaves the standard of profile.json.
      if (action === "check_antrag") Object.assign(params, { beruf: profile.beruf || "", kammer: profile.kammer || "" });
      return (await python({ action, params, files: { "entwurf.md": text } })).result;
    },
    saveFile: async (path, text, replace = true) => {
      const clean = cleanPath(path);
      if (!SUFFIXES.includes(suffixOf(clean))) throw new Error(`„${clean}“: dieses Format kann die Web-Version nicht speichern.`);
      if (new Blob([text]).size > FILE_MAX) throw new Error(`„${clean}“ ist zu groß. Möglich sind höchstens ${FILE_MAX / 1e6} MB.`);
      if (!await store.putFile(clean, text, replace)) throw new FileExistsError(`„${clean}“ gibt es schon.`);
      return clean;
    },
    saveAkteAnswer: (id, answer, block) => store.saveAnswer(AKTE, id, runs.receipt(id, answer), current => {
      const text = appendBlock(current, block, new Date().toISOString().slice(0, 10));
      if (new Blob([text]).size > FILE_MAX) throw new Error(`„${AKTE}“ ist zu groß. Möglich sind höchstens ${FILE_MAX / 1e6} MB.`);
      return text;
    }),
    history: store.historySummaries,
    historyEntry: async id => {
      const entry = await store.getHistory(id);
      if (!entry) throw new Error("Eintrag nicht gefunden.");
      return { ...entry, canResume: runs.canResume(entry) };
    },
    clearHistory: async () => { await store.clearHistory(); runs.clearSessions(); },
    guide: async () => (await getStatic("guide.json")).json(),
    antragFields: async () => (await getStatic("antrag.json")).json(),
    progress: async () => cleanProgress(await store.getProgress()),
    saveProgress: store.putProgress,
    exportProject: async () => {
      const all = await store.readAll();
      return packProject({ ...all, progress: cleanProgress(all.progress) });
    },
    importProject: async (file, replace = false, acceptSkipped = false) => {
      if (file.size > PROJECT_MAX) throw new Error("Die Projektdatei ist zu groß. Nichts wurde geändert.");
      const project = unpackProject(decode(await file.arrayBuffer()), raw => {
        const path = cleanPath(raw);
        if (!SUFFIXES.includes(suffixOf(path))) throw new Error(`Die Projektdatei enthält „${path}“. Dieses Format ist nicht erlaubt. Nichts wurde geändert.`);
        return path;
      });
      if (project.skipped && !acceptSkipped) throw new SkippedEntriesError(project.skipped);
      const now = await store.readAll();
      const used = now.files.length || now.history.length || cleanProgress(now.progress).gestartet;
      if (used && !replace) throw new FileExistsError("Hier liegt schon ein Projekt. Der Import würde es ganz ersetzen.");
      await store.replaceAll(project);
      runs.clearSessions();
    },
  };
}
