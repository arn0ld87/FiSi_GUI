// Browser flows of the web version. Each test starts with an empty browser profile (fresh context),
// does what a learner does, and then compares what is stored in IndexedDB with values written out here.
import { readFile } from "node:fs/promises";
import { test, expect } from "@playwright/test";
import { openApp, seed, stored } from "./helpers.mjs";

const PROGRESS = {
  gestartet: true, rollen: { antrag: "antrag.md", doku: "doku.md" }, erledigt: {}, schritte: {}, phasen: {},
  ausgeblendet: {}, laeufe: { antrag: null, doku: null }, weitere: {}, abgleich: [],
};

const nav = (page, name) => page.getByRole("button", { name, exact: true });
const editor = (page, path) => page.getByRole("textbox", { name: `Text von ${path}` });
const fileTab = (page, path) => page.getByRole("tab", { name: new RegExp(`^${path.replace(".", "\\.")}`) });

async function typeAtEnd(page, path, text) {
  const box = editor(page, path);
  await box.click();
  await box.press("ControlOrMeta+End");
  await box.pressSequentially(text);
}

test("editor: changing file A and opening file B right away keeps both texts (F01)", async ({ page }) => {
  await page.clock.install();
  await openApp(page);
  await seed(page, { files: { "a.md": "Text A", "b.md": "Text B" } });
  await nav(page, "Schreiben").click();

  await typeAtEnd(page, "a.md", " neu");
  await fileTab(page, "b.md").click();                    // before the save pause is over
  await expect(editor(page, "b.md")).toContainText("Text B");
  await typeAtEnd(page, "b.md", " auch");
  await fileTab(page, "a.md").click();
  await expect(editor(page, "a.md")).toContainText("Text A neu");
  await page.clock.runFor(3000);                          // lets every pending save timer fire

  await expect.poll(async () => (await stored(page)).files).toEqual({ "a.md": "Text A neu", "b.md": "Text B auch" });
});

test("editor: leaving Schreiben with unsaved text stores it", async ({ page }) => {
  await page.clock.install();
  await openApp(page);
  await seed(page, { files: { "entwurf.md": "Anfang" } });
  await nav(page, "Schreiben").click();

  await typeAtEnd(page, "entwurf.md", " und Ende");
  await nav(page, "Rechner").click();                     // leaves at once, the save pause has not run
  await page.clock.runFor(3000);

  await expect.poll(async () => (await stored(page)).files).toEqual({ "entwurf.md": "Anfang und Ende" });
});

test("calculator: 0,30 and 0.30 give the same electricity cost (F07)", async ({ page }) => {
  await openApp(page);
  await nav(page, "Rechner").click();
  await page.getByRole("tab", { name: /^Stromkosten/ }).click();
  const price = page.locator(".calc-pair").filter({ has: page.getByRole("slider", { name: "Preis je kWh (Regler)" }) }).locator("input.calc-num");
  const result = page.locator(".calc-result");
  const save = page.getByRole("button", { name: "Als „stromkosten.md“ speichern" });

  // 180 W * 8760 h = 1576,8 kWh; at 0,30 € that is 473,04 €.
  await price.fill("0,30");
  await expect(result).toContainText("473,04");
  await expect(save).toBeEnabled();
  await save.click();
  await expect.poll(async () => Object.keys((await stored(page)).files)).toEqual(["stromkosten.md"]);
  const comma = (await stored(page)).files["stromkosten.md"];
  expect(comma).toContain("473,04");

  // A different price in between, so the next result is visibly a new calculation.
  await price.fill("0,10");
  await expect(result).toContainText("157,68");
  await price.fill("0.30");
  await expect(result).toContainText("473,04");
  await expect(result).not.toContainText("47.304");
  await save.click();
  await page.getByRole("button", { name: "Ersetzen", exact: true }).click();

  await expect.poll(async () => (await stored(page)).files["stromkosten.md"]).toBe(comma);
  expect(Object.keys((await stored(page)).files)).toEqual(["stromkosten.md"]);
});

test("guide: fetching requirements from the application twice does not crash or duplicate (F06)", async ({ page }) => {
  const errors = [];
  page.on("pageerror", e => errors.push(e.message));
  await openApp(page);
  await seed(page, {
    files: { "antrag.md": "# Projektantrag\n\n## Ziele\n\n- Erstes Ziel\n- Zweites Ziel\n", "doku.md": "# Dokumentation\n" },
    progress: PROGRESS,
  });
  await nav(page, "Prüfen").click();
  const fetch = page.getByRole("button", { name: "Anforderungen aus dem Antrag holen" });

  await fetch.click();
  await expect(page.getByRole("radiogroup", { name: "Stand: Erstes Ziel" })).toBeVisible();
  await fetch.click();
  await expect(page.getByText("Alle Anforderungen aus dem Antrag stehen schon in der Liste.")).toBeVisible();

  await expect.poll(async () => (await stored(page)).progress.abgleich.map(({ text, stand }) => ({ text, stand })))
    .toEqual([{ text: "Erstes Ziel", stand: "" }, { text: "Zweites Ziel", stand: "" }]);
  expect(errors).toEqual([]);
});

