import { capped, summary, HISTORY_LIMIT } from "../history.js";
import { FileChangedError, FileExistsError, ProjectChangedError } from "./backend.js";
import { cleanProgress } from "../guide/progress.js";
// Project files, run history and progress of the web version, kept in IndexedDB of this browser.

const DB_NAME = "fisi";


const done = request => new Promise((resolve, reject) => {
  request.onsuccess = () => resolve(request.result);
  request.onerror = () => reject(request.error);
});
const finished = tx => new Promise((resolve, reject) => {
  tx.oncomplete = () => resolve();
  tx.onabort = () => reject(tx.error);   // not onerror: tx.error is still null there
});

let opening;
function open() {
  opening ??= new Promise((resolve, reject) => {
    const request = indexedDB.open(DB_NAME, 2);
    request.onupgradeneeded = ev => {
      if (ev.oldVersion < 1) {
        request.result.createObjectStore("files", { keyPath: "path" });
        request.result.createObjectStore("history", { autoIncrement: true }).createIndex("id", "id", { unique: true });
      }
      request.result.createObjectStore("progress");       // version 2: one record under the key "guide"
    };
    request.onsuccess = () => {
      request.result.onversionchange = () => request.result.close();
      resolve(request.result);
    };
    request.onerror = () => reject(request.error);
  }).catch(() => {
    opening = undefined;
    throw new Error("Der Browser lässt hier kein Speichern zu. Im privaten Fenster geht das oft nicht: Öffne die Seite in einem normalen Fenster.");
  });
  return opening;
}

async function write(names, work) {
  const tx = (await open()).transaction(names, "readwrite");
  const end = finished(tx);
  try {
    const result = await work(tx);
    await end;
    return result;
  } catch (e) {
    try { tx.abort(); } catch { /* already finished */ }
    await end.catch(() => {});
    if (e && e.name === "QuotaExceededError") throw new Error("Der Speicher des Browsers ist voll. Lösche nicht mehr benötigte Dateien.");
    throw e;
  }
}

export async function listFiles() {
  return done((await open()).transaction("files").objectStore("files").getAllKeys());
}

/** @returns {Promise<{path: string, text: string}|undefined>} */
export async function getFile(path) {
  return done((await open()).transaction("files").objectStore("files").get(path));
}

// A generation is an identity of the project, not of its individual contents. It survives
// reloads and is changed in the same transaction as clearing or replacing the project.
const generationOf = async tx => (await done(tx.objectStore("progress").get("generation"))) || "initial";
export const projectVersion = async () => generationOf((await open()).transaction("progress"));
async function historyGenerationOf(tx) {
  const [project, history] = await Promise.all([generationOf(tx), done(tx.objectStore("progress").get("historyGeneration"))]);
  return `${project}:${history || "initial"}`;
}
export const historyVersion = async () => historyGenerationOf((await open()).transaction("progress"));
async function requireHistory(tx, expected) {
  if (expected !== undefined && expected !== await historyGenerationOf(tx)) throw new ProjectChangedError();
}
async function requireProject(tx, expected) {
  const generation = await generationOf(tx);
  if (expected !== undefined && expected !== generation) throw new ProjectChangedError();
  return generation;
}
const fileVersion = file => file ? file.version ?? ("legacy:" + file.text) : null;

/** Text, current file version and project identity from the same snapshot. */
export async function fileSnapshot(path) {
  const tx = (await open()).transaction(["files", "progress"]);
  const [file, generation] = await Promise.all([done(tx.objectStore("files").get(path)), generationOf(tx)]);
  return { file, version: fileVersion(file), generation };
}

/** A check-and-write in one IndexedDB transaction: a second tab cannot overwrite a stale edit. */
export async function putFile(path, text, replace, { generation, version } = {}) {
  return write(["files", "progress"], async tx => {
    const currentProject = await requireProject(tx, generation);
    const files = tx.objectStore("files");
    const current = fileVersion(await done(files.get(path)));
    if (!replace && current !== null) {
      const error = new FileExistsError(`„${path}“ gibt es schon.`);
      error.version = current;
      error.generation = currentProject;
      throw error;
    }
    if (version !== undefined && current !== version) {
      throw new FileChangedError(`„${path}“ wurde inzwischen außerhalb dieser Ansicht geändert.`, current);
    }
    const saved = crypto.randomUUID();
    files.put({ path, text, version: saved });
    return saved;
  });
}

/** Commit the edit and its receipt together. A second tab must see the first tab's transfer. */
export async function saveAnswer(path, id, answer, edit, generation) {
  let failure;
  await write(["files", "history", "progress"], async tx => {
    await requireHistory(tx, generation);
    const files = tx.objectStore("files");
    const apply = cursor => {
      const entry = cursor?.value;
      const last = entry?.events?.at(-1);
      if (id && (entry?.exit_code !== 0 || last?.kind !== "text" || last.block !== answer.block || last.text !== answer.text)) {
        failure = new Error("Der Verlauf hat sich geändert. Öffne den Eintrag erneut.");
        return;
      }
      if (last?.akteSaved) {
        failure = new Error("Diese Antwort wurde bereits in die Projektakte übernommen.");
        return;
      }
      const file = files.get(path);
      file.onsuccess = () => {
        let text;
        try { text = edit(file.result?.text || ""); }
        catch (e) { failure = e; return; }
        files.put({ path, text, version: crypto.randomUUID() });
        if (cursor) {
          last.akteSaved = true;
          cursor.update(capped(entry));
        }
      };
    };
    if (!id) { apply(null); return; } // A live answer may not have fit into history.
    const request = tx.objectStore("history").index("id").openCursor(id);
    request.onsuccess = () => apply(request.result);
  });
  if (failure) throw failure;
}

