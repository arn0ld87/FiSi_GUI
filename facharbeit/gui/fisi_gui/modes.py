"""Mode catalogue of the abschlussarbeit skill, phases and prompt building.

Purpose, input and "not for" lines are read from the skill's own mode files
(modes/<key>.md) and the prompt text from its slash-command wrappers
(commands/fisi-<key>.md), so the GUI never drifts from the skill. The GUI only
adds what the skill does not know: a short label, the phase of the way to the
exam and whether a mode is naturally a conversation.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

# Local checks next to the Claude runs. Keys refer to runner.build_script_cmd.
CHECK_DOC = "check_doc"
CHECK_ANTRAG = "check_antrag"
CHECK_PDF = "check_pdf"
WIRT = "wirtschaftlichkeit"
EXPORT = "export"

LOCAL_ACTIONS = {
    CHECK_ANTRAG: ("Antrag nachrechnen",
                   "Zeitplanung, Stundenrahmen und Pflichtangaben des Projektantrags mechanisch prüfen"),
    CHECK_DOC: ("Dokument prüfen",
                "Platzhalter, Gliederung, Beschriftungen, Summenzeilen und Umfang mechanisch prüfen"),
    CHECK_PDF: ("PDF prüfen",
                "Seiten je Teil, Seitenformat, Dateigröße und Schriften der fertigen PDF messen"),
    WIRT: ("Wirtschaftlichkeit rechnen",
           "Amortisation, Projektkosten, Nutzwertanalyse, Gesamtkosten und Stromkosten nachrechnen"),
    EXPORT: ("Exportieren",
             "Markdown als PDF, DOCX oder HTML neben die Quelldatei schreiben"),
}


@dataclass(frozen=True)
class Mode:
    key: str
    label: str
    chat: bool = False  # mode is naturally multi-turn


MODES: tuple[Mode, ...] = (
    Mode("plan", "Planen", chat=True),
    Mode("antrag", "Antrag schreiben", chat=True),
    Mode("write", "Abschnitt schreiben", chat=True),
    Mode("style", "Sprache überarbeiten"),
    Mode("ihk", "IHK-Vorgaben prüfen"),
    Mode("techcheck", "Technik prüfen"),
    Mode("review", "Review"),
    Mode("redteam", "Kritischer Prüfer"),
    Mode("check", "Abschlusskontrolle"),
    Mode("praesentation", "Präsentation vorbereiten", chat=True),
    Mode("fachgespraech", "Fachgespräch üben", chat=True),
    Mode("sources", "Quellen prüfen"),
    Mode("export", "Abgabe-PDF bauen"),
)
MODE_BY_KEY = {m.key: m for m in MODES}


@dataclass(frozen=True)
class Phase:
    key: str
    label: str
    hint: str
    modes: tuple[str, ...]
    actions: tuple[str, ...]


# The way to the exam. A mode may serve more than one phase.
PHASES: tuple[Phase, ...] = (
    Phase("antrag", "Antrag", "Thema finden, Projektantrag schreiben und vor dem Einreichen prüfen",
          ("plan", "antrag", "ihk"), (CHECK_ANTRAG,)),
    Phase("doku", "Dokumentation", "Abschnitte erarbeiten, Sprache glätten, Zahlen und Quellen belegen",
          ("write", "style", "sources"), (CHECK_DOC, WIRT)),
    Phase("pruefen", "Prüfen", "Die Dokumentation fachlich, formal und aus Prüfersicht durchsehen",
          ("ihk", "techcheck", "review", "redteam"), (CHECK_DOC, WIRT)),
    Phase("abgabe", "Abgabe", "Abgabe-PDF bauen, messen und die Abschlusskontrolle durchlaufen",
          ("check", "export"), (EXPORT, CHECK_PDF, CHECK_DOC)),
    Phase("fachgespraech", "Fachgespräch", "Präsentation und Fragen des Prüfungsausschusses üben",
          ("praesentation", "fachgespraech"), ()),
)

_FRONTMATTER = re.compile(r"\A---\n.*?\n---\n", re.S)
_HEAD = re.compile(r"^(Zweck|Nicht dafür|Eingabe|Ohne Eingabe):\s*(.+)$", re.M)
_HEAD_KEYS = {"Zweck": "purpose", "Nicht dafür": "not_for", "Eingabe": "input", "Ohne Eingabe": "without_input"}


def mode_head(skill_dir: Path, key: str) -> dict[str, str]:
    """Head lines of modes/<key>.md: purpose, not_for, input, without_input."""
    out = {v: "" for v in _HEAD_KEYS.values()}
    path = skill_dir / "modes" / f"{key}.md"
    if not path.is_file():
        return out
    head = path.read_text(encoding="utf-8").split("\n\n", 2)
    for name, value in _HEAD.findall("\n".join(head[:2])):
        out[_HEAD_KEYS[name]] = value.strip()
    return out


def catalogue(skill_dir: Path) -> dict:
    """Modes, local actions and phases as the GUI shows them."""
    return {
        "modes": [{"key": m.key, "label": m.label, "chat": m.chat, **mode_head(skill_dir, m.key)} for m in MODES],
        "actions": [{"key": k, "label": label, "purpose": purpose} for k, (label, purpose) in LOCAL_ACTIONS.items()],
        "phases": [{"key": p.key, "label": p.label, "hint": p.hint,
                    "modes": list(p.modes), "actions": list(p.actions)} for p in PHASES],
    }


def command_template(skill_dir: Path, key: str) -> str:
    """Return the body of commands/fisi-<key>.md without frontmatter."""
    if key not in MODE_BY_KEY:
        raise KeyError(f"Unbekannter Modus: {key}")
    path = skill_dir / "commands" / f"fisi-{key}.md"
    text = path.read_text(encoding="utf-8")
    return _FRONTMATTER.sub("", text, count=1).strip()


# Examiner roles of /fisi-fachgespraech (references/fachgespraech.md, "Prüferrollen").
# "vorschlagen" leaves the choice to the mode, which then proposes roles that fit the documentation.
PRUEFERROLLEN = {"vorschlagen": "", "fachlich": "fachlich-technisch", "wirtschaftlich": "wirtschaftlich",
                 "kritisch": "kritisch nachhakend", "gemischt": "gemischt"}
# Role the committee plays in the presentation (modes/fachgespraech.md, step 2). A named role means the mode does not ask.
AUSSCHUSSROLLEN = {"keine": "keine besondere Rolle", "kunde": "Kunde", "geschaeftsleitung": "Geschäftsleitung",
                   "projektteam": "Projektteam / IT-Betrieb"}


API_PREAMBLE = """Du arbeitest in der FISI-App (Web- oder iPhone-Version) über die Claude-API, nicht in Claude Code.
- Du hast keinen Dateizugriff und kannst nichts ausführen. Vom Skill `abschlussarbeit` stehen unten `SKILL.md`, `references/integritaet.md`, das Profil und der Modus dieses Auftrags mit den Referenzen und Vorlagen, die er nennt. Welche Dateien beiliegen und welche nicht, steht vor dem Modus. Sagt ein Auftrag „Lies `SKILL.md`“, „`modes/…`“, „`references/…`“, „`templates/…`“ oder „`profiles/…`“, nimm den Abschnitt mit genau diesem Namen unten. Liegt er nicht bei, sag das und rate nicht, was darin steht.
- Für einen anderen Modus wählt der Prüfling ihn in der App. Empfiehl ihn dann, statt ihn selbst auszuführen.
- Dateien des Nutzers stehen in seiner Nachricht unter „===== Datei: …“. Fehlt eine genannte Datei dort, sag das und rate nicht.
- Skripte aus `scripts/` kannst Du nicht starten. Verweise stattdessen auf die Prüfungen der App: „Antrag nachrechnen“, „Dokument prüfen“ und „Wirtschaftlichkeit rechnen“.
- Du kannst keine Dateien schreiben. Gib Text zum Übernehmen als Markdown aus und sag, in welche Datei er gehört.
- Neue Fakten für die Projektakte (Zeilen mit ANGABE, OFFEN, KI-Einsatz) stehen am Ende Deiner Antwort unter der Überschrift „Zum Übernehmen in projektakte.md“. Die App bietet dem Nutzer dort „In die Projektakte übernehmen“ an."""


# Always part of the system text: SKILL.md asks for it as soon as an IHK project or a graded work is involved (ADR 0006).
ALWAYS_REFERENCES = ("integritaet.md",)
# Requirements of a single chamber other than the standard one: references/kammer-<key>.md
CHAMBER_PREFIX = "kammer-"
# A file name in a mode, optionally with its folder. Templates and other modes are written with their folder.
_FILE_MENTION = re.compile(r"(?<![\w/.-])((?:[a-z]+/)?[a-z0-9-]+\.md)")


def mode_references(skill_dir: Path) -> dict[str, list[str]]:
    """References each mode names, one level deep (ADR 0006).

    Counts `references/<name>.md` and a bare `<name>.md` that exists in references/. Names with another folder
    (templates/, modes/) do not count. A mode naming `references/<name>.md` that does not exist is an error.
    """
    known = {p.name for p in (skill_dir / "references").glob("*.md")}
    result = {}
    for mode in MODES:
        names = []
        for mention in _FILE_MENTION.findall((skill_dir / "modes" / f"{mode.key}.md").read_text(encoding="utf-8")):
            folder, _, name = mention.rpartition("/")
            if folder == "references" and name not in known:
                raise ValueError(f"modes/{mode.key}.md nennt references/{name}, die es nicht gibt")
            if (folder == "references" or not folder and name in known) and name not in names:
                names.append(name)
        result[mode.key] = sorted(n for n in names if n not in ALWAYS_REFERENCES)
    return result


def profiles(skill_dir: Path) -> dict:
    """Profession and chamber profiles from profiles/profile.json, reduced to what the GUI and prompt matcher need."""
    try:
        data = json.loads((skill_dir / "profiles" / "profile.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"berufe": [], "kammern": [], "standard": {}}
    return {
        "berufe": [{"key": k, "kurz": v.get("kurz", k.upper()), "name": v.get("name", k),
                    "max_stunden": v.get("max_stunden"), "fundstelle": v.get("max_stunden_fundstelle", "")}
                   for k, v in data.get("berufe", {}).items()],
        "kammern": [{"key": k, "name": v.get("name", k), "hinweis": v.get("hinweis", ""),
                     "prueferpraxis_berufe": v.get("prueferpraxis_berufe", []),
                     "suchwoerter": v.get("suchwoerter", []), "seiten": v.get("seiten") or ""}
                    for k, v in data.get("kammern", {}).items()],
        "standard": data.get("standard", {}),
    }


def chamber_material(skill_dir: Path) -> dict[str, dict]:
    """Chambers with their own requirements file (references/kammer-<key>.md), by key.

    A run gets only the file of the project's chamber, so these files are not part of `references`. A profile naming
    a file that does not exist is an error.
    """
    path = skill_dir / "profiles" / "profile.json"
    chambers = json.loads(path.read_text(encoding="utf-8")).get("kammern", {})
    result = {}
    for key, entry in chambers.items():
        rel = entry.get("anforderungen") or ""
        if not rel.startswith("references/" + CHAMBER_PREFIX):
            continue
        if not (skill_dir / rel).is_file():
            raise ValueError(f"profiles/profile.json nennt {rel}, die es nicht gibt")
        result[key] = {"suchwoerter": entry.get("suchwoerter", []), "datei": rel, "text": _section(rel, skill_dir / rel)}
    return result


def mode_templates(skill_dir: Path) -> dict[str, list[str]]:
    """Templates each mode names as `templates/<name>.md` (#126). Naming one that does not exist is an error."""
    known = {p.name for p in (skill_dir / "templates").glob("*.md")}
    result = {}
    for mode in MODES:
        text = (skill_dir / "modes" / f"{mode.key}.md").read_text(encoding="utf-8")
        names = sorted(set(re.findall(r"(?<![\w/.-])templates/([a-z0-9-]+\.md)", text)))
        for name in names:
            if name not in known:
                raise ValueError(f"modes/{mode.key}.md nennt templates/{name}, die es nicht gibt")
        result[mode.key] = names
    return result


def _section(name: str, path: Path) -> str:
    return f"===== {name} =====\n{path.read_text(encoding='utf-8')}"


def prompt_material(skill_dir: Path) -> dict:
    """What the page needs to build the prompt of a run (static/runs/prompt.js, ADR 0008).

    An older skill folder may lack the command of a newer mode: that mode is left out, the others still work.
    """
    return {"commands": {m.key: command_template(skill_dir, m.key) for m in MODES
                         if (skill_dir / "commands" / f"fisi-{m.key}.md").is_file()},
            "rollen": PRUEFERROLLEN, "ausschuss": AUSSCHUSSROLLEN}


def api_material(skill_dir: Path) -> dict:
    """System text parts and command wrappers for a run through the Messages API (web and iPhone).

    `core` is the same for every mode; `modes`, `references`, `templates` and their `*_by_mode` maps let the
    browser add the part of one mode (ADR 0006, #126). Each text is shipped once.
    """
    core = [API_PREAMBLE, _section("SKILL.md", skill_dir / "SKILL.md")]
    core += [_section(f"references/{n}", skill_dir / "references" / n) for n in ALWAYS_REFERENCES]
    core += [_section(f"profiles/{p.name}", p) for p in sorted((skill_dir / "profiles").glob("profile.json"))]
    by_mode = mode_references(skill_dir)
    used = sorted({n for names in by_mode.values() for n in names})
    templates_by_mode = mode_templates(skill_dir)
    templates = sorted({n for names in templates_by_mode.values() for n in names})
    return {"core": "\n\n".join(core),
            "modes": {m.key: _section(f"modes/{m.key}.md", skill_dir / "modes" / f"{m.key}.md") for m in MODES},
            "references": {n: _section(f"references/{n}", skill_dir / "references" / n) for n in used},
            "references_by_mode": by_mode,
            "references_all": sorted(p.name for p in (skill_dir / "references").glob("*.md") if not p.name.startswith(CHAMBER_PREFIX)),
            "profiles": profiles(skill_dir),
            "kammern": chamber_material(skill_dir),
            "always": list(ALWAYS_REFERENCES),
            "templates": {n: _section(f"templates/{n}", skill_dir / "templates" / n) for n in templates},
            "templates_by_mode": templates_by_mode,
            **prompt_material(skill_dir),
            # The web build ships its own skill, so here a missing command is an error.
            "commands": {m.key: command_template(skill_dir, m.key) for m in MODES}}
