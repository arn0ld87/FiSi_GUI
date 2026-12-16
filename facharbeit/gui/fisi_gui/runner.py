"""Run the skill's local scripts and headless Claude Code sessions.

Also holds everything else that touches the file system: the project's files,
the skill's library (templates, examples, references) and the run history.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

SCRIPT_TIMEOUT = 300  # seconds; pandoc/typst can be slow
JOB_TIMEOUT = 3600    # seconds; a full review takes minutes, not hours
JOB_EVENTS_MAX = 5000  # events kept per run
JOBS_KEPT = 20        # finished runs kept in memory; older ones live in the history
STDERR_MAX = 16_000   # characters of stderr kept per run
KILL_GRACE = 5        # seconds between asking a process to stop and killing it
DOC_SUFFIXES = {".md", ".txt", ".docx", ".odt", ".rtf", ".html", ".pdf", ".csv"}
TEXT_SUFFIXES = {".md", ".txt", ".csv", ".html"}
MAX_PREVIEW = 1_000_000  # bytes of a file shown in the inspector
SKIP_DIRS = {"node_modules", "__pycache__"}


class UserError(ValueError):
    """Input problem that is shown to the user as is."""


# --------------------------------------------------------------------------- paths

def resolve_in(base: Path, rel: str) -> Path:
    """Resolve rel inside base; refuse anything that leaves base."""
    if not rel:
        raise UserError("Keine Datei gewählt.")
    p = (base / rel).resolve()
    if p != base and base not in p.parents:
        raise UserError(f"Pfad liegt außerhalb des Projektordners: {rel}")
    return p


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

def skill_version(skill_dir: Path) -> str:
    """Newest version heading of the skill's CHANGELOG.md, or an empty string."""
    try:
        text = (skill_dir / "CHANGELOG.md").read_text(encoding="utf-8")
    except OSError:
        return ""
    m = re.search(r"^##\s+(\d+\.\d+\.\d+)", text, re.M)
    return m.group(1) if m else ""


