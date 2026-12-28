"""Rules of the local checks: form values in, argument list and result out.

Runs in two places: in the local server (runner.py starts the script as a process)
and inside Pyodide in the browser (webrun.py runs it in the same interpreter).
Standard library only, and nothing here may start a process.
"""
from __future__ import annotations

import hashlib
import json
import re
import shlex
import sys
from dataclasses import dataclass, field
from pathlib import Path

from . import modes
from .modes import profiles  # shared profile catalogue, also used in API material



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


def output_in(base: Path, path: Path) -> Path:
    """A file the app is about to write or replace. Never through a link, not even a dangling one: writing follows it."""
    if path.is_symlink():
        raise UserError(f"{path.name} ist eine Verknüpfung. Die App schreibt nicht durch Verknüpfungen; entferne sie und starte neu.")
    parent, base = path.parent.resolve(), base.resolve()
    if parent != base and base not in parent.parents:
        raise UserError(f"{path.name} liegt außerhalb des Projektordners; dort wird nicht geschrieben.")
    if path.exists() and not path.is_file():
        raise UserError(f"{path.name} ist keine Datei; dort wird nicht geschrieben.")
    return path


# --------------------------------------------------------------------------- skill facts

def skill_version(skill_dir: Path) -> str:
    """Newest version heading of the skill's CHANGELOG.md, or an empty string."""
    try:
        text = (skill_dir / "CHANGELOG.md").read_text(encoding="utf-8")
    except OSError:
        return ""
    m = re.search(r"^##\s+(\d+\.\d+\.\d+)", text, re.M)
    return m.group(1) if m else ""


# The digest refers to the actual rules, not a release label that may still be unchanged.
PROOF_ACTIONS = {"check_antrag", "check_doc"}
SOURCE_MAX = 20 * 1024 * 1024  # same bound as the skill's loader


def rule_version(skill_dir: Path) -> str | None:
    digest = hashlib.sha256()
    for path in [*(skill_dir / "scripts" / f"{n}.py" for n in ("_bericht", "_markdown", "check_antrag", "check_doc")),
                 skill_dir / "profiles" / "profile.json", Path(__file__)]:
        try:
            raw = path.read_bytes()
        except OSError:
            return None  # incomplete/missing rules cannot provide evidence
        digest.update(path.name.encode() + b"\0" + raw + b"\0")
    return digest.hexdigest()


def source_bytes(path: Path) -> bytes:
    if not path.is_file():
        raise UserError(f"Datei nicht gefunden: {path.name}")
    with path.open("rb") as f:
        raw = f.read(SOURCE_MAX + 1)
    if len(raw) > SOURCE_MAX:
        raise UserError(f"Datei ist zu groß: {path.name}")
    return raw


def source_text(path: Path, raw: bytes) -> str | None:
    if path.suffix.lower() not in {".md", ".txt", ".csv", ".html"}:
        return None
    return raw.decode("utf-8", errors="replace")


def source_state(skill_dir: Path, project_dir: Path, rel: str, include_text: bool = False) -> dict:
    path = resolve_in(project_dir, rel)
    raw = source_bytes(path)
    out = {"hash": hashlib.sha256(raw).hexdigest(), "rules": rule_version(skill_dir)}
    if include_text:
        out["text"] = source_text(path, raw)
    return out


def check_proof(action: str, cmd: list[str], raw: bytes, report: dict, rules: str) -> dict:
    return {"hash": hashlib.sha256(raw).hexdigest(), "rules": rules, "action": action,
            "flags": cmd[3:-1],  # actual validated command options, before --json
            "profile": {k: report[k] for k in ("beruf", "kammer", "rahmen_stunden") if k in report}}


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


def export_handoff(command: str, cwd: Path | None = None) -> dict | None:
    """What a denied call of export.sh was meant to do, as input for the local export; None for any other command.

    Only what the export form knows is taken over, and never FORCE: replacing a file stays a choice of the user.
    The values come from the model and only fill the form; build_script_cmd and build_script_env check them as usual.
    """
    try:
        words = shlex.split(command)
    except ValueError:   # unbalanced quotes: still a denied export, but nothing to take over
        return {"file": "", "params": {}} if "export.sh" in command else None
    at = next((i for i, w in enumerate(words) if w.rsplit("/", 1)[-1] == "export.sh"), None)
    if at is None:
        return None

    def local(path: str) -> str:
        """Relative to the project folder, as the file lists of the GUI name it."""
        if cwd is not None and path.startswith("/"):
            for base in (cwd, cwd.resolve()):
                if Path(path).is_relative_to(base):
                    return Path(path).relative_to(base).as_posix()
        return path.removeprefix("./")

    known = {**{var: (key, "switch") for key, var in _SWITCH.items()}, **{var: (key, "text") for key, var in _TEXT.items()},
             **{var: (key, "flag") for key, var in _FLAG.items() if var != "FORCE"},
             **{var: (key, "file") for key, (var, _suffix) in _FILE.items()}}
    params: dict = {}
    plain: list[str] = []
    for i, word in enumerate(words):
        if i > at and re.fullmatch(r"[|&;<>].*|\d?>.*", word):
            break   # what follows belongs to another command
        name, eq, value = word.partition("=")
        if eq and name in known:
            key, kind = known[name]
            if kind == "flag":
                if value in {"1", "true", "yes", "ja", "on"}:
                    params[key] = True
            elif kind != "switch" or value in {"0", "1"}:
                params[key] = local(value) if kind == "file" else value[:120]
        elif i > at and not re.fullmatch(r"[A-Z_]+", name if eq else ""):
            plain.append(word)
    if len(plain) > 1 and plain[1] in {"pdf", "docx", "html"}:
        params["format"] = plain[1]
    return {"file": local(plain[0]) if plain else "", "params": params}


