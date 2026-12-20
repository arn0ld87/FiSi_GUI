// Shared helpers: read and seed the browser storage the web version keeps in IndexedDB (database "fisi").
import { expect } from "@playwright/test";

/** Opens the app and waits until it has created its database. */
export async function openApp(page) {
  await page.goto("/");
  await expect.poll(() => page.evaluate(async () => (await indexedDB.databases()).some(d => d.name === "fisi"))).toBe(true);
}

/** What is stored now: files by path, history entries in order, progress record. */
export function stored(page) {
  return page.evaluate(() => new Promise((resolve, reject) => {
    const req = indexedDB.open("fisi");
    req.onerror = () => reject(req.error);
    req.onsuccess = () => {
      const db = req.result;
      const tx = db.transaction(["files", "history", "progress"]);
      const all = name => new Promise(res => { const r = tx.objectStore(name).getAll(); r.onsuccess = () => res(r.result); });
      const guide = new Promise(res => { const r = tx.objectStore("progress").get("guide"); r.onsuccess = () => res(r.result); });
      Promise.all([all("files"), all("history"), guide]).then(([files, history, progress]) => {
        db.close();
        resolve({ files: Object.fromEntries(files.map(f => [f.path, f.text])), history, progress });
      });
    };
  }));
}

/** Puts files, history entries and progress straight into the database, then reloads the app. */
export async function seed(page, { files = {}, history = [], progress } = {}) {
  await page.evaluate(({ files, history, progress }) => new Promise((resolve, reject) => {
    const req = indexedDB.open("fisi");
    req.onerror = () => reject(req.error);
    req.onsuccess = () => {
      const db = req.result;
      const tx = db.transaction(["files", "history", "progress"], "readwrite");
      for (const [path, text] of Object.entries(files)) tx.objectStore("files").put({ path, text });
      for (const entry of history) tx.objectStore("history").add(entry);
      if (progress) tx.objectStore("progress").put(progress, "guide");
      tx.oncomplete = () => { db.close(); resolve(); };
      tx.onerror = () => reject(tx.error);
    };
  }), { files, history, progress });
  await page.reload();
}
