"""Mode catalogue of the abschlussarbeit skill, phases and prompt building.

Purpose, input and "not for" lines are read from the skill's own mode files
(modes/<key>.md) and the prompt text from its slash-command wrappers
(commands/fisi-<key>.md), so the GUI never drifts from the skill. The GUI only
adds what the skill does not know: a short label, the phase of the way to the
exam and whether a mode is naturally a conversation.
"""
from __future__ import annotations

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
          ("fachgespraech",), ()),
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
- Du hast keinen Dateizugriff und kannst nichts ausführen. Der Skill `abschlussarbeit` steht vollständig unten. Sagt ein Auftrag „Lies `SKILL.md`“, „`modes/…`“, „`references/…`“ oder „`profiles/…`“, nimm den Abschnitt mit genau diesem Namen unten.
- Dateien des Nutzers stehen in seiner Nachricht unter „===== Datei: …“. Fehlt eine genannte Datei dort, sag das und rate nicht.
- Skripte aus `scripts/` kannst Du nicht starten. Verweise stattdessen auf die Prüfungen der App: „Antrag nachrechnen“, „Dokument prüfen“ und „Wirtschaftlichkeit rechnen“.
- Du kannst keine Dateien schreiben. Gib Text zum Übernehmen als Markdown aus und sag, in welche Datei er gehört.
- Neue Fakten für die Projektakte (Zeilen mit ANGABE, OFFEN, KI-Einsatz) stehen am Ende Deiner Antwort unter der Überschrift „Zum Übernehmen in projektakte.md“. Die App bietet dem Nutzer dort „In die Projektakte übernehmen“ an."""


def api_material(skill_dir: Path) -> dict:
    """System text and command wrappers for a run through the Messages API (web and iPhone)."""
    parts = [API_PREAMBLE, f"===== SKILL.md =====\n{(skill_dir / 'SKILL.md').read_text(encoding='utf-8')}"]
    for sub, pattern in (("modes", "*.md"), ("references", "*.md"), ("profiles", "profile.json")):
        for path in sorted((skill_dir / sub).glob(pattern)):
            parts.append(f"===== {sub}/{path.name} =====\n{path.read_text(encoding='utf-8')}")
    return {"system": "\n\n".join(parts), "commands": {m.key: command_template(skill_dir, m.key) for m in MODES},
            "rollen": PRUEFERROLLEN, "ausschuss": AUSSCHUSSROLLEN}


def build_prompt(skill_dir: Path, key: str, file: str | None, request: str, rolle: str = "", ausschuss: str = "") -> str:
    """Fill $ARGUMENTS of the command wrapper with file, examiner role and request."""
    parts = []
    if file:
        parts.append(f"Datei: {file}")
    if key == "fachgespraech" and AUSSCHUSSROLLEN.get(ausschuss):
        parts.append(f"Rolle des Ausschusses: {AUSSCHUSSROLLEN[ausschuss]}")
    if key == "fachgespraech" and PRUEFERROLLEN.get(rolle):
        parts.append(f"Prüferrolle: {PRUEFERROLLEN[rolle]}")
    if request.strip():
        parts.append(request.strip())
    arguments = "\n".join(parts) or "(kein Anliegen angegeben – frag nach, was fehlt)"
    template = command_template(skill_dir, key)
    if "$ARGUMENTS" not in template:
        return f"{template}\n\nAnliegen/Datei: {arguments}"
    return template.replace("$ARGUMENTS", arguments)
