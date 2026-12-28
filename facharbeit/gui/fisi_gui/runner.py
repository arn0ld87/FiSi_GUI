"""Run the skill's local scripts and headless Claude Code sessions.

Also holds everything else that touches the file system: the project's files,
the skill's library (templates, examples, references) and the run history.
How form values become an argument list is decided in checks.py, which the web
version shares.
"""
from __future__ import annotations

import functools
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path, PurePath
from typing import Callable

from . import checks, history, modes, programs

# Re-exported: server and tests reach the shared rules through this module.
from .checks import (JSON_ACTIONS, ScriptResult, UserError, _float_arg, build_script_cmd,  # noqa: F401
                     build_script_env, diagram_reason, export_handoff, history_entry, profiles, resolve_in,
                     script_summary, skill_version)

MMDC_TIMEOUT = 60      # seconds; mermaid-cli starts a browser for the smallest diagram
SCRIPT_TIMEOUT = 300  # seconds; pandoc/typst can be slow
JOB_TIMEOUT = 3600    # seconds; a full review takes minutes, not hours
JOB_EVENTS_MAX = 5000  # events kept per run
JOBS_KEPT = 20        # finished runs kept in memory; older ones live in the history
STDERR_MAX = 16_000   # characters of stderr kept per run
KILL_GRACE = 5        # seconds between asking a process to stop and killing it
DOC_SUFFIXES = {".md", ".txt", ".docx", ".odt", ".rtf", ".html", ".pdf", ".csv"}
TEXT_SUFFIXES = {".md", ".txt", ".csv", ".html"}
MAX_PREVIEW = 1_000_000  # bytes of a file shown in the inspector
# Read by the skill's scripts (scripts/_markdown.py, scripts/export.sh): they refuse paths outside this folder.
BOUNDARY = "FISI_PROJEKT"
FREE_IMAGES = "FISI_BILDER_FREI"
SKIP_DIRS = {"node_modules", "__pycache__"}


def list_files(base: Path, limit: int = 500) -> list[str]:
    """Documents below base, relative, hidden folders skipped."""
    out: list[str] = []
    for root, dirs, files in os.walk(base):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d not in SKIP_DIRS)
        for name in sorted(files):
            if Path(name).suffix.lower() in DOC_SUFFIXES and not name.startswith("."):
                out.append(str((Path(root) / name).relative_to(base)))
                if len(out) >= limit:
                    return out
    return out


def read_project_file(base: Path, rel: str) -> dict:
    """Text of a project file for the preview; other formats are only described."""
    p = resolve_in(base, rel)
    if not p.is_file():
        raise UserError(f"Datei nicht gefunden: {rel}")
    size = p.stat().st_size
    info = {"path": rel, "size": size, "suffix": p.suffix.lower(), "text": None, "truncated": False}
    if p.suffix.lower() not in TEXT_SUFFIXES:
        return info
    raw = p.read_bytes()[:MAX_PREVIEW]
    info["text"] = raw.decode("utf-8", errors="replace")
    info["truncated"] = size > MAX_PREVIEW
    return info


# --------------------------------------------------------------------------- skill facts

def _mmdc(project: Path | None) -> str | None:
    return programs.find(os.environ.get("MMDC") or "mmdc", project)


def tools(project: Path | None = None) -> dict[str, bool]:
    """External programs the skill can use; none of them is required for the local checks of Markdown."""
    return {"pandoc": bool(programs.find("pandoc", project)),
            "typst": bool(programs.find(os.environ.get("TYPST") or "typst", project)),
            "pdftotext": bool(programs.find("pdftotext", project)),
            "pdfinfo": bool(programs.find("pdfinfo", project)),
            "mmdc": bool(_mmdc(project))}


def _shell(project: Path | None) -> str:
    """sh for the diagram filter. Git for Windows has it next to bash, which may be the only one of both on the PATH."""
    if hit := programs.find("sh", project):
        return hit
    bash = programs.bash(project)
    return (bash and programs.find(str(Path(bash).with_name("sh")), project)) or ""


def check_mmdc(skill_dir: Path, project: Path | None = None) -> dict:
    """Draw one small diagram the way export.sh does: mermaid-cli on the PATH may lack its browser.

    Starts a browser, so only on demand and never as part of tools(). ok is None if nothing could be tried.
    """
    found = tools(project)
    missing = [name for key, name in (("mmdc", "mermaid-cli"), ("pandoc", "pandoc")) if not found[key]]
    if missing:
        return {"ok": None, "reason": f"Nicht ausprobiert, es fehlt: {', '.join(missing)}."}
    with tempfile.TemporaryDirectory(prefix="fisi-mmdc-") as tmp:
        env = {**programs.environment(project), "MMDC": _mmdc(project) or "", programs.SHELL: _shell(project), "MERMAID_DIR": tmp,
               "MERMAID_FORMAT": "svg"}
        try:
            proc = run_group([programs.need("pandoc", project), "--from=markdown", "--to=native",
                              f"--lua-filter={skill_dir / 'assets' / 'mermaid.lua'}"], MMDC_TIMEOUT,
                             text="```mermaid\nflowchart LR\n  A --> B\n```\n", env=env, encoding="utf-8")
        except subprocess.TimeoutExpired:
            return {"ok": False, "reason": f"mermaid-cli antwortet nicht (Abbruch nach {MMDC_TIMEOUT} s)."}
    if proc.returncode == 0 and "ließ sich nicht rendern" not in proc.stderr:
        return {"ok": True, "reason": ""}
    return {"ok": False, "reason": diagram_reason(proc.stderr) or proc.stderr.strip()[:500]}


