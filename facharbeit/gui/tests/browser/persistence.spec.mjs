import { test, expect } from "@playwright/test";
import { openApp } from "./helpers.mjs";

async function backend(page) {
  await openApp(page);
  await page.evaluate(async () => { window.persistenceBackend = (await import("/backend/browser.js")).createBackend(); });
}
const save = (page, path, text, replace = true) => page.evaluate(async ({ path, text, replace }) => {
  try { return await window.persistenceBackend.saveFile(path, text, replace); }
  catch (e) { window.persistenceError = e; return e.constructor.name; }
}, { path, text, replace });

test("separate browser tabs never silently overwrite an open file or independent progress", async ({ page, context }) => {
  const b = await context.newPage();
  try {
    await backend(page); await backend(b);
    expect(await save(page, "probe.md", "Original", false)).toBe("probe.md");
    for (const tab of [page, b]) await tab.evaluate(() => window.persistenceBackend.openText("probe.md"));
    expect(await save(page, "probe.md", "Original A")).toBe("probe.md");
    expect(await save(b, "probe.md", "Original B")).toBe("FileChangedError");
    expect(await b.evaluate(() => window.persistenceBackend.fileText("probe.md"))).toBe("Original A");
    // Confirming one version may replace it, not some subsequent edit.
    expect(await save(page, "probe.md", "Original A2")).toBe("probe.md");
    expect(await b.evaluate(async () => {
      try { await window.persistenceBackend.saveFile("probe.md", "B", true, window.persistenceError.version); return "saved"; }
      catch (e) { window.persistenceError = e; return e.constructor.name; }
    })).toBe("FileChangedError");
    await b.evaluate(() => window.persistenceBackend.saveFile("probe.md", "B", true, window.persistenceError.version));
    expect(await b.evaluate(() => window.persistenceBackend.fileText("probe.md"))).toBe("B");
    for (const tab of [page, b]) await tab.evaluate(async () => { window.pendingProgress = await window.persistenceBackend.progress(); });
    await page.evaluate(async () => { window.pendingProgress.erledigt.a = true; await window.persistenceBackend.saveProgress(window.pendingProgress); });
    await b.evaluate(async () => { window.pendingProgress.erledigt.b = true; await window.persistenceBackend.saveProgress(window.pendingProgress); });
    expect(await page.evaluate(async () => (await window.persistenceBackend.progress()).erledigt)).toEqual({ a: true, b: true });
    await page.evaluate(async () => { delete window.pendingProgress.erledigt.a; await window.persistenceBackend.saveProgress(window.pendingProgress); });
    expect(await b.evaluate(async () => (await window.persistenceBackend.progress()).erledigt)).toEqual({ b: true });

    const backup = await page.evaluate(() => window.persistenceBackend.exportProject());
    expect(JSON.parse(backup).dateien).toEqual([{ path: "probe.md", text: "B" }]);
    await page.evaluate(() => window.persistenceBackend.clearProject());
    expect(await save(b, "probe.md", "stale")).toBe("ProjectChangedError");
    expect(await b.evaluate(async () => {
      try { await window.persistenceBackend.saveProgress(window.pendingProgress); return "saved"; }
      catch (e) { return e.constructor.name; }
    })).toBe("ProjectChangedError");
    await page.evaluate(data => window.persistenceBackend.importProject(new File([data], "backup.json")), backup);
    expect(await save(b, "probe.md", "stale after import")).toBe("ProjectChangedError");
    expect(await page.evaluate(() => window.persistenceBackend.fileText("probe.md"))).toBe("B");
  } finally { await b.close(); }
});

test("backups beyond the previous 50 MB limit can be restored without file-version metadata", async ({ page }) => {
  await backend(page);
  const bytes = await page.evaluate(async () => {
    const be = window.persistenceBackend;
    for (let n = 0; n < 11; n++) await be.saveFile(`probe-${n}.md`, "x".repeat(4_800_000), false);
    const backup = new File([await be.exportProject()], "backup.json");
    await be.clearProject();
    await be.importProject(backup);
    if ((await be.listFiles()).length !== 11 || (await be.fileText("probe-10.md")).length !== 4_800_000) throw Error("incomplete restore");
    return backup.size;
  });
  expect(bytes).toBeGreaterThan(50_000_000);
  expect(bytes).toBeLessThan(100_000_000);
  expect(await page.evaluate(async () => {
    try {
      await window.persistenceBackend.importProject({ size: 100_000_001, arrayBuffer() { throw Error("must not read"); } }, true);
    } catch (e) { return e.message; }
  })).toContain("zu groß");
});

test("clearing history invalidates pending writes without invalidating the open editor", async ({ page }) => {
  await backend(page);
  expect(await save(page, "probe.md", "A", false)).toBe("probe.md");
  await page.evaluate(async () => {
    const be = window.persistenceBackend;
    const store = await import("/backend/store.js");
    const previous = await store.historyVersion();
    await be.openText("probe.md");
    await be.clearHistory();
    try { await store.addHistory({ art: "script", key: "check_doc", result: {} }, previous); throw Error("stale write accepted"); }
    catch (e) { if (e.constructor.name !== "ProjectChangedError") throw e; }
    await be.saveFile("probe.md", "B");
  });
  expect(await page.evaluate(() => window.persistenceBackend.fileText("probe.md"))).toBe("B");
  expect(await page.evaluate(() => window.persistenceBackend.history())).toEqual([]);
});
