// Every view opens by its address and from the sidebar, with its own title, and only one entry is marked as open.
// The expected texts are written out here on purpose: they pin what a learner sees, whichever module draws the view.
import { mkdtemp, realpath, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import { test, expect } from "@playwright/test";
import { openApp, seed, startServer, stored } from "./helpers.mjs";

// Subtitles without AI access, which is how the web version starts.
const PHASES = [
  ["phase:antrag", "Antrag", "Den Projektantrag vor dem Einreichen nachrechnen"],
  ["phase:durchfuehrung", "Durchführung", "Das genehmigte Projekt umsetzen und dabei alles festhalten"],
  ["phase:doku", "Dokumentation", "Umfang, Gliederung und Zahlen der Dokumentation prüfen"],
  ["phase:pruefen", "Prüfen", "Die fertige Dokumentation noch einmal ganz durchsehen"],
  ["phase:abgabe", "Abgabe", "Formales durchgehen und nach offenen Platzhaltern suchen"],
  ["phase:fachgespraech", "Fachgespräch", "Präsentation vorbereiten und Fragen sammeln"],
];
const PLAN = ["plan", "Fahrplan", "Dein Weg zur Prüfung, ein Schritt nach dem anderen"];
const MATERIAL = [
  ["antrag-form", "Antrag geführt", "Projektantrag Feld für Feld, mit Erwartung der IHK und Live-Summe"],
  ["write", "Schreiben", "Antrag und Doku im Programm schreiben, Befunde an der Zeile"],
  ["calc", "Rechner", "Amortisation, Kosten und Nutzwertanalyse mit Reglern"],
  ["templates", "Vorlagen", "Ausfüllbare Vorlagen als Kopie in Deinen Projektordner legen"],
  ["library", "Nachschlagen", "Lernbeispiele und Referenzen des Skills lesen"],
  ["history", "Verlauf", "Frühere Prüfungen und Gespräche dieses Projekts"],
];
const SETUP = ["setup", "Deine Dateien", "Dateien hinzufügen, herunterladen und löschen"];

const entries = page => page.locator("#nav-phases [data-view], #nav-material-list [data-view]");

/** The open view shows in the heading, the tab title, the address and as the only marked entry. */
async function expectView(page, [view, label, sub]) {
  await expect(page.locator("#view-title")).toHaveText(label);
  await expect(page.locator("#view-sub")).toHaveText(sub);
  await expect(page).toHaveTitle(`${label} · FISI-GUI`);
  expect(new URL(page.url()).searchParams.get("view")).toBe(view);
  const marked = await page.locator("[data-view][aria-current=page]").evaluateAll(all => all.map(b => b.dataset.view));
  expect(marked).toEqual([view]);
  await expect(page.locator("#main > .detail")).not.toBeEmpty();
}

test("views: the sidebar lists every view in order", async ({ page }) => {
  await openApp(page);
  await expect(entries(page).first()).toBeVisible();
  expect(await entries(page).evaluateAll(all => all.map(b => b.dataset.view)))
    .toEqual([PLAN, ...PHASES, ...MATERIAL].map(([view]) => view));
});

test("views: every view opens by its address", async ({ page }) => {
  await openApp(page);
  for (const expected of [PLAN, ...PHASES, ...MATERIAL, SETUP]) {
    await page.goto(`/?view=${encodeURIComponent(expected[0])}`);
    await expectView(page, expected);
  }
});

test("views: every view opens from the sidebar", async ({ page }) => {
  await openApp(page);
  for (const expected of [...PHASES, ...MATERIAL, PLAN]) {
    await entries(page).and(page.locator(`[data-view="${expected[0]}"]`)).click();
    await expectView(page, expected);
  }
  await page.locator("#project-button").click();
  await expectView(page, SETUP);
});

test("views: an unknown address opens the first phase", async ({ page }) => {
  await openApp(page);
  for (const view of ["gibt-es-nicht", "phase:gibt-es-nicht"]) {
    await page.goto(`/?view=${encodeURIComponent(view)}`);
    await expectView(page, PHASES[0]);
  }
});

test("views: a view that is still loading does not draw over the one opened after it", async ({ page }) => {
  await openApp(page);
  await expect(entries(page).first()).toBeVisible();
  for (const [view] of [PLAN, ...MATERIAL.filter(([v]) => v !== "calc")]) {
    await page.evaluate(v => {                             // both clicks in one go: the first view cannot have its data yet
      for (const key of [v, "calc"]) document.querySelector(`#nav-phases [data-view="${key}"], #nav-material-list [data-view="${key}"]`).click();
    }, view);
    await expectView(page, MATERIAL[2]);
    await page.waitForTimeout(500);                        // time for the late answer to arrive
    await expect(page.getByRole("tablist", { name: "Rechner" }), `after ${view}`).toBeVisible();
  }
});

test("views: when saving fails, Schreiben stays open and keeps the text", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { "entwurf.md": "Anfang" } });
  await entries(page).and(page.locator("[data-view=write]")).click();
  const box = page.getByRole("textbox", { name: "Text von entwurf.md" });
  await box.click();
  await page.evaluate(() => {
    const put = IDBObjectStore.prototype.put;
    IDBObjectStore.prototype.put = function (...args) {
      if (this.name === "files") throw new Error("Speicher voll");
      return put.apply(this, args);
    };
    window.restorePut = () => { IDBObjectStore.prototype.put = put; };
  });
  await box.press("ControlOrMeta+End");
  await box.pressSequentially(" und Ende");
  await entries(page).and(page.locator("[data-view=calc]")).click();

  await expect(page.getByText("Nicht gespeichert", { exact: true })).toBeVisible();
  await expectView(page, MATERIAL[1]);
  await expect(box).toContainText("Anfang und Ende");
  expect((await stored(page)).files).toEqual({ "entwurf.md": "Anfang" });

  await page.evaluate(() => window.restorePut());          // once saving works again, leaving works too
  await entries(page).and(page.locator("[data-view=calc]")).click();
  await expectView(page, MATERIAL[2]);
  expect((await stored(page)).files).toEqual({ "entwurf.md": "Anfang und Ende" });
});

test("views: the local server shows the project folder under the same address", async ({ page }) => {
  const project = await realpath(await mkdtemp(path.join(tmpdir(), "fisi-views-")));
  const { proc, url } = startServer(project);
  try {
    await page.goto(await url);
    await page.locator("#project-button").click();
    await expectView(page, ["setup", "Einrichtung", "Projektordner, gefundene Werkzeuge und Profile"]);
    await expect(page.getByRole("textbox", { name: "Pfad des Projektordners" })).toBeVisible();
  } finally {
    proc.kill();
    await rm(project, { recursive: true, force: true });
  }
});
