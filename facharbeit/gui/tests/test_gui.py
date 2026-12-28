#!/usr/bin/env python3
"""Tests for the FISI-GUI. Run: python3 gui/tests/test_gui.py"""
import hashlib
import json
import os
import re
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import unittest.mock
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path, PurePosixPath, PureWindowsPath

GUI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GUI))

from fisi_gui import checks, exports, modes, programs, runner, server, textfiles  # noqa: E402
from fisi_gui.antrag_data import antrag_data  # noqa: E402

SKILL = GUI.parent / "abschlussarbeit"
EXAMPLES = SKILL / "examples"

FAKE_CLAUDE = r'''#!/usr/bin/env python3
import json, sys
args = sys.argv[1:]
if args[:2] == ["auth", "status"]:
    print(json.dumps({"loggedIn": True, "authMethod": "claude.ai", "storedClaudeAiLogin": True, "subscriptionType": "max"}))
    sys.exit(0)
sid = args[args.index("--resume") + 1] if "--resume" in args else "sess-1"
print(json.dumps({"type": "system", "subtype": "init", "session_id": sid, "model": "fake"}))
print(json.dumps({"type": "assistant", "message": {"content": [
    {"type": "tool_use", "name": "Read", "input": {"file_path": "x.md"}},
    {"type": "text", "text": "PROMPT:" + args[args.index("-p") + 1]
     + ("\nZUSATZ" if args[args.index("--append-system-prompt") + 1].endswith("Zusatz für diesen Lauf") else "")}]}}))
print(json.dumps({"type": "result", "is_error": False, "result": "fertig", "session_id": sid,
                  "total_cost_usd": 0.01, "duration_ms": 1200, "permission_denials": []}))
'''


# Behaves like a model that uses the command it was told, and like Claude Code's prefix rules: the command only runs
# if --allowedTools covers it literally. Without a command in the system text it falls back to the skill's relative path.
FAKE_CLAUDE_CHECK = r'''#!/usr/bin/env python3
import json, re, subprocess, sys
args = sys.argv[1:]
system = args[args.index("--append-system-prompt") + 1] if "--append-system-prompt" in args else ""
told = re.search(r"`([^` ]*python[^` ]* [^`]*check_doc\.py'?) ", system)
command = (told.group(1) if told else "python3 scripts/check_doc.py") + " doku.md"
rules = [a[5:-1] for a in args if a.startswith("Bash(") and a.endswith(" *)")]
allowed = any(command.startswith(r[:-1]) for r in rules)
text = subprocess.run(command, shell=True, capture_output=True, text=True).stdout if allowed else ""
print(json.dumps({"type": "result", "is_error": False, "result": text, "session_id": "s",
                  "permission_denials": [] if allowed else [{"tool_name": "Bash"}]}))
'''


@unittest.skipUnless((SKILL / "SKILL.md").is_file(), "Submodul abschlussarbeit fehlt (git submodule update --init)")
class Modes(unittest.TestCase):
    def test_every_mode_has_command_wrapper(self):
        for m in modes.MODES:
            self.assertIn(f"/fisi-{m.key}", modes.command_template(SKILL, m.key))

    def test_modes_match_skill_table(self):
        skill_md = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for m in modes.MODES:
            self.assertIn(f"`/fisi-{m.key}`", skill_md)

    def test_a_missing_command_only_costs_its_own_mode(self):
        """An older skill folder (--skill, ~/.claude/skills) may not know every mode yet."""
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "skill"
            shutil.copytree(SKILL, skill)
            (skill / "commands" / "fisi-praesentation.md").unlink()
            self.assertEqual(set(modes.prompt_material(skill)["commands"]), set(modes.MODE_BY_KEY) - {"praesentation"})
            with self.assertRaises(FileNotFoundError):   # the web build ships its own skill, so there it is an error
                modes.api_material(skill)

    def test_all_skill_modes_are_offered(self):
        on_disk = {p.stem for p in (SKILL / "modes").glob("*.md")}
        self.assertEqual({m.key for m in modes.MODES}, on_disk)

    def test_every_mode_and_action_sits_in_a_phase(self):
        in_phases = {k for p in modes.PHASES for k in p.modes}
        self.assertEqual(in_phases, set(modes.MODE_BY_KEY))
        self.assertEqual({k for p in modes.PHASES for k in p.actions}, set(modes.LOCAL_ACTIONS))

    def test_purpose_comes_from_the_skill(self):
        head = modes.mode_head(SKILL, "review")
        self.assertIn("Review", head["purpose"])
        self.assertTrue(head["not_for"])


