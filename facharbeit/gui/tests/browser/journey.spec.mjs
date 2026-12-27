// One learner's whole way, from an empty browser profile to the export, only through the interface.
// The AI endpoint is mocked; all names and numbers are invented.
import { readFile } from "node:fs/promises";
import { test, expect } from "@playwright/test";
import { openApp, stored } from "./helpers.mjs";

const APPLICATION = "projektantrag.md";
const DOC = "ihk-projektdokumentation.md";
const SENTENCE = "Die Protokollsammlung spart im erfundenen Büro jede Woche Zeit.";
const WRONG_SUM = "angegeben 999.0, berechnet 300.0";
const AI_KEY = "journey-fake-key";

// Field number, heading of the template, invented text.
const TEXTS = [
  ["1", "Thema der Projektarbeit", "Einführung einer zentralen Protokollsammlung für ein erfundenes Büro"],
  ["2", "Geplanter Durchführungszeitraum", "Beginn nach der Genehmigung, Ende vier Wochen später."],
  ["3.1", "Unternehmensumfeld und Projektart", "Internes Projekt in einem erfundenen Büro mit zwölf Arbeitsplätzen."],
  ["3.2", "Ist-Zustand und Problem", "Protokolle liegen verteilt auf drei Servern, die Suche dauert 30 Minuten."],
  ["3.3", "Abgrenzung", "Zum Projekt gehört die Sammlung der Protokolle, nicht deren Langzeitarchiv."],
  ["3.4", "Schnittstellen", "Auftraggeber ist die Büroleitung, technisch die drei Server."],
  ["4.1", "Projektgegenstand", "Am Ende gibt es eine Protokollsammlung, die der IT-Betrieb nutzt."],
  ["4.2", "Quantitative Ziele (Ausgangswert → Zielwert)", "Suchaufwand von 30 Minuten auf unter 5 Minuten."],
  ["4.3", "Qualitative Ziele", "Nachvollziehbare und verständliche Bedienung."],
  ["4.4", "Alternativen", "Zwei Produkte werden in einer Nutzwertanalyse verglichen."],
  ["4.5", "Wirtschaftlichkeit", "Projektkosten und eingesparte Zeit werden als Amortisation gerechnet."],
  ["4.6", "Sicherheit und Datenschutz", "Zugriff nur für den IT-Betrieb."],
  ["6", "Anlagen", "Testprotokoll, Netzplan und Kundendokumentation."],
  ["7", "Präsentationsmittel", "Eigener Laptop und Monitor der Prüfung."],
  ["8", "Hinweis auf Eigenleistung", "Planung, Umsetzung und Test erfolgen selbst."],
];
const HOURS = [4, 4, 6, 12, 6, 3, 4, 1];   // 40 h, the frame of FISI

// The deliberate mistake is in the last line: 100 + 200 is not 999.
const ADDITION = `\n${SENTENCE}\n\nTabelle 9: Kostenprobe\n\n| Posten | Betrag |\n|---|---|\n| Hardware | 100 |\n| Software | 200 |\n| **Summe** | 999 |`;

const nav = (page, name) => page.getByRole("button", { name, exact: true });
const rowOf = (page, id) => page.locator(`#main .row[data-id="${id}"]`);

async function download(page, button) {
  const [file] = await Promise.all([page.waitForEvent("download"), button.click()]);
  return { name: file.suggestedFilename(), text: await readFile(await file.path(), "utf8") };
}