def profiles(skill_dir: Path) -> dict:
    """Profession and chamber profiles from profiles/profile.json, reduced to what the GUI shows."""
    try:
        data = json.loads((skill_dir / "profiles" / "profile.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"berufe": [], "kammern": [], "standard": {}}
    return {
        "berufe": [{"key": k, "kurz": v.get("kurz", k.upper()), "name": v.get("name", k),
                    "max_stunden": v.get("max_stunden"), "fundstelle": v.get("max_stunden_fundstelle", "")}
                   for k, v in data.get("berufe", {}).items()],
        "kammern": [{"key": k, "name": v.get("name", k), "hinweis": v.get("hinweis", ""),
                     "prueferpraxis_berufe": v.get("prueferpraxis_berufe", [])}
                    for k, v in data.get("kammern", {}).items()],
        "standard": data.get("standard", {}),
    }


def tools() -> dict[str, bool]:
    """External programs the skill can use; none of them is required for the local checks of Markdown."""
    return {"pandoc": bool(shutil.which("pandoc")),
            "typst": bool(os.environ.get("TYPST") or shutil.which("typst")),
            "pdftotext": bool(shutil.which("pdftotext")),
            "pdfinfo": bool(shutil.which("pdfinfo")),
            "mmdc": bool(os.environ.get("MMDC") or shutil.which("mmdc"))}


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

EXIT_MEANING = {
    "check_doc": {0: "Lauf erfolgreich – Befunde im Bericht. Exit 0 heißt nicht „abgabefertig“.",
                  1: "Befund: offene Platzhalter oder mögliche Geheimnisse (--strict).",
                  2: "Nichts geprüft: Datei, Format oder Konverter fehlt."},
    "check_antrag": {0: "Keine Rechen- oder Rahmenbefunde. Exit 0 heißt nicht „bestanden“.",
                     1: "Befund: Rechen- oder Rahmenfehler (mit --strict auch Inhalt/Text).",
                     2: "Nichts geprüft: Datei, Format, Konverter oder Gesamtzeile fehlt."},
    "check_pdf": {0: "Gemessen. Kein Befund, der zählt; kein Urteil über den Inhalt.",
                  1: "Befund an der PDF (--strict).",
                  2: "Nichts geprüft: Datei oder Werkzeug fehlt."},
    "wirtschaftlichkeit": {0: "Gerechnet. Ergebnisse nur so gut wie die Annahmen.",
                           2: "Eingabefehler – nichts berechnet."},
    "export": {0: "Export erstellt.", 1: "Satzfehler – keine brauchbare Datei.",
               2: "Nichts exportiert (siehe Meldung)."},
}

# What a run does not tell. Shown under every result so that no run reads as a verdict.
NOT_CHECKED = {
    "check_antrag": "Ob der Antrag genehmigt wird, entscheidet der Prüfungsausschuss. "
                    "Fachliche Eignung und Qualität des Themas prüft das Skript nicht.",
    "check_doc": "Kein fachliches Review. Inhaltliche Richtigkeit und das Layout der fertigen PDF "
                 "prüft das Skript nicht; die Seitenzahl ist aus der Wortzahl geschätzt.",
    "check_pdf": "Inhalt und Lesbarkeit. Gemessen werden Seiten, Format, Dateigröße, Schriften "
                 "und, mit Quelle, der Wortbestand.",
    "wirtschaftlichkeit": "Die Annahmen. Das Ergebnis ist nur so gut wie die eingegebenen Werte; "
                          "ihre Quelle gehört ins Dokument.",
    "export": "Der Inhalt. Die fertige PDF danach mit „PDF prüfen“ messen.",
}
JSON_ACTIONS = {"check_doc", "check_antrag", "check_pdf"}
_SWITCH = {"toc": "TOC", "deckblatt": "DECKBLATT"}  # tri-state: "", "0", "1"
_FLAG = {"lof": "LOF", "lot": "LOT", "number_sections": "NUMBER_SECTIONS", "force": "FORCE"}
_TEXT = {"kurztitel": "KURZTITEL", "fusstext": "FUSSTEXT"}
_FILE = {"antrag_pdf": ("ANTRAG_PDF", ".pdf"), "nachweis_pdf": ("NACHWEIS_PDF", ".pdf"),
         "reference_docx": ("REFERENCE_DOCX", ".docx")}


@dataclass
class ScriptResult:
    action: str
    cmd: list[str]
    exit_code: int
    stdout: str
    stderr: str
    env: dict[str, str] = field(default_factory=dict)

    def report(self) -> dict | None:
        """The script's JSON report, if it wrote one."""
        if self.action not in JSON_ACTIONS:
            return None
        try:
            data = json.loads(self.stdout)
        except json.JSONDecodeError:
            return None
        return data if isinstance(data, dict) else None

    def as_dict(self) -> dict:
        meaning = EXIT_MEANING.get(self.action, {}).get(self.exit_code, "Unerwarteter Exit-Code.")
        return {"action": self.action, "cmd": self.cmd, "env": self.env, "exit_code": self.exit_code,
                "meaning": meaning, "not_checked": NOT_CHECKED.get(self.action, ""),
                "stdout": self.stdout, "stderr": self.stderr, "report": self.report()}


def _filled(params: dict, key: str) -> bool:
    return bool(str(params.get(key, "") or "").strip())


def _num(value, name: str) -> str:
    s = str(value).strip()
    if not s:
        raise UserError(f"{name} fehlt.")
    if re.match(r"-\s*[\d.,]", s):
        raise UserError(f"{name} darf nicht negativ sein: {s[:32]}")
    if len(s) > 32 or s.startswith("-"):
        raise UserError(f"{name} ist keine Zahl: {s}")
    return s


def _float_arg(value, name: str) -> str:
    """German number as a command line value that float() and zahl() read alike.

    Same convention as zahl() in the skill's _markdown.py: a comma is the decimal
    separator, 1.890 is a thousands group, and a group never starts with 0 (0.325).
    """
    s = _num(value, name).replace("€", "").replace(" ", "").replace(" ", "")
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"[1-9]\d{0,2}(\.\d{3})+", s):
        s = s.replace(".", "")
    if not re.fullmatch(r"[0-9]+(\.[0-9]+)?", s):
        raise UserError(f"{name} ist keine Zahl: {value}")
    if re.fullmatch(r"[1-9]\d{0,2}\.\d{3}", s):
        s += "0"  # 14,025 must not reach the script as the thousands group 14.025
    return s


def _limit_arg(value, name: str, whole: bool = False) -> str:
    """Positive German number (hours, pages, years); whole for options that take an int."""
    s = _float_arg(value, name)
    if float(s) <= 0:
        raise UserError(f"{name} muss größer als 0 sein: {value}")
    if not whole:
        return s
    if not float(s).is_integer():
        raise UserError(f"{name} muss eine ganze Zahl sein: {value}")
    return str(int(float(s)))


def _text_arg(value, name: str) -> str:
    """Free text for the command line. A leading dash would be read as an option."""
    s = str(value).strip()
    if s.startswith("-"):
        raise UserError(f"{name} darf nicht mit einem Bindestrich beginnen: {s[:40]}")
    return s


def _profile_key(skill_dir: Path, group: str, value) -> str:
    key = str(value).strip()
    known = {p["key"] for p in profiles(skill_dir)[group]}
    if key not in known:
        raise UserError(f"Unbekanntes Profil: {key}")
    return key


def _page_flags(params: dict, whole: bool = False) -> list[str]:
    out: list[str] = []
    for key, flag, name in (("min_pages", "--min-pages", "Mindestens Seiten"),
                            ("max_pages", "--max-pages", "Höchstens Seiten")):
        if _filled(params, key):
            out += [flag, _limit_arg(params[key], name, whole)]
    return out


def build_script_cmd(skill_dir: Path, project_dir: Path, action: str, params: dict) -> list[str]:
    """Translate GUI parameters into an argument list (never a shell string)."""
    py = sys.executable
    scripts = skill_dir / "scripts"
    if action == "check_doc":
        cmd = [py, str(scripts / "check_doc.py"), str(resolve_in(project_dir, params.get("file", "")))]
        cmd += _page_flags(params)
        if params.get("strict"):
            cmd.append("--strict")
        return cmd
    if action == "check_antrag":
        cmd = [py, str(scripts / "check_antrag.py"), str(resolve_in(project_dir, params.get("file", "")))]
        if _filled(params, "beruf"):
            cmd += ["--beruf", _profile_key(skill_dir, "berufe", params["beruf"])]
        if _filled(params, "kammer"):
            cmd += ["--kammer", _profile_key(skill_dir, "kammern", params["kammer"])]
        if _filled(params, "max_stunden"):
            cmd += ["--max-stunden", _limit_arg(params["max_stunden"], "Stundenrahmen")]
        if params.get("strict"):
            cmd.append("--strict")
        return cmd
    if action == "check_pdf":
        pdf = resolve_in(project_dir, params.get("file", ""))
        if pdf.suffix.lower() != ".pdf":
            raise UserError("Die PDF-Prüfung braucht eine PDF-Datei. Oben die exportierte PDF wählen.")
        cmd = [py, str(scripts / "check_pdf.py"), str(pdf)]
        if _filled(params, "quelle"):
            cmd += ["--quelle", str(resolve_in(project_dir, str(params["quelle"]).strip()))]
        if _filled(params, "max_mb"):
            cmd += ["--max-mb", _float_arg(params["max_mb"], "Dateigröße")]
        pages = _page_flags(params, whole=True)
        if pages and not _filled(params, "quelle"):
            raise UserError("Der Seitenrahmen des Textteils braucht die Markdown-Quelle.")
        cmd += pages
        if params.get("strict"):
            cmd.append("--strict")
        return cmd
    if action == "wirtschaftlichkeit":
        sub = params.get("sub")
        cmd = [py, str(scripts / "wirtschaftlichkeit.py")]
        if sub == "amort":
            cmd += ["amort", "--investition", _float_arg(params.get("investition", ""), "Investition"),
                    "--einsparung", _float_arg(params.get("einsparung", ""), "Einsparung")]
            if _filled(params, "laufend"):
                cmd += ["--laufend", _float_arg(params["laufend"], "Laufende Kosten")]
            if _filled(params, "periode"):
                cmd += ["--periode", _text_arg(params["periode"], "Periode")[:20]]
        elif sub == "nwa":
            cmd += ["nwa", str(resolve_in(project_dir, params.get("file", "")))]
            if _filled(params, "skala"):
                cmd += ["--skala", _text_arg(params["skala"], "Skala")[:10]]
        elif sub == "kosten":
            posten = [_text_arg(p, "Posten") for p in str(params.get("posten", "")).splitlines() if p.strip()]
            if not posten:
                raise UserError("Mindestens ein Posten nötig, z. B. Prüfling:40h*15")
            cmd += ["kosten", "--posten", *posten]
        elif sub == "strom":
            cmd += ["strom", "--watt", _float_arg(params.get("watt", ""), "Leistung"),
                    "--preis", _float_arg(params.get("preis", ""), "Preis")]
            if _filled(params, "stunden"):
                cmd += ["--stunden", _float_arg(params["stunden"], "Stunden")]
        elif sub == "tco":
            alts = [_text_arg(a, "Alternative") for a in str(params.get("alternativen", "")).splitlines() if a.strip()]
            if not alts:
                raise UserError("Mindestens eine Alternative nötig, z. B. A:einmalig=5000,jaehrlich=1200")
            cmd += ["tco", "--jahre", _limit_arg(params.get("jahre", ""), "Jahre", whole=True)]
            for a in alts:
                cmd += ["--alt", a]
        else:
            raise UserError(f"Unbekannte Rechnung: {sub}")
        return cmd
    if action == "export":
        src = resolve_in(project_dir, params.get("file", ""))
        if src.suffix.lower() != ".md":
            raise UserError("Export braucht eine Markdown-Datei (.md).")
        fmt = params.get("format")
        if fmt not in {"docx", "pdf", "html"}:
            raise UserError("Format muss docx, pdf oder html sein.")
        return ["bash", str(scripts / "export.sh"), str(src), fmt]
    raise UserError(f"Unbekannte Aktion: {action}")


def build_script_env(project_dir: Path, action: str, params: dict) -> dict[str, str]:
    """Environment variables export.sh reads; only what the GUI has set."""
    if action != "export":
        return {}
    env: dict[str, str] = {}
    for key, var in _FLAG.items():
        if params.get(key):
            env[var] = "1"
    for key, var in _SWITCH.items():
        value = str(params.get(key, "") or "").strip()
        if value in {"0", "1"}:
            env[var] = value
    for key, var in _TEXT.items():
        if _filled(params, key):
            env[var] = str(params[key]).strip()[:120]
    for key, (var, suffix) in _FILE.items():
        if _filled(params, key):
            p = resolve_in(project_dir, str(params[key]).strip())
            if p.suffix.lower() != suffix or not p.is_file():
                raise UserError(f"{var} braucht eine vorhandene {suffix}-Datei im Projektordner.")
            env[var] = str(p)
    return env


def run_script(skill_dir: Path, project_dir: Path, action: str, params: dict) -> ScriptResult:
    cmd = build_script_cmd(skill_dir, project_dir, action, params)
    extra = build_script_env(project_dir, action, params)
    if action in JSON_ACTIONS:
        cmd.append("--json")
    try:
        proc = subprocess.run(cmd, cwd=project_dir, capture_output=True, text=True, errors="replace",
                              timeout=SCRIPT_TIMEOUT, env={**os.environ, **extra})
    except subprocess.TimeoutExpired:
        return ScriptResult(action, cmd, 124, "", f"Abbruch nach {SCRIPT_TIMEOUT} s.", extra)
    return ScriptResult(action, cmd, proc.returncode, proc.stdout, proc.stderr, extra)


# --------------------------------------------------------------------------- history

HISTORY_DIR = ".fisi-verlauf"
HISTORY_FILE = "verlauf.jsonl"
HISTORY_LIMIT = 200       # entries kept
HISTORY_ENTRY_MAX = 400_000  # bytes per entry; larger results are stored without their raw output


class History:
    """Runs of one project, stored in the project folder so they survive a restart."""

    def __init__(self, project_dir: Path) -> None:
        self.path = project_dir / HISTORY_DIR / HISTORY_FILE
        self._lock = threading.Lock()

    def _read(self) -> list[dict]:
        try:
            # not splitlines(): U+2028 and U+0085 stay unescaped inside an entry
            lines = self.path.read_text(encoding="utf-8").split("\n")
        except OSError:
            return []
        out = []
        for line in lines:
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(entry, dict) and entry.get("id"):
                out.append(entry)
        return out

    def _write(self, lines: list[str]) -> None:
        """Replace the file in one step: a crash or a parallel reader never sees half of it."""
        fd, tmp = tempfile.mkstemp(dir=self.path.parent, prefix=".verlauf-")  # created with mode 0600
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                fh.writelines(line + "\n" for line in lines)
            os.replace(tmp, self.path)
        except BaseException:
            Path(tmp).unlink(missing_ok=True)
            raise

    def add(self, entry: dict) -> dict:
        entry = {"id": uuid.uuid4().hex[:12], "zeit": time.strftime("%Y-%m-%dT%H:%M:%S"), **entry}
        line = json.dumps(entry, ensure_ascii=False)
        if len(line.encode()) > HISTORY_ENTRY_MAX:
            slim = dict(entry)
            result = dict(slim.get("result") or {})
            result.update(stdout="", stderr="(Rohausgabe zu groß für den Verlauf)")
            slim["result"] = result
            slim["events"] = [e for e in slim.get("events", []) if e.get("kind") != "tool"][-40:]
            line = json.dumps(slim, ensure_ascii=False)
            entry = slim
        with self._lock:
            entries = self._read()[-(HISTORY_LIMIT - 1):]
            try:
                self.path.parent.mkdir(exist_ok=True)
                self._write([json.dumps(old, ensure_ascii=False) for old in entries] + [line])
            except OSError:
                pass  # a read-only project folder must not break the run itself
        return entry

    def extend(self, entry_id: str, events: list[dict], **fields) -> bool:
        """Append the events of a follow-up turn to a stored conversation."""
        with self._lock:
            entries = self._read()
            for entry in entries:
                if entry.get("id") == entry_id:
                    entry["events"] = (entry.get("events") or []) + events
                    entry.update(fields)
                    break
            else:
                return False
            try:
                self._write([json.dumps(entry, ensure_ascii=False) for entry in entries])
            except OSError:
                return False
        return True

    def summaries(self) -> list[dict]:
        keys = ("id", "zeit", "art", "key", "label", "datei", "exit_code", "kurz")
        return [{k: e.get(k) for k in keys} for e in reversed(self._read())]

    def get(self, entry_id: str) -> dict | None:
        return next((e for e in self._read() if e.get("id") == entry_id), None)

    def clear(self) -> None:
        with self._lock:
            try:
                self.path.unlink()
            except OSError:
                pass


def script_summary(result: ScriptResult) -> str:
    """One line for the history list."""
    report = result.report()
    if result.exit_code == 2:
        return "nichts geprüft" if result.action in JSON_ACTIONS else "nichts ausgeführt"
    if report is not None:
        befunde = report.get("befunde") or []
        zaehlt = sum(1 for b in befunde if b.get("gewicht") == "immer")
        if not befunde:
            return "kein Befund"
        n = "1 Befund" if len(befunde) == 1 else f"{len(befunde)} Befunde"
        return n + (f", davon {zaehlt} {'zählt' if zaehlt == 1 else 'zählen'} immer" if zaehlt else "")
    return EXIT_MEANING.get(result.action, {}).get(result.exit_code, f"Exit {result.exit_code}").split(".")[0]


# --------------------------------------------------------------------------- Claude Code

PERMISSIONS = ("read", "edit")
# Scripts a run may start. gen_commands.py and dist.sh change the skill itself and stay out.
CLAUDE_SCRIPTS = ("check_antrag.py", "check_doc.py", "check_pdf.py", "wirtschaftlichkeit.py")
_SESSION_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}")
_MODEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:/@\[\]-]{0,127}")