# --------------------------------------------------------------------------- processes

_running: set[subprocess.Popen] = set()   # started by run_group and not finished yet
_running_lock = threading.Lock()


def run_group(cmd: list[str], timeout: float, text: str | None = None, **options) -> subprocess.CompletedProcess:
    """subprocess.run() with captured text output, but a timeout ends everything the command has started.

    Runs in a neutral folder, not in the project: paths in cmd have to be absolute.

    subprocess.run() kills only the command itself: export.sh would leave pandoc, typst or mermaid-cli behind.
    """
    proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL if text is None else subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True, start_new_session=True,
                            **{"encoding": "utf-8", "errors": "replace", "cwd": programs.neutral(), **options})
    with _running_lock:
        _running.add(proc)
    try:
        stdout, stderr = proc.communicate(text, timeout=timeout)
    except BaseException:
        stop_group(proc)
        proc.wait()   # not communicate(): a detached browser could hold the pipes open
        raise
    finally:
        with _running_lock:
            _running.discard(proc)
    return subprocess.CompletedProcess(cmd, proc.returncode, stdout, stderr)


def stop_running() -> None:
    """End what run_group has started. Its own process group keeps it from ending with the server or on Ctrl+C."""
    with _running_lock:
        procs = list(_running)
    threads = [threading.Thread(target=stop_group, args=(proc,)) for proc in procs]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()


def stop_group(proc: subprocess.Popen) -> None:
    """Ask the whole process group to stop, then insist.

    Waits for the group, not only for its first process: mermaid-cli closes its browser on SIGTERM,
    and that takes longer than pandoc needs to end.
    """
    signal_group(proc, "SIGTERM")
    end = time.monotonic() + KILL_GRACE
    while _group_alive(proc) and time.monotonic() < end:
        time.sleep(0.05)
    signal_group(proc, "SIGKILL")


def _group_alive(proc: subprocess.Popen) -> bool:
    ended = proc.poll() is not None   # also collects the process, which would count as alive otherwise
    if not hasattr(os, "killpg"):
        return not ended
    try:
        os.killpg(proc.pid, 0)
    except OSError:
        return False
    return True


def signal_group(proc: subprocess.Popen, name: str) -> None:
    """Signal a process started with start_new_session=True together with everything it started."""
    try:
        if hasattr(os, "killpg"):
            os.killpg(proc.pid, getattr(signal, name))
        elif name == "SIGTERM":
            proc.terminate()
        else:
            proc.kill()
    except OSError:
        pass  # already gone


# --------------------------------------------------------------------------- library

LIBRARY = {"templates": "Vorlagen", "examples": "Beispiele", "references": "Referenzen"}
_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*\.(md|csv)")
_TITLE = re.compile(r"^#\s+(.+)$", re.M)
_FM_TITLE = re.compile(r'^title:\s*"?(.+?)"?\s*$', re.M)


def _doc_title(text: str, fallback: str) -> str:
    m = _TITLE.search(text) or _FM_TITLE.search(text[:600])
    title = m.group(1).strip() if m else fallback
    if title[:1].isdigit():  # a numbered chapter heading names the first chapter, not the document
        sub = re.search(r'^subtitle:\s*"?([^"\n]+)', text[:600], re.M)
        title = re.sub(r"\s*\[\[[^\]]*\]\]", "", sub.group(1).split(" – ")[0]) if sub else fallback
    return re.sub(r"\[\[[A-ZÜ]+(?::\s*([^\]]*))?\]\]", lambda x: x.group(1) or "…", title).strip(" :–-")


def list_library(skill_dir: Path) -> dict[str, list[dict]]:
    """Readable documents of the skill by kind, README files left out."""
    out: dict[str, list[dict]] = {}
    for kind in LIBRARY:
        items = []
        for p in sorted((skill_dir / kind).glob("*")):
            if not p.is_file() or not _NAME.fullmatch(p.name) or p.name.lower() == "readme.md":
                continue
            head = p.read_text(encoding="utf-8", errors="replace")[:2000]
            items.append({"name": p.name, "title": _doc_title(head, p.stem) if p.suffix == ".md" else p.name})
        out[kind] = items
    return out


def library_path(skill_dir: Path, kind: str, name: str) -> Path:
    if kind not in LIBRARY or not _NAME.fullmatch(name or ""):
        raise UserError("Dokument nicht gefunden.")
    p = skill_dir / kind / name
    if not p.is_file():
        raise UserError(f"Dokument nicht gefunden: {name}")
    return p


def read_library(skill_dir: Path, kind: str, name: str) -> dict:
    p = library_path(skill_dir, kind, name)
    return {"kind": kind, "name": name, "text": p.read_text(encoding="utf-8", errors="replace")}


