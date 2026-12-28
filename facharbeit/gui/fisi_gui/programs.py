"""Where the app gets the programs it starts: only from absolute folders of the PATH outside the project.

A project folder can come from somebody else, and it is the working directory of most programs the app starts. A bare
name would find a program lying in it: on Windows CreateProcess and shutil.which() look into the working directory
before the PATH, elsewhere an empty or relative PATH entry does the same. So every program is started by its absolute
path, and what it starts itself gets a PATH without such entries.
"""
from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

PYTHON = "FISI_PYTHON"   # interpreter for scripts/export.sh and its filters
SHELL = "FISI_SH"        # shell for assets/mermaid.lua


def _inside(path: str, project: Path | None) -> bool:
    if project is None:
        return False
    try:
        return Path(path).resolve().is_relative_to(project.resolve())
    except (OSError, RuntimeError, ValueError):
        return True


def folders(project: Path | None = None) -> list[str]:
    """Usable PATH entries in their order."""
    found = (entry.strip('"') for entry in os.environ.get("PATH", os.defpath).split(os.pathsep))
    return [f for f in dict.fromkeys(found) if os.path.isabs(f) and not _inside(f, project)]


def find(name: str, project: Path | None = None) -> str | None:
    """Absolute path of a program, given by its name or by an absolute path; None if it is missing or not trusted."""
    if os.path.dirname(name):
        return shutil.which(name) if os.path.isabs(name) and not _inside(os.path.dirname(name), project) else None
    # With a folder in front, which() looks nowhere else; given only a name, it adds the working directory on Windows.
    return next((hit for f in folders(project) if (hit := shutil.which(os.path.join(f, name)))), None)


def need(name: str, project: Path | None = None) -> str:
    """Like find(), for a program that has to be there."""
    if hit := find(name, project):
        return hit
    raise FileNotFoundError(2, why_missing(name, project), name)


def why_missing(name: str, project: Path | None = None) -> str:
    if project is not None and find(name):
        return (f"{name} liegt im Projektordner. Von dort startet die App keine Programme. "
                "Wähle einen Projektordner, der nur Deine Unterlagen enthält.")
    return f"{name} nicht gefunden."


def environment(project: Path | None = None) -> dict[str, str]:
    """Environment for a program: what it starts by name is not looked up in the project either."""
    env = {**os.environ, "PATH": os.pathsep.join(folders(project)), PYTHON: sys.executable}
    env.pop(SHELL, None)
    if sys.platform == "win32":
        env["NoDefaultCurrentDirectoryInExePath"] = "1"   # cmd.exe, e.g. claude.cmd looking for node
    return env


def harden() -> None:
    """The same for this process, for what the standard library starts (webbrowser)."""
    os.environ["PATH"] = os.pathsep.join(folders())
    if sys.platform == "win32":
        os.environ["NoDefaultCurrentDirectoryInExePath"] = "1"
