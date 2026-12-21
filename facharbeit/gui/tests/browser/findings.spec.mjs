import { test, expect } from "@playwright/test";
import { openApp, seed } from "./helpers.mjs";

for (const width of [1280, 390]) test("finding order and labels at " + width, async ({ page }) => {
  await page.setViewportSize({ width, height: 844 });
  await openApp(page);
  const befunde = ["hinweis", "immer", "strict"].map(gewicht => ({ gewicht, befund: gewicht }));
  await seed(page, { history: [{ id: "check", zeit: "2026-01-01", art: "script", label: "Prüfung",
    result: { cmd: ["check_doc.py"], action: "check_doc", exit_code: 1, report: { befunde }, stdout: "", stderr: "" } }] });
  if (width === 390) await page.locator("#toggle-sidebar").click();
  await page.getByRole("button", { name: /^Verlauf/ }).click({ timeout: 5000 });
  await expect(page.locator(".result-head")).toHaveAttribute("data-state", "immer", { timeout: 5000 });
  await expect(page.locator(".finding-text")).toHaveText(["immer", "strict", "hinweis"]);
  await expect(page.locator(".finding-meta")).toHaveText(["zählt immer", "zählt bei „streng“", "Hinweis"]);
});
