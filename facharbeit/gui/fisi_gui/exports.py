"""What goes into an export, and whether a built file still fits its inputs (local server only).

After a successful export the app keeps fingerprints of every input and of the output in `.fisi-verlauf/exporte.json`.
Later they are compared with the files as they are now. Without an entry, or if something else has written the output
since, the answer is "unknown", never "current".
"""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import threading
from pathlib import Path

from . import programs, runner
from .checks import UserError, build_script_cmd, build_script_env, resolve_in

EXPORT_FILE = "exporte.json"
ENTRIES_MAX = 50
_LOCK = threading.Lock()
# Runs in its own process, like every script of the skill: images as export.sh looks for them.
# With -I, because -c would otherwise import modules lying in the working directory.
_IMAGES = ("import json, sys; from pathlib import Path; sys.path.insert(0, sys.argv[1]); "
           "from _markdown import lade; from check_ressourcen import entschluesseln, lokale_ressourcen; "
           "d = Path(sys.argv[2]); found = [z for _, z in lokale_ressourcen(lade(d).text)]; "
           "print(json.dumps(sorted({z if (d.parent / z).is_file() else entschluesseln(z) for z in found})))")
_PARTS = (("kundendoku", "Kundendokumentation"), ("admindoku", "Administratordokumentation"))
STATES = {"aktuell": "Passt zum Stand der Eingaben", "veraltet": "Veraltet", "unbekannt": "Aktualität unbekannt", "fehlt": "Noch nicht gebaut"}


