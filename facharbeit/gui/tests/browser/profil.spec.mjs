// Every check uses the profile of the project file: the guided form, the editor and the single check
// judge the same 70-hour application alike (#49, F05).
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { test, expect } from "@playwright/test";
import { PATH, blank, compose } from "../../fisi_gui/static/antrag/form.js";
import { akte as project, openApp, seed } from "./helpers.mjs";

const here = dirname(fileURLToPath(import.meta.url));
// An application of the guided form with 70 hours. Read when a test runs: the build exists only once the web server is up.
function antrag() {
  const data = JSON.parse(readFileSync(join(here, "../../build/web/skill/antrag.json"), "utf8"));
  const values = blank(data);
  values["5"].rows.forEach((r, n) => { r.stunden = n ? "0" : "70"; });
  return compose(data, values).text;
}
const akte = (beruf, kammer, stelle = "") => project(kammer, { beruf, stelle });

const nav = (page, name) => page.getByRole("button", { name, exact: true });
const status = page => page.locator(".detail-inner [role=status]");
const count = async page => Number((await status(page).textContent()).match(/^(\d+) Befunde/)?.[1] ?? 0);
const OVER = /Rahmen|überschreit|höchstens 40/i;

async function everywhere(page, expectProfile, expectBeruf) {
  // Guided form
  await nav(page, "Antrag geführt").click();
  await expect(status(page)).toContainText("Geprüft als:", { timeout: 60_000 });
  await expect(status(page)).toContainText(expectProfile);
  const inForm = await count(page);
  // Editor, same file
  await nav(page, "Schreiben").click();
  await page.getByRole("tab", { name: new RegExp(`^${PATH.replace(".", "\\.")}`) }).click();
  await expect(status(page)).toContainText("Geprüft als:", { timeout: 60_000 });
  await expect(status(page)).toContainText(expectProfile);
  expect(await count(page)).toBe(inForm);
  // Single check: the form is preset from the project file and the result names the profile
  await nav(page, "Antrag").click();
  await page.locator("#file").selectOption(PATH);
  await page.locator("#row-a-check_antrag").click();
  const form = page.locator("form.form").filter({ has: page.locator("select[name=beruf]") });
  await expect(form.locator("select[name=beruf]")).toHaveValue(expectBeruf);   // preset before the run starts
  await page.getByRole("button", { name: "Antrag prüfen", exact: true }).click();
  const result = page.locator(".detail-inner");
  await expect(result).toContainText(expectProfile, { timeout: 60_000 });
  return { form, result };
}

test("FIAE at another chamber: 70 hours are within the limit in the form, the editor and the single check", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { [PATH]: antrag(), "projektakte.md": akte("Fachinformatiker/-in Fachrichtung Anwendungsentwicklung", "allgemein", "IHK Dresden") } });
  const { form, result } = await everywhere(page, "FIAE, ohne Kammerprofil", "fiae");
  await expect(form.locator("select[name=kammer]")).toHaveValue("allgemein");
  await expect(result).toContainText("höchstens 80");
  await expect(result).not.toContainText("höchstens 40");
});

test("without a profession the standard is used and named: FISI, 70 hours exceed 40", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { [PATH]: antrag(), "projektakte.md": akte("", "leipzig") } });
  const { result } = await everywhere(page, "FISI, IHK zu Leipzig", "fisi");
  await expect(result).toContainText(OVER);
});

test("without a chamber no check starts, and a name in the project file sets none", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { [PATH]: antrag(), "projektakte.md": akte("FISI", "", "IHK zu Leipzig") }, progress: { gestartet: true } });
  await expect(page.locator("#chamber-name")).toHaveText("Noch nicht festgelegt");
  await expect(page.getByText("Lege zuerst Deine Kammer fest.", { exact: false }).first()).toBeVisible();
  await nav(page, "Antrag").click();
  await page.locator("#file").selectOption(PATH);
  await page.locator("#row-a-check_antrag").click();
  await nav(page, "Antrag prüfen").click();
  await expect(page.locator(".result")).toHaveCount(0);
  await page.locator(".detail-inner").getByRole("button", { name: "Kammer festlegen" }).click();
  await expect(page.getByLabel("Kammer (Pflicht)", { exact: true })).toHaveValue("");
  await page.getByRole("button", { name: "Speichern und weiter" }).click();
  await expect(page.getByLabel("Kammer (Pflicht)", { exact: true })).toBeVisible();      // not saved
  await page.getByLabel("Kammer (Pflicht)", { exact: true }).selectOption({ label: "IHK zu Leipzig" });
  await page.getByRole("button", { name: "Speichern und weiter" }).click();
  await expect(page.locator("#chamber-name")).toHaveText("IHK zu Leipzig");
});

