// Screenshots of a few stable views. Baselines come from the Linux CI runner and only from Chromium.
// A first run without baselines fails and writes them into visual.spec.mjs-snapshots/ (uploaded by CI).
import { test, expect } from "@playwright/test";
import { akte, openApp, seed } from "./helpers.mjs";

const NOW = new Date("2026-03-02T09:00:00");            // countdowns and exam options depend on the day
const SIZES = [{ name: "desktop", width: 1280, height: 800 }, { name: "narrow", width: 680, height: 800 }];
const SHOT = { animations: "disabled", caret: "hide", maxDiffPixelRatio: 0.01 };
const PROGRESS = {
  gestartet: true, rollen: { antrag: "antrag.md", doku: "doku.md" }, erledigt: {}, schritte: {}, phasen: {},
  ausgeblendet: {}, laeufe: { antrag: null, doku: null }, weitere: {}, abgleich: [],
};
const FILES = {
  "projektakte.md": akte(),
  "antrag.md": "# Projektantrag\n\n## 4. Projektziel\n\n- Protokolle zentral sammeln\n",
  "doku.md": "# Projektdokumentation\n\n## Kosten\n\n| Posten | Betrag |\n|---|---|\n| Hardware | 100 |\n| Software | 200 |\n| **Summe** | 999 |\n",
};

const status = page => page.locator("#main .detail-inner [role=status]");
const VIEWS = [
  ["plan", page => expect(page.getByRole("region", { name: "Nächster Schritt" })).toBeVisible()],
  ["antrag-form", page => expect(status(page)).toContainText("Befund")],
  ["write", async page => {
    await expect(status(page)).toContainText("Befund");
    await page.locator(".cm-content").blur();           // the drawn cursor is not the native caret
  }],
  ["calc", page => expect(page.locator(".calc-result")).toContainText("9,64")],
  ["setup", page => expect(page.getByRole("heading", { name: "Deine Dateien", level: 2 })).toBeVisible()],
];

test.skip(({ browserName }) => browserName !== "chromium", "baselines exist for Chromium only");

for (const size of SIZES) {
  for (const [view, ready] of VIEWS) {
    test(`visual: ${view} at ${size.width} px`, async ({ page }) => {
      await page.setViewportSize({ width: size.width, height: size.height });
      await page.emulateMedia({ reducedMotion: "reduce" });
      // CodeMirror waits by the clock before it checks: with a fixed time the findings never come. Write shows no date.
      if (view !== "write") await page.clock.setFixedTime(NOW);
      await openApp(page);
      await seed(page, { files: FILES, progress: PROGRESS });
      await page.goto(`/?view=${encodeURIComponent(view)}`);
      await ready(page);
      await page.evaluate(async () => {
        await Promise.all([document.fonts.load("16px Archivo"), document.fonts.load("16px 'Geist Mono'")]);
        await document.fonts.ready;
      });
      await expect(page).toHaveScreenshot(`${view}-${size.name}.png`, {
        ...SHOT,
        mask: [page.getByText(/^Regelstand:/)],         // changes with every release of the skill
      });
    });
  }
}
