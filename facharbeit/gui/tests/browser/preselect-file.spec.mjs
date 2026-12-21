// The top bar shows the fixed file of a phase (issue #50).
import { test, expect } from "@playwright/test";
import { openApp, seed } from "./helpers.mjs";

const progress = rollen => ({
  gestartet: true, rollen, erledigt: {}, schritte: {}, phasen: {},
  ausgeblendet: {}, laeufe: { antrag: null, doku: null }, weitere: {}, abgleich: [],
});
const nav = (page, name) => page.getByRole("button", { name, exact: true });
const topFile = page => page.locator("#file");

test("role chooser: Übernehmen shows the file in the top bar at once", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { "antrag.md": "# Antrag", "doku.md": "# Doku" }, progress: progress({ antrag: "", doku: "" }) });
  await nav(page, "Antrag").click();
  await expect(topFile(page)).toHaveValue("");
  await page.locator("#rolle-antrag select").selectOption("antrag.md");
  await page.getByRole("button", { name: "Übernehmen" }).click();
  await expect(topFile(page)).toHaveValue("antrag.md");
});

test("opening the check phase preselects the documentation; a hand pick stays in the phase", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { "antrag.md": "# Antrag", "doku.md": "# Doku", "notiz.md": "Notiz" }, progress: progress({ antrag: "antrag.md", doku: "doku.md" }) });
  await nav(page, "Prüfen").click();
  await expect(topFile(page)).toHaveValue("doku.md");

  await topFile(page).selectOption("notiz.md");
  await page.locator("#row-a-check_doc").click();    // "Dokument prüfen", same phase
  await expect(topFile(page)).toHaveValue("notiz.md");

  await nav(page, "Antrag").click();
  await expect(topFile(page)).toHaveValue("antrag.md");
});

test("a preselected file leaves with its phase, but not once the user picked it by hand", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { "doku.md": "# Doku", "notiz.md": "Notiz" }, progress: progress({ antrag: "", doku: "doku.md" }) });
  await nav(page, "Prüfen").click();
  await expect(topFile(page)).toHaveValue("doku.md");
  await nav(page, "Antrag").click();                    // no application fixed: the documentation must not stay
  await expect(topFile(page)).toHaveValue("");

  await nav(page, "Prüfen").click();
  await expect(topFile(page)).toHaveValue("doku.md");
  await topFile(page).selectOption("notiz.md");
  await topFile(page).selectOption("doku.md");          // the same file again, this time by hand
  await nav(page, "Antrag").click();
  await expect(topFile(page)).toHaveValue("doku.md");
});
