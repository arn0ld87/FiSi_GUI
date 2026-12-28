// Backend of the web version: files and history in IndexedDB, checks in Pyodide.
// Nothing the user enters is ever part of a request, except a Claude run to the endpoint the user set up.
import { documentState, fingerprint } from "../history.js";
import { FileExistsError, ProjectChangedError, SkippedEntriesError } from "./backend.js";
import * as claude from "./claude-api.js";
import { cleanProgress, packProject, unpackProject } from "../guide/progress.js";
import * as store from "./store.js";
import { withConversionNotes } from "./conversion.js";
import { AKTE, appendBlock } from "../runs/akte.js";

const SUFFIXES = [".md", ".txt", ".csv"];
const CONVERT = { ".docx": "docx", ".pdf": "pdf" };   // converted on adding, stored as Markdown with a marker
const FILE_MAX = 5_000_000;         // bytes
const CONVERT_MAX = 20_000_000;     // bytes of a Word or PDF file; pictures make them big. Same limit as the skill.
const PROJECT_MAX = 100_000_000;    // shared byte limit for both backup and restore
const PREVIEW_MAX = 1_000_000;      // characters
const LOAD_TIMEOUT = 120_000;       // ms to start Pyodide and load the check program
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
export function createPython({ loadTimeout = LOAD_TIMEOUT, runTimeout = RUN_TIMEOUT } = {}) {
  let worker = null;
  let queue = Promise.resolve();
  let lastId = 0;
  let loaded = false;

  const stop = () => { worker?.terminate(); worker = null; loaded = false; };

  const runNow = (request, onstatus) => new Promise((resolve, reject) => {
    const what = request.convert ? "Umwandlung" : "Prüfung";
    worker ??= new Worker(new URL("./worker.js", import.meta.url), { type: "module" });
    const id = ++lastId;
    let timer, settled = false;
    const finish = (work) => {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      work();
    };
    const fail = text => finish(() => { stop(); reject(new Error(text)); });
    const loadLimit = () => fail(LOAD_ERROR);
    const runLimit = () => fail(`Die ${what} hat zu lange gedauert und wurde abgebrochen.`);
    // Even an unresponsive worker must not block this or any later check.
    timer = setTimeout(loaded ? runLimit : loadLimit, loaded ? runTimeout : loadTimeout);
    try {
      onstatus?.(loaded ? `${what} läuft …` : "Prüfprogramm wird geladen. Beim ersten Mal dauert das etwas …");
      worker.onerror = ev => { console.error("worker", ev.message); fail(LOAD_ERROR); };
      worker.onmessage = ({ data }) => {
        if (settled || data.id !== id) return;
        if (data.running) {
          clearTimeout(timer);
          loaded = true;
          timer = setTimeout(runLimit, runTimeout);
          onstatus?.(`${what} läuft …`);
        } else if (data.failed) {
          console.error("python", data.detail);
          fail(data.failed === "load" ? LOAD_ERROR : `Die ${what} ist an einem Programmfehler gescheitert. Es wurde nichts ${request.convert ? "umgewandelt" : "geprüft"}.`);
        } else {
          finish(() => {
            if (data.answer.error) reject(new Error(data.answer.error));
            else resolve(request.convert ? data.answer : data.answer.entry);
          });
        }
      };
      worker.postMessage({ id, request });
    } catch { fail(LOAD_ERROR); }
  });

  return (request, onstatus) => {
    const run = queue.then(() => runNow(request, onstatus));
    queue = run.catch(() => {});
    return run;
  };
}