def copy_template(skill_dir: Path, project_dir: Path, name: str, target: str) -> str:
    """Copy a template into the project folder. Never overwrites: templates are filled in as copies."""
    src = library_path(skill_dir, "templates", name)
    rel = (target or name).strip()
    if Path(rel).suffix.lower() != src.suffix:
        rel += src.suffix
    dst = resolve_in(project_dir, rel)
    if not dst.parent.is_dir():
        raise UserError(f"Ordner fehlt im Projektordner: {Path(rel).parent}")
    try:
        with dst.open("xb") as fh:  # exclusive: refuses an existing file without a gap between check and write
            fh.write(src.read_bytes())
    except FileExistsError:
        raise UserError(f"{rel} gibt es im Projektordner schon. Anderen Namen wählen; nichts wurde überschrieben.") from None
    return str(dst.relative_to(project_dir))


# --------------------------------------------------------------------------- local scripts

def _script_env(project_dir: Path, action: str, extra: dict[str, str]) -> dict[str, str]:
    """Environment of a script the learner has started. The other actions get paths the app has already checked."""
    env = {k: v for k, v in programs.environment(project_dir).items() if k not in (BOUNDARY, FREE_IMAGES)}
    if action == "export":   # checked again right before writing; images may lie next to the project folder (../bilder)
        env |= {BOUNDARY: str(project_dir), FREE_IMAGES: "1"}
    return {**env, **extra}


def run_script(skill_dir: Path, project_dir: Path, action: str, params: dict) -> ScriptResult:
    cmd = build_script_cmd(skill_dir, project_dir, action, params)
    extra = build_script_env(project_dir, action, params)
    start = cmd
    if action == "export":   # `cmd` is what the page shows; started is the bash found outside the project
        bash = programs.bash(project_dir)
        if not bash:
            hint = " Installiere Git für Windows (git-scm.com), es bringt bash mit." if sys.platform == "win32" else ""
            raise UserError(f"{programs.why_missing('bash', project_dir)} Der Export braucht es.{hint}")
        start = [bash, *cmd[1:]]
    if action in JSON_ACTIONS:
        cmd.append("--json")
    try:
        if action in checks.PROOF_ACTIONS:
            source = Path(cmd[2])
            try:
                raw = checks.source_bytes(source)
            except UserError:
                # The skill provides its usual exit-2 report, but do not claim a snapshot.
                raw = None
            if raw is not None:
                rules = checks.rule_version(skill_dir)
                # The external checker reads the immutable copy, never a version that an editor
                # might replace while the process runs. Keep the public command/path unchanged.
                with tempfile.TemporaryDirectory(prefix="fisi-check-") as tmp:
                    copy = Path(tmp) / source.name
                    copy.write_bytes(raw)
                    actual = [*cmd[:2], str(copy), *cmd[3:]]
                    proc = run_group(actual, SCRIPT_TIMEOUT, env=_script_env(project_dir, action, extra))
                result = ScriptResult(action, cmd, proc.returncode, proc.stdout, proc.stderr, extra)
                report = result.report()
                if report:
                    if "datei" in report:
                        report["datei"] = str(source)
                        result.stdout = json.dumps(report, ensure_ascii=False)
                    if proc.returncode in (0, 1) and isinstance(report.get("befunde"), list):
                        if rules and rules == checks.rule_version(skill_dir):
                            result.proof = checks.check_proof(action, cmd, raw, report, rules)
                            result.checked_text = checks.source_text(source, raw)
                return result
        proc = run_group(start, SCRIPT_TIMEOUT, env=_script_env(project_dir, action, extra))
    except subprocess.TimeoutExpired:
        return ScriptResult(action, cmd, 124, "", f"Abbruch nach {SCRIPT_TIMEOUT} s.", extra)
    return ScriptResult(action, cmd, proc.returncode, proc.stdout, proc.stderr, extra)


# --------------------------------------------------------------------------- history

HISTORY_DIR = ".fisi-verlauf"
HISTORY_FILE = "verlauf.jsonl"
HISTORY_LIMIT = 200       # entries kept



def own_file(project_dir: Path, name: str) -> Path:
    """A file in the app's own folder (.fisi-verlauf) of the project.

    Refused if the folder or the file is a symlink: a prepared project folder could otherwise make the app
    read, overwrite or delete files elsewhere on the computer.
    """
    folder = project_dir / HISTORY_DIR
    path = folder / name
    if folder.is_symlink() or path.is_symlink():
        raise PermissionError(f"{HISTORY_DIR} im Projektordner ist eine Verknüpfung; die App liest und schreibt dort nichts.")
    return path


_UMASK = os.umask(0o077)  # can only be read by setting it: done once, before any thread runs
os.umask(_UMASK)


def write_atomic(path: Path, text: str, mode: int | None = None, newline: str | None = None) -> None:
    """Replace a file in one step: after a crash or a full disk the old content is still there.

    Without mode an existing file keeps its own, a new one gets the usual default. newline: as for open().
    """
    if mode is None:
        try:
            mode = path.stat().st_mode & 0o777
        except FileNotFoundError:
            mode = 0o666 & ~_UMASK
        else:
            if not os.access(path, os.W_OK):  # os.replace would swap out a read-only file
                raise PermissionError(13, "Datei ist schreibgeschützt", str(path))
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.stem}-")  # created with mode 0600
    try:
        try:
            fh = os.fdopen(fd, "w", encoding="utf-8", newline=newline)
        except BaseException:
            os.close(fd)
            raise
        with fh:
            fh.write(text)
        os.chmod(tmp, mode)
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


