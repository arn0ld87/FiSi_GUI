import { execFileSync } from "node:child_process";
import { test, expect } from "@playwright/test";
import { openApp, stored } from "./helpers.mjs";

test("local history survives web import and shows truncation after reload (#129)", async ({ page }) => {
  const local = JSON.parse(execFileSync("python3", ["-c", `
from pathlib import Path
from tempfile import TemporaryDirectory
from fisi_gui.runner import History
with TemporaryDirectory() as folder:
    history = History(Path(folder))
    history.add({"art": "claude", "key": "plan", "label": "Plan", "session_id": "local",
                 "events": [{"kind": "user", "text": "ä" * 220000},
                            {"kind": "tool", "text": "Lesen"}, {"kind": "text", "text": "Letzte Antwort"},
                            {"kind": "result", "text": "Letzte Antwort", "cost_usd": 1.0}]})
    print(history.path.read_text(encoding="utf-8"))
`], { encoding: "utf8" }));
  await openApp(page);
  await page.evaluate(async entry => {
    const { packProject, unpackProject } = await import("/guide/progress.js");
    const { replaceAll } = await import("/backend/store.js");
    const raw = packProject({ files: [], progress: { gestartet: true }, history: [entry] });
    await replaceAll(unpackProject(raw, p => p));
  }, local);
  await page.reload();
  expect((await stored(page)).history).toEqual([local]);
  await page.getByRole("button", { name: /^Verlauf/ }).click();
  await expect(page.getByText(/^Gespräch gekürzt/)).toBeVisible();
  await expect(page.getByText("Letzte Antwort")).toBeVisible();
  await expect(page.getByText(/^Der vollständige Gesprächskontext fehlt/)).toBeVisible();
  await expect(page.locator(".composer")).toBeHidden();
});

test("an old conversation says that the document has changed and leads to a new one (#237)", async ({ page }) => {
  await openApp(page);
  await page.evaluate(async () => {
    const { fingerprint } = await import("/history.js");
    const { replaceAll } = await import("/backend/store.js");
    const talk = (id, fassung) => ({ id, zeit: "2026-12-27T10:00:00", art: "claude", key: "fachgespraech", label: `Gespräch ${id}`, datei: "doku.md",
      exit_code: 0, kurz: "Antwort liegt vor", session_id: null, events: [{ kind: "text", text: "Nach 7,42 Monaten." }], ...(fassung ? { fassung } : {}) });
    await replaceAll({ files: [{ path: "doku.md", text: "# Doku\n\nNach 9,34 Monaten.\n" }], progress: { gestartet: true }, history: [
      talk("alt"), talk("gleich", { "doku.md": await fingerprint("# Doku\n\nNach 9,34 Monaten.\n") }),
      talk("anders", { "doku.md": await fingerprint("# Doku\n\nNach 7,42 Monaten.\n") })] });
  });
  await page.reload();
  await page.getByRole("button", { name: /^Verlauf/ }).click();
  await page.getByRole("tab", { name: /Gespräch alt/ }).click();
  await expect(page.getByText("Fassung nicht festgehalten")).toBeVisible();
  await page.getByRole("tab", { name: /Gespräch gleich/ }).click();
  await expect(page.getByText("Seit dem Start dieses Gesprächs unverändert: doku.md.")).toBeVisible();
  await page.getByRole("tab", { name: /Gespräch anders/ }).click();
  await expect(page.getByText("Dieses Gespräch gehört zu einer älteren Fassung.")).toBeVisible();
  await expect(page.getByText("Nach 7,42 Monaten.")).toBeVisible();
  if (process.env.SHOT) await page.screenshot({ path: process.env.SHOT });
  await page.getByRole("button", { name: "Neues Gespräch mit der aktuellen Fassung" }).click();
  await expect(page.getByRole("heading", { name: "Fachgespräch üben" })).toBeVisible();
  await expect(page.locator("#file")).toHaveValue("doku.md");
});

// Keep the real browser backend, but control the order of its responses.
async function controlledBackend(page) {
  await page.route("**/backend/browser.js", route => route.fulfill({
    contentType: "text/javascript",
    body: `
      import { createBackend as original } from "./browser.js?original";
      export function createBackend() {
        return window.testBackend = original();
      }`,
  }));
  await openApp(page);
  await expect(page.getByRole("button", { name: /^Verlauf/ })).toBeVisible();
}

