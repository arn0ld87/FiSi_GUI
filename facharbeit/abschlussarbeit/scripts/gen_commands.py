#!/usr/bin/env python3
"""Erzeugt aus den Köpfen in modes/<name>.md alles, was die Modi aufzählt:
commands/fisi-<name>.md und die Modustabellen in SKILL.md und README.md (zwischen den Marken).

Aufruf:
  python3 scripts/gen_commands.py          schreibt Command-Dateien und Tabellen
  python3 scripts/gen_commands.py --check  schreibt nichts; Exit 1, wenn etwas abweicht

Exit 2: eine Modusdatei hat keinen gültigen Kopf, ein Modus fehlt in REIHENFOLGE oder
eine Marke fehlt (nichts wird geschrieben).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODES = ROOT / "modes"
COMMANDS = ROOT / "commands"
FELDER = ("Zweck", "Eingabe", "Ohne Eingabe", "Lade")
WAHLFELDER = ("Nicht dafür",)
# Reihenfolge der Tabellen: der Weg durch das Projekt, nicht das Alphabet
REIHENFOLGE = ("plan", "antrag", "write", "style", "ihk", "techcheck", "review", "redteam", "check",
               "praesentation", "fachgespraech", "sources", "export")
MARKEN = ("<!-- MODI -->", "<!-- /MODI -->")

VORLAGE = """---
description: {description}
argument-hint: {hint}
---

<!-- Erzeugt von scripts/gen_commands.py aus modes/{name}.md. Nicht von Hand ändern. -->
Nutze den Skill `{skill}` im Modus `/fisi-{name}`. Lies zuerst `SKILL.md` des Skills, dann `modes/{name}.md` (beide im Skill-Ordner, nicht im Arbeitsverzeichnis) und führe den Ablauf dort Schritt für Schritt aus.

Eingabe: $ARGUMENTS

Ist die Eingabe leer: {leer}. Wird eine Datei genannt, die es nicht gibt: das melden und nachfragen, nicht raten.
"""


def yaml_wert(text):
    if ":" in text or text.startswith(("[", "{", "&", "*", "!", "|", ">", "'", '"', "%", "@", "`", "#", "-", "?")):
        return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return text


def lies_kopf(pfad):
    name = pfad.stem
    zeilen = pfad.read_text(encoding="utf-8").splitlines()
    if not zeilen or zeilen[0].strip() != f"# /fisi-{name}":
        raise ValueError(f"{pfad.name}: Überschrift muss „# /fisi-{name}“ lauten")
    kopf = {}
    for z in zeilen[1:]:
        if re.match(r"\s*\d+\.\s", z) or z.startswith("## "):
            break
        for f in FELDER + WAHLFELDER:
            if z.startswith(f + ":"):
                kopf.setdefault(f, z[len(f) + 1:].strip())
    fehlend = [f + ":" for f in FELDER if not kopf.get(f)]
    if fehlend:
        raise ValueError(f"{pfad.name}: Kopfzeile fehlt oder ist leer: {', '.join(fehlend)}")
    return kopf


def skill_name():
    m = re.search(r"^name:\s*([a-z0-9-]+)\s*$", (ROOT / "SKILL.md").read_text(encoding="utf-8"), re.M)
    if not m:
        raise ValueError("SKILL.md: Feld name im Kopf nicht lesbar")
    return m.group(1)


def erzeuge(name, kopf, skill):
    return VORLAGE.format(
        name=name,
        skill=skill,
        description=yaml_wert(f"{kopf['Zweck']} (Skill {skill})"),
        hint=yaml_wert(kopf["Eingabe"]),
        leer=kopf["Ohne Eingabe"],
    )


def zelle(text):
    return text.replace("|", "\\|")


def tabelle_skill(koepfe):
    zeilen = ["| Modus | Zweck | Nicht dafür |", "|---|---|---|"]
    zeilen += [f"| `/fisi-{n}` | {zelle(k['Zweck'])} | {zelle(k.get('Nicht dafür', '–'))} |" for n, k in koepfe.items()]
    return "\n".join(zeilen)


def tabelle_readme(koepfe):
    zeilen = ["| Aufruf | Zweck |", "|---|---|"]
    zeilen += [f"| `/fisi-{n} {zelle(k['Eingabe'])}` | {zelle(k['Zweck'])} |" for n, k in koepfe.items()]
    return "\n".join(zeilen)


def zwischen_marken(pfad, tabelle):
    text = pfad.read_text(encoding="utf-8")
    anfang, ende = MARKEN
    if text.count(anfang) != 1 or text.count(ende) != 1 or text.index(anfang) > text.index(ende):
        raise ValueError(f"{pfad.name}: Marken {anfang} und {ende} müssen je einmal und in dieser Reihenfolge stehen")
    return text[:text.index(anfang) + len(anfang)] + "\n" + tabelle + "\n" + text[text.index(ende):]


def soll_stand():
    """Alle erzeugten Dateien: Pfad -> Inhalt."""
    namen = {p.stem for p in MODES.glob("*.md")}
    if namen != set(REIHENFOLGE) or len(set(REIHENFOLGE)) != len(REIHENFOLGE):
        raise ValueError("REIHENFOLGE in gen_commands.py passt nicht zu modes/: "
                         + ", ".join(sorted(namen ^ set(REIHENFOLGE))))
    skill = skill_name()
    koepfe = {n: lies_kopf(MODES / f"{n}.md") for n in REIHENFOLGE}
    soll = {COMMANDS / f"fisi-{n}.md": erzeuge(n, k, skill) for n, k in koepfe.items()}
    soll[ROOT / "SKILL.md"] = zwischen_marken(ROOT / "SKILL.md", tabelle_skill(koepfe))
    soll[ROOT / "README.md"] = zwischen_marken(ROOT / "README.md", tabelle_readme(koepfe))
    return soll


def main(argv):
    check = "--check" in argv
    try:
        soll = soll_stand()
    except (ValueError, OSError) as e:
        print(f"Fehler: {e}", file=sys.stderr)
        return 2
    ueberzaehlig = [p for p in COMMANDS.glob("fisi-*.md") if p not in soll] if COMMANDS.is_dir() else []
    if check:
        probleme = [f"{'abweichend' if p.is_file() else 'fehlt'}: {p.relative_to(ROOT)}" for p, text in soll.items()
                    if not p.is_file() or p.read_text(encoding="utf-8") != text]
        probleme += [f"überzählig: {p.relative_to(ROOT)}" for p in ueberzaehlig]
        if probleme:
            print("Erzeugte Dateien entsprechen nicht modes/ (python3 scripts/gen_commands.py):", file=sys.stderr)
            print("\n".join(probleme), file=sys.stderr)
            return 1
        return 0
    COMMANDS.mkdir(exist_ok=True)
    for p, text in soll.items():
        p.write_text(text, encoding="utf-8")
    for p in ueberzaehlig:
        p.unlink()
    print(f"{len(REIHENFOLGE)} Dateien in commands/ und die Modustabellen in SKILL.md und README.md geschrieben")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