export const removeFile = (path, generation) => write(["files", "progress"], async tx => {
  await requireProject(tx, generation);
  tx.objectStore("files").delete(path);
});

const ALL = ["files", "history", "progress"];
export const clearAll = generation => write(ALL, async tx => {
  await requireProject(tx, generation);
  for (const name of ALL) tx.objectStore(name).clear();
  const next = crypto.randomUUID();
  tx.objectStore("progress").put(next, "generation");
  return next;
});

async function readProgress(tx) {
  const store = tx.objectStore("progress");
  const [guide, ki] = await Promise.all([done(store.get("guide")), done(store.get("befunde.json"))]);
  return { ...guide, ki };
}
function writeProgress(tx, { ki = [], ...guide }) {
  const store = tx.objectStore("progress");
  store.put(guide, "guide");
  store.put(ki, "befunde.json");
}
export const getProgress = async () => readProgress((await open()).transaction("progress"));
export async function progressSnapshot() {
  const tx = (await open()).transaction("progress");
  const [progress, generation] = await Promise.all([readProgress(tx), generationOf(tx)]);
  return { progress: cleanProgress(progress), generation };
}

const object = value => value !== null && typeof value === "object" && !Array.isArray(value);
const equal = (a, b) => JSON.stringify(a) === JSON.stringify(b);

/** Three-way merge: keep the other tab's untouched values, apply this tab's changed flags.
 * Competing edits of the same value (including lists) must never be silently discarded. */
export function mergeProgress(base, ours, theirs) {
  if (equal(base, ours)) return theirs;
  if (equal(base, theirs) || equal(ours, theirs)) return ours;
  if (object(base) && object(ours) && object(theirs)) {
    const keys = new Set([...Object.keys(base), ...Object.keys(ours), ...Object.keys(theirs)]);
    const own = (o, k) => Object.hasOwn(o, k) ? o[k] : undefined;
    return Object.fromEntries([...keys].flatMap(k => {
      const v = mergeProgress(own(base, k), own(ours, k), own(theirs, k));
      return v === undefined ? [] : [[k, v]];
    }));
  }
  throw new Error("Der Fahrplan wurde gleichzeitig in einem anderen Fenster geändert. Deine Änderung wurde nicht gespeichert. Lade die Seite neu und wiederhole sie.");
}
export const putProgress = (progress, base, generation) => write(["progress"], async tx => {
  await requireProject(tx, generation);
  const current = cleanProgress(await readProgress(tx));
  const merged = base === undefined ? progress : mergeProgress(base, progress, current);
  writeProgress(tx, merged);
  return merged;
});

export async function readAll() {
  const tx = (await open()).transaction(ALL);
  const [files, history, progress] = await Promise.all([done(tx.objectStore("files").getAll()),
    done(tx.objectStore("history").getAll()), readProgress(tx)]);
  return { files: files.map(({ path, text }) => ({ path, text })), history, progress };
}

/** Replaces the whole project in one step: either everything is there or nothing has changed. */
export const replaceAll = ({ files, history, progress }, generation, replace = true) => {
  const entries = history.slice(-HISTORY_LIMIT).map(capped);
  return write(ALL, async tx => {
    await requireProject(tx, generation);
    if (!replace) {
      const [files, history, progress] = await Promise.all([
        done(tx.objectStore("files").count()), done(tx.objectStore("history").count()), readProgress(tx),
      ]);
      if (files || history || progress.gestartet) throw new FileExistsError("Hier liegt schon ein Projekt. Der Import würde es ganz ersetzen.");
    }
    for (const name of ALL) tx.objectStore(name).clear();
    for (const file of files) tx.objectStore("files").add({ ...file, version: crypto.randomUUID() });
    for (const entry of entries) tx.objectStore("history").add(entry);
    writeProgress(tx, progress);
    const next = crypto.randomUUID();
    tx.objectStore("progress").put(next, "generation");
    return next;
  });
};

const two = n => String(n).padStart(2, "0");
function localTime(d = new Date()) {
  return `${d.getFullYear()}-${two(d.getMonth() + 1)}-${two(d.getDate())}T${two(d.getHours())}:${two(d.getMinutes())}:${two(d.getSeconds())}`;
}

/** Adds id and time, stores the entry and drops the oldest ones beyond the limit. */
export async function addHistory(entry, generation) {
  const full = capped({ id: crypto.randomUUID(), zeit: localTime(), ...entry });
  await write(["history", "progress"], async tx => {
    await requireHistory(tx, generation);
    const store = tx.objectStore("history");
    store.add(full);
    store.getAllKeys().onsuccess = ev => {
      for (const key of ev.target.result.slice(0, -HISTORY_LIMIT)) store.delete(key);
    };
  });
  return full;
}

export async function historySummaries() {
  const all = await done((await open()).transaction("history").objectStore("history").getAll());
  return all.reverse().map(summary);
}

export async function getHistory(id) {
  return done((await open()).transaction("history").objectStore("history").index("id").get(id));
}

/** Changes fields of one stored entry, for example a Claude conversation that went on. */
export async function updateHistory(id, patch, generation) {
  let saved;
  await write(["history", "progress"], async tx => {
    await requireHistory(tx, generation);
    const req = tx.objectStore("history").index("id").openCursor(id);
    req.onsuccess = () => {
      const cursor = req.result;
      if (!cursor) return;
      saved = capped({ ...cursor.value, ...patch });
      cursor.update(saved);
    };
  });
  return saved;
}

export const clearHistory = generation => write(["history", "progress"], async tx => {
  await requireProject(tx, generation);
  tx.objectStore("history").clear();
  tx.objectStore("progress").put(crypto.randomUUID(), "historyGeneration");
});
