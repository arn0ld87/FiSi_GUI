// The project file of the guide is its own kind in "Schreiben": listed as "Projektakte", no check runs on its own.
import { test, expect } from "@playwright/test";
import { akte, openApp, seed } from "./helpers.mjs";

const nav = (page, name) => page.getByRole("button", { name, exact: true });

test("editor: projektakte.md is listed as Projektakte and opens without a documentation check (#51)", async ({ page }) => {
  await openApp(page);
  // An open placeholder: the documentation check would flag it.
  await seed(page, { files: { "projektakte.md": `${akte()}\n[[OFFEN: Thema]]\n`, "notizen.md": "Text" } });
  await nav(page, "Schreiben").click();

  const row = name => page.getByRole("tab", { name: new RegExp(`^${name.replace(".", "\\.")}`) });
  await expect(row("projektakte.md")).toContainText("Projektakte");
  await expect(row("notizen.md")).toContainText("Dokumentation");

  await row("projektakte.md").click();
  await expect(page.getByRole("textbox", { name: "Text von projektakte.md" })).toContainText("Projektakte");
  await expect(page.getByRole("combobox")).toHaveValue("");
  await page.waitForTimeout(2000);                       // longer than the pause before a check starts
  await expect(page.getByRole("status")).toHaveText("");
  await expect(page.locator(".cm-lint-marker")).toHaveCount(0);

  // A check picked by hand runs at once, without waiting for the next keystroke; "nicht prüfen" clears it again.
  await page.getByRole("combobox").selectOption("check_doc");
  await expect(page.getByRole("status")).toContainText("Befund");
  await page.getByRole("combobox").selectOption("");
  await expect(page.getByRole("status")).toHaveText("");
});

test("editor: a check still running does not come back after \"nicht prüfen\" was chosen", async ({ page }) => {
  await openApp(page);
  await seed(page, { files: { "notizen.md": "# Notizen\n\n[[OFFEN: Thema]]\n", "projektakte.md": akte() } });
  await nav(page, "Schreiben").click();
  await page.getByRole("tab", { name: /^notizen\.md/ }).click();
  // The first check loads Python and takes a while: choose "nicht prüfen" while it runs.
  await expect(page.getByRole("status")).toHaveText("Wird geprüft …");
  await page.getByRole("combobox").selectOption("");
  await expect(page.getByRole("status")).toHaveText("");
  await page.waitForTimeout(8000);                       // the abandoned check has answered by now
  await expect(page.getByRole("status")).toHaveText("");
  await expect(page.locator(".cm-lint-marker")).toHaveCount(0);

  // The chosen check still works afterwards.
  await page.getByRole("combobox").selectOption("check_doc");
  await expect(page.getByRole("status")).toContainText("Befund");
});