class History:
    """Runs of one project, stored in the project folder so they survive a restart."""

    def __init__(self, project_dir: Path) -> None:
        self.project_dir = project_dir
        self._lock = threading.Lock()

    @property
    def path(self) -> Path:
        return own_file(self.project_dir, HISTORY_FILE)  # checked on every access: links may appear later

    def _load(self) -> list[tuple[str, dict]]:
        """Every usable entry with its line. A damaged line is skipped, it must not take the others with it.

        Raises OSError if there is a file that cannot be read: saving would then replace it.
        """
        try:
            text = self.path.read_text(encoding="utf-8", errors="replace")
        except FileNotFoundError:
            return []
        out = []
        for line in text.split("\n"):  # not splitlines(): U+2028 and U+0085 stay unescaped inside an entry
            try:
                entry = json.loads(line)
                json.dumps(entry, ensure_ascii=False, allow_nan=False).encode()  # the page gets it like this
            except (ValueError, RecursionError):
                continue
            if isinstance(entry, dict) and entry.get("id"):
                out.append((line, entry))
        return out

    def _read(self) -> list[dict]:
        try:
            return [entry for _, entry in self._load()]
        except OSError:
            return []

    def _write(self, lines: list[str]) -> None:
        """Replace the file in one step: a crash or a parallel reader never sees half of it."""
        write_atomic(self.path, "".join(line + "\n" for line in lines), mode=0o600)

    def add(self, entry: dict) -> dict:
        entry = {"id": uuid.uuid4().hex[:12], "zeit": time.strftime("%Y-%m-%dT%H:%M:%S"), **entry}
        entry = history.capped(entry)
        line = history.encode(entry)
        with self._lock:
            try:
                old = [text for text, _ in self._load()][-(HISTORY_LIMIT - 1):]
                self.path.parent.mkdir(exist_ok=True)
                self._write(old + [line])
            except OSError:
                pass  # a read-only project folder must not break the run itself
        return entry

    def extend(self, entry_id: str, events: list[dict], **fields) -> bool:
        """Append the events of a follow-up turn to a stored conversation."""
        with self._lock:
            try:
                stored = self._load()
                lines = [text for text, _ in stored]
                for index, (_, entry) in enumerate(stored):
                    if entry.get("id") == entry_id:
                        entry["events"] = (entry.get("events") or []) + events
                        entry.update(fields)
                        lines[index] = history.encode(history.capped(entry))
                        break
                else:
                    return False
                self._write(lines)
            except OSError:
                return False
        return True

    def get(self, entry_id: str) -> dict | None:
        return next((e for e in self._read() if e.get("id") == entry_id), None)

    def summaries(self) -> list[dict]:
        return [history.summary(e) for e in reversed(self._read())]

    def clear(self) -> None:
        with self._lock:
            try:
                self.path.unlink()
            except OSError:
                pass


# --------------------------------------------------------------------------- Claude Code

PERMISSIONS = ("read", "edit")
# Scripts a run may start. gen_commands.py and dist.sh change the skill itself and stay out.
CLAUDE_SCRIPTS = ("check_antrag.py", "check_doc.py", "check_pdf.py", "wirtschaftlichkeit.py")
_SESSION_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}")
_MODEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:/@\[\]-]{0,127}")


def claude_unsafe() -> bool:
    """FISI_CLAUDE_UNSAFE=1 starts Claude Code without any permission checks. Never set in the end-user bundle."""
    return os.environ.get("FISI_CLAUDE_UNSAFE") == "1"


def claude_bin(project: Path | None = None) -> str | None:
    found = programs.find(os.environ.get("FISI_CLAUDE_BIN") or "claude", project)
    return programs.direct(found) if found else None


def claude_missing(project: Path | None = None) -> str:
    """Why claude_bin() finds nothing, for the page."""
    if claude_bin():
        return programs.why_missing("claude", project)
    if programs.find(os.environ.get("FISI_CLAUDE_BIN") or "claude", project):
        return "Dieses Claude Code startet über eine Stapeldatei, die lange Texte abschneidet. Installiere es neu wie auf claude.com/claude-code beschrieben."
    return "Claude Code ist nicht installiert."


def _stored_login_present() -> bool:
    """Whether a claude.ai login is stored, without reading it: macOS keychain item or credentials file."""
    config = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    if (config / ".credentials.json").is_file():
        return True
    security = "/usr/bin/security"
    if sys.platform == "darwin" and os.path.exists(security):
        try:
            return subprocess.run([security, "find-generic-password", "-s", "Claude Code-credentials"],
                                  capture_output=True, stdin=subprocess.DEVNULL, timeout=10, cwd=programs.neutral()).returncode == 0
        except (OSError, subprocess.TimeoutExpired):
            return False
    return False


