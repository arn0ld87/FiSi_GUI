// Local version (python server): progress belongs to the project folder it was made in (#44).
import { mkdtemp, mkdir, readFile, realpath, writeFile, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import { test, expect } from "@playwright/test";
import { setChamber, startServer } from "./helpers.mjs";

const progressOf = async dir => JSON.parse(await readFile(path.join(dir, ".fisi-verlauf", "fortschritt.json"), "utf8"));

test("local: ticking in project A, then switching to empty folder B, leaves each project its own progress (#44)", async ({ page }) => {
  const root = await realpath(await mkdtemp(path.join(tmpdir(), "fisi-browser-")));   // the server shows resolved paths
  const a = path.join(root, "a");
  const b = path.join(root, "b");
  await mkdir(a);
  await mkdir(b);
  await writeFile(path.join(a, "antrag.md"), "# Antrag\n");
  const { proc, url } = startServer(a);
  try {
    await page.goto(await url);
    await setChamber(page);
    await page.getByRole("button", { name: "Antrag", exact: true }).click();
    await expect(page.getByRole("heading", { name: "Mit Claude" })).toBeVisible();
    const mindest = page.getByRole("checkbox", { name: /^Pflicht Mindestinhalt nach Prüfungsverordnung/ });
    await mindest.check();
    await expect.poll(async () => Object.keys((await progressOf(a)).erledigt)).toEqual(["a11386cb9325"]);

    await page.locator("#project-button").click()          // sidebar button for the project folder;
    await page.getByRole("textbox", { name: "Pfad des Projektordners" }).fill(b);
    await page.getByRole("button", { name: "Ordner übernehmen" }).click();
    await expect(page.getByText(`Projektordner: ${b}`)).toBeVisible();

    await page.getByRole("button", { name: "Antrag", exact: true }).click();
    await expect(page.getByRole("heading", { name: /^Checkliste 0 von \d+ abgehakt/ })).toBeVisible();
    await expect(page.getByRole("checkbox", { name: /^Pflicht Mindestinhalt nach Prüfungsverordnung/ })).not.toBeChecked();

    // B has no progress file yet. WebKit can finish the click before the server creates it.
    const saved = page.waitForResponse(r => r.url().endsWith("/api/progress") && r.request().method() === "POST");
    await page.getByRole("checkbox", { name: /^Pflicht Alle Felder des Portalformulars/ }).check();
    expect((await saved).ok()).toBe(true);
    expect(Object.keys((await progressOf(b)).erledigt)).toEqual(["07b9a3070616"]);
    expect(Object.keys((await progressOf(a)).erledigt)).toEqual(["a11386cb9325"]);
  } finally {
    proc.kill();
    await rm(root, { recursive: true, force: true });
  }
});

test("local: writing saves into the folder, and a file changed meanwhile is not overwritten", async ({ page }) => {
  const root = await realpath(await mkdtemp(path.join(tmpdir(), "fisi-browser-")));
  const file = path.join(root, "doku.md");
  await writeFile(file, "# 1 Einleitung\n");
  const { proc, url } = startServer(root);
  try {
    await page.goto(await url);
    await setChamber(page);
    await page.getByRole("button", { name: "Schreiben", exact: true }).click();
    const text = page.getByRole("textbox", { name: "Text von doku.md" });
    await text.click();
    await page.keyboard.press("ControlOrMeta+End");
    await page.keyboard.type("Mein Satz.");
    await expect.poll(() => readFile(file, "utf8")).toContain("Mein Satz.");

    await writeFile(file, "von Claude\n");
    await page.keyboard.type(" Noch einer.");
    await expect(page.getByText("wurde inzwischen außerhalb dieser Ansicht geändert")).toBeVisible();
    expect(await readFile(file, "utf8")).toBe("von Claude\n");
    await page.getByRole("button", { name: "Meinen Text speichern" }).click();
    await expect.poll(() => readFile(file, "utf8")).toContain("Mein Satz. Noch einer.");

    await page.getByRole("button", { name: "Rechner", exact: true }).click();
    await expect(page.locator(".calc-result table").first()).toBeVisible();
  } finally {
    proc.kill();
    await rm(root, { recursive: true, force: true });
  }
});
