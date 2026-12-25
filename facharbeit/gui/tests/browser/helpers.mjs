// Shared helpers: read and seed the browser storage the web version keeps in IndexedDB (database "fisi"),
// and start the local server.
import { spawn } from "node:child_process";
import path from "node:path";
import { expect } from "@playwright/test";

/** Opens the app and waits until it has created its database. */
export async function openApp(page) {
  await page.goto("/");
  await expect.poll(() => page.evaluate(async () => {
    const store = await import("/backend/store.js");
    return Array.isArray(await store.listFiles());
  })).toBe(true);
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

const SERVER = path.resolve(import.meta.dirname, "../../fisi-gui.py");

/** Starts the local server for a project folder; resolves with the URL it prints (token included). */
export function startServer(project, env = {}) {
  const proc = spawn("python3", ["-u", SERVER, "--project", project, "--port", "0", "--no-browser"], { stdio: ["ignore", "pipe", "pipe"], env: { ...process.env, ...env } });
  const url = new Promise((resolve, reject) => {
    let out = "";
    proc.stdout.on("data", chunk => {
      out += chunk;
      const m = out.match(/https?:\/\/127\.0\.0\.1:\d+\/#t=\S+/);
      if (m) resolve(m[0]);
    });
    proc.on("exit", code => reject(new Error(`server exited early (${code}): ${out}`)));
    setTimeout(() => reject(new Error(`server did not print its URL: ${out}`)), 30_000);
  });
  return { proc, url };
}
