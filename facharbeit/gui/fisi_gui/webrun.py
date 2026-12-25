"""Run the skill's check scripts inside one interpreter (Pyodide in the browser).

The browser cannot start processes, so the script runs in place of one: own
argv, own working folder, captured output. The argument list comes from
checks.py, exactly as for the local server.
"""
from __future__ import annotations

import base64
import contextlib
import io
import json
import os
import runpy
import shutil
import sys
import traceback
from pathlib import Path

from . import checks, docx_md

ACTIONS = ("check_antrag", "check_doc", "wirtschaftlichkeit")  # standard library only
TEXT_SUFFIXES = {".md", ".txt"}


def _refuse_other_formats(action: str, params: dict) -> None:
    """The scripts would point to pandoc or pdftotext, which do not exist in a browser."""
    name = str(params.get("file") or "")
    if action == "wirtschaftlichkeit":
        if params.get("sub") == "nwa" and name and Path(name).suffix.lower() != ".csv":
            raise checks.UserError("Die Nutzwertanalyse braucht eine CSV-Datei (Endung .csv). Oben die passende Datei wählen.")
    elif name and Path(name).suffix.lower() not in TEXT_SUFFIXES:
        raise checks.UserError("Diese Prüfung liest nur Markdown- und Textdateien (.md, .txt). Oben eine andere Datei wählen.")


OUTPUT_MAX = 1_000_000  # characters per stream; a script must not fill the tab's memory


class _Capped(io.StringIO):
    """StringIO that drops everything beyond OUTPUT_MAX and says so once."""

    def write(self, s: str) -> int:
        room = OUTPUT_MAX - self.tell()
        if room > 0:
            super().write(s[:room])
            if len(s) > room:
                super().write("\n(Ausgabe gekürzt)\n")
        return len(s)


def _execute(cmd: list[str], cwd: Path) -> tuple[int, str, str]:
    """Run a script file like `python3 script args…` and return exit code, stdout, stderr."""
    script, args = cmd[1], cmd[2:]
    out, err = _Capped(), _Capped()
    folder = str(Path(script).parent)
    argv, path, old_cwd = sys.argv, list(sys.path), os.getcwd()
    code = 0
    try:
        sys.argv = [script, *args]
        sys.path.insert(0, folder)
        os.chdir(cwd)
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                runpy.run_path(script, run_name="__main__")
            except SystemExit as exc:
                if exc.code is None:
                    code = 0
                elif isinstance(exc.code, int):
                    code = exc.code
                else:
                    print(exc.code, file=sys.stderr)
                    code = 1
            except Exception:  # noqa: BLE001 - a process would print the traceback and exit with 1
                traceback.print_exc()
                code = 1
    finally:
        sys.argv, sys.path[:] = argv, path
        os.chdir(old_cwd)
        # The next run starts with fresh script modules, as a new process would.
        for name, module in list(sys.modules.items()):
            if str(getattr(module, "__file__", None) or "").startswith(folder + os.sep):
                del sys.modules[name]
    return code, out.getvalue(), err.getvalue()


def run(skill_dir: str, project_dir: str, action: str, params: dict, files: dict[str, str]) -> dict:
    """Write the files, run one check and return the same entry the local server stores."""
    skill, project = Path(skill_dir), Path(project_dir)
    if action not in ACTIONS:
        raise checks.UserError("Diese Funktion gibt es in der Web-Version nicht.")
    _refuse_other_formats(action, params)
    shutil.rmtree(project, ignore_errors=True)
    project.mkdir(parents=True)
    project = project.resolve()
    try:
        for rel, text in files.items():
            target = checks.resolve_in(project, rel)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(text.encode("utf-8"))
        cmd = checks.build_script_cmd(skill, project, action, params)
        if action in checks.JSON_ACTIONS:
            cmd.append("--json")
        try:
            raw = checks.source_bytes(Path(cmd[2])) if action in checks.PROOF_ACTIONS else None
        except checks.UserError:
            raw = None
        rules = checks.rule_version(skill) if raw is not None else None
        code, out, err = _execute(cmd, project)
    finally:
        shutil.rmtree(project, ignore_errors=True)  # nothing of the user's text stays in memory
    result = checks.ScriptResult(action, cmd, code, out, err)
    report = result.report()
    if raw is not None and rules and code in (0, 1) and report and isinstance(report.get("befunde"), list):
        result.proof = checks.check_proof(action, cmd, raw, report, rules)
    return checks.history_entry(result, params)


def run_json(request: str) -> str:
    """Entry point for JavaScript: JSON in, JSON out. Input problems come back as {"error": …}."""
    data = json.loads(request)
    sys.executable = sys.executable or "python3"
    try:
        return json.dumps({"entry": run(**data)}, ensure_ascii=False)
    except checks.UserError as exc:
        return json.dumps({"error": str(exc)}, ensure_ascii=False)


def convert_json(request: str) -> str:
    """DOCX (base64) to Markdown for the web version: {"text", "notes"} or {"error"}."""
    data = json.loads(request)
    try:
        if data.get("convert") != "docx":
            raise docx_md.DocxError("Diese Umwandlung gibt es nicht.")
        text, notes = docx_md.convert(base64.b64decode(data["data"]))
    except docx_md.DocxError as exc:
        return json.dumps({"error": str(exc)}, ensure_ascii=False)
    except (RecursionError, MemoryError, ValueError, KeyError) as exc:  # crafted or broken files
        return json.dumps({"error": f"Das DOCX-Dokument lässt sich nicht lesen ({type(exc).__name__})."}, ensure_ascii=False)
    return json.dumps({"text": text, "notes": notes}, ensure_ascii=False)