def claude_status(project: Path | None = None) -> dict:
    """Whether Claude Code can answer, without a paid request: `claude auth status`.

    Runs read no settings files (see build_claude_cmd), so an apiKeyHelper there does not count;
    what counts is the stored claude.ai login or an API key in the environment.
    """
    binary = claude_bin(project)
    if not binary:
        return {"connected": False, "reason": claude_missing(project)}
    try:
        proc = run_group([binary, "auth", "status", "--json"], 15, env=programs.environment(project))
        data = json.loads(proc.stdout or "{}")
    except subprocess.TimeoutExpired:
        return {"connected": False, "reason": "Claude Code antwortet nicht (Zeitüberschreitung)."}
    except (OSError, json.JSONDecodeError):
        return {"connected": False, "reason": "Claude Code meldet keinen lesbaren Anmeldestatus."}
    if not isinstance(data, dict):
        return {"connected": False, "reason": "Claude Code meldet keinen lesbaren Anmeldestatus."}
    if os.environ.get("ANTHROPIC_API_KEY"):
        return {"connected": True, "via": "API-Key aus der Umgebung"}
    stored = data.get("storedClaudeAiLogin")
    if stored is None:
        # With an apiKeyHelper in the settings the CLI may report only the helper; look for the stored login itself.
        stored = (data.get("loggedIn") and data.get("authMethod") == "claude.ai") or _stored_login_present()
    login = stored
    if not login:
        return {"connected": False, "reason": "Nicht angemeldet. Im Terminal `claude` starten und `/login` ausführen."}
    plan = data.get("subscriptionType")
    return {"connected": True, "via": f"claude.ai-Abo ({plan})" if isinstance(plan, str) and plan else "claude.ai-Login",
            "expires": data.get("loginExpiresAt") if isinstance(data.get("loginExpiresAt"), str) else None}


def script_commands(skill_dir: Path) -> list[str]:
    """How a run starts the skill's scripts: absolute paths, also of the interpreter, quoted for the shell if needed.

    The permission rules and the text for Claude both come from here. Claude Code compares a rule with the
    command as written, so any other spelling, such as the skill's own `python3 scripts/…`, is denied.
    Relative paths stay denied on purpose: they would start a script of that name in the project folder.
    """
    scripts = skill_dir / "scripts"
    python, bash = (shlex.quote(Path(p).as_posix()) for p in (sys.executable, programs.bash() or "bash"))
    return [*(f"{python} {shlex.quote((scripts / name).as_posix())}" for name in CLAUDE_SCRIPTS),
            f"{bash} {shlex.quote((scripts / 'export.sh').as_posix())}"]


def script_hint(skill_dir: Path) -> str:
    """System text for a run: the skill writes its scripts with relative paths, only these commands are allowed."""
    return "\n".join([
        "Skripte des Skills `abschlussarbeit`: Freigegeben sind nur die folgenden Aufrufe, genau in dieser Schreibweise. "
        "Nennt der Skill `python3 scripts/<name>.py` oder `scripts/export.sh`, nimm stattdessen den passenden Aufruf:",
        *(f"- `{command} …`" for command in script_commands(skill_dir)),
        "Für „…“ kommen Datei und Optionen; Dateipfade gelten ab dem Projektordner, dem aktuellen Ordner. "
        "Optionen des Exports stehen als `NAME=wert` hinter dem Format (`… dokument.md pdf TOC=0`), nie vor dem Aufruf. "
        "Je Bash-Aufruf nur ein Skript, ohne `cd`, `cat`, Pipe, Umleitung oder weitere Befehle davor oder dahinter. "
        "Dateien liest Du mit Read."])


CLAUDE_MIN = (2, 1, 314)   # first version that knows every setting of claude_settings()


@functools.lru_cache(maxsize=8)
def _claude_version(binary: str, _mtime: float) -> tuple[int, ...] | None:
    try:
        found = re.search(r"(\d+)\.(\d+)\.(\d+)", run_group([binary, "--version"], 15, env=programs.environment()).stdout)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return tuple(map(int, found.groups())) if found else None


def claude_version(binary: str) -> tuple[int, ...] | None:
    try:
        return _claude_version(binary, os.stat(binary).st_mtime)
    except OSError:
        return None


@functools.lru_cache(maxsize=1)
def sandbox_kind() -> str:
    """How Claude Code can put its shell commands into a sandbox of the operating system here: "full", "files" or "" (not).

    It has one for macOS, Linux and WSL2, none for Windows. Linux needs bubblewrap and socat, and some distributions
    restrict user namespaces, so it is tried. "files": bubblewrap works, but the filter for Unix sockets inside it does
    not (Ubuntu's AppArmor profile forbids a second namespace); with it every command would fail.
    """
    if sys.platform == "darwin":
        return "full" if os.path.exists("/usr/bin/sandbox-exec") else ""
    if not sys.platform.startswith("linux") or not programs.find("socat") or not (bwrap := programs.find("bwrap")):
        return ""
    base = [bwrap, "--new-session", "--die-with-parent", "--unshare-net", "--unshare-pid", "--ro-bind", "/", "/",
            "--dev", "/dev", "--proc", "/proc"]

    def works(*command: str) -> bool:
        try:
            return run_group([*base, *command], 10).returncode == 0
        except (OSError, subprocess.TimeoutExpired):
            return False

    if not works("true"):
        return ""
    return "full" if works("unshare", "--user", "--map-root-user", "true") else "files"


