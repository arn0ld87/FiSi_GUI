// A phone-sized viewport in both engines is useful; this is not a test on an actual iPhone.
import { test, expect } from "@playwright/test";
import { openApp, seed, stored } from "./helpers.mjs";

test("phone viewport: navigation, editing and persisted text", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await openApp(page);
  await seed(page, { files: { "entwurf.md": "Anfang" } });
  await page.locator("#toggle-sidebar").click();
  await expect(page.locator("#sidebar")).toBeVisible();
  await page.getByRole("button", { name: "Schreiben", exact: true }).click();
  const box = page.getByRole("textbox", { name: "Text von entwurf.md" });
  await expect(box).toBeVisible();
  await box.click();
  await box.press("ControlOrMeta+End");
  await box.pressSequentially(" und Ende");
  await expect.poll(async () => (await stored(page)).files["entwurf.md"]).toEqual("Anfang und Ende");
  await page.reload();
  await expect(box).toContainText("Anfang und Ende");
});