def diagram_reason(stderr: str) -> str:
    """Why assets/mermaid.lua could not draw a diagram, and what helps: its "Grund:" and "Abhilfe:" lines."""
    return " ".join(line for line in stderr.splitlines() if line.startswith(("Grund: ", "Abhilfe: ")))


@dataclass
class ScriptResult:
    action: str
    cmd: list[str]
    exit_code: int
    stdout: str
    stderr: str
    env: dict[str, str] = field(default_factory=dict)
    proof: dict | None = None
    checked_text: str | None = None  # transient; never copied to history

    def report(self) -> dict | None:
        """The script's JSON report, if it wrote one."""
        if self.action not in JSON_ACTIONS:
            return None
        try:
            data = json.loads(self.stdout)
        except json.JSONDecodeError:
            return None
        return data if isinstance(data, dict) else None

    def warning(self) -> dict | None:
        """An export that was written, but with Mermaid source where diagrams belong."""
        if self.action != "export" or self.exit_code != 0:
            return None
        n = len(re.findall(r"^Mermaid-Diagramm \d+ ließ sich nicht rendern", self.stderr, re.M))
        if n:
            return {"text": f"{'1 Diagramm fehlt' if n == 1 else f'{n} Diagramme fehlen'} im Export; "
                            "dort steht nur der Mermaid-Code.", "sub": diagram_reason(self.stderr)}
        missing = re.search(r"^Hinweis: (Mermaid-Blöcke gefunden, .*)", self.stderr, re.M)
        return {"text": "Die Diagramme fehlen im Export; dort steht nur der Mermaid-Code.",
                "sub": missing[1]} if missing else None

    def as_dict(self) -> dict:
        meaning = EXIT_MEANING.get(self.action, {}).get(self.exit_code, "Unerwarteter Exit-Code.")
        return {"action": self.action, "cmd": self.cmd, "env": self.env, "exit_code": self.exit_code,
                "meaning": meaning, "warning": self.warning(), "not_checked": NOT_CHECKED.get(self.action, ""),
                "stdout": self.stdout, "stderr": self.stderr, "report": self.report(),
                **({"proof": self.proof} if self.proof else {})}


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


NO_CHAMBER = "Lege zuerst Deine Kammer fest. Das Programm rät sie nicht, weil Fristen, Umfang und Regeln je Kammer verschieden sind."


def _profile_key(skill_dir: Path, group: str, value) -> str:
    key = str(value).strip()
    known = {p["key"] for p in profiles(skill_dir)[group]}
    if group == "berufe" and key == "unbekannt":
        raise UserError("Beruf unbekannt oder mehrdeutig. Bitte einen unterstützten Ausbildungsberuf in der Projektakte oder im Prüfformular eindeutig auswählen.")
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


def _chamber(skill_dir: Path, params: dict) -> list[str]:
    if not _filled(params, "kammer"):
        raise UserError(NO_CHAMBER)
    return ["--kammer", _profile_key(skill_dir, "kammern", params["kammer"])]


def build_script_cmd(skill_dir: Path, project_dir: Path, action: str, params: dict) -> list[str]:
    """Translate GUI parameters into an argument list (never a shell string)."""
    py = sys.executable
    scripts = skill_dir / "scripts"
    if action == "check_doc":
        cmd = [py, str(scripts / "check_doc.py"), str(resolve_in(project_dir, params.get("file", "")))]
        cmd += _page_flags(params)
        cmd += _chamber(skill_dir, params)
        if params.get("strict"):
            cmd.append("--strict")
        return cmd
    if action == "check_antrag":
        cmd = [py, str(scripts / "check_antrag.py"), str(resolve_in(project_dir, params.get("file", "")))]
        if _filled(params, "beruf"):
            cmd += ["--beruf", _profile_key(skill_dir, "berufe", params["beruf"])]
        cmd += _chamber(skill_dir, params)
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
        output_in(project_dir, src.with_suffix(f".{fmt}"))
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
    kurz = EXIT_MEANING.get(result.action, {}).get(result.exit_code, f"Exit {result.exit_code}").split(".")[0]
    warning = result.warning()
    return f"{kurz}, aber: {warning['text'].split(' im Export')[0]}" if warning else kurz


def history_entry(result: ScriptResult, params: dict) -> dict:
    """What the history keeps of a run; id and time are added by the store."""
    label = modes.LOCAL_ACTIONS.get(result.action, (result.action, ""))[0]
    if result.action == "wirtschaftlichkeit":
        label += f" ({params.get('sub')})"
    kammer = str((result.report() or {}).get("kammer") or "")
    return {"art": "script", "key": result.action, "label": label, "datei": str(params.get("file") or ""),
            **({"kammer": kammer} if kammer else {}),
            "exit_code": result.exit_code, "kurz": script_summary(result), "params": params,
            "result": result.as_dict()}
