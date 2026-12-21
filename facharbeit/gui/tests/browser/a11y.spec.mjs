// Accessibility of the lists and the calculators (#53, F22): every calculator field has a unique name,
// a tablist holds nothing but tabs, and the arrow keys move through the guided form.
import { test, expect } from "@playwright/test";
import { openApp, seed } from "./helpers.mjs";

const PROGRESS = {
  gestartet: true, rollen: { antrag: "antrag.md", doku: "doku.md" }, erledigt: {}, schritte: {}, phasen: {},
  ausgeblendet: {}, laeufe: { antrag: null, doku: null }, weitere: {}, abgleich: [],
};
const SCRIPT_RUN = {
  id: "lauf-1", art: "script", zeit: "2026-12-19T10:00:00", key: "check_doc", label: "Dokument prüfen", datei: "doku.md",
  exit_code: 0, kurz: "2 Befunde", params: { file: "doku.md" }, result: { stdout: "Befund eins\n", stderr: "", exit_code: 0 },
};
const nav = (page, name) => page.getByRole("button", { name, exact: true });

/** Names of all form controls inside the detail pane; null where a control has none. */
const controlNames = page => page.locator(".detail").evaluate(root => [...root.querySelectorAll("input, select, textarea")].map(el => {
  const text = id => document.getElementById(id)?.textContent.trim() || "";
  const labelled = (el.getAttribute("aria-labelledby") || "").split(/\s+/).filter(Boolean).map(text).join(" ");
  const label = [...(el.labels || [])].map(l => l.textContent.trim()).join(" ");
  const name = el.getAttribute("aria-label") || labelled || label || el.getAttribute("title") || "";
  return { name: name.trim(), type: el.type };
}));

/** Every child of a tablist must be a tab. */
const strangers = page => page.evaluate(() => [...document.querySelectorAll("[role=tablist] > *")]
  .filter(el => el.getAttribute("role") !== "tab").map(el => `${el.tagName.toLowerCase()}.${el.className}`));

test("calculators: every field has its own accessible name", async ({ page }) => {
  await openApp(page);
  await nav(page, "Rechner").click();
  for (const calc of ["Amortisation", "Projektkosten", "Nutzwertanalyse", "Stromkosten"]) {
    await page.getByRole("tab", { name: new RegExp(`^${calc}`) }).click();
    await expect(page.locator(".detail h2")).toHaveText(calc);
    const controls = await controlNames(page);
    expect(controls.length, calc).toBeGreaterThan(0);
    expect(controls.filter(c => !c.name), `${calc}: unnamed`).toEqual([]);
    const names = controls.map(c => c.name);
    expect(new Set(names).size, `${calc}: duplicate names in ${names.join(" | ")}`).toBe(names.length);
  }
  await page.getByRole("tab", { name: /^Amortisation/ }).click();
  await expect(page.getByRole("textbox", { name: "Investition in €", exact: true })).toBeVisible();
  await expect(page.getByRole("slider", { name: "Investition (Regler)" })).toBeVisible();
  await page.getByRole("tab", { name: /^Stromkosten/ }).click();
  await expect(page.getByRole("textbox", { name: "Leistung in W", exact: true })).toBeVisible();
  await expect(page.getByRole("textbox", { name: "Preis je kWh in €", exact: true })).toBeVisible();
  await expect(page.getByRole("textbox", { name: "Betriebsstunden im Jahr in h", exact: true })).toBeVisible();
});

test("tablists hold nothing but tabs in every view that has one", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { "antrag.md": "# Antrag\n", "doku.md": "# Doku\n" }, history: [SCRIPT_RUN], progress: PROGRESS });
  const views = [
    async () => { await nav(page, "Antrag").click(); },
    async () => { await nav(page, "Antrag geführt").click(); },
    async () => { await nav(page, "Schreiben").click(); },
    async () => { await nav(page, "Rechner").click(); },
    async () => { await nav(page, "Vorlagen").click(); },
    async () => { await nav(page, "Nachschlagen").click(); },
    async () => { await page.getByRole("button", { name: /^Verlauf/ }).click(); },
  ];
  for (const [i, open] of views.entries()) {
    await open();
    await expect(page.locator("[role=tablist] [role=tab]").first(), `view ${i}`).toBeVisible();
    expect(await strangers(page), `view ${i}`).toEqual([]);
    expect(await page.locator("[role=tablist] [role=tab]").count()).toBeGreaterThan(0);
  }
});

test("guided form: ArrowDown moves focus and selection to the next tab", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { "antrag.md": "# Antrag\n" }, progress: PROGRESS });
  await nav(page, "Antrag geführt").click();
  const tabs = page.getByRole("tab");
  await expect(tabs.first()).toHaveAttribute("aria-selected", "true");
  await tabs.first().focus();
  await page.keyboard.press("ArrowDown");
  await expect(tabs.nth(1)).toBeFocused();
  await expect(tabs.nth(1)).toHaveAttribute("aria-selected", "true");
  await expect(tabs.first()).toHaveAttribute("aria-selected", "false");
});
