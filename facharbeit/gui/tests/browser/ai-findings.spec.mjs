import { test, expect } from "@playwright/test";
import { akte, openApp, seed } from "./helpers.mjs";

test("Review creates a persistent task and jumps into the editor", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { "doku.md": "# Kosten\nSumme 12", "projektakte.md": akte() }, progress: { gestartet: true } });
  await page.evaluate(() => localStorage.setItem("fisi-claude-api", JSON.stringify({
    format: "openai", endpoint: "https://mock.example/v1", key: "fake", model: "test",
  })));
  await page.route("https://mock.example/**", route => {
    const row = { kapitel: "Kosten", zitat: "Summe 12", befund: "Einheit fehlt", hinweis: "Währung ergänzen", prioritaet: "mittel" };
    const content = "Bitte prüfen.\n```befunde\n" + JSON.stringify([row]) + "\n```";
    const data = JSON.stringify({ choices: [{ delta: { content }, finish_reason: "stop" }] });
    return route.fulfill({ contentType: "text/event-stream", body: "data: " + data + "\n\ndata: [DONE]\n\n" });
  });
  await page.goto("/?mode=export");
  await expect(page.getByRole("heading", { name: "Abgabe-PDF vorbereiten" })).toBeVisible();
  await page.goto("/?mode=review");
  await page.locator("#file").selectOption("doku.md");
  await page.getByRole("button", { name: "Starten", exact: true }).click();
  await expect(page.getByText("KI-Befunde im Fahrplan aktualisiert.")).toBeVisible({ timeout: 5000 });
  await expect(page.locator(".turn").last()).not.toContainText("```befunde");
  await page.goto("/?view=setup");
  await page.getByRole("button", { name: "KI ausschalten" }).click();
  await expect(page.getByRole("button", { name: "KI einschalten" })).toBeVisible();
  const dialog = page.waitForEvent("dialog");
  const download = page.waitForEvent("download");
  const click = page.getByRole("button", { name: "Projekt herunterladen" }).click();
  const warning = await dialog;
  expect(warning.message()).toContain("Offene KI-Befunde");
  await warning.accept();
  await click;
  await download;
  await page.goto("/?mode=review");
  await expect(page.getByRole("button", { name: "Starten", exact: true })).toBeDisabled();
  await page.goto("/");
  await page.getByText(/KI-Befund · Review/).click();
  await page.getByText("Zur Textstelle", { exact: true }).click();
  await expect(page.locator(".cm-content")).toContainText("Summe 12");
  await page.goto("/");
  await page.getByText(/KI-Befund · Review/).click();
  await page.getByRole("button", { name: "Verwerfen" }).click();
  await expect(page.getByText(/verworfen — Einheit/)).toBeVisible();
  await page.reload();
  await expect(page.getByText(/verworfen — Einheit/)).toBeVisible();
});
