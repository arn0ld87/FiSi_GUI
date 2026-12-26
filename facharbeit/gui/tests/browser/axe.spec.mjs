// Automated accessibility rules (axe-core, WCAG 2.0 and 2.1, A and AA) on every view with a small sample project.
// The app has one theme only (dark, "color-scheme: dark"), so there is no second pass for a light one.
import AxeBuilder from "@axe-core/playwright";
import { test, expect } from "@playwright/test";
import { akte, openApp, seed } from "./helpers.mjs";

const TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"];
const SAMPLE = {
  files: {
    "projektakte.md": akte(),
    "antrag.md": "# Projektantrag\n\n## 4. Projektziel\n\n- Protokolle zentral sammeln\n",
    "doku.md": "# Projektdokumentation\n\n## Kosten\n\n| Posten | Betrag |\n|---|---|\n| Hardware | 100 |\n| Software | 200 |\n| **Summe** | 999 |\n",
  },
  progress: {
    gestartet: true, rollen: { antrag: "antrag.md", doku: "doku.md" }, erledigt: {}, schritte: {}, phasen: {},
    ausgeblendet: {}, laeufe: { antrag: null, doku: null }, weitere: {}, abgleich: [],
  },
  history: [{
    id: "lauf-1", art: "script", zeit: "2026-03-01T10:00:00", key: "check_doc", label: "Dokument prüfen", datei: "doku.md",
    exit_code: 1, kurz: "1 Befund",
    result: { cmd: ["check_doc.py"], action: "check_doc", exit_code: 1, meaning: "Befunde", stdout: "", stderr: "",
      report: { befunde: [{ gewicht: "immer", befund: "Summe stimmt nicht", zeile: 9 }] } },
  }],
};

// Each view with what shows that it has finished drawing.
const phase = key => [`phase:${key}`, page => expect(page.locator("#main .step-list")).toBeVisible()];
const VIEWS = [
  ["plan", page => expect(page.getByRole("region", { name: "Nächster Schritt" })).toBeVisible()],
  ...["antrag", "durchfuehrung", "doku", "pruefen", "abgabe", "fachgespraech"].map(phase),
  ["antrag-form", page => expect(page.locator("#main .detail-inner [role=status]")).toContainText("Befund")],
  ["write", async page => {
    await expect(page.locator(".cm-content")).toBeVisible();
    await expect(page.locator("#main .detail-inner [role=status]")).toContainText("Befund");
  }],
  ["calc", async page => {
    await expect(page.locator(".calc-result")).toContainText("Monate");
  }],
  ["templates", async page => {
    await expect(page.locator("#main .reader")).not.toBeEmpty();
    await expect(page.locator("#main .reader")).not.toContainText("Vorlage wird geladen");
  }],
  ["library", async page => {
    await expect(page.locator("#main .reader .md")).not.toBeEmpty();
    await expect(page.locator("#main .reader .md")).not.toContainText("Wird geladen");
  }],
  ["history", page => expect(page.locator("#main .result-head")).toBeVisible()],
  ["setup", page => expect(page.getByRole("heading", { name: "Deine Dateien", level: 2 })).toBeVisible()],
];

for (const [view, ready] of VIEWS) {
  test(`axe: ${view} has no serious or critical violation`, async ({ page }) => {
    await page.emulateMedia({ reducedMotion: "reduce" });   // no colour read in the middle of a transition
    await openApp(page);
    await seed(page, SAMPLE);
    await page.goto(`/?view=${encodeURIComponent(view)}`);
    await ready(page);

    const { violations } = await new AxeBuilder({ page }).withTags(TAGS).analyze();
    const serious = violations.filter(v => ["serious", "critical"].includes(v.impact))
      .flatMap(v => v.nodes.map(n => `${view}: ${v.id} (${v.impact}) at ${n.target.flat().join(" >> ")}`));
    expect(serious, serious.join("\n")).toEqual([]);
  });
}
