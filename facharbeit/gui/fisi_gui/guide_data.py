"""Checklists and deadlines for the guided web version, read from the references of the skill.

Nothing is copied into code. If a reference changes its form, the build stops here
instead of quietly leaving something out.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

# phase -> (section of checklisten.md, group inside the section or None)
CHECKLISTS = {"antrag": ("Projektantrag (IHK)", None),
              "doku": ("Projektdokumentation (IHK)", "Inhalt"),
              "abgabe": ("Projektdokumentation (IHK)", "Formales"),
              "fachgespraech": ("Präsentation", None)}

_ITEM = re.compile(r"^- \[ \] \[([^\]]+)\] (.+)$")
_DAY = r"(\d{2}\.\d{2}\.)"


def _items(text: str, section: str, group: str | None) -> list[dict]:
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    bodies = dict(zip(parts[1::2], parts[2::2]))
    if section not in bodies:
        raise ValueError(f"checklisten.md: Abschnitt „{section}“ fehlt.")
    out, current = [], None
    for line in bodies[section].splitlines():
        line = line.strip()
        if line.startswith("- [ ]"):
            m = _ITEM.match(line)
            if not m:
                raise ValueError(f"checklisten.md: Punkt ohne Kennzeichnung: {line[:60]}")
            if group is None or current == group:
                # The id follows the wording: a changed requirement has to be looked at again.
                key = hashlib.sha256(f"{section}|{m[2]}".encode()).hexdigest()[:12]
                out.append({"id": key, "stufe": m[1], "text": m[2]})
        elif line:
            current = line
    if not out:
        raise ValueError(f"checklisten.md: keine Punkte in „{section}“ / {group}.")
    return out


def _deadlines(text: str, sources: str) -> dict:
    out = {}
    for key, name in (("sommer", "Frist Sommerprüfung"), ("winter", "Frist Winterprüfung")):
        row = re.search(rf"^\| {name} \| (.+?) \| V \| (L-\w+) \|$", text, re.M)
        if not row:
            raise ValueError(f"ihk-anforderungen.md: Zeile „{name}“ fehlt.")
        found = {
            "antrag": re.search(rf"Antrag bis {_DAY}", row[1]),
            "bestaetigung": re.search(rf"[Bb]estätigung bis {_DAY}", row[1]),
            "durchfuehrung": re.search(rf"Durchführung {_DAY}–{_DAY}", row[1]),
            "abgabe": re.search(r"Abgabe (ca\. [^;]+)", row[1]),
            "fachgespraech": re.search(r"Fachgespräch ([^;]+)$", row[1]),
        }
        missing = [k for k, m in found.items() if not m]
        if missing:
            raise ValueError(f"ihk-anforderungen.md: „{name}“ ohne {', '.join(missing)}.")
        out[key] = {k: (list(m.groups()) if k == "durchfuehrung" else m[1]) for k, m in found.items()}
        src = re.search(rf"^\| {row[2]} \| ([^|]+) \| (https://\S+) \| ([^|]+) \|$", sources, re.M)
        if not src:
            raise ValueError(f"quellen.md: Quelle {row[2]} fehlt.")
        out[key]["quelle"] = {"name": src[1].strip(), "url": src[2], "stand": src[3].strip()}
    return out


def guide_data(skill: Path) -> dict:
    read = lambda *p: skill.joinpath(*p).read_text(encoding="utf-8")  # noqa: E731
    lists = read("references", "checklisten.md")
    return {"checklisten": {k: _items(lists, *where) for k, where in CHECKLISTS.items()},
            "fristen": {"leipzig": _deadlines(read("references", "ihk-anforderungen.md"), read("research", "quellen.md"))}}
