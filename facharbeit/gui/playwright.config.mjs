// Browser tests of the web version (dev only, not shipped). Run from this folder: npx playwright test
import { defineConfig } from "@playwright/test";

const PORT = 8765;

export default defineConfig({
  testDir: "tests/browser",
  testMatch: "*.spec.mjs",
  timeout: 90_000,                       // calculators load Pyodide on first use
  expect: { timeout: 45_000 },
  fullyParallel: false,
  workers: 1,
  retries: 0,
  reporter: [["list"], ["html", { open: "never", outputFolder: "playwright-report" }]],
  outputDir: "test-results",
  use: { baseURL: `http://127.0.0.1:${PORT}`, trace: "retain-on-failure", locale: "de-DE" },
  projects: [{ name: "chromium", use: { browserName: "chromium" } },
    { name: "webkit", use: { browserName: "webkit" } }],
  webServer: {
    // Builds the static web version and serves it; same command a developer uses by hand.
    command: `python3 build_web.py --serve ${PORT}`,
    url: `http://127.0.0.1:${PORT}/`,
    reuseExistingServer: !process.env.CI,
    timeout: 180_000,
    stderr: "ignore",
  },
});
