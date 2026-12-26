"""Checklists and deadlines for the guided web version, read from the references of the skill.

Nothing is copied into code. If a reference changes its form, the build stops here
instead of quietly leaving something out.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

# phase -> (section of checklisten.md, group inside the section or None); a chamber file calls it "section: group"
CHECKLISTS = {"antrag": ("Projektantrag (IHK)", None),
              "doku": ("Projektdokumentation (IHK)", "Inhalt"),
              "abgabe": ("Projektdokumentation (IHK)", "Formales"),
              "fachgespraech": ("Präsentation", None)}

_ITEM = re.compile(r"^- \[ \] \[([^\]]+)\] (.+)$")
_DAY = r"(\d{2}\.\d{2}\.)"


def _item(line: str, section: str, source: str) -> dict:
    m = _ITEM.match(line)
    if not m:
        raise ValueError(f"{source}: Punkt ohne Kennzeichnung: {line[:60]}")
    # The id follows the wording: a changed requirement has to be looked at again.
    return {"id": hashlib.sha256(f"{section}|{m[2]}".encode()).hexdigest()[:12], "stufe": m[1], "text": m[2]}


def _items(text: str, section: str, group: str | None) -> list[dict]:
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    bodies = dict(zip(parts[1::2], parts[2::2]))
    if section not in bodies:
        raise ValueError(f"checklisten.md: Abschnitt „{section}“ fehlt.")
    out, current = [], None
    for line in bodies[section].splitlines():
        line = line.strip()
        if line.startswith("- [ ]"):
            item = _item(line, section, "checklisten.md")
            if group is None or current == group:
                out.append(item)
        elif line:
            current = line
    if not out:
        raise ValueError(f"checklisten.md: keine Punkte in „{section}“ / {group}.")
    return out


def _chamber_items(text: str, source: str) -> dict[str, list[dict]]:
    """Section „Checkliste“ of a chamber file by phase, {} without one. Same ids as the general list for the same wording."""
    part = re.search(r"^## Checkliste\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not part:
        return {}
    phases = {re.sub(r" \(IHK\)$", "", section) + (f": {group}" if group else ""): (phase, section)
              for phase, (section, group) in CHECKLISTS.items()}
    out: dict[str, list[dict]] = {}
    for block in re.split(r"^### ", part[1], flags=re.M)[1:]:
        title, _, body = block.partition("\n")
        if title.strip() not in phases:
            raise ValueError(f"{source}: Checkliste „{title.strip()}“ gehört zu keiner Phase.")
        phase, section = phases[title.strip()]
        out[phase] = [_item(line.strip(), section, source) for line in body.splitlines() if line.strip().startswith("- [ ]")]
    return out


def _deadlines(text: str, sources: str) -> dict:
    out = {}
    for key, name in (("sommer", "Frist Sommerprüfung"), ("winter", "Frist Winterprüfung")):
        row = re.search(rf"^\| {name} \| (.+?) \| V \| (L-\w+) \|$", text, re.M)
        if not row:
            raise ValueError(f"kammer-leipzig.md: Zeile „{name}“ fehlt.")
        found = {
            "antrag": re.search(rf"Antrag bis {_DAY}", row[1]),
            "bestaetigung": re.search(rf"[Bb]estätigung bis {_DAY}", row[1]),
            "durchfuehrung": re.search(rf"Durchführung {_DAY}–{_DAY}", row[1]),
            "abgabe": re.search(r"Abgabe (ca\. [^;]+)", row[1]),
            "fachgespraech": re.search(r"Fachgespräch ([^;]+)$", row[1]),
        }
        missing = [k for k, m in found.items() if not m]
        if missing:
            raise ValueError(f"kammer-leipzig.md: „{name}“ ohne {', '.join(missing)}.")
        out[key] = {k: (list(m.groups()) if k == "durchfuehrung" else m[1]) for k, m in found.items()}
        src = re.search(rf"^\| {row[2]} \| ([^|]+) \| (https://\S+) \| ([^|]+) \|$", sources, re.M)
        if not src:
            raise ValueError(f"quellen.md: Quelle {row[2]} fehlt.")
        out[key]["quelle"] = {"name": src[1].strip(), "url": src[2], "stand": src[3].strip()}
    return out


def guide_data(skill: Path) -> dict:
    read = lambda *p: skill.joinpath(*p).read_text(encoding="utf-8")  # noqa: E731
    lists = read("references", "checklisten.md")
    chambers = {f.stem.removeprefix("kammer-"): _chamber_items(f.read_text(encoding="utf-8"), f.name)
                for f in sorted((skill / "references").glob("kammer-*.md"))}
    return {"checklisten": {k: _items(lists, *where) for k, where in CHECKLISTS.items()},
            "checklisten_kammer": {k: v for k, v in chambers.items() if v},
            "fristen": {"leipzig": _deadlines(read("references", "kammer-leipzig.md"), read("research", "quellen.md"))}}