test("calculator: a taken file name asks first; Escape keeps the old file, renaming creates amortisation-2.md (#45)", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { "amortisation.md": "ALT" } });
  await nav(page, "Rechner").click();
  const save = page.getByRole("button", { name: "Als „amortisation.md“ speichern" });
  await expect(save).toBeEnabled();                       // enabled once the first result is there

  await save.click();
  await expect(page.getByText("„amortisation.md“ gibt es schon. Ersetzen oder unter anderem Namen speichern?")).toBeVisible();
  await page.keyboard.press("Escape");
  await expect(page.getByText("Nicht gespeichert. Die vorhandene Datei bleibt unverändert.")).toBeVisible();
  expect((await stored(page)).files).toEqual({ "amortisation.md": "ALT" });

  await save.click();
  await expect(page.getByRole("textbox", { name: "Neuer Dateiname" })).toHaveValue("amortisation-2.md");
  await page.getByRole("button", { name: "Unter anderem Namen speichern" }).click();

  await expect.poll(async () => Object.keys((await stored(page)).files).sort()).toEqual(["amortisation-2.md", "amortisation.md"]);
  const { files } = await stored(page);
  expect(files["amortisation.md"]).toBe("ALT");
  expect(files["amortisation-2.md"]).toContain("Amortisationsdauer: 9,64 Monate");
  expect(files["amortisation-2.md"]).toMatch(/\n\n\[\[QUELLE: Woher stammen die angenommenen Werte\?\]\]\n$/);
});

const SCRIPT_RUN = {
  id: "lauf-1", art: "script", zeit: "2026-12-19T10:00:00", key: "check_doc", label: "Dokument prüfen", datei: "doku.md",
  exit_code: 0, kurz: "2 Befunde", params: { file: "doku.md" }, result: { stdout: "Befund eins\nBefund zwei\n", stderr: "", exit_code: 0 },
};
const CONVERSATION = {
  id: "gespraech-1", art: "claude", zeit: "2026-12-19T11:00:00", key: "review", label: "Review", datei: "doku.md",
  exit_code: 0, kurz: "Gespräch", session_id: null,
  messages: [{ role: "user", content: "Ist das Ziel messbar?" }, { role: "assistant", content: "Nein, es fehlt ein Zielwert." }],
  events: [{ kind: "user", text: "Ist das Ziel messbar?" }, { kind: "text", text: "Nein, es fehlt ein Zielwert." }],
};

test("project backup: history with runs and conversations survives download and load; unknown entries ask first (#46)", async ({ page, browser }) => {
  const progress = { ...PROGRESS, erledigt: { "checkliste-antrag-1": true } };
  await openApp(page);
  await seed(page, { files: { "antrag.md": "# Antrag\n", "doku.md": "# Doku\n" }, history: [SCRIPT_RUN, CONVERSATION], progress });
  await nav(page, "Deine Dateien In diesem Browser").click();
  const [download] = await Promise.all([page.waitForEvent("download"), page.getByRole("button", { name: "Projekt herunterladen" }).click()]);
  const backup = await readFile(await download.path(), "utf8");
  expect(JSON.parse(backup).verlauf).toEqual([SCRIPT_RUN, CONVERSATION]);

  // A second, empty browser profile loads the backup file.
  const other = await browser.newContext();
  try {
    const page2 = await other.newPage();
    await openApp(page2);
    await nav(page2, "Deine Dateien In diesem Browser").click();
    await page2.locator("input#project-input").setInputFiles({ name: "projekt.json", mimeType: "application/json", buffer: Buffer.from(backup) });
    await expect(page2.getByText("Projekt geladen")).toBeVisible();
    await expect.poll(async () => (await stored(page2)).history).toEqual([SCRIPT_RUN, CONVERSATION]);
    expect(await stored(page2)).toEqual({
      files: { "antrag.md": "# Antrag\n", "doku.md": "# Doku\n" }, history: [SCRIPT_RUN, CONVERSATION], progress,
    });

    // A file with an entry of unknown kind: notice with the count, "Abbrechen" changes nothing.
    const before = await stored(page2);
    const unknown = { format: "fisi-projekt", version: 1, dateien: [{ path: "neu.md", text: "NEU" }], fortschritt: {},
      verlauf: [{ id: "x-1", art: "zukunft", zeit: "2026-12-19T12:00:00" }, SCRIPT_RUN] };
    await page2.locator("input#project-input").setInputFiles({ name: "neu.json", mimeType: "application/json", buffer: Buffer.from(JSON.stringify(unknown)) });
    await expect(page2.getByText("Die Projektdatei enthält 1 Verlaufseintrag, den diese Oberfläche nicht übernehmen kann")).toBeVisible();
    await page2.getByRole("button", { name: "Abbrechen", exact: true }).click();
    await expect(page2.getByText("Nichts geändert")).toBeVisible();
    expect(await stored(page2)).toEqual(before);
  } finally {
    await other.close();
  }
});