test("single check: a click before the project file is read still uses its profile", async ({ page }) => {
  // Reading projektakte.md takes 1.5 s once `slowAkte` is set: time enough to submit before the preset arrives.
  await page.addInitScript(() => {
    const get = IDBObjectStore.prototype.get;
    IDBObjectStore.prototype.get = function (key) {
      const real = get.call(this, key);
      if (key !== "projektakte.md" || !window.slowAkte) return real;
      return {
        set onsuccess(fn) { real.onsuccess = () => setTimeout(() => { this.result = real.result; fn(); }, 1500); },
        set onerror(fn) { real.onerror = fn; },
      };
    };
  });
  await openApp(page);
  await seed(page, { files: { [PATH]: antrag(), "projektakte.md": akte("Fachinformatiker/-in Fachrichtung Anwendungsentwicklung", "allgemein", "IHK Dresden") } });
  await nav(page, "Antrag").click();
  await page.locator("#file").selectOption(PATH);
  await page.evaluate(() => { window.slowAkte = true; });
  await page.locator("#row-a-check_antrag").click();
  const form = page.locator("form.form").filter({ has: page.locator("select[name=beruf]") });
  await expect(form.locator("select[name=beruf]")).toBeDisabled();     // no pick that the preset would overwrite
  await page.getByRole("button", { name: "Antrag prüfen", exact: true }).click();
  await expect(page.locator(".detail-inner")).toContainText("FIAE, ohne Kammerprofil", { timeout: 60_000 });
  await expect(form.locator("select[name=beruf]")).toBeEnabled();
  await expect(form.locator("select[name=beruf]")).toHaveValue("fiae");
});

test("a clean application check explains its limits and points to the AI review", async ({ page }) => {
  const clean = readFileSync(join(here, "../../../abschlussarbeit/tests/fixtures/antrag-gut-liste.md"), "utf8");
  await openApp(page);
  await seed(page, { files: { [PATH]: clean, "projektakte.md": akte("FISI", "leipzig") } });
  await nav(page, "Antrag").click();
  await page.locator("#file").selectOption(PATH);
  await page.locator("#row-a-check_antrag").click();
  await nav(page, "Antrag prüfen").click();
  const head = page.locator(".result-head");
  await expect(head).toContainText("Kein Befund der geprüften Art");
  const hint = await head.locator(".result-sub").innerText();
  expect(hint).toMatch(/Rechnung, Rahmen und Stichworte/);
  expect(hint).toMatch(/Ziele, Begründungen und Wirtschaftlichkeit/);
  expect(hint).toContain("mit KI");
});

test("an explicitly ambiguous profession does not get the FISI check; selecting a known one is deliberate", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { [PATH]: antrag(), "projektakte.md": akte("FISI oder FIAE", "allgemein", "IHK Köln oder Leipzig") } });
  await nav(page, "Antrag geführt").click();
  await expect(status(page)).toContainText("Beruf unbekannt oder mehrdeutig", { timeout: 60_000 });
  await expect(status(page)).not.toContainText("Geprüft als:");
  await nav(page, "Schreiben").click();
  await page.getByRole("tab", { name: new RegExp(`^${PATH.replace(".", "\\.")}`) }).click();
  await expect(status(page)).toContainText("Beruf unbekannt oder mehrdeutig", { timeout: 60_000 });
  await nav(page, "Antrag").click();
  await page.locator("#file").selectOption(PATH);
  await page.locator("#row-a-check_antrag").click();
  const form = page.locator("form.form").filter({ has: page.locator("select[name=beruf]") });
  await expect(form.locator("select[name=beruf]")).toHaveValue("unbekannt");
  await expect(form.locator("select[name=kammer]")).toHaveValue("allgemein");
  await nav(page, "Antrag prüfen").click();
  await expect(page.locator(".detail-inner")).toContainText("Beruf unbekannt oder mehrdeutig");
  await form.locator("select[name=beruf]").selectOption("fiae");
  await nav(page, "Antrag prüfen").click();
  await expect(page.locator(".detail-inner")).toContainText("FIAE, ohne Kammerprofil", { timeout: 60_000 });
});