def claude_protection(project: Path | None = None) -> dict:
    """What keeps a run inside the project folder on this computer, in words for the page: {"system", "text"}."""
    if claude_unsafe():
        return {"system": False, "text": "Die Rechteprüfung ist abgeschaltet (FISI_CLAUDE_UNSAFE=1). Nichts hält Claude im Projektordner."}
    base = "Claude liest und schreibt nur im Projektordner; den Skill-Ordner kann es nur lesen. "
    binary = claude_bin(project)
    version = claude_version(binary) if binary else None
    if binary and (version is None or version < CLAUDE_MIN):
        return {"system": False, "text": base + "Dein Claude Code ist dafür zu alt oder nennt keine Version: Die Grenze setzen nur seine "
                "Rechteregeln und die Skripte der App. Aktualisiere es mit `claude update`."}
    if sandbox_kind():
        return {"system": True, "text": base + "Für die Skripte setzt das zusätzlich das Betriebssystem durch (Sandbox)."}
    why = ("Installiere dafür bubblewrap und socat; unter Ubuntu kann AppArmor sie zusätzlich sperren."
           if sys.platform.startswith("linux") else "Für dieses System bietet Claude Code keine an.")
    return {"system": False, "text": base + "Die Grenze setzen Claude Code und die Skripte der App selbst, nicht das "
            f"Betriebssystem: Hier läuft keine Sandbox. {why} Nutze für Unterlagen aus fremder Hand „Nur lesen“."}


def _tool_paths() -> list[str]:
    """Programs of the scripts that lie where the sandbox hides files (home folder), as narrow as possible.

    Not simply their folders: ~/.local or ~/.cargo also hold sign-in data.
    """
    hidden = [Path.home(), *map(Path, ("/Users", "/home", "/root", "/Volumes", "/mnt", "/media", "/srv"))]
    out: set[str] = set()

    def add(path: Path) -> None:
        if path != Path.home() and path not in Path.home().parents and any(h in path.parents for h in hidden):
            out.add(str(path))

    for name in (sys.executable, "python3", "bash", "pandoc", "pdftotext", "pdfinfo", "pdffonts", os.environ.get("TYPST") or "typst"):
        found = programs.find(name)
        if not found:
            continue
        path = Path(found).absolute()
        add(path)
        add(path.resolve())
        if path.parent.name == "shims":          # pyenv, asdf, mise: a small script that needs its manager
            add(path.parent.parent)
        if "linuxbrew" in path.parts:            # /home/linuxbrew/.linuxbrew
            add(Path(*path.parts[:path.parts.index("linuxbrew") + 2]))
    for python in {sys.executable, programs.find("python3") or sys.executable}:
        try:   # -I: without the working directory on the module path
            proc = run_group([python, "-I", "-c", "import sys; print(sys.prefix); print(sys.base_prefix)"], 10)
            for line in proc.stdout.splitlines():
                add(Path(line))
                add(Path(line).resolve())
        except (OSError, subprocess.TimeoutExpired):
            pass
    return sorted(out)


def claude_settings(skill_dir: Path) -> dict:
    """Limits of a run that hold whatever the model asks for. The folders it may use are the project and the skill."""
    settings: dict = {"permissions": {"blockReadsOutsideWorkingDirectories": True, "blockWritesOutsideWorkingDirectories": True}}
    if kind := sandbox_kind():
        # failIfUnavailable: rather no run than one without the sandbox the page has promised.
        # allowUnsandboxedCommands: otherwise the model could ask to repeat a command outside of it.
        settings["sandbox"] = {"enabled": True, "failIfUnavailable": True, "autoAllowBashIfSandboxed": False,
                               "allowUnsandboxedCommands": False,
                               "filesystem": {"denyWrite": [str(skill_dir.resolve())], "allowRead": _tool_paths()}}
        if kind == "files":   # leaves out the filter that cannot start; the limits for files and network stay
            settings["sandbox"]["network"] = {"allowAllUnixSockets": True}
    return settings


def claude_env(project_dir: Path) -> dict[str, str]:
    """Environment of a run. BOUNDARY reaches the scripts Claude starts; they check every path against it."""
    env = {k: v for k, v in programs.environment(project_dir).items() if k not in (FREE_IMAGES, "FORCE")}
    # Claude Code lets `git status` pass as harmless, but git runs commands from .git/config (core.fsmonitor), and that
    # file may come with the project. Without a repository it reads none; build_claude_cmd also denies git.
    return {**env, BOUNDARY: str(project_dir.resolve()), "GIT_DIR": os.devnull}


def rule_path(path: PurePath) -> str:
    """Absolute path for a permission rule: "//" marks it, and Claude Code writes C:\\Users as /c/Users."""
    if path.drive.endswith(":"):
        return f"//{path.drive[0].lower()}/{path.relative_to(path.anchor).as_posix()}"
    return "/" + path.as_posix()