const akteAnswer = { kind: "text", text: "## Zum Übernehmen in projektakte.md\n- ANGABE: Test" };
const offer = page => page.getByRole("button", { name: "In die Projektakte übernehmen", exact: true });
async function openAnswer(page, entry) {
  await openApp(page);
  await seed(page, { history: [{ ...CONVERSATION, events: [akteAnswer], ...entry }] });
  await page.goto("/?view=history");
  await expect(page.locator(".talk")).toContainText("ANGABE: Test");
}

for (const [reason, entry] of [
  ["failed", { exit_code: 1 }],
  ["aborted", { events: [akteAnswer, { kind: "log", text: "Abgebrochen." }] }],
]) {
  test(reason + " answers never offer a transfer to the project file", async ({ page }) => {
    await openAnswer(page, entry);
    await expect(offer(page)).toHaveCount(0, { timeout: 1000 });
  });
}

test("the same edited answer cannot be appended again from history", async ({ page }) => {
  await openAnswer(page, {});
  const second = await page.context().newPage();
  await second.goto("/?view=history");
  await offer(second).click();
  await offer(page).click();
  await page.getByLabel("Text für die Projektakte").fill("- ANGABE: Eigener Text");
  await page.getByRole("button", { name: "Jetzt übernehmen" }).click();
  await expect(page.locator(".akte-offer")).toContainText("In die Projektakte übernommen.");
  await second.getByRole("button", { name: "Jetzt übernehmen" }).click();
  await expect(second.locator(".akte-offer")).toContainText("bereits in die Projektakte übernommen");
  await second.close();
  const file = (await stored(page)).files["projektakte.md"];
  expect(file).toContain("Eigener Text");
  expect(file).not.toContain("ANGABE: Test");
  await page.reload();
  await expect(page.locator(".talk")).toContainText("ANGABE: Test");
  await expect(offer(page)).toHaveCount(0, { timeout: 1000 });
});

test("web tasks and their start form use provider-neutral labels (#87)", async ({ page }) => {
  await openApp(page);
  await seed(page, { progress: PROGRESS });
  await nav(page, "Antrag").click();
  await expect(page.getByRole("heading", { name: "Mit KI" })).toBeVisible();
  await page.getByRole("tablist", { name: "Aufgaben mit KI in Antrag" }).getByRole("tab").first().click();
  await expect(page.getByText(/Die KI antwortet hier/)).toBeVisible();
  await expect(page.getByText(/Claude/)).toHaveCount(0);
});

test("history labels each round and can still show older replies (#87)", async ({ page }) => {
  await openApp(page);
  await seed(page, { progress: PROGRESS, history: [{ ...CONVERSATION, events: [
    ...CONVERSATION.events, { kind: "text", text: "A", model: "model-a", host: "first.example" },
    { kind: "text", text: "B", model: "model-b", host: "second.example" },
  ] }] });
  await page.getByRole("button", { name: /^Verlauf/ }).click();
  await expect(page.locator(".turn .turn-who")).toHaveText(["Du", "KI", "model-a (first.example)", "model-b (second.example)"]);
});

test("long model names in the history and in answers fit narrow screens (#87)", async ({ page }) => {
  const source = { model: "customModelNameWhichIsLongerThanASingleLineOnMobileScreens", host: "llm.example" };
  await openApp(page);
  await seed(page, { progress: PROGRESS, history: [{ ...CONVERSATION, ...source, events: [
    { kind: "text", text: "Hallo", ...source },
  ] }] });
  await page.getByRole("button", { name: /^Verlauf/ }).click();
  await expect(page.getByText("Hallo", { exact: true })).toBeVisible();
  for (const width of [680, 375]) {
    await page.setViewportSize({ width, height: 800 });
    const pane = page.locator(".detail-inner");
    expect(await pane.evaluate(el => el.scrollWidth <= el.clientWidth), String(width)).toBe(true);
  }
});