def _sha(path: Path) -> str | None:
    try:
        with path.open("rb") as fh:
            return hashlib.file_digest(fh, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else hashlib.sha256(fh.read()).hexdigest()
    except OSError:
        return None


def fingerprints(project: Path, paths) -> dict[str, str | None]:
    """Hash of each file as it is now; None for one that is missing or outside the project."""
    def now(rel: str) -> str | None:
        try:
            path = resolve_in(project, rel)
            return _sha(path) if path.is_file() else None
        except (UserError, OSError, ValueError):
            return None
    return {rel: now(rel) for rel in paths}


def _read(project: Path) -> dict:
    try:
        data = json.loads(runner.own_file(project, EXPORT_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    files = data.get("dateien") if isinstance(data, dict) else None
    return {k: v for k, v in files.items() if isinstance(v, dict) and isinstance(v.get("eingaben"), dict)} if isinstance(files, dict) else {}


def _name(project: Path, path: Path) -> str:
    return path.relative_to(project).as_posix() if path.is_relative_to(project) else str(path)


def target(skill: Path, project: Path, params: dict) -> tuple[Path, Path]:
    """Source and output of an export; refuses what the export itself would refuse."""
    cmd = build_script_cmd(skill, project, "export", params)
    source = Path(cmd[2])
    return source, source.with_suffix(f".{cmd[3]}")


def inputs(skill: Path, project: Path, params: dict) -> dict[str, str | None]:
    """Fingerprint of every file the export reads: source, embedded PDFs, Word template and images."""
    source, _ = target(skill, project, params)
    env = build_script_env(project, "export", params)
    files = [source, *(Path(env[k]) for k in ("ANTRAG_PDF", "NACHWEIS_PDF", "REFERENCE_DOCX") if k in env)]
    try:
        proc = subprocess.run([sys.executable, "-I", "-c", _IMAGES, str(skill / "scripts"), str(source)], capture_output=True, text=True, timeout=60, cwd=programs.neutral())
        images = json.loads(proc.stdout) if proc.returncode == 0 else []
    except (OSError, ValueError, subprocess.TimeoutExpired):
        images = []
    files += [(source.parent / i).resolve() for i in images]
    return {_name(project, f): _sha(f) for f in files}


def status(project: Path, output: Path) -> dict:
    """Whether a built file still fits: {"stand", "titel", "sub", "quelle"?, "zeit"?}."""
    name, entry = _name(project, output), _read(project).get(_name(project, output))

    def answer(state: str, sub: str) -> dict:
        found = {k: entry[k] for k in ("quelle", "zeit", "bereiche") if k in entry} if entry and state in {"aktuell", "veraltet"} else {}
        return {"datei": name, "stand": state, "titel": STATES[state], "sub": sub, **found}

    now = _sha(output)
    if now is None:
        return answer("fehlt", f"{name} gibt es noch nicht.")
    if not entry:
        return answer("unbekannt", f"{name} wurde nicht über „Exportieren“ in dieser App gebaut oder stammt aus einer älteren Fassung der App.")
    if now != entry.get("ausgabe"):
        return answer("unbekannt", f"{name} wurde seit dem letzten Export in der App ersetzt oder geändert.")
    changed = [i for i, sha in entry["eingaben"].items() if _sha(Path(i) if Path(i).is_absolute() else project / i) != sha]
    if changed:
        more = f" und {len(changed) - 5} weitere" if len(changed) > 5 else ""
        return answer("veraltet", f"Seit dem Export geändert oder entfernt: {', '.join(changed[:5])}{more}. Baue die Datei neu.")
    return answer("aktuell", f"Seit dem Export hat sich keine Eingabe geändert ({', '.join(list(entry['eingaben'])[:6])}). Das sagt nichts über den Inhalt.")


def record(project: Path, output: Path, source: Path, before: dict, pages: list[dict]) -> None:
    """Keep what this export was built from. `before` was read before the build: a change during it counts as later."""
    sha = _sha(output)
    if sha is None:
        return
    with _LOCK:
        files = _read(project)
        files.pop(_name(project, output), None)
        files[_name(project, output)] = {"zeit": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                                         "quelle": _name(project, source), "ausgabe": sha, "eingaben": before, "bereiche": pages}
        path = runner.own_file(project, EXPORT_FILE)
        path.parent.mkdir(exist_ok=True)
        runner.write_atomic(path, json.dumps({"version": 1, "dateien": dict(list(files.items())[-ENTRIES_MAX:])}, ensure_ascii=False), mode=0o600)


def _headings(source: Path) -> list[str]:
    try:
        text = source.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    found = [(re.search(rf"(?m)^#\s+{name}\s*$", text), name) for _, name in _PARTS]
    return [name for m, name in sorted(((m.start(), name) for m, name in found if m))]


def plan(skill: Path, project: Path, params: dict, chamber: dict | None) -> dict:
    """The parts of the file in their order, the target and the state of a file that is already there."""
    source, output = target(skill, project, params)
    if not source.is_file():
        raise UserError(f"Die Datei {params.get('file')} gibt es im Projektordner nicht.")
    chamber = chamber or {}
    wanted = chamber.get("abgabe_teile") or {}
    parts = []

    def missing(key: str) -> dict:
        if key in wanted.get("teile", []):
            extra = " Sie entfällt nur bei einem rein technischen Projekt ohne Benutzer, mit Begründung." if key == "kundendoku" else ""
            return {"zustand": "offen", "text": f"Nicht enthalten. {chamber['name']} verlangt diesen Teil ({wanted.get('fundstelle', '')}).{extra}"}
        return {"zustand": "ohne", "text": "Nicht enthalten. Ob Deine Kammer diesen Teil verlangt, steht in ihrem Merkblatt."}

    if params.get("format") == "pdf":
        text = source.read_text(encoding="utf-8", errors="replace")
        head = re.match(r"---\s*\n(.*?)\n(?:---|\.\.\.)\s*(?:\n|$)", text, re.S)
        cover = str(params.get("deckblatt") or "") or ("1" if head and re.search(r"(?m)^pruefnummer:", head.group(1)) else "0")
        parts.append({"teil": "Deckblatt", **({"zustand": "dabei", "text": "Aus den Kopfangaben der Quelle"} if cover == "1"
                                              else {"zustand": "ohne", "text": "Keins: abgeschaltet, oder den Kopfangaben fehlt „pruefnummer:“."})})
        if str(params.get("toc") or "") != "0":
            parts.append({"teil": "Inhaltsverzeichnis", "zustand": "dabei", "text": "Wird erzeugt"})
        for key, title in (("antrag", "Genehmigter Antrag"), ("nachweis", "Nachweisblatt")):
            chosen = str(params.get(f"{key}_pdf") or "").strip()
            if chosen and not resolve_in(project, chosen).is_file():
                parts.append({"teil": title, "zustand": "offen", "text": f"{chosen} gibt es nicht mehr."})
            else:
                parts.append({"teil": title, **({"zustand": "dabei", "text": chosen} if chosen else missing(key))})
    parts.append({"teil": "Hauptteil", "zustand": "dabei", "text": _name(project, source)})
    present = _headings(source)
    for key, title in _PARTS:
        parts.append({"teil": title, **({"zustand": "dabei", "text": f"Kapitel in {_name(project, source)}"} if title in present else missing(key))})
    return {"ziel": _name(project, output), "teile": parts, "stand": status(project, output)}


def page_ranges(skill: Path, project: Path, output: Path, source: Path) -> list[dict]:
    """Pages of each part, measured by check_pdf.py; empty if it cannot tell."""
    if output.suffix != ".pdf":
        return []
    try:
        proc = runner.run_group([sys.executable, str(skill / "scripts" / "check_pdf.py"), str(output), "--json"], runner.SCRIPT_TIMEOUT,
                                env=programs.environment(project))
        report = json.loads(proc.stdout)
        found = report["teile"]
    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
        return []
    names = ["Hauptteil", *_headings(source)]
    if len(names) != len(found):
        names = [f"Teil {i}" for i in range(1, len(found) + 1)]
    return [{"teil": n, "ab": t["ab"], "bis": t["bis"]} for n, t in zip(names, found)]


def run(skill: Path, project: Path, params: dict):
    """The export itself plus what the result has to say about the file: (ScriptResult, state of the output)."""
    source, output = target(skill, project, params)
    before = inputs(skill, project, params)
    old = _sha(output)
    result = runner.run_script(skill, project, "export", params)
    if result.exit_code == 0:
        try:
            record(project, output, source, before, page_ranges(skill, project, output, source))
        except OSError:
            pass   # the export is there; without an entry its state reads as unknown
        return result, status(project, output)
    state = status(project, output)
    if old is not None:
        state = {**state, "alt": True, "hinweis": f"{state['datei']} ist noch die Datei von vorher und wurde nicht neu gebaut."}
    return result, state


def open_pdf(project: Path, rel: str) -> None:
    """Show a PDF of the project in the usual viewer of this computer. Only PDFs: any other file could be a program."""
    path = resolve_in(project, rel)
    if path.suffix.lower() != ".pdf" or not path.is_file():
        raise UserError("Öffnen geht nur mit einer PDF im Projektordner.")
    with path.open("rb") as fh:
        if fh.read(5) != b"%PDF-":
            raise UserError("Die Datei ist keine PDF.")
    try:
        if sys.platform == "win32":
            os.startfile(path)
        else:
            subprocess.Popen([programs.need("open" if sys.platform == "darwin" else "xdg-open", project), str(path)], stdin=subprocess.DEVNULL,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True, cwd=programs.neutral())
    except OSError as exc:
        raise UserError(f"Es ließ sich kein PDF-Programm starten. Öffne die Datei im Projektordner: {rel}") from exc