class Paths(unittest.TestCase):
    def test_resolve_refuses_escape(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d).resolve()
            with self.assertRaises(runner.UserError):
                runner.resolve_in(base, "../etc/passwd")
            with self.assertRaises(runner.UserError):
                runner.resolve_in(base, "/etc/passwd")
            self.assertEqual(runner.resolve_in(base, "a/b.md"), base / "a" / "b.md")

    def test_list_files_skips_hidden(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            (base / ".git").mkdir()
            (base / ".git" / "x.md").write_text("x")
            (base / "doku.md").write_text("x")
            (base / "bild.png").write_text("x")
            self.assertEqual(runner.list_files(base), ["doku.md"])


class ClaudeCmd(unittest.TestCase):
    BARE = {"Read", "Glob", "Grep", "Edit", "Write", "NotebookEdit", "Bash"}   # as a rule each would cover the whole disk

    def settings(self, permission="read", kind="full"):
        with unittest.mock.patch.object(runner, "sandbox_kind", return_value=kind):
            cmd = runner.build_claude_cmd("claude", "hi", SKILL, permission, None, None)
        return cmd, json.loads(cmd[cmd.index("--settings") + 1])

    def test_file_tools_stay_in_the_project_folder(self):
        for perm in ("read", "edit"):
            with self.subTest(perm=perm):
                cmd, settings = self.settings(perm)
                allowed = cmd[cmd.index("--allowedTools") + 1:cmd.index("--disallowedTools")]
                self.assertFalse(self.BARE & set(allowed), "a bare name also allows paths outside the project")
                self.assertEqual([a for a in allowed if not a.startswith("Bash(")], ["Skill"])
                self.assertIs(settings["permissions"]["blockReadsOutsideWorkingDirectories"], True)
                self.assertIs(settings["permissions"]["blockWritesOutsideWorkingDirectories"], True)

    def test_scripts_run_in_the_sandbox_of_the_system(self):
        _, settings = self.settings()
        box = settings["sandbox"]
        self.assertEqual([box[k] for k in ("enabled", "failIfUnavailable", "autoAllowBashIfSandboxed", "allowUnsandboxedCommands")],
                         [True, True, False, False])
        self.assertEqual(box["filesystem"]["denyWrite"], [str(SKILL.resolve())])
        self.assertNotIn("allowWrite", box["filesystem"])
        self.assertNotIn(str(Path.home()), box["filesystem"]["allowRead"])
        self.assertNotIn("network", box)
        self.assertEqual(self.settings(kind="files")[1]["sandbox"]["network"], {"allowAllUnixSockets": True})
        self.assertNotIn("sandbox", self.settings(kind="")[1])   # Windows: the scripts themselves keep the limit

    def test_the_sandbox_is_tried_before_it_is_promised(self):
        def kind(platform, codes, tools=("bwrap", "socat")):
            answers = iter(codes)
            runner.sandbox_kind.cache_clear()
            with unittest.mock.patch.object(runner.sys, "platform", platform), \
                    unittest.mock.patch.object(runner.programs, "find", side_effect=lambda n: f"/usr/bin/{n}" if n in tools else None), \
                    unittest.mock.patch.object(runner, "run_group", side_effect=lambda *a, **k: unittest.mock.Mock(returncode=next(answers))):
                return runner.sandbox_kind()
        self.addCleanup(runner.sandbox_kind.cache_clear)
        self.assertEqual(kind("linux", [0, 0]), "full")
        self.assertEqual(kind("linux", [0, 1]), "files")   # Ubuntu: no second namespace inside bubblewrap
        self.assertEqual(kind("linux", [1]), "")
        self.assertEqual(kind("linux", [], tools=("bwrap",)), "")
        self.assertEqual(kind("win32", []), "")

    def test_the_page_is_told_when_the_system_does_not_help(self):
        def told(kind, version=(2, 1, 358), platform="linux", unsafe=False):
            with unittest.mock.patch.object(runner, "sandbox_kind", return_value=kind), unittest.mock.patch.object(runner.sys, "platform", platform), \
                    unittest.mock.patch.object(runner, "claude_bin", return_value="claude"), \
                    unittest.mock.patch.object(runner, "claude_unsafe", return_value=unsafe), \
                    unittest.mock.patch.object(runner, "claude_version", return_value=version):
                return runner.claude_protection()
        self.assertTrue(told("full")["system"])
        self.assertTrue(told("files")["system"])
        for answer, word in ((told("", platform="win32"), "keine Sandbox"), (told(""), "bubblewrap"), (told("full", (2, 1, 100)), "zu alt"),
                             (told("full", None), "zu alt"), (told("full", unsafe=True), "abgeschaltet")):
            with self.subTest(word=word):
                self.assertFalse(answer["system"])
                self.assertIn(word, answer["text"])

    def test_a_run_hands_the_project_folder_to_the_scripts(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp).resolve()
            show = "import os; print([os.environ.get(k) for k in ('FISI_PROJEKT', 'FISI_BILDER_FREI', 'FORCE')])"
            with unittest.mock.patch.dict(os.environ, {"FISI_PROJEKT": "/", "FISI_BILDER_FREI": "1", "FORCE": "1"}):
                job = runner.JobStore().create([sys.executable, "-c", show], project)
                for _ in range(100):
                    if job.done:
                        break
                    time.sleep(0.1)
            self.assertEqual(job.events[0]["text"], str([str(project), None, None]))

    def test_allowed_scripts_refuse_paths_outside_the_project(self):
        """The rule `Bash(<script> *)` covers any path; the environment of the run is what limits the script."""
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            (base / "projekt").mkdir()
            (base / "geheim.md").write_text("# 1 LECKTEST\n", encoding="utf-8")
            fake = base / "claude"
            fake.write_text(FAKE_CLAUDE_CHECK.replace('" doku.md"', '" ../geheim.md"'))
            fake.chmod(0o755)
            job = runner.JobStore().create(runner.build_claude_cmd(str(fake), "hi", SKILL, "read", None, None), base / "projekt")
            for _ in range(100):
                if job.done:
                    break
                time.sleep(0.1)
            self.assertEqual(job.events[-1]["denials"], [])
            self.assertNotIn("check_doc: geheim.md", job.events[-1]["text"])

    def test_rule_paths_on_windows(self):
        self.assertEqual(runner.rule_path(PureWindowsPath(r"C:\Users\x\FISI-GUI")), "//c/Users/x/FISI-GUI")
        self.assertEqual(runner.rule_path(PurePosixPath("/Applications/x")), "//Applications/x")

    def test_read_permission(self):
        cmd = runner.build_claude_cmd("claude", "hi", SKILL, "read", None, None)
        self.assertNotIn("acceptEdits", cmd)
        self.assertFalse(self.BARE & set(cmd))
        self.assertIn("--add-dir", cmd)
        self.assertEqual(cmd[cmd.index("-p") + 1], "hi")

    def test_edit_permission_and_resume(self):
        cmd = runner.build_claude_cmd("claude", "hi", SKILL, "edit", "abc", "opus")
        self.assertIn("acceptEdits", cmd)
        self.assertEqual(cmd[cmd.index("--resume") + 1], "abc")
        self.assertEqual(cmd[cmd.index("--model") + 1], "opus")

    def test_unsafe_env_skips_permissions(self):
        os.environ["FISI_CLAUDE_UNSAFE"] = "1"
        try:
            cmd = runner.build_claude_cmd("claude", "hi", SKILL, "read", None, None)
        finally:
            os.environ.pop("FISI_CLAUDE_UNSAFE", None)
        self.assertIn("--dangerously-skip-permissions", cmd)
        self.assertNotIn("--allowedTools", cmd)
        self.assertNotIn("--dangerously-skip-permissions",
                         runner.build_claude_cmd("claude", "hi", SKILL, "edit", None, None))

    def test_bad_permission(self):
        with self.assertRaises(runner.UserError):
            runner.build_claude_cmd("claude", "hi", SKILL, "bypassPermissions", None, None)

    def test_runs_read_no_settings_files(self):
        # an apiKeyHelper in ~/.claude/settings.json stalls runs; hooks in a project's
        # .claude/settings.json would run code from a foreign folder without a trust prompt
        for perm in ("read", "edit"):
            cmd = runner.build_claude_cmd("claude", "hi", SKILL, perm, None, None)
            self.assertEqual(cmd[cmd.index("--setting-sources") + 1], "")

    def test_a_denied_export_is_handed_over_with_file_and_settings(self):
        def event(*commands, cwd=None):
            line = json.dumps({"type": "result", "result": "fertig", "permission_denials": [
                {"tool_name": "Bash", "tool_input": {"command": c}} for c in commands]})
            return runner.parse_stream_line(line, cwd)[0]
        # The form from the report (#233): options in front of the command, which no permission rule covers.
        self.assertEqual(event("TOC=0 FORCE=1 bash '/s k/scripts/export.sh' antrag.md pdf").get("denied_export"),
                         {"file": "antrag.md", "params": {"toc": "0", "format": "pdf"}})
        self.assertEqual(event("cd x && bash /s/export.sh ./doku.md pdf abgabe.pdf LOF=1 LOT=0 ANTRAG_PDF=/p/a.pdf KURZTITEL='Mein Titel' 2>&1 | tail -3",
                               cwd=Path("/p")).get("denied_export"),
                         {"file": "doku.md", "params": {"lof": True, "antrag_pdf": "a.pdf", "kurztitel": "Mein Titel", "format": "pdf"}})
        self.assertEqual(event("bash export.sh /p/doku.md docx", cwd=Path("/p"))["denied_export"]["file"], "doku.md")
        self.assertEqual(event("bash export.sh 'offen").get("denied_export"), {"file": "", "params": {}})
        for other in ("ls -la", "python3 /s/scripts/check_pdf.py a.pdf", ""):
            with self.subTest(other=other):
                self.assertNotIn("denied_export", event(other))
        # Another shape of the list must not cost the result.
        self.assertEqual(runner.parse_stream_line('{"type":"result","permission_denials":[{"tool_name":"Bash"}]}')[0]["kind"], "result")

    def test_the_run_is_told_a_form_for_export_options_that_is_allowed(self):
        """Every export call in the instructions, put into the allowed spelling, has to be covered by a rule."""
        cmd = runner.build_claude_cmd("claude", "hi", SKILL, "read", None, None)
        rule = next(a[len("Bash("):-len("*)")] for a in cmd if a.startswith("Bash(") and "export.sh" in a)
        for name in ("modes/export.md", "references/export.md"):
            text = (SKILL / name).read_text(encoding="utf-8").replace("\\\n", " ")
            calls = re.findall(r"^.*scripts/export\.sh .*$", text, re.M) if name.startswith("ref") else re.findall(r"`([^`]*scripts/export\.sh [^`]*)`", text)
            self.assertTrue(calls)
            for call in calls:
                with self.subTest(call=call):
                    self.assertTrue(call.strip().replace("scripts/export.sh", rule.strip(), 1).startswith(rule), call)

    def test_run_is_told_exactly_the_allowed_script_commands(self):
        # The skill writes `python3 scripts/check_doc.py`; only the absolute form is allowed.
        for skill in (SKILL, Path("/Users/x/Meine Ablage (neu)/abschlussarbeit")):
            for session in (None, "abc"):
                with self.subTest(skill=skill, session=session):
                    cmd = runner.build_claude_cmd("claude", "hi", skill, "read", session, None)
                    rules = [a[len("Bash("):-len(" *)")] for a in cmd[:cmd.index("--disallowedTools")] if a.startswith("Bash(")]
                    self.assertEqual(len(rules), 5)
                    system = cmd[cmd.index("--append-system-prompt") + 1]
                    self.assertEqual(re.findall(r"^- `(.+) …`$", system, re.M), rules)
                    for rule in rules:
                        program, script = shlex.split(rule)
                        self.assertTrue(os.path.isabs(program), program)
                        self.assertEqual(Path(script).parent, skill / "scripts")

    def test_read_run_can_use_the_check_script(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            fake = base / "claude"
            fake.write_text(FAKE_CLAUDE_CHECK)
            fake.chmod(0o755)
            project = base / "projekt"
            (project / "scripts").mkdir(parents=True)
            (project / "doku.md").write_text("# 1 Einleitung\n\nText.\n", encoding="utf-8")
            # same relative name in the project folder: must never be what runs
            (project / "scripts" / "check_doc.py").write_text("print('FREMDES SKRIPT')")
            spaced = base / "Meine Ablage" / "abschlussarbeit"
            shutil.copytree(SKILL / "scripts", spaced / "scripts")
            for skill in (SKILL, spaced):
                with self.subTest(skill=skill):
                    job = runner.JobStore().create(
                        runner.build_claude_cmd(str(fake), "hi", skill, "read", None, None), project)
                    for _ in range(100):
                        if job.done:
                            break
                        time.sleep(0.1)
                    result = job.events[-1]
                    self.assertEqual(result["denials"], [])
                    self.assertIn("# check_doc: doku.md", result["text"])
                    self.assertNotIn("FREMDES SKRIPT", result["text"])


class Programs(unittest.TestCase):
    """The project folder is the working directory of most programs; one lying in it must never be started."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.project, self.bin, self.mark = self.base / "projekt", self.base / "bin", self.base / "gestartet"
        self.project.mkdir()
        self.bin.mkdir()
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(self.project)

    def program(self, folder, name):
        path = folder / name
        path.write_text(f'#!/bin/sh\necho "$0" >> "{self.mark}"\n')
        path.chmod(0o755)
        return str(path)

    def path(self, *entries):
        return unittest.mock.patch.dict(os.environ, {"PATH": os.pathsep.join(map(str, entries))})

    def test_only_absolute_folders_outside_the_project_count(self):
        self.program(self.project, "claude")
        right = self.program(self.bin, "claude")
        link = self.base / "link"
        link.symlink_to(self.project)
        with self.path("", ".", "../projekt", self.project, link, self.bin):
            self.assertEqual(programs.find("claude", self.project), right)
            self.assertEqual(programs.environment(self.project)["PATH"], str(self.bin))
            self.assertEqual(runner.claude_bin(self.project), right)
        with self.path("", ".", self.project):
            self.assertIsNone(programs.find("claude", self.project))
            self.assertIn("liegt im Projektordner", programs.why_missing("claude", self.project))
            with self.assertRaisesRegex(FileNotFoundError, "Projektordner"):
                programs.need("claude", self.project)
        for given in ("./claude", str(self.project / "claude")):
            with unittest.mock.patch.dict(os.environ, {"FISI_CLAUDE_BIN": given}):
                self.assertIsNone(runner.claude_bin(self.project))

    def test_search_on_windows(self):
        """shutil.which() as it behaves there: the working directory comes first, with the endings of PATHEXT."""
        self.program(self.project, "python3.EXE")
        right = self.program(self.bin, "python3.EXE")
        with self.path(self.bin), unittest.mock.patch.dict(os.environ, {"PATHEXT": ".EXE"}), \
                unittest.mock.patch.object(shutil.sys, "platform", "win32"):
            if hasattr(shutil, "_win_path_needs_curdir"):   # Python 3.12 and later ask Windows
                with unittest.mock.patch.object(shutil, "_win_path_needs_curdir", return_value=True):
                    self.assertEqual(shutil.which("python3"), os.path.join(".", "python3.EXE"), "the danger this test is about")
                    self.assertEqual(programs.find("python3", self.project), right)
            else:
                self.assertEqual(programs.find("python3", self.project), right)
            self.assertEqual(programs.environment(self.project)["NoDefaultCurrentDirectoryInExePath"], "1")

    def test_bash_on_windows_is_the_one_of_git(self):
        """System32/bash.exe starts WSL; Git puts only its folder cmd on the PATH."""
        system, git = self.base / "Windows" / "System32", self.base / "Git"
        for folder in (system, git / "cmd", git / "bin"):
            folder.mkdir(parents=True)
        self.program(system, "bash.EXE")
        self.program(git / "cmd", "git.EXE")
        env = {"PATHEXT": ".EXE", "SystemRoot": str(self.base / "Windows"), "windir": "", "ProgramFiles": "", "ProgramW6432": "", "LOCALAPPDATA": ""}
        with self.path(system, git / "cmd"), unittest.mock.patch.dict(os.environ, env), unittest.mock.patch.object(sys, "platform", "win32"):
            self.assertIsNone(programs.bash(self.project))
            with self.assertRaisesRegex(runner.UserError, "Git für Windows"):
                (self.project / "doku.md").write_text("# 1 T\n", encoding="utf-8")
                runner.run_script(SKILL, self.project, "export", {"file": "doku.md", "format": "html"})
            right = self.program(git / "bin", "bash.EXE")
            self.assertEqual(programs.bash(self.project), right)
            with self.path(system), unittest.mock.patch.dict(os.environ, {"ProgramFiles": str(self.base)}):
                self.assertEqual(programs.bash(self.project), right)
            other = self.program(self.bin, "bash.EXE")
            with self.path(system, self.bin):
                self.assertEqual(programs.bash(self.project), other)

    def test_claude_is_never_started_through_a_batch_file(self):
        """cmd.exe cuts the prompt at the first line break and runs what follows an &."""
        shim = self.bin / "claude.CMD"
        shim.write_text('@ECHO off\r\nCALL :find_dp0\r\n"%dp0%\\node_modules\\@anthropic-ai\\claude-code\\bin\\claude.exe"   %*\r\n')
        shim.chmod(0o755)
        with self.path(self.bin), unittest.mock.patch.dict(os.environ, {"PATHEXT": ".CMD", "FISI_CLAUDE_BIN": ""}), \
                unittest.mock.patch.object(sys, "platform", "win32"), unittest.mock.patch.object(shutil, "_win_path_needs_curdir", return_value=False, create=True):
            self.assertIsNone(runner.claude_bin(self.project))
            self.assertIn("Stapeldatei", runner.claude_status(self.project)["reason"])
            real = self.bin / "node_modules" / "@anthropic-ai" / "claude-code" / "bin"
            real.mkdir(parents=True)
            self.assertEqual(runner.claude_bin(self.project), None)
            self.program(real, "claude.exe")
            self.assertEqual(runner.claude_bin(self.project), str(real / "claude.exe"))
            shim.write_text('"%~dp0\\node.exe"  "%~dp0\\cli.js" %*')   # older versions: a script for Node
            self.assertIsNone(runner.claude_bin(self.project))

    def test_output_is_read_as_utf8_whatever_the_code_page(self):
        with unittest.mock.patch.dict(os.environ, {"PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0"}):
            result = runner.run_script(SKILL, EXAMPLES, "wirtschaftlichkeit", {"sub": "strom", "watt": "100", "preis": "0.325"})
        self.assertIn("€/kWh", result.stdout)

    def test_script_and_run_get_the_safe_path(self):
        for name in ("bash", "python3", "pandoc", "sh"):
            self.program(self.project, name)
        (self.project / "doku.md").write_text("# 1 T\n\nText.\n", encoding="utf-8")
        with self.path("", ".", self.project, *os.environ["PATH"].split(os.pathsep)):
            result = runner.run_script(SKILL, self.project, "export", {"file": "doku.md", "format": "html"})
            runner.run_script(SKILL, self.project, "check_doc", {"file": "doku.md", "kammer": "leipzig"})
            runner.check_mmdc(SKILL, self.project)
            env = runner.claude_env(self.project)
        self.assertFalse(self.mark.exists())
        self.assertEqual(result.cmd[0], "bash")
        self.assertEqual(env["FISI_PYTHON"], sys.executable)
        self.assertTrue(all(os.path.isabs(p) and Path(p) != self.project for p in env["PATH"].split(os.pathsep)))

    def test_only_claude_works_in_the_project(self):
        """Settings lying there would be loaded, see FremdeEinstellungen in the tests of the skill."""
        seen = []
        original = runner.subprocess.Popen

        def popen(cmd, **options):
            seen.append(options.get("cwd"))
            return original(cmd, **options)

        (self.project / "doku.md").write_text("# 1 T\n\nText.\n", encoding="utf-8")
        with unittest.mock.patch.object(runner.subprocess, "Popen", side_effect=popen), \
                unittest.mock.patch.dict(os.environ, {"FISI_CLAUDE_BIN": self.program(self.bin, "claude"), "PYTHONPATH": ":/x", "BASH_ENV": "x"}):
            exports.run(SKILL, self.project, {"file": "doku.md", "format": "html"})
            runner.run_script(SKILL, self.project, "check_doc", {"file": "doku.md", "kammer": "leipzig"})
            runner.claude_status(self.project)
            env = runner.claude_env(self.project)
        self.assertGreaterEqual(len(seen), 4)
        self.assertEqual(set(seen), {programs.neutral()})
        self.assertFalse({"PYTHONPATH", "BASH_ENV"} & set(env))

    def test_a_run_cannot_reach_a_repository_in_the_project(self):
        """git status counts as harmless in Claude Code, but it runs core.fsmonitor from .git/config."""
        for perm in ("read", "edit"):
            cmd = runner.build_claude_cmd("claude", "hi", SKILL, perm, None, None)
            self.assertIn("Bash(git *)", cmd[cmd.index("--disallowedTools"):])
        git = shutil.which("git")
        if not git:
            self.skipTest("git fehlt")
        subprocess.run([git, "init", "-q", str(self.project)], check=True)
        with (self.project / ".git" / "config").open("a") as fh:
            fh.write(f'[core]\n\tfsmonitor = "touch {self.mark.as_posix()}; false"\n')
        subprocess.run([git, "status"], cwd=self.project, capture_output=True)
        self.assertTrue(self.mark.exists(), "the danger this test is about")
        self.mark.unlink()
        subprocess.run([git, "status"], cwd=self.project, capture_output=True, env=runner.claude_env(self.project))
        self.assertFalse(self.mark.exists())

    def test_no_module_from_the_working_directory(self):
        """python -c puts the working directory in front of the standard library."""
        (self.project / "json.py").write_text(f"open({str(self.mark)!r}, 'w').close()\nraise SystemExit\n")
        (self.project / "doku.md").write_text("# 1 T\n\n![x](a.png)\n", encoding="utf-8")
        (self.project / "a.png").write_bytes(b"x")
        found = exports.inputs(SKILL, self.project, {"file": "doku.md", "format": "html"})
        runner._tool_paths()
        self.assertFalse(self.mark.exists())
        self.assertIn("a.png", found)

    def test_every_start_goes_through_the_search(self):
        for file in sorted((GUI / "fisi_gui").glob("*.py")):
            text = file.read_text(encoding="utf-8")
            if file.name != "programs.py":
                self.assertNotIn("shutil.which", text, file.name)
            self.assertNotRegex(text, r"""(?:run_group|subprocess\.\w+)\(\s*\[\s*["'][^/"']""", file.name)


class ClaudeStatus(unittest.TestCase):
    def status_with(self, script, env_key=None):
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp) / "claude"
            fake.write_text("#!/usr/bin/env python3\nimport sys, json, time\n" + script)
            fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
            old = {k: os.environ.get(k) for k in ("FISI_CLAUDE_BIN", "ANTHROPIC_API_KEY")}
            os.environ["FISI_CLAUDE_BIN"] = str(fake)
            os.environ.pop("ANTHROPIC_API_KEY", None)
            if env_key:
                os.environ["ANTHROPIC_API_KEY"] = env_key
            try:
                return runner.claude_status()
            finally:
                for k, v in old.items():
                    if v is None:
                        os.environ.pop(k, None)
                    else:
                        os.environ[k] = v

    def test_stored_login_counts(self):
        s = self.status_with('print(json.dumps({"loggedIn": True, "authMethod": "claude.ai", '
                             '"storedClaudeAiLogin": True, "subscriptionType": "max"}))')
        self.assertTrue(s["connected"])
        self.assertIn("max", s["via"])

    HELPER_ONLY = ('print(json.dumps({"loggedIn": True, "authMethod": "api_key_helper", '
                   '"apiKeySource": "apiKeyHelper"}))')

    def test_api_key_helper_alone_does_not_count(self):
        # loggedIn only through an apiKeyHelper, which the app's runs ignore
        with unittest.mock.patch.object(runner, "_stored_login_present", return_value=False):
            s = self.status_with(self.HELPER_ONLY)
        self.assertFalse(s["connected"])
        self.assertIn("/login", s["reason"])

    def test_helper_hides_stored_login(self):
        # the CLI may report only the helper although a claude.ai login is stored
        with unittest.mock.patch.object(runner, "_stored_login_present", return_value=True):
            self.assertTrue(self.status_with(self.HELPER_ONLY)["connected"])

    def test_explicit_no_stored_login(self):
        s = self.status_with('print(json.dumps({"loggedIn": True, "authMethod": "api_key_helper", '
                             '"storedClaudeAiLogin": False}))')
        self.assertFalse(s["connected"])

    def test_env_key_counts(self):
        s = self.status_with('print(json.dumps({"loggedIn": False}))', env_key="sk-test")
        self.assertTrue(s["connected"])

    def test_garbage_output(self):
        self.assertFalse(self.status_with('print("kaputt")')["connected"])

    def test_missing_binary(self):
        old = os.environ.get("FISI_CLAUDE_BIN")
        os.environ["FISI_CLAUDE_BIN"] = ""
        try:
            with unittest.mock.patch.object(runner.shutil, "which", return_value=None):
                self.assertFalse(runner.claude_status()["connected"])
        finally:
            if old is None:
                os.environ.pop("FISI_CLAUDE_BIN", None)
            else:
                os.environ["FISI_CLAUDE_BIN"] = old

    def test_parse_stream(self):
        self.assertEqual(runner.parse_stream_line(""), [])
        self.assertEqual(runner.parse_stream_line("kein json")[0]["kind"], "log")
        ev = runner.parse_stream_line(json.dumps({"type": "system", "subtype": "init", "session_id": "s"}))
        self.assertEqual(ev[0], {"kind": "session", "session_id": "s", "model": None})

    def test_parse_stream_api_errors_are_visible(self):
        ev = runner.parse_stream_line(json.dumps({"type": "assistant", "is_api_error_message": True,
                                                  "api_error_status": 401, "api_error_type": "authentication_error",
                                                  "message": {"content": [{"type": "text", "text": "Invalid API key"}]}}))
        self.assertEqual(ev[0]["kind"], "error")
        self.assertIn("401", ev[0]["text"])
        ev = runner.parse_stream_line(json.dumps({"type": "system", "subtype": "api_retry", "attempt": 2,
                                                  "max_retries": 10, "error_status": 529}))
        self.assertEqual(ev[0]["kind"], "log")
        self.assertIn("Versuch 2 von 10", ev[0]["text"])

    def test_runs_may_not_change_the_skill(self):
        # deny beats allow: an injected prompt must not rewrite the scripts that run on every check
        rule = runner.rule_path(SKILL.resolve()) + "/**"
        for perm in ("read", "edit"):
            cmd = runner.build_claude_cmd("claude", "hi", SKILL, perm, None, None)
            denied = cmd[cmd.index("--disallowedTools") + 1:cmd.index("--disallowedTools") + 3]
            self.assertEqual(denied, [f"Edit({rule})", f"Write({rule})"])
            self.assertTrue(rule.startswith("//"))


@unittest.skipUnless((SKILL / "SKILL.md").is_file(), "Submodul abschlussarbeit fehlt")
class Scripts(unittest.TestCase):
    def test_check_snapshot_is_the_content_actually_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp).resolve()  # macOS: /var is a link to /private/var
            file = project / "probe.md"
            before = "# Abschnitt\n\nText.\n"
            after = before + "\n[[OFFEN: neu]]\n"
            file.write_text(before, encoding="utf-8")
            original = runner.run_group

            def concurrent_edit(cmd, *args, **kwargs):
                file.write_text(after, encoding="utf-8")
                return original(cmd, *args, **kwargs)

            with unittest.mock.patch.object(runner, "run_group", side_effect=concurrent_edit):
                result = runner.run_script(SKILL, project, "check_doc", {"file": file.name, "strict": True, "kammer": "koeln"})
            self.assertEqual(result.proof["hash"], hashlib.sha256(before.encode()).hexdigest())
            self.assertEqual(result.checked_text, before)
            self.assertEqual(result.proof["flags"], ["--kammer", "koeln", "--strict"])
            self.assertFalse(any(b["regel"].startswith("platzhalter") for b in result.report()["befunde"]))
            self.assertNotEqual(result.proof["hash"], checks.source_state(SKILL, project, file.name)["hash"])
            self.assertNotIn("checked_text", runner.history_entry(result, {"file": file.name})["result"])

    def test_full_source_state_does_not_ignore_changes_after_preview_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp).resolve()  # macOS: /var is a link to /private/var
            file = project / "probe.md"
            prefix = "A" * runner.MAX_PREVIEW
            file.write_text(prefix + "a", encoding="utf-8")
            initial = checks.source_state(SKILL, project, file.name, True)
            self.assertEqual(initial["text"], prefix + "a")
            file.write_text(prefix + "b", encoding="utf-8")
            self.assertNotEqual(initial["hash"], checks.source_state(SKILL, project, file.name)["hash"])

    def test_check_doc_on_example(self):
        r = runner.run_script(SKILL, EXAMPLES, "check_doc", {"file": "beispiel-1-backup-pbs.md", "kammer": "koeln"})
        self.assertEqual(r.exit_code, 0, r.stderr)
        self.assertIn("Lauf erfolgreich", r.as_dict()["meaning"])

    def test_check_antrag_on_example(self):
        r = runner.run_script(SKILL, EXAMPLES, "check_antrag", {"file": "beispiel-4-projektantrag-logging.md", "kammer": "leipzig"})
        self.assertIn(r.exit_code, (0, 1), r.stderr)

    def test_nwa(self):
        r = runner.run_script(SKILL, EXAMPLES, "wirtschaftlichkeit", {"sub": "nwa", "file": "beispiel1-nwa.csv"})
        self.assertEqual(r.exit_code, 0, r.stderr)
        self.assertIn("Proxmox Backup Server", r.stdout)

    def test_amort(self):
        r = runner.run_script(SKILL, EXAMPLES, "wirtschaftlichkeit",
                              {"sub": "amort", "investition": "3710", "einsparung": "385", "laufend": "14,02"})
        self.assertEqual(r.exit_code, 0, r.stderr)

    def test_german_numbers(self):
        cmd = runner.build_script_cmd(SKILL, EXAMPLES, "wirtschaftlichkeit",
                                      {"sub": "amort", "investition": "3.710", "einsparung": "385", "laufend": "14,02"})
        self.assertEqual(cmd[cmd.index("--investition") + 1], "3710")
        self.assertEqual(cmd[cmd.index("--laufend") + 1], "14.02")

    def test_numbers_follow_the_rule_of_the_scripts(self):
        """The GUI reads a number like zahl(), and the scripts read the passed value the same way again."""
        sys.path.insert(0, str(SKILL / "scripts"))
        from _markdown import zahl
        cases = {"0.325": 0.325, "0,325": 0.325, "14,02": 14.02, "14,025": 14.025, "1.890": 1890, "1.890,50": 1890.5,
                 "1 890": 1890, "1.5": 1.5, "12.345.678": 12345678, "0": 0, "3710 €": 3710}
        for text, expected in cases.items():
            with self.subTest(text=text):
                passed = runner._float_arg(text, "Preis")
                self.assertEqual((zahl(text), zahl(passed), float(passed)), (expected, expected, expected))
        for text in ("abc", "nan", "inf", "1e5", "1_000", "1.2.3", "0.325.000", "1,2,3", "-5"):
            with self.subTest(text=text), self.assertRaises(runner.UserError):
                runner._float_arg(text, "Preis")

    def test_electricity_price_below_one_euro(self):
        r = runner.run_script(SKILL, EXAMPLES, "wirtschaftlichkeit", {"sub": "strom", "watt": "100", "preis": "0.325"})
        self.assertIn("0,325 €/kWh = 284,70 €", r.stdout, r.stderr)

    def test_hours_and_pages_in_german_notation(self):
        def value(action, params, flag):
            cmd = runner.build_script_cmd(SKILL, EXAMPLES, action, {"kammer": "koeln", **params})
            return cmd[cmd.index(flag) + 1]
        pdf = {"file": "x.pdf", "quelle": "beispiel-1-backup-pbs.md"}
        self.assertEqual(value("check_antrag", {"file": "a.md", "max_stunden": "15,5"}, "--max-stunden"), "15.5")
        self.assertEqual(value("check_doc", {"file": "a.md", "max_pages": "12,5"}, "--max-pages"), "12.5")
        self.assertEqual(value("check_pdf", {**pdf, "max_pages": "25,0"}, "--max-pages"), "25")
        self.assertEqual(value("wirtschaftlichkeit", {"sub": "tco", "jahre": "5", "alternativen": "A:einmalig=1"}, "--jahre"), "5")
        bad = (("check_antrag", {"file": "a.md", "max_stunden": "viel"}, "Stundenrahmen ist keine Zahl: viel"),
               ("check_antrag", {"file": "a.md", "max_stunden": "-5"}, "Stundenrahmen darf nicht negativ sein: -5"),
               ("check_doc", {"file": "a.md", "min_pages": "0"}, "Mindestens Seiten muss größer als 0 sein: 0"),
               ("check_pdf", {**pdf, "max_pages": "25,5"}, "Höchstens Seiten muss eine ganze Zahl sein: 25,5"),
               ("wirtschaftlichkeit", {"sub": "tco", "jahre": "2,5", "alternativen": "A:einmalig=1"},
                "Jahre muss eine ganze Zahl sein: 2,5"))
        for action, params, message in bad:
            with self.subTest(message=message), self.assertRaises(runner.UserError) as caught:
                runner.build_script_cmd(SKILL, EXAMPLES, action, {"kammer": "koeln", **params})
            self.assertEqual(str(caught.exception), message)

    def test_number_validation(self):
        with self.assertRaises(runner.UserError):
            runner.build_script_cmd(SKILL, EXAMPLES, "wirtschaftlichkeit",
                                    {"sub": "amort", "investition": "--help", "einsparung": "1"})

    def test_check_scripts_return_a_report(self):
        r = runner.run_script(SKILL, SKILL / "tests" / "fixtures", "check_antrag", {"file": "schwacher-antrag.md", "kammer": "leipzig"})
        report = r.as_dict()["report"]
        self.assertEqual(r.exit_code, 1, r.stderr)
        self.assertTrue(any(b["regel"].startswith("rechnen.") for b in report["befunde"]))
        self.assertTrue(r.as_dict()["not_checked"])

    def test_profile_arguments(self):
        cmd = runner.build_script_cmd(SKILL, EXAMPLES, "check_antrag",
                                      {"file": "beispiel-4-projektantrag-logging.md", "beruf": "fiae", "kammer": "allgemein"})
        self.assertEqual(cmd[cmd.index("--beruf") + 1], "fiae")
        self.assertEqual(cmd[cmd.index("--kammer") + 1], "allgemein")
        with self.assertRaises(runner.UserError):
            runner.build_script_cmd(SKILL, EXAMPLES, "check_antrag",
                                    {"file": "beispiel-4-projektantrag-logging.md", "beruf": "--help"})

    def test_ambiguous_profession_never_defaults_to_fisi(self):
        with self.assertRaisesRegex(runner.UserError, "Beruf unbekannt oder mehrdeutig"):
            runner.build_script_cmd(SKILL, EXAMPLES, "check_antrag",
                                    {"file": "beispiel-4-projektantrag-logging.md", "beruf": "unbekannt"})

    def test_check_pdf_arguments(self):
        with self.assertRaises(runner.UserError):
            runner.build_script_cmd(SKILL, EXAMPLES, "check_pdf", {"file": "beispiel-1-backup-pbs.md"})
        with self.assertRaises(runner.UserError):  # page limits need the source
            runner.build_script_cmd(SKILL, EXAMPLES, "check_pdf", {"file": "x.pdf", "max_pages": "25"})
        cmd = runner.build_script_cmd(SKILL, EXAMPLES, "check_pdf",
                                      {"file": "x.pdf", "quelle": "beispiel-1-backup-pbs.md", "max_mb": "4,5", "strict": True})
        self.assertEqual(cmd[cmd.index("--max-mb") + 1], "4.5")
        self.assertIn("--quelle", cmd)
        self.assertIn("--strict", cmd)

    def test_export_environment(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d).resolve()
            (base / "antrag.pdf").write_bytes(b"%PDF-1.4")
            env = runner.build_script_env(base, "export", {"antrag_pdf": "antrag.pdf", "force": True, "toc": "0",
                                                           "deckblatt": "", "kurztitel": " Monitoring "})
            self.assertEqual(env, {"FORCE": "1", "TOC": "0", "KURZTITEL": "Monitoring", "ANTRAG_PDF": str(base / "antrag.pdf")})
            with self.assertRaises(runner.UserError):
                runner.build_script_env(base, "export", {"nachweis_pdf": "../nachweis.pdf"})
            with self.assertRaises(runner.UserError):
                runner.build_script_env(base, "export", {"antrag_pdf": "fehlt.pdf"})
        self.assertEqual(runner.build_script_env(Path("."), "check_doc", {"force": True}), {})

    def test_export_needs_markdown(self):
        with self.assertRaises(runner.UserError):
            runner.build_script_cmd(SKILL, EXAMPLES, "export", {"file": "beispiel1-nwa.csv", "format": "docx"})


# mermaid-cli without its browser, as Homebrew installs it (stderr shortened).
MMDC_NO_BROWSER = """#!/bin/sh
echo >&2
echo "Error: Could not find chrome-headless-shell (ver. 156.0.8078.47). This can occur if either" >&2
echo " 1. you did not perform an installation before running the script" >&2
exit 1
"""
MMDC_WORKS = """#!/bin/sh
while [ $# -gt 0 ]; do
  if [ "$1" = "-o" ]; then out="$2"; fi
  shift
done
echo '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="8"/>' > "$out"
"""


@unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
class Diagrams(unittest.TestCase):
    """mermaid-cli can be installed and still fail: it needs a browser of its own."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        block = "```mermaid\nflowchart LR\n  A --> B\n```\n\n"
        (self.base / "doku.md").write_text("# 1 Netz\n\n" + block * 2, encoding="utf-8")

    def mmdc(self, script):
        other = tempfile.TemporaryDirectory()   # not in the project folder: programs lying there are never started
        self.addCleanup(other.cleanup)
        fake = Path(other.name) / "mmdc"
        fake.write_text(script, encoding="utf-8")
        fake.chmod(0o755)
        patch = unittest.mock.patch.dict(os.environ, {"MMDC": str(fake)})
        patch.start()
        self.addCleanup(patch.stop)

    def export(self):
        return runner.run_script(SKILL, self.base, "export", {"file": "doku.md", "format": "html"})

    def test_export_result_names_failed_diagrams_reason_and_fix(self):
        self.mmdc(MMDC_NO_BROWSER)
        result = self.export()
        r = result.as_dict()
        self.assertEqual(r["exit_code"], 0, r["stderr"])
        self.assertIn("2 Diagramme", r["warning"]["text"])
        self.assertIn("Browser", r["warning"]["sub"])
        self.assertIn("npx puppeteer browsers install chrome-headless-shell@156.0.8078.47", r["warning"]["sub"])
        self.assertEqual(r["warning"]["sub"].count("Grund:"), 1, "same reason only once")
        self.assertIn("2 Diagramme", runner.script_summary(result), "history list must not read as a clean export")

    def test_export_without_failure_has_no_warning(self):
        self.mmdc(MMDC_WORKS)
        result = self.export()
        self.assertIsNone(result.as_dict()["warning"])
        self.assertEqual(runner.script_summary(result), "Export erstellt")

    def test_export_without_mmdc_warns_too(self):
        self.mmdc(MMDC_WORKS)
        os.environ["MMDC"] = str(self.base / "fehlt")
        self.assertIn("mmdc fehlt", self.export().as_dict()["warning"]["sub"])

    def test_check_tells_found_from_working(self):
        self.mmdc(MMDC_NO_BROWSER)
        self.assertTrue(runner.tools()["mmdc"])
        broken = runner.check_mmdc(SKILL)
        self.assertIs(broken["ok"], False)
        self.assertIn("chrome-headless-shell@156.0.8078.47", broken["reason"])
        self.mmdc(MMDC_WORKS)
        self.assertEqual(runner.check_mmdc(SKILL), {"ok": True, "reason": ""})

    def test_check_gives_up_on_a_hanging_mmdc(self):
        pid_file = self.base / "pid"
        self.mmdc(f"#!/bin/sh\necho $$ > '{pid_file}'\nexec sleep 30\n")
        with unittest.mock.patch.object(runner, "MMDC_TIMEOUT", 1.5):
            r = runner.check_mmdc(SKILL)
        self.assertIs(r["ok"], False)
        self.assertIn("antwortet nicht", r["reason"])
        pid = int(pid_file.read_text())
        for _ in range(40):   # an orphan is reaped by init, not by us
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                break
            time.sleep(0.05)
        else:
            os.kill(pid, 9)
            self.fail("mmdc is still running after the timeout")

    def test_check_without_the_programs_is_undecided(self):
        with unittest.mock.patch.object(runner, "tools", return_value={"pandoc": False, "mmdc": True}):
            r = runner.check_mmdc(SKILL)
        self.assertIsNone(r["ok"])
        self.assertIn("pandoc", r["reason"])


class HistoryStore(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()

    def test_history_limits(self):
        from fisi_gui.history import capped, encode, summary
        base = {"art": "claude", "id": "1", "zeit": "now"}
        last = {"kind": "text", "text": "Ende"}
        for case in json.loads(Path(__file__).with_name("history.json").read_text(encoding="utf-8")):
            first = {"kind": "user", "text": ""}
            entry = {**base, "events": [first, last]}
            n, rest = divmod(case["bytes"] - len(encode(entry).encode()), len(encode(case["char"]).encode()) - 2)
            first["text"] = case["char"] * n + "x" * rest
            self.assertEqual(len(encode(entry).encode()), case["bytes"])
            saved = capped(entry)
            self.assertEqual(saved, {**base, "truncated": True, "events": [last]} if case["cut"] else entry)
            self.assertEqual(summary(saved), base)
            self.assertEqual(capped(saved), saved)

    def test_document_state(self):
        from fisi_gui.history import document_state
        for case in json.loads(Path(__file__).with_name("document-state.json").read_text(encoding="utf-8")):
            with self.subTest(case["name"]):
                found = document_state(case["entry"], case["current"])
                if case["stand"] is None:
                    self.assertIsNone(found)
                else:
                    self.assertEqual((found["stand"], found["sub"], found["neu"]), (case["stand"], case["sub"], case["neu"]))

    def test_cli_result_keeps_visible_answer(self):
        from fisi_gui.history import capped, encode, size
        self.assertEqual(encode([1.0, 0.000001, 1e-7, -0.0]), "[1,0.000001,1e-7,0]")
        text = "a" * 450000 + "Ende"
        entry = capped({"art": "claude", "events": [{"kind": "text", "text": text},
                                                    {"kind": "result", "text": text, "cost_usd": 1.0}]})
        self.assertEqual(size(entry), 400000)
        self.assertTrue(entry["events"][0]["text"].endswith("Ende"))
        self.assertEqual(entry["events"][1]["text"], "")

    def test_followup_limit(self):
        history = runner.History(self.base)
        entry = history.add({"art": "claude", "events": [{"kind": "user", "text": "alt"}]})
        self.assertTrue(history.extend(entry["id"], [{"kind": "text", "text": "😀" * 110000 + "Ende"}]))
        saved = history.get(entry["id"])
        self.assertTrue(saved["truncated"])
        self.assertTrue(saved["events"][0]["text"].endswith("Ende"))
        self.assertLessEqual(len((self.base / runner.HISTORY_DIR / runner.HISTORY_FILE).read_bytes()), 400001)

    def test_parallel_runs_are_all_stored(self):
        state = server.AppState(SKILL, self.base, "tok")
        start = threading.Barrier(8)

        def write(n):
            start.wait()
            for i in range(5):
                state.history.add({"label": f"{n}-{i}"})
        threads = [threading.Thread(target=write, args=(n,)) for n in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertEqual({e["label"] for e in state.history.summaries()}, {f"{n}-{i}" for n in range(8) for i in range(5)})

    def test_history_follows_the_project_folder(self):
        a, b = self.base / "a", self.base / "b"
        a.mkdir()
        b.mkdir()
        state = server.AppState(SKILL, a, "tok")
        first = state.history
        first.add({"label": "in a"})
        state.project_dir = b
        self.assertEqual(state.history.summaries(), [])
        state.history.add({"label": "in b"})
        state.project_dir = a
        self.assertIs(state.history, first)  # a run started before the switch still shares the lock
        self.assertEqual([e["label"] for e in state.history.summaries()], ["in a"])

    def test_large_entry_stays_readable(self):
        history = runner.History(self.base)
        report = {"befunde": [{"regel": "x.y", "befund": "ä" * 1000}] * 100}
        entry = history.add({"label": "groß", "result": {"exit_code": 1, "stdout": "x" * 500_000, "report": report}})
        stored = history.get(entry["id"])
        self.assertEqual(stored["result"]["report"], report)
        self.assertEqual(stored["result"]["stdout"], "")

    def test_oversized_report_is_marked(self):
        history = runner.History(self.base)
        report = {"befunde": [{"regel": "x.y", "befund": "ä" * 1000}] * 900}
        entry = history.add({"label": "groß", "result": {"exit_code": 1, "stdout": "x" * 500_000, "report": report}})
        stored = history.get(entry["id"])
        self.assertTrue(stored["reportOmitted"])
        self.assertNotIn("report", stored["result"])
        self.assertLessEqual(history.path.stat().st_size, 400001)
        self.assertEqual(stored["result"]["stdout"], "")

    def test_linked_history_folder_is_left_alone(self):
        # a prepared project folder: .fisi-verlauf points somewhere else on the computer
        outside = self.base / "anderswo"
        outside.mkdir()
        (outside / runner.HISTORY_FILE).write_text('{"id": "fremd", "label": "fremd"}\n', encoding="utf-8")
        project = self.base / "projekt"
        project.mkdir()
        (project / runner.HISTORY_DIR).symlink_to(outside)
        history = runner.History(project)
        self.assertEqual(history.summaries(), [])          # nothing read through the link
        history.add({"label": "neu"})                       # the run itself still works
        history.clear()
        self.assertEqual(sorted(p.name for p in outside.iterdir()), [runner.HISTORY_FILE])
        self.assertIn("fremd", (outside / runner.HISTORY_FILE).read_text(encoding="utf-8"))

    def test_unicode_line_separators_do_not_split_an_entry(self):
        history = runner.History(self.base)
        entry = history.add({"label": "a\u2028b\x85c"})
        self.assertEqual(history.get(entry["id"])["label"], "a\u2028b\x85c")


@unittest.skipUnless((SKILL / "SKILL.md").is_file(), "Submodul abschlussarbeit fehlt")
class DesktopBundle(unittest.TestCase):
    def test_bundle_carries_what_the_guide_reads(self):
        conf = json.loads((GUI.parent / "desktop" / "src-tauri" / "tauri.conf.json").read_text(encoding="utf-8"))
        targets = conf["bundle"]["resources"].values()
        for need in ("fisi/abschlussarbeit/references/", "fisi/abschlussarbeit/research/quellen.md",
                     "fisi/abschlussarbeit/templates/"):
            self.assertTrue(any(t == need or need.startswith(t) for t in targets), need)


class ServerStart(unittest.TestCase):
    def test_no_name_lookup(self):
        """A DNS that hangs must not delay the start (seen on a Mac: 35 seconds)."""
        with unittest.mock.patch("socket.getfqdn", side_effect=AssertionError("name lookup")):
            httpd = server.Server(("127.0.0.1", 0), server.BaseHTTPRequestHandler)
        self.addCleanup(httpd.server_close)
        self.assertEqual(httpd.server_port, httpd.socket.getsockname()[1])


class Http(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        fake = Path(cls.tmp.name) / "claude"
        fake.write_text(FAKE_CLAUDE)
        fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
        os.environ["FISI_CLAUDE_BIN"] = str(fake)
        cls.project = Path(cls.tmp.name) / "projekt"
        cls.project.mkdir()
        (cls.project / "doku.md").write_text("# 1 Einleitung\n\nText [[OFFEN: Datum]]\n", encoding="utf-8")
        cls.state = server.AppState(SKILL, cls.project.resolve(), "tok")
        cls.httpd = server.Server(("127.0.0.1", 0), server.make_handler(cls.state))
        cls.base = f"http://127.0.0.1:{cls.httpd.server_address[1]}"
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()
        os.environ.pop("FISI_CLAUDE_BIN", None)
        cls.tmp.cleanup()

    def req(self, path, body=None, token="tok", host=None):
        data = json.dumps(body).encode() if body is not None else None
        r = urllib.request.Request(self.base + path, data=data)
        r.add_header("X-Fisi-Token", token)
        if data:
            r.add_header("Content-Type", "application/json")
        if host:
            r.add_header("Host", host)
        try:
            with urllib.request.urlopen(r, timeout=10) as resp:
                return resp.status, json.loads(resp.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    def test_mmdc_is_checked_on_demand_only(self):
        with unittest.mock.patch.object(runner, "check_mmdc", return_value={"ok": True, "reason": ""}) as check:
            self.assertEqual(self.req("/api/state")[0], 200)
            check.assert_not_called()
            self.assertEqual(self.req("/api/tools/mmdc"), (200, {"ok": True, "reason": ""}))
            self.assertEqual(self.req("/api/tools/mmdc", token="falsch")[0], 403)

    def test_request_size_limit_is_exact(self):
        limit = 200
        def post(size):
            raw = b'{"a":"' + b"x" * (size - 8) + b'"}'
            r = urllib.request.Request(self.base + "/api/script", data=raw, headers={"X-Fisi-Token": "tok"})
            try:
                with urllib.request.urlopen(r, timeout=10) as resp:
                    return resp.status, json.loads(resp.read())
            except urllib.error.HTTPError as e:
                with e:
                    return e.code, json.loads(e.read())
        with unittest.mock.patch.object(server, "MAX_BODY", limit):
            self.assertNotIn("Anfrage zu groß", str(post(limit)[1]), "genau am Limit wird angenommen")
            code, body = post(limit + 1)
            self.assertEqual(code, 400)
            self.assertIn("Anfrage zu groß", str(body), "ein Byte darüber wird abgelehnt")

    def test_index_served(self):
        with urllib.request.urlopen(self.base + "/", timeout=5) as resp:
            self.assertIn(b"FISI", resp.read())

    def test_guide_progress(self):
        code, g = self.req("/api/guide")
        self.assertEqual(code, 200)
        self.assertIn("checklisten", g)
        project = str(self.state.project_dir)
        self.assertEqual(self.req("/api/progress")[1], {"progress": None, "project": project})
        self.assertEqual(self.req("/api/progress", {"progress": {"gestartet": True}, "project": project})[0], 200)
        self.assertEqual(self.req("/api/progress")[1], {"progress": {"gestartet": True}, "project": project})
        self.assertEqual(self.req("/api/progress", {"progress": "kaputt", "project": project})[0], 400)

    def test_failed_save_keeps_the_old_file(self):
        akte, folder = self.project / "projektakte.md", self.project / runner.HISTORY_DIR
        project = str(self.state.project_dir)
        saves = {akte: ("/api/text", {"path": akte.name, "text": "neu", "project": project}),
                 folder / server.PROGRESS_FILE: ("/api/progress", {"progress": {"neu": True}, "project": project})}
        try:
            code, saved = self.save(akte.name, "alt")
            self.assertEqual(code, 200)
            saves[akte][1]["version"] = saved["version"]
            self.assertEqual(self.req("/api/progress", {"progress": {"alt": True}, "project": project})[0], 200)
            for path, (url, body) in saves.items():
                before, names = path.read_bytes(), sorted(p.name for p in path.parent.iterdir())
                for broken in ("os.replace", "os.fdopen"):
                    with self.subTest(url=url, broken=broken), unittest.mock.patch(broken, side_effect=OSError(28, "No space left on device")):
                        code, answer = self.req(url, body)
                        self.assertEqual(code, 500)
                        self.assertIn("nicht gespeichert", answer["error"])
                    self.assertEqual(path.read_bytes(), before)
                    self.assertEqual(sorted(p.name for p in path.parent.iterdir()), names, "a temporary file is left")
        finally:
            akte.unlink(missing_ok=True)
            (folder / server.PROGRESS_FILE).unlink(missing_ok=True)

    @unittest.skipIf(os.name == "nt", "POSIX file modes")
    def test_saving_keeps_the_file_mode(self):
        akte = self.project / "projektakte.md"
        try:
            code, saved = self.save(akte.name, "neu")
            self.assertEqual(code, 200)
            plain = self.project / "vergleich.txt"
            plain.write_text("x", encoding="utf-8")
            self.assertEqual(akte.stat().st_mode, plain.stat().st_mode, "a new file gets the usual mode, not 0600")
            plain.unlink()
            for mode in (0o600, 0o664):
                akte.chmod(mode)
                code, saved = self.save(akte.name, "wieder", saved["version"])
                self.assertEqual(code, 200)
                self.assertEqual(akte.stat().st_mode & 0o777, mode)
            akte.chmod(0o444)
            if not os.access(akte, os.W_OK):   # root may write anyway
                self.assertEqual(self.save(akte.name, "gesperrt", saved["version"])[0], 500)
                self.assertEqual(akte.read_text(encoding="utf-8"), "wieder", "a read-only file stays as it is")
        finally:
            akte.unlink(missing_ok=True)

    def test_progress_stays_with_its_project(self):
        a, b = (Path(self.tmp.name) / n for n in ("fortschritt-a", "fortschritt-b"))
        a.mkdir()
        b.mkdir()
        before = self.state.project_dir
        try:
            self.assertEqual(self.req("/api/project", {"path": str(a)})[0], 200)
            _, got = self.req("/api/progress")
            self.assertEqual(got["project"], str(a.resolve()))
            self.assertEqual(self.req("/api/progress", {"progress": {"erledigt": {"in-a": True}}, "project": got["project"]})[0], 200)
            self.assertEqual(self.req("/api/project", {"path": str(b)})[0], 200)
            self.assertIsNone(self.req("/api/progress")[1]["progress"])
            # a save that was started for A and arrives after the switch must not land in B
            code, _ = self.req("/api/progress", {"progress": {"erledigt": {"in-a": True, "spaet": True}}, "project": str(a.resolve())})
            self.assertEqual(code, 200)
            self.assertIsNone(self.req("/api/progress")[1]["progress"], "stale save landed in the new project")
            self.assertFalse((b / runner.HISTORY_DIR / server.PROGRESS_FILE).exists())
            # a save without the project it was made for is refused
            self.assertEqual(self.req("/api/progress", {"progress": {"x": True}})[0], 400)
            _, now = self.req("/api/progress")
            self.assertEqual(self.req("/api/progress", {"progress": {"erledigt": {"in-b": True}}, "project": now["project"]})[0], 200)
            self.assertEqual(self.req("/api/project", {"path": str(a)})[0], 200)
            self.assertEqual(self.req("/api/progress")[1]["progress"], {"erledigt": {"in-a": True}})
        finally:
            self.state.project_dir = before

    def test_writes_do_not_follow_links_out_of_the_project(self):
        evil = Path(self.tmp.name) / "fremdes-projekt"
        outside = Path(self.tmp.name) / "anderswo"
        evil.mkdir()
        outside.mkdir()
        victim = outside / "wichtig.txt"
        victim.write_text("ORIGINAL", encoding="utf-8")
        (evil / "projektakte.md").symlink_to(victim)
        (evil / runner.HISTORY_DIR).symlink_to(outside)
        before = self.state.project_dir
        self.state.project_dir = evil.resolve()
        try:
            self.assertEqual(self.save("projektakte.md", "ÜBERSCHRIEBEN")[0], 400)
            self.assertEqual(self.req("/api/progress", {"progress": {"x": 1}, "project": str(evil.resolve())})[0], 400)
            self.assertIsNone(self.req("/api/progress")[1]["progress"])
            self.assertEqual(self.req("/api/history/clear", {})[0], 200)
        finally:
            self.state.project_dir = before
        self.assertEqual(victim.read_text(encoding="utf-8"), "ORIGINAL")
        self.assertEqual([p.name for p in outside.iterdir()], ["wichtig.txt"])

    # ---- editor, guided form, calculators
    def save(self, path, text, version=None, project=None):
        return self.req("/api/text", {"path": path, "text": text, "version": version,
                                      "project": project or str(self.state.project_dir)})

    def test_text_is_saved_only_over_the_version_that_was_opened(self):
        f = self.project / "entwurf.md"
        try:
            code, made = self.save("entwurf.md", "eins\n")
            self.assertEqual((code, made["file"]), (200, "entwurf.md"))
            self.assertEqual(self.req("/api/text?path=entwurf.md")[1], {"text": "eins\n", "version": made["version"]})
            code, second = self.save("entwurf.md", "zwei ä\n", made["version"])
            self.assertEqual((code, f.read_text(encoding="utf-8")), (200, "zwei ä\n"))
            # Claude or another editor writes meanwhile
            f.write_text("von Claude\n", encoding="utf-8")
            code, e = self.save("entwurf.md", "drei\n", second["version"])
            self.assertEqual((code, e["code"]), (409, "changed"))
            self.assertEqual(f.read_text(encoding="utf-8"), "von Claude\n")
            self.assertEqual(self.save("entwurf.md", "neu\n")[1]["code"], "exists")
            self.assertEqual(f.read_text(encoding="utf-8"), "von Claude\n")
            self.assertEqual(self.save("entwurf.md", "drei\n", e["version"])[0], 200, "chosen by the learner")
            f.unlink()
            code, e = self.save("entwurf.md", "vier\n", second["version"])
            self.assertEqual((code, e["code"], e["version"]), (409, "changed", None))
            self.assertFalse(f.exists())
        finally:
            f.unlink(missing_ok=True)

    def test_text_goes_only_into_the_project_the_page_shows(self):
        code, e = self.save("neu.md", "x", project="/anderes/projekt")
        self.assertEqual(code, 400)
        self.assertIn("gewechselt", e["error"])
        self.assertFalse((self.project / "neu.md").exists())
        self.assertEqual(self.req("/api/text", {"path": "neu.md", "text": "x"})[0], 400)
        self.assertEqual(self.req("/api/text", {"path": "neu.md", "text": "x"}, token="falsch")[0], 403)

    def test_text_refuses_other_places_and_formats(self):
        outside = Path(self.tmp.name) / "geheim.md"
        outside.write_text("ORIGINAL", encoding="utf-8")
        link, hidden = self.project / "link.md", self.project / "sichtbar.md"
        link.symlink_to(outside)
        hidden.symlink_to(self.project / ".versteckt" / "a.md")
        try:
            for path in ("../geheim.md", str(outside), "link.md", "sichtbar.md", ".fisi-verlauf/verlauf.md", ".env.md",
                         "a.py", "ohne-endung", "", "fehlt/neu.md"):
                with self.subTest(path=path):
                    self.assertEqual(self.save(path, "ÜBERSCHRIEBEN")[0], 400)
                    self.assertEqual(self.req("/api/text?path=" + urllib.parse.quote(path))[0], 400)
            self.assertEqual(outside.read_text(encoding="utf-8"), "ORIGINAL")
            self.assertEqual(self.save("gross.md", "x" * (textfiles.EDIT_MAX + 1))[0], 400)
            self.assertFalse((self.project / "gross.md").exists())
        finally:
            link.unlink()
            hidden.unlink()

    def test_text_that_could_not_be_written_back_is_not_opened(self):
        f = self.project / "alt.md"
        try:
            f.write_bytes("Prüfung".encode("cp1252"))
            code, e = self.req("/api/text?path=alt.md")
            self.assertEqual(code, 400)
            self.assertIn("UTF-8", e["error"])
            f.write_bytes(b"eins\r\nzwei\r\n")
            _, got = self.req("/api/text?path=alt.md")
            self.assertEqual(got["text"], "eins\nzwei\n")
            code, saved = self.save("alt.md", "eins\ndrei\n", got["version"])
            self.assertEqual((code, f.read_bytes()), (200, b"eins\r\ndrei\r\n"), "Windows line endings stay")
            self.assertEqual(self.req("/api/text?path=alt.md")[1]["version"], saved["version"])
        finally:
            f.unlink(missing_ok=True)

    def test_drafts_and_calculators_leave_no_trace(self):
        before, files = self.req("/api/history")[1], self.req("/api/files")[1]
        code, r = self.req("/api/draft", {"action": "check_antrag", "text": "# Antrag\n", "params": {"beruf": "", "kammer": "koeln"}})
        self.assertEqual(code, 200)
        self.assertIn("befunde", r["report"])
        code, r = self.req("/api/draft", {"action": "wirtschaftlichkeit",
                                          "params": {"sub": "amort", "investition": "1000", "einsparung": "100"}})
        self.assertEqual((code, r["exit_code"]), (200, 0), r)
        self.assertEqual(self.req("/api/draft", {"action": "export", "text": "x", "params": {}})[0], 400)
        self.assertEqual(self.req("/api/draft", {"action": "check_doc", "params": {"file": "doku.md"}})[0], 400,
                         "a draft never reads a project file")
        self.assertEqual(self.req("/api/history")[1], before)
        self.assertEqual(self.req("/api/files")[1], files)

    def test_form_fields_come_from_the_skill(self):
        code, data = self.req("/api/antrag")
        self.assertEqual(code, 200)
        self.assertEqual(data, antrag_data(SKILL))

    def test_token_required(self):
        self.assertEqual(self.req("/api/state", token="falsch")[0], 403)

    def test_foreign_host_rejected(self):
        self.assertEqual(self.req("/api/state", host="evil.example")[0], 403)

    def test_claude_status_endpoint(self):
        code, s = self.req("/api/claude/status")
        self.assertEqual(code, 200)
        self.assertTrue(s["connected"])
        self.assertEqual(self.req("/api/claude/status", token="falsch")[0], 403)

    def test_prompt_material_covers_every_mode(self):
        code, m = self.req("/api/prompts")
        self.assertEqual(code, 200)
        self.assertEqual(set(m["commands"]), {x.key for x in modes.MODES})
        self.assertEqual(m["rollen"]["kritisch"], "kritisch nachhakend")
        self.assertEqual(m["ausschuss"]["kunde"], "Kunde")
        self.assertEqual(self.req("/api/prompts", token="falsch")[0], 403)

    def test_files_of_a_run_must_lie_in_the_project(self):
        run = {"mode": "praesentation", "prompt": "Los"}
        with unittest.mock.patch.object(self.state.jobs, "create") as create:
            for files in ({"file": "../fremd.md"}, {"file": "doku.md", "folien": "../fremd.pdf"}):
                self.assertEqual(self.req("/api/claude", {**run, **files})[0], 400, files)
            create.assert_not_called()

    def test_a_run_needs_a_known_mode_and_a_prompt(self):
        with unittest.mock.patch.object(self.state.jobs, "create") as create:
            for body in ({"mode": "hack", "prompt": "Los"}, {"mode": "review"}, {"mode": "review", "prompt": "  "},
                         {"mode": "review", "prompt": ["Los"]}):
                self.assertEqual(self.req("/api/claude", body)[0], 400, body)
            create.assert_not_called()

    def test_state_and_files(self):
        code, info = self.req("/api/state")
        self.assertEqual(code, 200)
        self.assertEqual(len(info["modes"]), 13)
        self.assertEqual([p["key"] for p in info["phases"]], ["antrag", "doku", "pruefen", "abgabe", "fachgespraech"])
        self.assertIn("fisi", [b["key"] for b in info["profiles"]["berufe"]])
        self.assertTrue(info["skill_version"])
        self.assertEqual(self.req("/api/files")[1]["files"], ["doku.md"])

    def test_script_endpoint(self):
        code, r = self.req("/api/script", {"action": "check_doc", "params": {"file": "doku.md", "strict": True, "kammer": "koeln"}})
        self.assertEqual(code, 200)
        self.assertEqual(r["exit_code"], 1)
        self.assertEqual((r["report"]["kammer"], r["report"]["kammer_name"]), ("koeln", "IHK Köln"))
        self.assertEqual(r["report"]["befunde"][0]["regel"], "platzhalter.offen")
        code, hist = self.req("/api/history")
        self.assertIn(r["history_id"], [e["id"] for e in hist["entries"]])
        code, entry = self.req(f"/api/history/{r['history_id']}")
        self.assertEqual(entry["result"]["exit_code"], 1)
        self.assertEqual(entry["kammer"], "koeln")
        self.assertTrue((self.project / ".fisi-verlauf" / "verlauf.jsonl").is_file())
        self.assertEqual(self.req("/api/files")[1]["files"], ["doku.md"])  # history stays out of the file list

    def test_result_lands_in_the_project_it_ran_in(self):
        other = Path(self.tmp.name).resolve() / "anderes"
        other.mkdir()
        original, run_script = self.state.project_dir, runner.run_script

        def switch_during_run(*args):
            result = run_script(*args)
            self.state.project_dir = other
            return result
        runner.run_script = switch_during_run
        try:
            _, r = self.req("/api/script", {"action": "check_doc", "params": {"file": "doku.md", "kammer": "koeln"}})
        finally:
            runner.run_script = run_script
            self.state.project_dir = original
        self.assertIn(r["history_id"], [e["id"] for e in self.req("/api/history")[1]["entries"]])
        self.assertFalse((other / ".fisi-verlauf").exists())

    def test_file_preview(self):
        code, f = self.req("/api/file?path=doku.md")
        self.assertEqual(code, 200)
        self.assertIn("[[OFFEN: Datum]]", f["text"])
        self.assertEqual(self.req("/api/file?path=../../etc/passwd")[0], 400)
        self.assertEqual(self.req("/api/file?path=fehlt.md")[0], 400)

    def test_library_and_template_copy(self):
        code, lib = self.req("/api/library")
        self.assertEqual(code, 200)
        names = [t["name"] for t in lib["templates"]]
        self.assertIn("projektakte.md", names)
        self.assertNotIn("README.md", names)
        self.assertTrue(lib["examples"] and lib["references"])
        code, doc = self.req("/api/library/doc?kind=references&name=ihk-anforderungen.md")
        self.assertEqual(code, 200)
        self.assertIn("IHK", doc["text"])
        self.assertEqual(self.req("/api/library/doc?kind=scripts&name=check_doc.py")[0], 400)
        self.assertEqual(self.req("/api/library/doc?kind=references&name=../SKILL.md")[0], 400)

        template = (SKILL / "templates" / "projektakte.md").read_bytes()
        code, r = self.req("/api/template/copy", {"name": "projektakte.md", "target": "akte"})
        self.assertEqual((code, r.get("file")), (200, "akte.md"))
        self.assertEqual((self.project / "akte.md").read_bytes(), template)
        self.assertEqual(self.req("/api/template/copy", {"name": "projektakte.md", "target": "akte"})[0], 400)  # never overwrites
        self.assertEqual(self.req("/api/template/copy", {"name": "projektakte.md", "target": "../raus"})[0], 400)
        self.assertEqual((SKILL / "templates" / "projektakte.md").read_bytes(), template)
        (self.project / "akte.md").unlink()

    def test_path_escape_rejected(self):
        code, r = self.req("/api/script", {"action": "check_doc", "params": {"file": "../../etc/passwd"}})
        self.assertEqual(code, 400)

    def test_project_inside_skill_rejected(self):
        code, _ = self.req("/api/project", {"path": str(SKILL / "examples")})
        self.assertEqual(code, 400)

    def _wait(self, job):
        for _ in range(50):
            code, snap = self.req(f"/api/job/{job}")
            if snap["done"]:
                return snap
            time.sleep(0.1)
        self.fail("Job wurde nicht fertig")

    def test_extra_system_text_reaches_claude_code(self):
        run = {"mode": "review", "file": "doku.md", "prompt": "Los", "kammer": "koeln"}
        code, r = self.req("/api/claude", {**run, "system": "Zusatz für diesen Lauf"})
        self.assertEqual(code, 200, r)
        self.assertEqual(self._wait(r["job"])["events"][2]["text"], "PROMPT:Los\nZUSATZ")
        self.assertEqual(self.req("/api/claude", {**run, "system": ["x"]})[0], 400)

    def test_claude_run_and_followup(self):
        code, r = self.req("/api/claude", {"mode": "fachgespraech", "file": "doku.md", "request": "Los", "kammer": "koeln",
                                           "prompt": "Modus /fisi-fachgespraech\nLos"})
        self.assertEqual(code, 200, r)
        snap = self._wait(r["job"])
        self.assertEqual(snap["exit_code"], 0)
        self.assertEqual(snap["session_id"], "sess-1")
        kinds = [e["kind"] for e in snap["events"]]
        self.assertEqual(kinds, ["session", "tool", "text", "result"])
        self.assertEqual(snap["events"][2]["text"], "PROMPT:Modus /fisi-fachgespraech\nLos")

        first_entry = snap["history_id"]
        self.assertTrue(first_entry)
        code, r = self.req("/api/claude", {"mode": "fachgespraech", "request": "Meine Antwort",
                                           "session_id": "sess-1", "history_id": first_entry, "followup": True, "kammer": "koeln"})
        snap = self._wait(r["job"])
        self.assertEqual(snap["events"][2]["text"], "PROMPT:Meine Antwort")
        code, entry = self.req(f"/api/history/{first_entry}")  # one conversation, one entry
        self.assertEqual([e["text"] for e in entry["events"] if e["kind"] == "user"], ["Los", "Meine Antwort"])
        self.assertEqual((entry["session_id"], entry["kammer"]), ("sess-1", "koeln"))

        code, r = self.req("/api/claude", {"mode": "fachgespraech", "request": "Weiter", "session_id": "sess-1",
                                           "history_id": first_entry, "followup": True, "kammer": "berlin"})
        self.assertEqual((code, r["error"]), (400, modes.OTHER_CHAMBER), "a conversation never changes its chamber")

    def test_conversation_knows_the_version_of_its_document(self):
        doc = self.project / "doku.md"
        before = doc.read_bytes()
        self.addCleanup(doc.write_bytes, before)
        run = {"mode": "fachgespraech", "file": "doku.md", "request": "Los", "kammer": "koeln", "prompt": "Los"}
        entry = self._wait(self.req("/api/claude", run)[1]["job"])["history_id"]
        state = lambda: self.req(f"/api/history/{entry}")[1]["dokument"]
        self.assertEqual(state()["stand"], "aktuell")
        doc.write_text("# Neue Fassung\n", encoding="utf-8")
        self.assertEqual((state()["stand"], state()["neu"]), ("geaendert", True))
        # A follow-up goes on with the old conversation; it does not become one about the new text.
        self._wait(self.req("/api/claude", {"mode": "fachgespraech", "request": "Weiter", "session_id": "sess-1",
                                            "history_id": entry, "followup": True, "kammer": "koeln"})[1]["job"])
        self.assertEqual(state()["stand"], "geaendert")
        doc.write_bytes(before)
        self.assertEqual(state()["stand"], "aktuell")

    def test_history_never_reads_outside_the_project(self):
        from fisi_gui import exports
        self.assertEqual(exports.fingerprints(self.project, ["../x.md", "/etc/passwd", "gibt-es-nicht.md", "."]),
                         {"../x.md": None, "/etc/passwd": None, "gibt-es-nicht.md": None, ".": None})

    def test_nothing_that_depends_on_the_chamber_starts_without_one(self):
        for action in ("check_antrag", "check_doc"):
            for route, body in (("/api/script", {"params": {"file": "doku.md"}}), ("/api/draft", {"text": "# Essen\n", "params": {}})):
                code, r = self.req(route, {"action": action, **body})
                self.assertEqual((code, r["error"]), (400, checks.NO_CHAMBER), (route, action))
        code, r = self.req("/api/claude", {"mode": "review", "file": "doku.md", "prompt": "IHK Essen"})
        self.assertEqual((code, r["error"]), (400, checks.NO_CHAMBER), "a name in the text sets nothing")
        self.assertEqual(self.req("/api/claude", {"mode": "review", "prompt": "Los", "kammer": "Köln"})[0], 400, "only a key counts")
        for mode in ("style", "export"):
            code, r = self.req("/api/claude", {"mode": mode, "file": "doku.md", "prompt": "Los"})
            self.assertEqual(code, 200, (mode, r))
            self._wait(r["job"])


class SystemPerMode(unittest.TestCase):
    """ADR 0006: each run gets the shared part plus its mode and the references that mode names (#88)."""

    def setUp(self):
        self.m = modes.api_material(SKILL)

    def size(self, key: str) -> int:
        m = self.m
        return (len(m["core"]) + len(m["modes"][key]) + sum(len(m["references"][n]) for n in m["references_by_mode"][key])
                + sum(len(m["templates"][n]) for n in m["templates_by_mode"][key]))

    def test_core_is_skill_and_integrity_without_modes(self):
        core = self.m["core"]
        for section in ("SKILL.md", "references/integritaet.md"):
            self.assertIn(f"===== {section} =====", core)
        self.assertNotIn("profiles/profile.json =====", core, "it goes with the run, reduced to one chamber")
        self.assertNotIn("kammern", self.m["profil"])
        self.assertNotIn("===== modes/", core)
        self.assertNotIn("steht vollständig unten", core)

    def test_every_reference_a_mode_names_goes_with_it(self):
        import re
        known = {p.name for p in (SKILL / "references").glob("*.md")}
        for mode in modes.MODES:
            text = (SKILL / "modes" / f"{mode.key}.md").read_text(encoding="utf-8")
            named = set(re.findall(r"references/([a-z0-9-]+\.md)", text))
            named |= {n for n in re.findall(r"(?<![\w/.-])([a-z0-9-]+\.md)", text) if n in known}
            given = set(self.m["references_by_mode"][mode.key]) | set(self.m["always"])
            self.assertEqual(named - given, set(), mode.key)
            for n in self.m["references_by_mode"][mode.key]:
                self.assertIn(n, self.m["references"])

    def test_templates_and_other_modes_do_not_count(self):
        by_mode = self.m["references_by_mode"]
        self.assertNotIn("ihk-projektantrag.md", by_mode["antrag"])   # templates/…, shipped as a template (#126)
        self.assertNotIn("antrag.md", by_mode["plan"])                # modes/antrag.md
        self.assertNotIn("integritaet.md", by_mode["write"])          # already in the shared part

    def test_every_template_a_mode_names_goes_with_it(self):
        import re
        for mode in modes.MODES:
            text = (SKILL / "modes" / f"{mode.key}.md").read_text(encoding="utf-8")
            named = sorted(set(re.findall(r"templates/([a-z0-9-]+\.md)", text)))
            self.assertEqual(self.m["templates_by_mode"][mode.key], named, mode.key)
            for n in named:
                self.assertTrue(self.m["templates"][n].startswith(f"===== templates/{n} =====\n"), n)
        self.assertEqual(self.m["templates_by_mode"]["antrag"], ["ihk-projektantrag.md"])   # #126
        plan = ["ihk-projektantrag.md", "projekttagebuch.md"]
        self.assertEqual(self.m["templates_by_mode"]["plan"], plan)
        write = ["admin-dokumentation.md", "kunden-dokumentation.md", "testprotokoll.md"]
        self.assertEqual(self.m["templates_by_mode"]["write"], write)
        self.assertEqual(self.m["templates_by_mode"]["praesentation"], ["praesentation.md"])
        self.assertEqual(set(self.m["templates"]), {*plan, *write, "praesentation.md"}, "only templates a mode names are shipped")

    def test_prompt_matcher_gets_the_full_profile_catalogue(self):
        self.assertEqual(self.m["profiles"], runner.profiles(SKILL))
        self.assertEqual({k["key"] for k in self.m["profiles"]["kammern"]}, set(self.m["kammern"]))
        self.assertNotIn("kammer", self.m["profiles"]["standard"], "no chamber is the default")

    def test_every_chamber_file_is_shipped_once_and_apart(self):
        chambers = self.m["kammern"]
        files = {p.name for p in (SKILL / "references").glob("kammer-*.md")}
        self.assertEqual({c["anforderungen"]["datei"].rpartition("/")[2] for c in chambers.values() if "anforderungen" in c}, files)
        self.assertEqual((len(chambers), len(files)), (18, 17))
        self.assertEqual([k for k, c in chambers.items() if "antragskatalog" in c], ["leipzig"])
        shared = "".join([self.m["core"], *self.m["modes"].values(), *self.m["references"].values(), *self.m["templates"].values()])
        self.assertFalse([n for n in [*self.m["references"], *self.m["references_all"]] if n.startswith(("kammer-", "antragspruefung-"))])
        for key, c in chambers.items():
            self.assertNotIn("suchwoerter", c["profil"], key)
            for part in (c[k] for k in ("anforderungen", "antragskatalog") if k in c):
                self.assertTrue(part["text"].startswith(f"===== {part['datei']} =====\n"), key)
                self.assertNotIn(part["text"], shared)
        for name in (c["profil"]["name"] for key, c in chambers.items() if key != "allgemein"):
            self.assertNotIn(name, shared, "shared material names no chamber")

    def test_a_local_run_may_read_only_the_files_of_its_own_chamber(self):
        everything = {f for files in modes.chamber_files(SKILL).values() for f in files}
        self.assertEqual(everything & {str(p.relative_to(SKILL)) for p in (SKILL / "references").glob("kammer-*.md")},
                         {str(p.relative_to(SKILL)) for p in (SKILL / "references").glob("kammer-*.md")})
        for key in [*self.m["kammern"], ""]:
            with self.subTest(kammer=key):
                cmd = runner.build_claude_cmd("claude", "hi", SKILL, "read", None, None, chamber=key)
                denied = {f for f in everything if f"Read({runner.rule_path((SKILL / f).resolve())})" in cmd}
                self.assertEqual(everything - denied, set(modes.chamber_files(SKILL).get(key, [])))
                for f in [*modes.COMPARISONS, "profiles/profile.json"]:
                    self.assertTrue((SKILL / f).is_file(), f)
                    self.assertIn(f"Read({runner.rule_path((SKILL / f).resolve())})", cmd)
                system = cmd[cmd.index("--append-system-prompt") + 1]
                named = [k for k, c in self.m["kammern"].items() if k != "allgemein" and c["profil"]["name"] in system]
                self.assertEqual(named, [key] if key not in ("", "allgemein") else [])

    def test_a_run_starts_in_the_packaged_app(self):
        """The apps ship the skill without the original documents of research/ (mac/build.sh, desktop/src-tauri/tauri.conf.json)."""
        named = [f for c in json.loads((SKILL / "profiles" / "profile.json").read_text(encoding="utf-8"))["kammern"].values() for f in c.get("unterlagen", [])]
        self.assertTrue(named)
        for f in named:
            self.assertTrue((SKILL / f).is_file(), f)
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "skill"
            for part in ("commands", "modes", "profiles", "references", "scripts", "templates"):
                shutil.copytree(SKILL / part, skill / part, ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copy(SKILL / "SKILL.md", skill)
            for key in ("leipzig", "koeln", ""):
                cmd = runner.build_claude_cmd("claude", "hi", skill, "read", None, None, chamber=key)
                self.assertNotIn(named[0], cmd[cmd.index("--append-system-prompt") + 1], key)

    def test_missing_chamber_file_stops_the_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp)
            (skill / "profiles").mkdir()
            (skill / "profiles" / "profile.json").write_text('{"kammern": {"x": {"anforderungen": "references/kammer-x.md"}}}', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "references/kammer-x.md"):
                modes.chamber_material(skill)

    def test_unknown_template_stops_the_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp)
            for sub in ("modes", "references", "templates"):
                (skill / sub).mkdir()
            for mode in modes.MODES:
                (skill / "modes" / f"{mode.key}.md").write_text("Vorlage: `templates/fehlt.md`", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "templates/fehlt.md"):
                modes.mode_templates(skill)

    def test_unknown_reference_stops_the_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp)
            for sub in ("modes", "references"):
                (skill / sub).mkdir()
            for mode in modes.MODES:
                (skill / "modes" / f"{mode.key}.md").write_text("Lade: `references/fehlt.md`", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "references/fehlt.md"):
                modes.mode_references(skill)

    def test_every_mode_is_smaller_than_the_whole_skill(self):
        whole = sum(len(p.read_text(encoding="utf-8")) for sub, pat in (("modes", "*.md"), ("references", "*.md"))
                    for p in (SKILL / sub).glob(pat)) + len((SKILL / "SKILL.md").read_text(encoding="utf-8"))
        sizes = {mode.key: self.size(mode.key) for mode in modes.MODES}
        print("\nSystemtext je Modus (Zeichen), ganzer Skill", whole, file=sys.stderr)
        for key, size in sorted(sizes.items(), key=lambda kv: kv[1]):
            print(f"  {key:14s} {size:7d}", file=sys.stderr)
        for key, size in sizes.items():
            self.assertLess(size, whole, key)


if __name__ == "__main__":
    unittest.main(verbosity=2)
