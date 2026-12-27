"""Fields of the guided application form, read from the skill at build time.

Template (headings, what is expected), the questions for every chamber, the catalogues of single
chambers (typical objections) and the fictitious example 4 stay the only sources. If one of them changes its form, the build
stops here instead of quietly leaving something out.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

TEMPLATE = ("templates", "ihk-projektantrag.md")
QUESTIONS = ("references", "antragspruefung.md")
PROFILES = ("profiles", "profile.json")
EXAMPLE = ("examples", "beispiel-4-projektantrag-logging.md")

_HEAD = re.compile(r"^(#{2,3}) (\d+(?:\.\d+)?)\.? (.+)$", re.M)
_HINT = re.compile(r"\[\[(?:OFFEN|PRÜFEN)\s*:\s*([^\]]+)\]\]")
_ROW = re.compile(r"^\| ([^|]+) \| ([^|]+) \| ([^|]+) \|$")


def _sections(text: str) -> list[tuple[int, str, str, str]]:
    """(level, number, title, body) for every numbered ## / ### heading."""
    heads = list(_HEAD.finditer(text))
    out = []
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        out.append((len(m[1]), m[2], m[3].strip(), text[m.end():end].strip("\n")))
    return out


def _fields(template: str) -> tuple[str, list[dict]]:
    sections = _sections(template)
    if not sections:
        raise ValueError("ihk-projektantrag.md: keine nummerierten Überschriften.")
    head = template[:template.index("## ")].rstrip() + "\n"
    with_sub = {n.split(".")[0] for lvl, n, _, _ in sections if lvl == 3}
    fields = []
    for lvl, nr, title, body in sections:
        if lvl == 2 and nr in with_sub:
            fields.append({"nr": nr, "titel": title, "ebene": 2, "gruppe": True, "vorlage": body.strip()})
            continue
        fields.append({"nr": nr, "titel": title, "ebene": lvl, "gruppe": False, "vorlage": body.strip(),
                       "erwartung": [h.strip() for h in _HINT.findall(body)]})
    return head, fields


def _phases(body: str) -> list[dict]:
    out = []
    for line in body.splitlines():
        m = _ROW.match(line.strip())
        if not m or m[1].strip() in ("Phase", "---") or "Summe" in m[1]:
            continue
        out.append({"phase": m[1].strip(), "taetigkeiten": m[2].strip()})
    if len(out) < 4:
        raise ValueError("ihk-projektantrag.md: Zeitplan-Tabelle nicht erkannt.")
    return out


def _questions(text: str) -> dict[str, list[str]]:
    """Questions of antragspruefung.md by top-level field number. They hold for every chamber."""
    part = text.split("## Prüffragen je Feld", 1)
    out: dict[str, list[str]] = {}
    for line in part[-1].split("\n## ", 1)[0].splitlines() if len(part) == 2 else []:
        m = re.match(r"^\| (\d[^|]*) \| ([^|]+) \|$", line.strip())
        for n in re.findall(r"\b(\d)\b", m[1]) if m else []:
            out.setdefault(n, []).append(m[2].strip())
    if not out:
        raise ValueError("antragspruefung.md: keine Prüffragen je Feld.")
    return out


def _objections(catalogue: str, name: str) -> dict[str, list[dict]]:
    """Catalogue rows by top-level field number („3 Ausgangssituation und 4 Projektziel“ -> 3 and 4)."""
    part = catalogue.split("## Katalog der Beanstandungen", 1)
    if len(part) != 2:
        raise ValueError(f"{name}: Katalog fehlt.")
    out: dict[str, list[dict]] = {}
    for block in re.split(r"^### ", part[1].split("\n## ", 1)[0], flags=re.M)[1:]:
        title, _, rest = block.partition("\n")
        numbers = re.findall(r"\b(\d)\b", title)
        if not numbers:
            continue                                   # FIAE-only and general rules are not per field
        rows = []
        for line in rest.splitlines():
            m = _ROW.match(line.strip())
            if m and m[1].strip() not in ("Beanstandung", "---"):
                rows.append({"beanstandung": m[1].strip(), "stufe": m[2].strip(), "pruefen": m[3].strip()})
        for n in numbers:
            out.setdefault(n, []).extend(rows)
    if not out:
        raise ValueError(f"{name}: keine Beanstandungen je Feld.")
    return out


def _examples(example: str) -> dict[str, str]:
    if "FIKTIV" not in example[:400]:
        raise ValueError("Beispiel 4 ist nicht mehr als fiktiv gekennzeichnet.")
    return {nr: body.strip() for lvl, nr, _, body in _sections(example) if lvl == 2}


def antrag_data(skill: Path) -> dict:
    read = lambda p: skill.joinpath(*p).read_text(encoding="utf-8")  # noqa: E731
    head, fields = _fields(read(TEMPLATE))
    questions = _questions(read(QUESTIONS))
    chambers = json.loads(read(PROFILES))["kammern"]
    # Only the chamber a catalogue was collected at gets its objections.
    objections = {k: _objections(read(v["antragskatalog"].split("/")), v["antragskatalog"])
                  for k, v in chambers.items() if v.get("antragskatalog")}
    examples = _examples(read(EXAMPLE))
    for f in fields:
        top = f["nr"].split(".")[0]
        # Objections and example belong to the top-level section; sub-fields share them via the group.
        own = "." not in f["nr"]
        f["prueffragen"] = questions.get(top, []) if own else []
        f["beanstandungen"] = {k: v[top] for k, v in objections.items() if v.get(top)} if own else {}
        f["beispiel"] = examples.get(top, "") if own else ""
    plan = next((f for f in fields if f["nr"] == "5"), None)
    if not plan:
        raise ValueError("ihk-projektantrag.md: Abschnitt 5 (Zeitplanung) fehlt.")
    plan["zeitplan"] = _phases(plan["vorlage"])
    return {"kopf": head, "felder": fields, "quelle": "/".join(EXAMPLE)}
