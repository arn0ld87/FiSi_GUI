// Local version: findings of a review with Claude Code reach the plan (#203). Claude Code is a stand-in, no AI runs.
import { chmod, mkdir, mkdtemp, realpath, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import { test, expect } from "@playwright/test";
import { startServer } from "./helpers.mjs";

const CLAUDE = String.raw`#!/usr/bin/env python3
# Stand-in for Claude Code: answers a review with one finding, no AI involved.
import json, sys
FENCE = chr(96) * 3   # three backticks, which would end this JavaScript string
args = sys.argv[1:]
if args[:2] == ["auth", "status"]:
    print(json.dumps({"loggedIn": True, "authMethod": "claude.ai", "storedClaudeAiLogin": True, "subscriptionType": "max"}))
    sys.exit(0)
row = {"kapitel": "Kosten", "zitat": "Summe 12", "zeile": 2, "befund": "Einheit fehlt", "hinweis": "Währung ergänzen", "prioritaet": "mittel"}
text = "Bitte prüfen."
if FENCE + "befunde" in args[args.index("--append-system-prompt") + 1]:
    text += "\n" + FENCE + "befunde\n" + json.dumps([row]) + "\n" + FENCE
print(json.dumps({"type": "system", "subtype": "init", "session_id": "s1", "model": "fake"}))
print(json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": text}]}}))
print(json.dumps({"type": "result", "is_error": False, "result": text, "session_id": "s1", "permission_denials": []}))
`;

test("local: a review that only reads creates a task, one that may change files does not", async ({ page }) => {
  const root = await realpath(await mkdtemp(path.join(tmpdir(), "fisi-browser-")));
  const claude = path.join(root, "claude"), project = path.join(root, "p");
  await mkdir(project);
  await writeFile(claude, CLAUDE);
  await chmod(claude, 0o755);
  await writeFile(path.join(project, "doku.md"), "# Kosten\nSumme 12\n");
  const { proc, url } = startServer(project, { FISI_CLAUDE_BIN: claude });
  try {
    const start = new URL(await url);
    await page.goto(start.href);
    await page.getByRole("button", { name: "Überspringen" }).click();
    await expect(page.getByRole("button", { name: "Überspringen" })).toHaveCount(0);   // saved
    await page.goto(start.origin + "/?mode=review");
    await page.locator("#file").selectOption("doku.md");
    await page.getByRole("radio", { name: "Dateien ändern" }).check();
    await page.getByRole("button", { name: "Starten", exact: true }).click();
    await expect(page.locator(".turn").last()).toContainText("Bitte prüfen.");
    await expect(page.getByRole("button", { name: "Starten", exact: true })).toBeEnabled();
    await expect(page.getByText("KI-Befunde im Fahrplan aktualisiert.")).toHaveCount(0);

    await page.getByRole("radio", { name: "Nur lesen" }).check();
    await page.getByRole("button", { name: "Starten", exact: true }).click();
    await expect(page.getByText("KI-Befunde im Fahrplan aktualisiert.")).toBeVisible();
    await expect(page.locator(".turn").last()).toHaveText(/Bitte prüfen\.$/);
    await page.goto(start.origin + "/");
    await page.getByText(/KI-Befund · Review/).click();
    await page.getByText("Zur Textstelle", { exact: true }).click();
    await expect(page.locator(".cm-content")).toContainText("Summe 12");
  } finally {
    proc.kill();
    await rm(root, { recursive: true, force: true });
  }
});
