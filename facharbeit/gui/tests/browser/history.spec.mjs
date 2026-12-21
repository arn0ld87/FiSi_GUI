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