/** @returns {import("./backend.js").Backend} */
export function createBackend() {
  const python = createPython();

  // The backend represents the project shown in this tab. The generation belongs to that
  // view, not to whichever project happens to be stored by the time a delayed edit commits.
  let pageGeneration;
  const shownProject = async () => pageGeneration ??= await store.projectVersion();
  const versions = new Map();
  const progressBase = new WeakMap();
  let progressQueue = Promise.resolve();

  const writeFile = async (path, text, replace, override, generation) => {
    const opened = versions.get(path);
    const expected = generation ?? (replace ? opened?.generation : undefined) ?? await shownProject();
    const version = replace ? (override !== undefined ? override : (opened?.version ?? null)) : undefined;
    try {
      const saved = await store.putFile(path, text, replace, { generation: expected, version });
      versions.set(path, { version: saved, generation: expected });
      return path;
    } catch (e) {
      // A refused creation is the version the learner is asked to replace (e.g. the calculator).
      if (!replace && e instanceof FileExistsError) versions.set(path, { version: e.version, generation: e.generation });
      throw e;
    }
  };

  const generationOf = async () => {
    const expected = await shownProject();
    if (expected !== await store.projectVersion()) throw new ProjectChangedError();
    return expected;
  };

  const historyVersion = async () => {
    const expected = await generationOf();
    const version = await store.historyVersion();
    if (expected !== await store.projectVersion()) throw new ProjectChangedError();
    return version;
  };

  const progress = async () => {
    const expected = await shownProject();
    const snap = await store.progressSnapshot();
    if (snap.generation !== expected) throw new ProjectChangedError();
    progressBase.set(snap.progress, { base: structuredClone(snap.progress), generation: expected });
    return snap.progress;
  };
  const saveProgress = value => {
    const desired = cleanProgress(value);  // immutable snapshot of the requested edit
    const tracked = progressBase.get(value);
    if (!tracked) return Promise.reject(new Error("Der Fahrplan wurde noch nicht geladen. Nicht gespeichert. Lade die Seite neu."));
    const save = progressQueue.then(async () => {
      await store.putProgress(desired, tracked.base, tracked.generation);
      tracked.base = desired;
    });
    progressQueue = save.catch(() => {});
    return save;
  };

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
    historyVersion,
    fileText: async path => (await store.getFile(path))?.text ?? null,
    history: {
      add: async (entry, generation) => store.addHistory({ ...entry, label: (await appState()).modes.find(m => m.key === entry.key)?.label || "KI" }, generation),
      update: store.updateHistory,
      get: store.getHistory,
    },
  });
  const libraryDoc = async (kind, name) => ({ kind, name, text: await (await getStatic(`${encodeURIComponent(kind)}/${encodeURIComponent(name)}`)).text() });

  return {
    can: { ai: true, exportAdvice: true, aiFiles: false, projectFolder: false, guide: true, write: true, actions: ["check_antrag", "check_doc", "wirtschaftlichkeit"] },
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
      await shownProject();
      const ai = claude.getSettings();
      return { ...structuredClone(await appState()), project_dir: "In diesem Browser", claude: ai && claude.aiEnabled() ? `${ai.model} über ${claude.where(ai)}` : null, tools: {} };
    },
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
    listFiles: async () => { await shownProject(); return store.listFiles(); },
    readFile: async path => {
      const { text } = await needFile(path);
      return { path, size: new Blob([text]).size, suffix: suffixOf(path), text: text.slice(0, PREVIEW_MAX), truncated: text.length > PREVIEW_MAX };
    },
    fileText: async path => (await needFile(path)).text,
    checkState: async path => {
      const expected = await generationOf();
      const snap = await store.fileSnapshot(path);
      if (snap.generation !== expected || !snap.file) throw new ProjectChangedError();
      const hash = await fingerprint(snap.file.text);
      const rules = (await appState()).rules;
      if (expected !== await store.projectVersion()) throw new ProjectChangedError();
      return { hash, rules };
    },
    openText: async path => {
      const expected = await shownProject();
      const snap = await store.fileSnapshot(path);
      if (snap.generation !== expected) throw new ProjectChangedError();
      if (!snap.file) throw new Error(`Datei nicht gefunden: ${path}`);
      versions.set(path, { version: snap.version, generation: snap.generation });
      return snap.file.text;
    },
    addFile: async (file, replace = false, onstatus) => {
      const generation = await generationOf();
      let path = cleanPath(file.name);
      const suffix = suffixOf(path);
      const converted = CONVERT[suffix] && typeof file.text !== "string";
      const destination = converted ? cleanPath(`${path}.md`) : path;
      // replace=true is an explicit import decision. Use the collision that caused the
      // question, or take the current version before conversion, never after it.
      let replaceVersion;
      if (replace) {
        const prior = versions.get(destination);
        if (prior?.generation === generation) replaceVersion = prior.version;
        else {
          const snap = await store.fileSnapshot(destination);
          if (snap.generation !== generation) throw new ProjectChangedError();
          replaceVersion = snap.version;
        }
      }
      const size = "text" in file && typeof file.text === "string" ? new Blob([file.text]).size : file.size;
      if (converted) {
        if (size > CONVERT_MAX) throw new Error(`„${path}“ ist zu groß. Möglich sind höchstens ${CONVERT_MAX / 1e6} MB.`);
        const { text, notes } = CONVERT[suffix] === "pdf"
          ? await pdfToMarkdown(await file.arrayBuffer(), onstatus)
          : await python({ convert: CONVERT[suffix], data: await file.arrayBuffer() }, onstatus);
        path = destination;
        const savedText = withConversionNotes(text, notes);
        if (new Blob([savedText]).size > FILE_MAX) throw new Error(`„${path}“ ist umgewandelt zu groß. Möglich sind höchstens ${FILE_MAX / 1e6} MB. Teile die Datei auf.`);
        await writeFile(path, savedText, replace, replaceVersion, generation);
        return { path, notes: [CONVERTED[suffix], ...notes] };
      }
      if (!SUFFIXES.includes(suffix)) {
        throw new Error(`„${path}“ kann die Web-Version noch nicht lesen. Möglich sind Word-Dateien (.docx), PDF, Markdown- und Textdateien (.md, .txt) und CSV-Tabellen. `
          + "Bei anderen Formaten: Text dort markieren, kopieren und unten einfügen.");
      }
      if (size > FILE_MAX) throw new Error(`„${path}“ ist zu groß. Möglich sind höchstens ${FILE_MAX / 1e6} MB.`);
      const text = typeof file.text === "string" ? file.text : decode(await file.arrayBuffer());
      if (!text.trim()) throw new Error(`„${path}“ ist leer.`);
      if (new Blob([text]).size > FILE_MAX) throw new Error(`„${path}“ ist als UTF-8 zu groß. Möglich sind höchstens ${FILE_MAX / 1e6} MB.`);
      await writeFile(path, text, replace, replaceVersion, generation);
      return { path, notes: [] };
    },
    removeFile: async path => store.removeFile(path, await shownProject()),
    clearProject: async () => { pageGeneration = await store.clearAll(await shownProject()); runs.clearSessions(); },
    library: async () => (await getStatic("library.json")).json(),
    libraryDoc,
    copyTemplate: async (name, target) => {
      const generation = await generationOf();
      let path = cleanPath(target || name);
      if (suffixOf(path) !== suffixOf(name)) path = cleanPath(path + suffixOf(name));
      const { text } = await libraryDoc("templates", name);
      try { await writeFile(path, text, false, undefined, generation); }
      catch (e) {
        if (e instanceof FileExistsError) throw new FileExistsError(`„${path}“ gibt es schon. Wähle einen anderen Namen; nichts wurde überschrieben.`);
        throw e;
      }
      return path;
    },
    runScript: async (action, params, onstatus) => {
      const project = await generationOf(), generation = await historyVersion();
      const ensureProject = async () => {
        if (project !== await store.projectVersion()) throw new Error("Das Projekt wurde inzwischen gewechselt. Die alte Prüfung wird nicht übernommen.");
      };
      const files = params.file ? { [params.file]: (await needFile(params.file)).text } : {};
      await ensureProject();
      const entry = await python({ action, params, files }, onstatus);
      await ensureProject();
      // A full or blocked store must not take the result away from the user. An old generation must not write there.
      const stored = await store.addHistory(entry, generation).catch(e => { console.error("history", e); return null; });
      await ensureProject();
      return { ...entry.result, history_id: stored?.id, ...(entry.result.proof ? { checked_text: files[params.file] } : {}) };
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
      const params = { file: "entwurf.md", kammer: profile.kammer || "" };
      // Only the application check knows professions; "" leaves the standard of profile.json.
      if (action === "check_antrag") params.beruf = profile.beruf || "";
      return (await python({ action, params, files: { "entwurf.md": text } })).result;
    },
    saveFile: async (path, text, replace = true, version) => {
      const clean = cleanPath(path);
      if (!SUFFIXES.includes(suffixOf(clean))) throw new Error(`„${clean}“: dieses Format kann die Web-Version nicht speichern.`);
      if (new Blob([text]).size > FILE_MAX) throw new Error(`„${clean}“ ist zu groß. Möglich sind höchstens ${FILE_MAX / 1e6} MB.`);
      return writeFile(clean, text, replace, version);
    },
    saveAkteAnswer: (id, answer, block) => store.saveAnswer(AKTE, id, runs.receipt(id, answer), current => {
      const text = appendBlock(current, block, new Date().toISOString().slice(0, 10));
      if (new Blob([text]).size > FILE_MAX) throw new Error(`„${AKTE}“ ist zu groß. Möglich sind höchstens ${FILE_MAX / 1e6} MB.`);
      return text;
    }, runs.answerVersion(answer)),
    history: store.historySummaries,
    historyEntry: async id => {
      const generation = await historyVersion();
      const entry = await store.getHistory(id);
      const now = await Promise.all(Object.keys(entry?.fassung || {}).map(async path => {
        const { file } = await store.fileSnapshot(path);
        return [path, file ? await fingerprint(file.text) : null];
      }));
      if (!entry || generation !== await historyVersion()) throw new Error("Eintrag nicht gefunden oder der Verlauf wurde geändert.");
      runs.bindHistory(entry, generation);
      const dokument = documentState(entry, Object.fromEntries(now));
      return { ...entry, canResume: runs.canResume(entry), ...(dokument ? { dokument } : {}) };
    },
    clearHistory: async () => { await store.clearHistory(await shownProject()); runs.clearSessions(); },
    guide: async () => (await getStatic("guide.json")).json(),
    antragFields: async () => (await getStatic("antrag.json")).json(),
    progress,
    saveProgress,
    exportProject: async () => {
      const all = await store.readAll();
      const backup = packProject({ ...all, progress: cleanProgress(all.progress) });
      if (new Blob([backup]).size > PROJECT_MAX) {
        throw new Error(`Die Sicherung überschreitet ${PROJECT_MAX / 1e6} MB und wäre nicht wiederherstellbar. Nichts wurde geändert. Sichere große Dateien einzeln, bevor Du sie aus dem Projekt entfernst.`);
      }
      return backup;
    },
    importProject: async (file, replace = false, acceptSkipped = false) => {
      const generation = await generationOf();
      if (file.size > PROJECT_MAX) throw new Error("Die Projektdatei ist zu groß. Nichts wurde geändert.");
      const project = unpackProject(decode(await file.arrayBuffer()), raw => {
        const path = cleanPath(raw);
        if (!SUFFIXES.includes(suffixOf(path))) throw new Error(`Die Projektdatei enthält „${path}“. Dieses Format ist nicht erlaubt. Nichts wurde geändert.`);
        return path;
      });
      if (project.skipped && !acceptSkipped) throw new SkippedEntriesError(project.skipped);
      pageGeneration = await store.replaceAll(project, generation, replace);
      runs.clearSessions();
    },
  };
}