test("journey: from an empty project to the export", async ({ page }) => {
  test.setTimeout(300_000);                             // several checks, one after another, on a slow runner
  const errors = [];
  page.on("pageerror", e => errors.push(e.message));
  /** A stage of the journey; an uncaught error fails the stage in which it happened. */
  const stage = (name, run) => test.step(name, async () => {
    await run();
    expect(errors, `uncaught page errors in stage "${name}"`).toEqual([]);
  });

  const requests = [];
  await page.route("https://mock.example/**", route => {
    const body = route.request().postDataJSON();
    if (!body.stream) {                                 // the connection test
      return route.fulfill({ json: { model: "test", choices: [{ message: { content: "ok" } }] } });
    }
    requests.push(route.request().postData());
    const finding = { kapitel: "", zitat: SENTENCE, befund: "Zeitersparnis ohne Zahl", hinweis: "Stunden je Woche nennen", prioritaet: "mittel" };
    const content = "Bitte prüfen.\n```befunde\n" + JSON.stringify([finding]) + "\n```";
    const data = JSON.stringify({ choices: [{ delta: { content }, finish_reason: "stop" }] });
    return route.fulfill({ contentType: "text/event-stream", body: "data: " + data + "\n\ndata: [DONE]\n\n" });
  });

  await stage("start: the first questions lead to the plan", async () => {
    await openApp(page);
    await expect(page.getByRole("heading", { name: "Wo stehst Du?" })).toBeVisible();
    expect((await stored(page)).files).toEqual({});
    await page.getByLabel("Ausbildungsberuf", { exact: true }).selectOption("Fachinformatiker/-in Fachrichtung Systemintegration");
    // The chamber is never preselected, and without it the answers are not saved.
    await expect(page.getByLabel("Kammer (Pflicht)", { exact: true })).toHaveValue("");
    await page.getByLabel("Kammer (Pflicht)", { exact: true }).selectOption({ label: "IHK zu Leipzig" });
    await page.getByLabel("Betrieb", { exact: true }).fill("Erfundene Büro GmbH");
    await page.getByLabel("Thema", { exact: true }).fill("Zentrale Protokollsammlung");
    await page.getByRole("button", { name: "Speichern und weiter" }).click();
    await expect(page.getByRole("region", { name: "Nächster Schritt" })).toBeVisible();
    expect((await stored(page)).files["projektakte.md"]).toContain("Erfundene Büro GmbH");
    expect((await stored(page)).files["projektakte.md"]).toMatch(/^\| Kammerprofil[^|]*\| leipzig \| ANGABE \|$/m);
    await expect(page.locator("#chamber-name")).toHaveText("IHK zu Leipzig");
  });

  await stage("application: the guided form is filled and saved", async () => {
    await nav(page, "Antrag geführt").click();
    for (const [nr, title, text] of TEXTS) {
      await rowOf(page, `a:${nr}`).click();
      await page.getByRole("textbox", { name: `${title}: Dein Text` }).fill(text);
    }
    await rowOf(page, "a:5").click();
    await page.getByRole("textbox", { name: "Tätigkeiten, Zeile 4", exact: true }).fill("Server einrichten und anbinden");
    for (const [i, hours] of HOURS.entries()) {
      await page.getByRole("textbox", { name: `Stunden, Zeile ${i + 1}`, exact: true }).fill(String(hours));
    }
    await expect.poll(async () => (await stored(page)).files[APPLICATION] || "").toContain("| **Summe** | | **40** |");
    const saved = (await stored(page)).files[APPLICATION];
    for (const [, , text] of TEXTS) expect(saved).toContain(text);
  });

  await stage("application check: the form and the phase show a result", async () => {
    await expect(page.locator(".antrag-sum")).toContainText("Summe: 40 h");
    await expect(page.locator("#main .detail-inner [role=status]")).toContainText(/Befunde?.*Geprüft als: FISI, IHK zu Leipzig/);

    await nav(page, "Antrag").click();
    const chooser = page.locator("#rolle-antrag");
    await chooser.locator("select").selectOption(APPLICATION);
    await chooser.getByRole("button", { name: "Übernehmen" }).click();
    await rowOf(page, "a:check_antrag").click();
    await expect(page.locator("#file")).toHaveValue(APPLICATION);
    await page.getByRole("button", { name: "Antrag prüfen" }).click();
    await expect(page.locator(".result .result-title")).toContainText(/Befund/);
    await expect(page.locator(".result .facts")).toContainText("40 h");
    await expect.poll(async () => (await stored(page)).progress?.laeufe.antrag?.datei).toBe(APPLICATION);
  });

  await stage("documentation: a copy of the template", async () => {
    await nav(page, "Vorlagen").click();
    await rowOf(page, `t:${DOC}`).click();
    await expect(page.getByRole("textbox", { name: "Dateiname der Kopie" })).toHaveValue(DOC);
    await page.getByRole("button", { name: "Als eigene Datei anlegen" }).click();
    await expect(page.getByText(`Kopie angelegt: ${DOC}`)).toBeVisible();
    expect((await stored(page)).files[DOC]).toContain("# 1 Einleitung");
  });

  const box = page.getByRole("textbox", { name: `Text von ${DOC}` });
  const status = page.locator("#main .detail-inner [role=status]");
  const sumLine = text => page.locator(".cm-line", { hasText: `| **Summe** | ${text} |` });
  let findingsWithMistake = 0;

  await stage("write: the wrong sum row is reported", async () => {
    await nav(page, "Schreiben").click();
    await expect(rowOf(page, `w:${DOC}`)).toHaveAttribute("aria-selected", "true");   // the first file opens by itself
    await expect(status).toContainText(/\d+ Befunde/);
    await box.click();
    await box.press("ControlOrMeta+End");
    await box.pressSequentially(ADDITION);
    await sumLine(999).locator(".cm-lintRange").first().hover();
    await expect(page.locator(".cm-tooltip .cm-diagnostic").filter({ hasText: WRONG_SUM })).toBeVisible();
    findingsWithMistake = Number((await status.textContent()).match(/^(\d+) Befunde/)[1]);
  });

  await stage("write: after the correction the finding is gone", async () => {
    await page.mouse.move(0, 0);
    await box.press("ControlOrMeta+End");
    await box.press("ArrowLeft");
    await box.press("ArrowLeft");                       // behind "999", before " |"
    for (let i = 0; i < 3; i++) await box.press("Backspace");
    await box.pressSequentially("300");
    await expect(status).toContainText(new RegExp(`^${findingsWithMistake - 1} Befunde`));
    await expect(sumLine(300).locator(".cm-lintRange")).toHaveCount(0);
    await expect(page.locator(".cm-diagnostic").filter({ hasText: WRONG_SUM })).toHaveCount(0);
    await expect.poll(async () => (await stored(page)).files[DOC]).toContain("| **Summe** | 300 |");
    await expect(page.getByText("Gespeichert", { exact: true })).toBeVisible();
  });

  await stage("reload: nothing is lost", async () => {
    const before = await stored(page);
    await page.reload();
    await expect(page.locator("#view-title")).toHaveText("Schreiben");
    await expect(rowOf(page, `w:${DOC}`)).toHaveAttribute("aria-selected", "true");   // the first file opens by itself
    await box.click();
    await box.press("ControlOrMeta+End");               // the editor draws only the visible lines
    await expect(box).toContainText(SENTENCE);
    await expect(box).toContainText("| **Summe** | 300 |");
    const after = await stored(page);
    expect(after.files).toEqual(before.files);
    expect(after.history).toEqual(before.history);
    expect(after.progress).toEqual(before.progress);
  });

  await stage("AI review against the mocked endpoint", async () => {
    await page.locator("#project-button").click();
    await page.getByLabel("Endpunkt", { exact: true }).fill("https://mock.example/v1");
    await page.getByLabel("API-Key", { exact: true }).fill(AI_KEY);
    await page.getByLabel("Modell", { exact: true }).fill("test");
    await page.getByRole("button", { name: "Speichern und testen" }).click();
    await expect(page.getByText("Gespeichert und getestet: test antwortet.")).toBeVisible();

    await nav(page, "Prüfen").click();
    await rowOf(page, "m:review").click();
    await page.locator("#file").selectOption(DOC);
    await page.getByRole("button", { name: "Starten", exact: true }).click();
    await expect(page.getByText("KI-Befunde im Fahrplan aktualisiert.")).toBeVisible();
    expect(requests).toHaveLength(1);
    expect(requests[0]).toContain(SENTENCE);

    await nav(page, "Fahrplan").click();
    await expect(page.getByText(/KI-Befund · Review/)).toContainText("Zeitersparnis ohne Zahl");
  });

  // The web version has no PDF or DOCX export: it offers single files and the whole project as downloads.
  await stage("export: single files and the whole project", async () => {
    const files = (await stored(page)).files;

    await nav(page, "Antrag geführt").click();
    const application = await download(page, page.getByRole("button", { name: "Als Markdown herunterladen" }));
    expect(application.name).toBe(APPLICATION);
    expect(application.text).toContain(TEXTS[0][2]);

    await page.locator("#project-button").click();
    const doc = await download(page, page.getByRole("button", { name: `${DOC} herunterladen` }));
    expect(doc.name).toBe(DOC);
    expect(doc.text).toBe(files[DOC]);
    expect(doc.text).toContain(SENTENCE);

    page.once("dialog", dialog => dialog.accept());     // open AI findings: the app asks first
    const project = await download(page, page.getByRole("button", { name: "Projekt herunterladen" }));
    expect(project.name).toMatch(/^fisi-projekt-\d{4}-\d{2}-\d{2}\.json$/);
    expect(project.text).not.toContain(AI_KEY);
    const backup = JSON.parse(project.text);
    expect(Object.fromEntries(backup.dateien.map(f => [f.path, f.text]))).toEqual(files);
    expect(files[DOC]).toContain(SENTENCE);
  });
});
