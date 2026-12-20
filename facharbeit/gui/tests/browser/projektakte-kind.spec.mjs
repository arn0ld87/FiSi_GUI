// The project file of the guide is its own kind in "Schreiben": listed as "Projektakte", no check runs on its own.
import { test, expect } from "@playwright/test";
import { openApp, seed } from "./helpers.mjs";

const nav = (page, name) => page.getByRole("button", { name, exact: true });

test("editor: projektakte.md is listed as Projektakte and opens without a documentation check (#51)", async ({ page }) => {
  await openApp(page);
  // An open placeholder: the documentation check would flag it.
  await seed(page, { files: { "projektakte.md": "# Projektakte\n\n[[OFFEN: Thema]]\n", "notizen.md": "Text" } });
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
