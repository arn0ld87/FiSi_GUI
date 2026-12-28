// Before and after an export: parts, target, and whether the built file still fits its inputs (#235). Pandoc is a stand-in.
import { chmod, mkdir, mkdtemp, realpath, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import { test, expect } from "@playwright/test";
import { setChamber, startServer } from "./helpers.mjs";

test("the export names its parts, and an old file is called outdated", async ({ page }) => {
  const root = await realpath(await mkdtemp(path.join(tmpdir(), "fisi-export-state-")));
  const project = path.join(root, "projekt");
  await mkdir(project);
  await writeFile(path.join(project, "doku.md"), "# 1 Einleitung\n\nText.\n\n# Kundendokumentation\n\nHilfe.\n");
  await writeFile(path.join(project, "antrag.pdf"), "%PDF-1.4\n");
  await writeFile(path.join(project, "doku.pdf"), "%PDF-1.4\n");
  await writeFile(path.join(root, "pandoc"), '#!/bin/bash\nwhile [ $# -gt 0 ]; do [ "$1" = -o ] && echo "<html>" > "$2"; shift; done\n');
  await chmod(path.join(root, "pandoc"), 0o755);
  const { proc, url } = startServer(project, { PATH: `${root}:${process.env.PATH}` });
  try {
    const start = new URL(await url);
    await page.goto(start.href);
    await setChamber(page);
    await page.goto(start.origin + "/?view=phase:abgabe");
    const open = () => page.getByRole("tab", { name: /^Exportieren|Dokument exportieren|Export/ }).first().click();
    await open();
    await page.locator("#file").selectOption("doku.md");
    const plan = page.getByRole("region", { name: "Was gebaut wird" });
    await expect(plan).toContainText("Ziel: doku.pdf");
    await expect(plan.locator("tr", { hasText: "Genehmigter Antrag" })).toContainText("IHK zu Leipzig verlangt diesen Teil");
    await expect(plan).toContainText("Aktualität unbekannt: doku.pdf");       // a file from elsewhere is never "current"
    await page.locator('[name="antrag_pdf"]').selectOption("antrag.pdf");
    await expect(plan.locator("tr", { hasText: "Genehmigter Antrag" })).toContainText("antrag.pdf");

    await page.locator('[name="format"][value="html"]').check({ force: true });
    await expect(plan).toContainText("Ziel: doku.html");
    await page.getByRole("button", { name: "Exportieren", exact: true }).click();
    await page.getByRole("button", { name: "Trotzdem exportieren" }).click();
    await expect(page.getByText("Passt zum Stand der Eingaben: doku.html").first()).toBeVisible({ timeout: 20_000 });
    await writeFile(path.join(project, "doku.md"), "# 1 Einleitung\n\nNeuer Text.\n");
    await page.reload();
    await open();
    await page.locator("#file").selectOption("doku.md");
    await page.locator('[name="format"][value="html"]').check({ force: true });
    await expect(plan).toContainText("Veraltet: doku.html");
  } finally {
    proc.kill();
    await rm(root, { recursive: true, force: true });
  }
});
