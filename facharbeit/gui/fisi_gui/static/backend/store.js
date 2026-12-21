import { capped, summary } from "../history.js";
// Project files, run history and progress of the web version, kept in IndexedDB of this browser.

const DB_NAME = "fisi";
const HISTORY_LIMIT = 200;          // entries kept, as in the local version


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
    work(tx);
    await end;
  } catch (e) {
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

/** @returns {Promise<boolean>} false if the file exists and must not be replaced */
export async function putFile(path, text, replace) {
  try {
    await write(["files"], tx => { tx.objectStore("files")[replace ? "put" : "add"]({ path, text }); });
    return true;
  } catch (e) {
    if (!replace && e && e.name === "ConstraintError") return false;
    throw e;
  }
}

/** Commit the edit and its receipt together. A second tab must see the first tab's transfer. */
export async function saveAnswer(path, id, answer, edit) {
  let failure;
  await write(["files", "history"], tx => {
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
        files.put({ path, text });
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

export const removeFile = path => write(["files"], tx => { tx.objectStore("files").delete(path); });

const ALL = ["files", "history", "progress"];
export const clearAll = () => write(ALL, tx => { for (const name of ALL) tx.objectStore(name).clear(); });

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
export const putProgress = progress => write(["progress"], tx => writeProgress(tx, progress));

export async function readAll() {
  const tx = (await open()).transaction(ALL);
  const [files, history, progress] = await Promise.all([done(tx.objectStore("files").getAll()),
    done(tx.objectStore("history").getAll()), readProgress(tx)]);
  return { files, history, progress };
}

/** Replaces the whole project in one step: either everything is there or nothing has changed. */
export const replaceAll = ({ files, history, progress }) => {
  const entries = history.slice(-HISTORY_LIMIT).map(capped);
  return write(ALL, tx => {
    for (const name of ALL) tx.objectStore(name).clear();
    for (const file of files) tx.objectStore("files").add(file);
    for (const entry of entries) tx.objectStore("history").add(entry);
    writeProgress(tx, progress);
  });
};

const two = n => String(n).padStart(2, "0");
function localTime(d = new Date()) {
  return `${d.getFullYear()}-${two(d.getMonth() + 1)}-${two(d.getDate())}T${two(d.getHours())}:${two(d.getMinutes())}:${two(d.getSeconds())}`;
}

/** Adds id and time, stores the entry and drops the oldest ones beyond the limit. */
export async function addHistory(entry) {
  const full = capped({ id: crypto.randomUUID(), zeit: localTime(), ...entry });
  await write(["history"], tx => {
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
export async function updateHistory(id, patch) {
  let saved;
  await write(["history"], tx => {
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

export const clearHistory = () => write(["history"], tx => { tx.objectStore("history").clear(); });