def claude_unsafe() -> bool:
    """FISI_CLAUDE_UNSAFE=1 starts Claude Code without any permission checks. Never set in the end-user bundle."""
    return os.environ.get("FISI_CLAUDE_UNSAFE") == "1"


def claude_bin() -> str | None:
    return os.environ.get("FISI_CLAUDE_BIN") or shutil.which("claude")


def build_claude_cmd(binary: str, prompt: str, skill_dir: Path, permission: str,
                     session_id: str | None, model: str | None) -> list[str]:
    if permission not in PERMISSIONS:
        raise UserError(f"Unbekannte Berechtigung: {permission}")
    if session_id and not _SESSION_ID.fullmatch(session_id):
        raise UserError("Ungültige Sitzungskennung.")
    if model and not _MODEL.fullmatch(model):
        raise UserError("Ungültiger Modellname.")
    if prompt.startswith("-"):
        prompt = " " + prompt  # an answer such as "- Punkt 1" is text, not an option
    scripts = skill_dir / "scripts"
    allowed = ["Read", "Glob", "Grep", "Skill",
               *(f"Bash(python3 {scripts}/{name} *)" for name in CLAUDE_SCRIPTS),
               f"Bash(bash {scripts}/export.sh *)"]
    cmd = [binary, "-p", prompt, "--output-format", "stream-json", "--verbose",
           "--add-dir", str(skill_dir)]
    if claude_unsafe():
        cmd += ["--dangerously-skip-permissions"]
    else:
        if permission == "edit":
            allowed += ["Edit", "Write"]
            cmd += ["--permission-mode", "acceptEdits"]
        cmd += ["--allowedTools", *allowed]
    if session_id:
        cmd += ["--resume", session_id]
    if model:
        cmd += ["--model", model]
    return cmd


