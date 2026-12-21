import { chromium } from "playwright";
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";

const origin = "https://fisi.alex-schneider.dev";
const file = "projektantrag.md";
const text = readFileSync(new URL("../../probelauf-8021x/" + file, import.meta.url), "utf8");
const browser = await chromium.launch();
try {
  const page = await browser.newPage();
  const external = [];
  let wasm;
  page.on("request", r => {
    if (/^https?:/.test(r.url()) && new URL(r.url()).origin !== origin) external.push(r.url());
  });
  page.on("response", r => {
    if (r.url().endsWith(".wasm")) wasm = r.headers()["content-type"];
  });
  await page.goto(origin);
  const answer = await page.evaluate(request => new Promise((resolve, reject) => {
    const worker = new Worker("/backend/worker.js", { type: "module" });
    worker.onerror = e => reject(Error(e.message));
    worker.onmessage = ({ data }) => {
      if (!data.running) resolve(data.answer ?? data);
    };
    worker.postMessage({ id: 1, request });
    setTimeout(() => reject(Error("Zeitüberschreitung")), 180000);
  }), { action: "check_antrag", params: { file }, files: { [file]: text } });
  assert.deepEqual(external, []);
  assert.match(wasm, /^application\/wasm\b/);
  assert.ok(answer.entry?.result?.report, JSON.stringify(answer).slice(0, 300));
  console.log("Projektantrag geprüft, WASM-Typ korrekt, alle HTTP-Anfragen an", origin);
} finally {
  await browser.close();
}
