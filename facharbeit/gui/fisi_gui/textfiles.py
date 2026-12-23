"""Text files the learner edits in the UI: read exactly, saved only if nobody else changed them.

The project folder is shared with Claude Code and other editors, and the UI saves by itself after a
pause in typing. Every save therefore names the version it is based on; if the file on disk is another
one by now, nothing is written and the learner decides.
"""
from __future__ import annotations

import hashlib
import tempfile
from pathlib import Path

from . import runner

SUFFIXES = {".md", ".txt", ".csv"}
EDIT_MAX = 800_000   # bytes; the JSON around the text still fits into server.MAX_BODY
DRAFT_NAME = {"check_antrag": "entwurf.md", "check_doc": "entwurf.md", "wirtschaftlichkeit": "nutzwertanalyse.csv"}


class Conflict(runner.UserError):
    """Nothing was saved. code: "exists" (a new file was asked for) or "changed"; version: what is there now."""

    def __init__(self, message: str, code: str, version: str | None) -> None:
        super().__init__(message)
        self.code, self.version = code, version


def _version(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _path(project: Path, rel: str) -> Path:
    path = runner.resolve_in(project, rel)
    inside = path.relative_to(project)
    if any(part.startswith(".") for part in (*Path(rel).parts, *inside.parts)):
        raise runner.UserError(f"„{rel}“: Versteckte Dateien und Ordner bearbeitet die Oberfläche nicht.")
    if path.suffix.lower() not in SUFFIXES:
        raise runner.UserError(f"„{rel}“: Schreiben geht nur in Dateien mit der Endung .md, .txt oder .csv.")
    return path


def _check_size(rel: str, size: int) -> None:
    if size > EDIT_MAX:
        raise runner.UserError(f"„{rel}“ ist zu groß zum Bearbeiten. Möglich sind höchstens {EDIT_MAX // 1000} KB.")


def open_text(project: Path, rel: str) -> dict:
    """Whole text and its version. Refuses what could not be written back unchanged."""
    path = _path(project, rel)
    if not path.is_file():
        raise runner.UserError(f"Datei nicht gefunden: {rel}")
    _check_size(rel, path.stat().st_size)
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        raise runner.UserError(f"„{rel}“ ist nicht als UTF-8 gespeichert. Damit keine Umlaute verloren gehen, "
                               "bearbeitet die Oberfläche sie nicht. Speichere sie in Deinem Editor als UTF-8.") from None
    return {"text": text.replace("\r\n", "\n"), "version": _version(raw)}


def save_text(project: Path, rel: str, text: str, version: str | None) -> dict:
    """Writes the text if the file still has `version`; None means: the file must not exist yet."""
    path = _path(project, rel)
    _check_size(rel, len(text.encode("utf-8")))
    if not path.parent.is_dir():
        raise runner.UserError(f"Ordner fehlt im Projektordner: {Path(rel).parent}")
    if path.exists() and not path.is_file():
        raise runner.UserError(f"„{rel}“ ist keine Datei.")
    old = path.read_bytes() if path.exists() else None
    now = _version(old) if old is not None else None
    if now != version:
        if version is None:
            raise Conflict(f"„{rel}“ gibt es schon.", "exists", now)
        raise Conflict(f"„{rel}“ wurde inzwischen außerhalb dieser Ansicht {'geändert' if old is not None else 'gelöscht'}.",
                       "changed", now)
    text = text.replace("\r\n", "\n")
    if old is None:
        raw = text.encode("utf-8")
        try:
            with path.open("xb") as fh:   # exclusive: no gap between the check above and the write
                try:
                    fh.write(raw)
                    fh.flush()
                except BaseException:
                    fh.close()
                    path.unlink(missing_ok=True)
                    raise
        except FileExistsError:
            raise Conflict(f"„{rel}“ gibt es schon.", "exists", _version(path.read_bytes())) from None
    else:
        if b"\r\n" in old:   # a file from Windows keeps its line endings
            text = text.replace("\n", "\r\n")
        raw = text.encode("utf-8")
        runner.write_atomic(path, text, newline="")
    return {"file": str(path.relative_to(project)), "version": _version(raw)}


def run_draft(skill_dir: Path, action: str, params: dict, text: str | None) -> dict:
    """One check or calculation on unsaved text, in a folder of its own; no history entry."""
    name = DRAFT_NAME.get(action)
    if not name:
        raise runner.UserError("Diese Prüfung gibt es im Editor nicht.")
    params = {k: v for k, v in params.items() if k != "file"}
    with tempfile.TemporaryDirectory(prefix="fisi-", ignore_cleanup_errors=True) as tmp:
        folder = Path(tmp).resolve()
        if text is not None:
            (folder / name).write_bytes(text.encode("utf-8"))
            params["file"] = name
        return runner.run_script(skill_dir, folder, action, params).as_dict()