def build_claude_cmd(binary: str, prompt: str, skill_dir: Path, permission: str,
                     session_id: str | None, model: str | None, system: str = "", chamber: str = "") -> list[str]:
    if permission not in PERMISSIONS:
        raise UserError(f"Unbekannte Berechtigung: {permission}")
    if session_id and not _SESSION_ID.fullmatch(session_id):
        raise UserError("Ungültige Sitzungskennung.")
    if model and not _MODEL.fullmatch(model):
        raise UserError("Ungültiger Modellname.")
    if prompt.startswith("-"):
        prompt = " " + prompt  # an answer such as "- Punkt 1" is text, not an option
    # Read, Glob, Grep, Edit and Write are missing on purpose: a rule with the bare name would also allow them outside
    # the project. In the project and the skill folder reading needs no rule; acceptEdits allows the changes.
    allowed = ["Skill", *(f"Bash({command} *)" for command in script_commands(skill_dir))]
    # No settings file is read: not the user's (~/.claude/settings.json: an apiKeyHelper, hooks or plugins
    # there can stall or redirect the run) and not the project folder's (.claude/settings*.json: hooks or
    # MCP servers there would run code from a foreign folder, and `-p` shows no trust prompt).
    # Claude then always uses the stored claude.ai login.
    cmd = [binary, "-p", prompt, "--output-format", "stream-json", "--verbose",
           "--setting-sources", "", "--add-dir", str(skill_dir),
           "--append-system-prompt", "\n\n".join(filter(None, [script_hint(skill_dir), modes.chamber_hint(skill_dir, chamber), system]))]
    if claude_unsafe():
        cmd += ["--dangerously-skip-permissions"]
    else:
        if permission == "edit":
            cmd += ["--permission-mode", "acceptEdits"]
        cmd += ["--settings", json.dumps(claude_settings(skill_dir))]
        cmd += ["--allowedTools", *allowed]
        # Deny beats allow: no run may change the skill itself. Its scripts run on every check, so a
        # prompt injected through a project document must not be able to rewrite them.
        skill_rule = rule_path(skill_dir.resolve()) + "/**"
        # Nor may it read the rules of another chamber: values must not mix.
        foreign = [f"Read({rule_path((skill_dir / name).resolve())})" for name in modes.foreign_files(skill_dir, chamber)]
        cmd += ["--disallowedTools", f"Edit({skill_rule})", f"Write({skill_rule})", *foreign, "Bash(git *)", "Bash(git)"]
    if session_id:
        cmd += ["--resume", session_id]
    if model:
        cmd += ["--model", model]
    return cmd


def parse_stream_line(line: str, cwd: Path | None = None) -> list[dict]:
    """Map one stream-json line to zero or more GUI events. `cwd` is the project folder of the run."""
    line = line.strip()
    if not line:
        return []
    try:
        msg = json.loads(line)
    except json.JSONDecodeError:
        return [{"kind": "log", "text": line}]
    try:
        return _stream_events(msg, cwd)
    except (AttributeError, TypeError):  # valid JSON in an unexpected shape must not end the run
        return [{"kind": "log", "text": line[:2000]}]


def _stream_events(msg: dict, cwd: Path | None = None) -> list[dict]:
    t = msg.get("type")
    if t == "system" and msg.get("subtype") == "init":
        return [{"kind": "session", "session_id": msg.get("session_id"), "model": msg.get("model")}]
    if t == "system" and msg.get("subtype") == "api_retry":
        # The CLI retries silently otherwise; without this line the GUI looks frozen.
        status = msg.get("error_status") or msg.get("error") or "?"
        return [{"kind": "log", "text": f"Die Claude-API antwortet nicht ({status}), Versuch "
                                        f"{msg.get('attempt', '?')} von {msg.get('max_retries', '?')} …"}]
    if t == "assistant" and msg.get("is_api_error_message"):
        status = msg.get("api_error_status") or "?"
        kind = msg.get("api_error_type") or msg.get("error") or "Fehler"
        return [{"kind": "error", "text": f"Die Claude-API hat abgelehnt: {kind} (HTTP {status}). "
                                          "Prüfe die Anmeldung mit `claude` im Terminal."}]
    if t == "assistant":
        events = []
        for block in msg.get("message", {}).get("content", []):
            if block.get("type") == "text" and block.get("text", "").strip():
                events.append({"kind": "text", "text": block["text"]})
            elif block.get("type") == "tool_use":
                events.append({"kind": "tool", "text": _tool_summary(block)})
        return events
    if t == "result":
        denied = msg.get("permission_denials") or []
        event = {"kind": "result", "is_error": bool(msg.get("is_error")),
                 "text": msg.get("result") or "", "session_id": msg.get("session_id"),
                 "cost_usd": msg.get("total_cost_usd"), "duration_ms": msg.get("duration_ms"),
                 "denials": [d.get("tool_name") for d in denied]}
        commands = [str((d.get("tool_input") or {}).get("command") or "") for d in denied if d.get("tool_name") == "Bash"]
        exports = [e for e in (export_handoff(c, cwd) for c in commands) if e is not None]
        if exports:   # the last attempt is closest to what the run wanted
            event["denied_export"] = exports[-1]
        return [event]
    return []


