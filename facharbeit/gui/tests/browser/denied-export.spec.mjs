// A run that was not allowed to start export.sh hands over to the local export (#233). Claude Code is a stand-in, no AI runs.
import { chmod, mkdir, mkdtemp, realpath, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import path from "node:path";
import { test, expect } from "@playwright/test";
import { setChamber, startServer } from "./helpers.mjs";

const CLAUDE = String.raw`#!/usr/bin/env python3
import json, sys
if sys.argv[1:3] == ["auth", "status"]:
    print(json.dumps({"loggedIn": True, "authMethod": "claude.ai", "storedClaudeAiLogin": True, "subscriptionType": "max"}))
    sys.exit(0)
command = "TOC=0 LOF=1 FORCE=1 KURZTITEL='Mein Titel' bash /skill/scripts/export.sh doku.md docx"
print(json.dumps({"type": "system", "subtype": "init", "session_id": "s1", "model": "fake"}))
print(json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": "Der Export lief nicht."}]}}))
print(json.dumps({"type": "result", "is_error": False, "result": "fertig", "session_id": "s1",
                  "permission_denials": [{"tool_name": "Bash", "tool_input": {"command": command}}]}))
`;

test("a denied export leads to the local export with the same file and settings", async ({ page }) => {
  const root = await realpath(await mkdtemp(path.join(tmpdir(), "fisi-denied-export-")));
  const project = path.join(root, "projekt"), claude = path.join(root, "claude");
  await mkdir(project);
  await writeFile(claude, CLAUDE);
  await chmod(claude, 0o755);
  await writeFile(path.join(project, "doku.md"), "# Kosten\nSumme 12\n");
  await writeFile(path.join(project, "doku.docx"), "alt");
  const { proc, url } = startServer(project, { FISI_CLAUDE_BIN: claude });
  try {
    const start = new URL(await url);
    await page.goto(start.href);
    await setChamber(page);
    await page.goto(start.origin + "/?mode=export");
    await page.locator("#file").selectOption("doku.md");
    await page.getByRole("button", { name: "Starten", exact: true }).click();
    await expect(page.getByText("Eine vorhandene Ausgabedatei kann also älter sein.")).toBeVisible();
    await page.getByRole("button", { name: "Lokal exportieren" }).click();
    await expect(page.getByRole("button", { name: "Exportieren", exact: true })).toBeVisible();
    await expect(page.locator("#file")).toHaveValue("doku.md");
    await expect(page.locator('[name="format"][value="docx"]')).toBeChecked();
    await expect(page.locator('[name="toc"]')).toHaveValue("0");
    await expect(page.locator('[name="kurztitel"]')).toHaveValue("Mein Titel");
    await expect(page.locator('[name="lof"]')).toBeChecked();
    await expect(page.locator('[name="force"]')).not.toBeChecked();
  } finally {
    proc.kill();
    await rm(root, { recursive: true, force: true });
  }
});
