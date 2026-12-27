import { test, expect } from "@playwright/test";
import { akte } from "./helpers.mjs";

// Browser-level regression tests using the real IndexedDB backend and fake worker/fetch.
// No provider receives test data and no paid request is made.
test("a delayed check never writes history into a replaced project", async ({ page }) => {
  await page.goto("/");
  const result = await page.evaluate(async () => {
    const { createBackend } = await import("/backend/browser.js");
    const a = createBackend(), b = createBackend();
    await a.saveFile("old.md", "old project", false);
    await b.listFiles();
    let posted, finish;
    const ready = new Promise(resolve => { posted = resolve; });
    const nativeWorker = window.Worker;
    window.Worker = class {
      terminate() {}
      postMessage({ id }) {
        finish = () => this.onmessage({ data: { id, answer: { entry: { art: "script", key: "check_doc", datei: "old.md", result: { exit_code: 0 } } } } });
        posted();
      }
    };
    try {
      const running = a.runScript("check_doc", { file: "old.md" }).catch(e => e.message);
      await ready;
      await b.clearProject();
      await b.saveFile("new.md", "new project", false);
      finish();
      const outcome = await running;
      return { outcome, history: await b.history(), files: await b.listFiles() };
    } finally { window.Worker = nativeWorker; }
  });
  expect(result.outcome).toContain("Projekt");
  expect(result.history).toEqual([]);
  expect(result.files).toEqual(["new.md"]);
});

test("clearing a project's history invalidates a delayed AI job and its conversation", async ({ page }) => {
  await page.goto("/");
  const result = await page.evaluate(async projektakte => {
    const { createBackend } = await import("/backend/browser.js");
    const a = createBackend(), b = createBackend();
    await a.saveFile("projektakte.md", projektakte, false);   // without a chamber no run starts
    await a.saveFile("old.md", "old project", false);
    await b.listFiles();
    a.saveAiSettings({ endpoint: "https://synthetic.invalid/v1", key: "test-key", model: "fake", format: "openai" });
    const nativeFetch = window.fetch;
    let finish, posted, signal;
    const ready = new Promise(resolve => { posted = resolve; });
    window.fetch = async (url, init) => {
      if (!String(url).startsWith("https://synthetic.invalid/")) return nativeFetch(url, init);
      signal = init.signal;
      return new Promise(resolve => { finish = resolve; posted(); });
    };
    try {
      const id = await a.startRun({ mode: "plan", file: "old.md", prompt: "fake", request: "test" });
      await ready;
      await b.clearHistory();
      const snap = await a.runStatus(id, 0);
      finish(new Response('data: {"choices":[{"delta":{"content":"old answer"},"finish_reason":"stop"}]}\n\ndata: [DONE]\n\n'));
      await new Promise(resolve => setTimeout(resolve, 10));
      return { snap, history: await b.history(), aborted: signal.aborted };
    } finally { window.fetch = nativeFetch; }
  }, akte());
  expect(result.snap).toMatchObject({ done: true, invalidated: true, exit_code: 1, session_id: null, history_id: null, events: [] });
  expect(result.history).toEqual([]);
  expect(result.aborted).toBe(true);
});