for (const reject of [false, true]) {
  test(`late history ${reject ? "error" : "result"} cannot replace a newer selection`, async ({ page }) => {
    await controlledBackend(page);
    await page.evaluate(reject => {
      const entries = ["Alpha", "Beta"].map(id => ({ id, label: id, art: "claude", key: "plan", events: [] }));
      window.testBackend.history = async () => entries;
      window.testBackend.historyEntry = id => id === "Beta" ? Promise.resolve(entries[1]) :
        new Promise((resolve, fail) => {
          window.finishRead = () => reject ? fail(new Error("Veraltet")) : resolve(entries[0]);
        });
    }, reject);
    await page.getByRole("button", { name: /^Verlauf/ }).click();
    await page.getByRole("tab", { name: /Beta/ }).click();
    const title = page.locator("#main .detail h2");
    await expect(title).toHaveText("Beta");
    await page.evaluate(() => window.finishRead());
    expect(await title.textContent()).toBe("Beta");
    await page.getByRole("tab", { name: /Alpha/ }).click();
    await page.getByRole("button", { name: /^Deine Dateien/ }).click();
    await expect(title).toHaveText("Deine Dateien");
    await page.evaluate(() => window.finishRead());
    expect(await title.textContent()).toBe("Deine Dateien");
  });
}

test("failed history read is distinct from an empty project, including after clearing", async ({ page }) => {
  await controlledBackend(page);
  await page.evaluate(() => {
    window.testBackend.history = async () => { throw new Error("Lesefehler"); };
  });
  await page.getByRole("button", { name: /^Verlauf/ }).click();
  await expect(page.locator("#main [role=alert]")).toContainText("Lesefehler");
  await page.getByRole("button", { name: /^Deine Dateien/ }).click();
  await page.getByRole("button", { name: "Alles löschen …" }).click();
  await page.getByRole("button", { name: "Alles löschen", exact: true }).click();
  await expect(page.locator("#main [role=alert]")).toContainText("Alles gelöscht. Laden fehlgeschlagen: Verlauf");
});

test("replacing the project discards a pending preview of the same path", async ({ page }) => {
  await controlledBackend(page);
  const backup = await page.evaluate(async () => {
    const backend = window.testBackend;
    await backend.saveFile("text.md", "Neuer Inhalt");
    const backup = await backend.exportProject();
    await backend.saveFile("text.md", "Alter Inhalt");
    return backup;
  });
  await page.reload();
  await page.getByRole("button", { name: /^Deine Dateien/ }).click();
  await page.evaluate(() => {
    const backend = window.testBackend;
    const read = backend.readFile;
    backend.readFile = async path => {
      backend.readFile = read;
      const old = await read(path);
      return new Promise(resolve => { window.finishRead = () => resolve(old); });
    };
  });
  await page.locator(".file-name").click();
  await page.waitForFunction(() => Boolean(window.finishRead));
  await page.locator("#project-input").setInputFiles({ name: "projekt.json", mimeType: "application/json", buffer: Buffer.from(backup) });
  await page.getByRole("button", { name: "Vorhandenes Projekt ersetzen" }).click();
  await expect(page.getByText("Projekt geladen")).toBeVisible();
  await page.locator(".file-name").click();
  await expect(page.locator("#insp-body")).toContainText("Neuer Inhalt");
  await page.evaluate(() => window.finishRead());
  expect(await page.locator("#insp-body").textContent()).toContain("Neuer Inhalt");
});

test("a project cleared in the background refreshes the newly opened history", async ({ page }) => {
  await controlledBackend(page);
  await page.evaluate(() => {
    const backend = window.testBackend;
    const history = backend.history;
    const clear = backend.clearProject;
    backend.history = async () => [{ id: "old", label: "Altes Projekt", art: "claude", key: "plan" }];
    backend.historyEntry = () => new Promise(resolve => {
      window.finishRead = () => resolve({ label: "Veraltet", art: "claude", key: "plan", events: [] });
    });
    backend.clearProject = async () => {
      await new Promise(resolve => { window.finishClear = resolve; });
      backend.history = history;
      await clear();
    };
  });
  await page.getByRole("button", { name: /^Deine Dateien/ }).click();
  await page.getByRole("button", { name: "Alles löschen …" }).click();
  await page.getByRole("button", { name: "Alles löschen", exact: true }).click();
  await page.getByRole("button", { name: /^Verlauf/ }).click();
  await expect(page.getByRole("tab", { name: /Altes Projekt/ })).toBeVisible();
  await page.evaluate(() => window.finishClear());
  await expect(page.getByText("Noch kein Lauf in diesem Projekt.")).toBeVisible();
  await page.evaluate(() => window.finishRead());
  expect(await page.locator("#main .detail h2").textContent()).toBe("Verlauf");
});