def _tool_summary(block: dict) -> str:
    name = block.get("name", "?")
    inp = block.get("input") or {}
    detail = inp.get("file_path") or inp.get("command") or inp.get("pattern") or inp.get("skill") or ""
    detail = str(detail)
    return f"{name}: {detail[:160]}" if detail else name


@dataclass
class Job:
    id: str
    cmd: list[str]
    cwd: Path
    meta: dict = field(default_factory=dict)
    on_done: Callable[["Job"], None] | None = None
    events: list[dict] = field(default_factory=list)
    done: bool = False
    exit_code: int | None = None
    session_id: str | None = None
    started: float = field(default_factory=time.time)
    _proc: subprocess.Popen | None = None
    _stopped: bool = False
    _lock: threading.Lock = field(default_factory=threading.Lock)

    def add(self, ev: dict) -> None:
        with self._lock:
            if ev.get("session_id"):
                self.session_id = ev["session_id"]
            # The result and errors always get through; a flood of other events does not.
            if len(self.events) < JOB_EVENTS_MAX or ev.get("kind") in {"result", "error"}:
                self.events.append(ev)
                if len(self.events) == JOB_EVENTS_MAX:
                    self.events.append({"kind": "log", "text": "Zu viele Meldungen: Weitere werden nicht angezeigt."})

    def snapshot(self, since: int) -> dict:
        since = max(since, 0)
        with self._lock:
            return {"id": self.id, "events": self.events[since:], "next": len(self.events),
                    "done": self.done, "exit_code": self.exit_code, "session_id": self.session_id,
                    "history_id": self.meta.get("history_id")}

    def start(self) -> None:
        threading.Thread(target=self._run, daemon=True).start()

    def _run(self) -> None:
        code, err, timer = 1, _Tail(STDERR_MAX), None
        try:
            # Its own process group, so that a stop also reaches the tools Claude Code has started.
            self._proc = subprocess.Popen(self.cmd, cwd=self.cwd, env=claude_env(self.cwd), stdout=subprocess.PIPE,
                                          stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, bufsize=1,
                                          text=True, encoding="utf-8", errors="replace", start_new_session=True)
            if self._stopped:  # cancelled while the process was starting
                stop_group(self._proc)
            timer = threading.Timer(JOB_TIMEOUT, self.stop, args=(f"Abbruch nach {JOB_TIMEOUT // 60} Minuten.",))
            timer.daemon = True
            timer.start()
            reader = threading.Thread(target=err.read, args=(self._proc.stderr,), daemon=True)
            reader.start()
            for line in self._proc.stdout:
                for ev in parse_stream_line(line, self.cwd):
                    self.add(ev)
            code = self._proc.wait()
            reader.join(timeout=2)
            if code != 0 and err.text:
                self.add({"kind": "error", "text": err.text[-4000:]})
        except OSError as exc:
            code = 127
            self.add({"kind": "error", "text": f"Claude Code ließ sich nicht starten: {exc}"})
        except Exception as exc:  # noqa: BLE001 - whatever happens, the run has to end for the UI
            self.add({"kind": "error", "text": f"Interner Fehler beim Lesen der Ausgabe: {type(exc).__name__}"})
        finally:
            if timer:
                timer.cancel()
            if self._proc and self._proc.poll() is None:
                stop_group(self._proc)
            if self._proc:
                self._proc.stdout.close()
            self._finish(code)

    def _finish(self, code: int) -> None:
        if self.on_done:
            try:
                self.exit_code = code
                self.on_done(self)
            except Exception:  # noqa: BLE001 - storing the history must never hide the run's result
                pass
        with self._lock:
            self.exit_code = code
            self.done = True

    def cancel(self) -> None:
        self.stop("Abgebrochen.")

    def stop(self, reason: str) -> None:
        with self._lock:
            if self.done or self._stopped:
                return
            self._stopped = True
        self.add({"kind": "log", "text": reason})
        if self._proc and self._proc.poll() is None:
            stop_group(self._proc)


class _Tail:
    """Keeps the end of a stream without holding all of it."""

    def __init__(self, limit: int) -> None:
        self.limit = limit
        self.text = ""

    def read(self, stream) -> None:
        with stream:
            while chunk := stream.read(4096):
                self.text = (self.text + chunk)[-self.limit:]


class JobStore:
    def __init__(self) -> None:
        self._jobs: dict[str, Job] = {}
        self._lock = threading.Lock()

    def create(self, cmd: list[str], cwd: Path, meta: dict | None = None,
               on_done: Callable[[Job], None] | None = None) -> Job:
        job = Job(id=uuid.uuid4().hex, cmd=cmd, cwd=cwd, meta=meta or {}, on_done=on_done)
        with self._lock:
            finished = [k for k, j in self._jobs.items() if j.done]
            for k in finished[:max(len(finished) - JOBS_KEPT + 1, 0)]:
                del self._jobs[k]
            self._jobs[job.id] = job
        job.start()
        return job

    def stop_all(self) -> None:
        """Runs have their own process group, so ending the server must end them too."""
        with self._lock:
            running = [j for j in self._jobs.values() if not j.done]
        for job in running:
            job.stop("Oberfläche beendet.")

    def get(self, job_id: str) -> Job | None:
        with self._lock:
            return self._jobs.get(job_id)