def parse_stream_line(line: str) -> list[dict]:
    """Map one stream-json line to zero or more GUI events."""
    line = line.strip()
    if not line:
        return []
    try:
        msg = json.loads(line)
    except json.JSONDecodeError:
        return [{"kind": "log", "text": line}]
    try:
        return _stream_events(msg)
    except (AttributeError, TypeError):  # valid JSON in an unexpected shape must not end the run
        return [{"kind": "log", "text": line[:2000]}]


def _stream_events(msg: dict) -> list[dict]:
    t = msg.get("type")
    if t == "system" and msg.get("subtype") == "init":
        return [{"kind": "session", "session_id": msg.get("session_id"), "model": msg.get("model")}]
    if t == "assistant":
        events = []
        for block in msg.get("message", {}).get("content", []):
            if block.get("type") == "text" and block.get("text", "").strip():
                events.append({"kind": "text", "text": block["text"]})
            elif block.get("type") == "tool_use":
                events.append({"kind": "tool", "text": _tool_summary(block)})
        return events
    if t == "result":
        return [{"kind": "result", "is_error": bool(msg.get("is_error")),
                 "text": msg.get("result") or "", "session_id": msg.get("session_id"),
                 "cost_usd": msg.get("total_cost_usd"), "duration_ms": msg.get("duration_ms"),
                 "denials": [d.get("tool_name") for d in msg.get("permission_denials") or []]}]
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
            self._proc = subprocess.Popen(self.cmd, cwd=self.cwd, stdout=subprocess.PIPE,
                                          stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, bufsize=1,
                                          text=True, encoding="utf-8", errors="replace", start_new_session=True)
            if self._stopped:  # cancelled while the process was starting
                self._kill()
            timer = threading.Timer(JOB_TIMEOUT, self.stop, args=(f"Abbruch nach {JOB_TIMEOUT // 60} Minuten.",))
            timer.daemon = True
            timer.start()
            reader = threading.Thread(target=err.read, args=(self._proc.stderr,), daemon=True)
            reader.start()
            for line in self._proc.stdout:
                for ev in parse_stream_line(line):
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
                self._kill()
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
            self._kill()

    def _signal(self, name: str) -> None:
        try:
            if hasattr(os, "killpg"):
                os.killpg(self._proc.pid, getattr(signal, name))
            elif name == "SIGTERM":
                self._proc.terminate()
            else:
                self._proc.kill()
        except OSError:
            pass  # already gone

    def _kill(self) -> None:
        """Ask the whole process group to stop, then insist."""
        self._signal("SIGTERM")
        try:
            self._proc.wait(timeout=KILL_GRACE)
        except subprocess.TimeoutExpired:
            pass
        self._signal("SIGKILL")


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
