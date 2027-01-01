import { test, expect } from "@playwright/test";
import { openApp, seed } from "./helpers.mjs";

test("the preview starts closed, can pick a file and returns focus on a phone", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  await openApp(page);
  await seed(page, { files: { "test.md": "# Beispiel" } });
  const toggle = page.locator("#toggle-inspector");
  await expect(toggle).toHaveAttribute("aria-pressed", "false");
  await page.setViewportSize({ width: 390, height: 844 });
  await toggle.click();
  await expect(page.locator("#main")).toHaveJSProperty("inert", true);
  await page.locator("#insp-body select").selectOption("test.md");
  await expect(page.locator("#insp-body")).toContainText("Beispiel");
  await page.keyboard.press("Escape");
  await expect(toggle).toBeFocused();
  await expect(page.locator("#main")).toHaveJSProperty("inert", false);
});

test("mobile reference selection can return to the selected row", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await openApp(page);
  await page.goto("/?view=library");
  const row = page.locator(".list .row").nth(2);
  await row.click();
  await expect(page.locator(".list")).toBeHidden();
  await page.locator(".list-back").click();
  await expect(row).toBeFocused();
});

test("the editor links to headings outside fences and rejects duplicate file names", async ({ page }) => {
  await page.setViewportSize({ width: 1440, height: 900 });
  await openApp(page);
  await seed(page, { files: { "test.md": "# Anfang\n~~~\n# Code\n~~~\n## Ziel" } });
  await page.goto("/?view=write");
  const links = page.locator(".outline-links button");
  await expect(links).toHaveText(["Anfang", "Ziel"]);
  await links.last().click();
  await expect(page.locator(".cm-content")).toBeFocused();
  const create = page.getByRole("button", { name: "Neue Datei", exact: true });
  await create.click();
  const dialog = page.getByRole("dialog");
  await dialog.getByRole("textbox").fill("test");
  await dialog.getByRole("button", { name: "Datei anlegen" }).click();
  await expect(dialog.getByRole("alert")).toContainText("gibt es schon");
  await page.keyboard.press("Escape");
  await expect(create).toBeFocused();
  await create.click();
  await dialog.getByRole("textbox").fill("notizen");
  await dialog.getByRole("button", { name: "Datei anlegen" }).click();
  await expect(page.locator(".detail h2")).toHaveText("notizen.md");
  await page.locator('.row[data-id="w:test.md"]').click();
  await expect(page.locator(".cm-content")).toContainText("## Ziel");
});

test("the next step comes before the optional tool list on phones", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await openApp(page);
  await page.goto("/?view=phase%3Aantrag");
  const tools = page.locator("#phase-tools");
  const toggle = page.locator(".phase-menu");
  await expect(tools).toBeHidden();
  await toggle.click();
  await tools.getByRole("tab").nth(1).click();
  await expect(toggle).toHaveAttribute("aria-expanded", "false");
  await page.setViewportSize({ width: 1024, height: 768 });
  await expect(tools).toBeVisible();
  await expect(tools.getByRole("tab").nth(1)).toHaveAttribute("aria-selected", "true");
});
