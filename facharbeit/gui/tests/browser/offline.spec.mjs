import { test, expect } from "@playwright/test";

test("offline mode hides AI setup and exposes no API run methods", async ({ page }) => {
  await page.route("/", async route => {
    const response = await route.fetch();
    const body = (await response.text()).replace("</head>", '<meta name="fisi-offline" content="true"></head>');
    await route.fulfill({ response, body });
  });
  await page.goto("/");
  await expect(page.locator("#ai-note")).toBeVisible();
  expect(await page.evaluate(async () => {
    const { createBackend } = await import("/backend/browser.js");
    const backend = createBackend();
    return [backend.can.ai, "startRun" in backend, "aiSettings" in backend, (await backend.state()).claude];
  })).toEqual([false, false, false, null]);
});
