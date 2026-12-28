"""Where the app gets the programs it starts: only from absolute folders of the PATH outside the project.

A project folder can come from somebody else, and it is the working directory of most programs the app starts. A bare
name would find a program lying in it: on Windows CreateProcess and shutil.which() look into the working directory
before the PATH, elsewhere an empty or relative PATH entry does the same. So every program is started by its absolute
path, and what it starts itself gets a PATH without such entries.

Many programs also load settings or code from the working directory and the folders above it (Puppeteer runs
.puppeteerrc.cjs, version managers read .tool-versions). Only Claude Code works in the project; everything else is
started in neutral(), with full paths to its files.
"""
from __future__ import annotations

import os
import re
import shutil
import sys
from pathlib import Path

PYTHON = "FISI_PYTHON"   # interpreter for scripts/export.sh and its filters
SHELL = "FISI_SH"        # shell for assets/mermaid.lua


# Would load code named by the environment, possibly relative to the working directory: PYTHONPATH=":/x" holds an empty entry.
DROPPED = ("PYTHONPATH", "BASH_ENV", "ENV", SHELL)


def neutral() -> str:
    """A folder only administrators can write to, like all folders above it. A temporary folder would not do: anybody on
    the computer may put a file into /tmp."""
    return (os.environ.get("SystemRoot") or "C:\\Windows") if sys.platform == "win32" else "/"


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


def bash(project: Path | None = None) -> str | None:
    """The bash that can run export.sh. On Windows that is the one of Git: the bash.exe of the system starts WSL, which
    has other paths and programs or is not set up at all, and Git usually puts only git itself on the PATH."""
    if sys.platform != "win32":
        return find("bash", project)
    system = [Path(os.environ[k]) for k in ("SystemRoot", "windir") if os.environ.get(k)]

    def wsl(path: str) -> bool:
        return any(Path(os.path.normcase(s)) in Path(os.path.normcase(path)).parents for s in system) or "windowsapps" in path.lower()

    hits = (shutil.which(os.path.join(f, "bash")) for f in folders(project))
    if hit := next((h for h in hits if h and not wsl(h)), None):
        return hit
    git = find("git", project)
    roots = [*(Path(git).parents[1:3] if git else ()),
             *(Path(os.environ[k]) / rest for k, rest in (("ProgramW6432", "Git"), ("ProgramFiles", "Git"), ("LOCALAPPDATA", "Programs/Git"))
               if os.environ.get(k))]
    return next((hit for r in roots if (hit := find(str(r / "bin" / "bash"), project))), None)


def direct(path: str) -> str | None:
    """The program behind a batch file as npm creates them (claude.cmd); any other path as it is, None if unknown.

    cmd.exe would run the batch file. It cuts arguments at a line break, reads & and % in them as commands and takes
    8191 characters at most: no way to hand over a prompt.
    """
    if sys.platform != "win32" or not path.lower().endswith((".cmd", ".bat")):
        return path
    try:
        text = Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    for rest in re.findall(r'"%(?:~dp0|dp0%)[\\/]?([^"%]+\.exe)"', text, re.I):
        program = Path(path).parent / rest.replace("\\", "/")
        if program.name.lower() != "node.exe" and program.is_file():
            return os.path.normpath(program)
    return None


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
    env = {**os.environ, "PATH": os.pathsep.join(folders(project)), PYTHON: sys.executable,
           "PYTHONIOENCODING": "utf-8"}   # run_group() reads UTF-8, Windows would write its own code page
    for name in DROPPED:
        env.pop(name, None)
    if sys.platform == "win32":
        env["NoDefaultCurrentDirectoryInExePath"] = "1"   # cmd.exe, e.g. claude.cmd looking for node
    return env


def harden() -> None:
    """The same for this process, for what the standard library starts (webbrowser)."""
    os.environ["PATH"] = os.pathsep.join(folders())
    if sys.platform == "win32":
        os.environ["NoDefaultCurrentDirectoryInExePath"] = "1"
