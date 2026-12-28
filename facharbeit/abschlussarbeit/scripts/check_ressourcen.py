#!/usr/bin/env python3
"""Prüft vor dem Export, ob alle eingebundenen Bilddateien vorhanden sind (nur Standardbibliothek).

Aufruf: check_ressourcen.py <datei.md>
Gesucht wird wie bei export.sh: relative Pfade gelten ab dem Ordner der Markdown-Datei
(pandoc --resource-path). Markdown-Bilder ![..](pfad "Titel"), Bilder mit Verweis (![..][plan] und
[plan]: pfad) und <img src="..."> zählen;
http(s):-, data:- und andere URLs, Codeblöcke (auch eingerückte), Inline-Code und Kommentare bleiben außen vor.
Exit 0 = alles da, 1 = Dateien fehlen (jede steht in einer eigenen Zeile auf stderr),
2 = Eingabe nicht lesbar.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from _markdown import LoadError, aus_text, lade

# ![alt](ziel "titel") – Alt-Text darf eine Ebene eckiger Klammern enthalten; Ziel als <…> oder bis zum
# Leerzeichen, mit einer Ebene runder Klammern wie in plan(1).png.
MD_BILD_RE = re.compile(r"!\[(?:[^\[\]\\]|\\.|\[[^\[\]]*\])*\]\(\s*(<[^>\n]*>|(?:[^\s()]|\([^\s()]*\))*)")
# ![alt][name], ![name][] und ![name]; dahinter keine runde Klammer, das wäre die Form oben.
VERWEIS_BILD_RE = re.compile(r"!\[((?:[^\[\]\\]|\\.|\[[^\[\]]*\])*)\](?!\()(?:\[([^\[\]]*)\])?")
# [name]: ziel "titel" – das Ziel darf in der nächsten Zeile stehen und, wie bei pandoc, Leerzeichen enthalten.
VERWEIS_ZIEL_RE = re.compile(r"""^(?:[ ]{0,3}>[ ]?)*[ \t]*\[([^\[\]\n]+)\]:[ \t]*\n?[ \t]*(<[^>\n]*>|[^\s"'({][^\n]*)""", re.M)
VERWEIS_REST_RE = re.compile(r"""\s+(?:"[^"]*"|'[^']*'|\([^()]*\))?\s*(?:\{[^{}]*\})?\s*$""")
EINGERUECKT_RE = re.compile(r"^(?: {4}|\t)")
LISTENPUNKT_RE = re.compile(r"^ {0,3}(?:[-*+]|\d+[.)])\s")
HTML_BILD_RE = re.compile(r"""<img\b[^>]*?\bsrc\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.IGNORECASE)
INLINE_CODE_RE = re.compile(r"(`+)(?!`).+?(?<!`)\1(?!`)")
PROZENT_RE = re.compile(r"(?:%[0-9a-fA-F]{2})+")
URL_RE = re.compile(r"^(?:[a-zA-Z][a-zA-Z0-9+.\-]+:|//|#)")


def entschluesseln(ziel: str) -> str:
    """%20 & Co. wie pandoc auflösen (ungültiges UTF-8 bleibt stehen)."""
    return PROZENT_RE.sub(lambda m: bytes.fromhex(m.group(0).replace("%", "")).decode("utf-8", "replace"), ziel)


def ohne_eingerueckten_code(text: str) -> str:
    """Eingerückte Codeblöcke geleert (vier Leerzeichen nach einer Leerzeile), Zeilennummern unverändert.

    Unter einem Listenpunkt ist dieselbe Einrückung Fließtext der Liste und bleibt stehen.
    """
    out, im_block, in_liste, davor_leer = [], False, False, True
    for z in text.split("\n"):
        leer = not z.strip()
        if leer:
            out.append(z)
            davor_leer = True
            continue
        eingerueckt = bool(EINGERUECKT_RE.match(z))
        if not eingerueckt:
            in_liste = bool(LISTENPUNKT_RE.match(z))
        im_block = eingerueckt and not in_liste and (im_block or davor_leer)
        out.append("" if im_block else z)
        davor_leer = False
    return "\n".join(out)


def verweise(text: str) -> dict[str, str]:
    """Ziel je Verweisname; Groß-/Kleinschreibung und Leerraum im Namen zählen nicht."""
    out, ende = {}, 0
    for m in VERWEIS_ZIEL_RE.finditer(text):
        davor = text[text.rfind("\n", 0, max(m.start() - 1, 0)) + 1:m.start()].strip(" \t\n>")
        if davor and not davor.startswith("#") and text[ende:m.start()].strip():
            continue  # mitten im Absatz: für pandoc gewöhnlicher Text
        ende = m.end()
        ziel = m.group(2)
        out[_name(m.group(1))] = ziel[1:-1] if ziel.startswith("<") else VERWEIS_REST_RE.sub("", ziel + " ")
    return out


def _name(text: str) -> str:
    return " ".join(text.split()).casefold()


def lokale_ressourcen(text: str) -> list[tuple[int, str]]:
    """(Zeilennummer, Pfad) jeder lokalen Bilddatei, in Dokumentreihenfolge."""
    bereinigt = ohne_eingerueckten_code(aus_text(text).ohne_kommentare().ohne_code().text)
    # Inline-Code zeilenweise leeren; ein Treffer über Zeilengrenzen hinweg ist selten und bleibt unberührt.
    bereinigt = "\n".join(INLINE_CODE_RE.sub("", z) for z in bereinigt.split("\n"))
    treffer: list[tuple[int, str]] = []
    for m in MD_BILD_RE.finditer(bereinigt):
        ziel = m.group(1)
        treffer.append((m.start(), ziel[1:-1] if ziel.startswith("<") else ziel))
    ziele = verweise(bereinigt)
    for m in VERWEIS_BILD_RE.finditer(bereinigt) if ziele else ():
        ziel = ziele.get(_name(m.group(2) or m.group(1)))
        if ziel is not None:
            treffer.append((m.start(), ziel))
    for m in HTML_BILD_RE.finditer(bereinigt):
        treffer.append((m.start(), m.group(1) if m.group(1) is not None else m.group(2)))
    out = []
    for pos, ziel in sorted(treffer):
        ziel = ziel.strip()
        if ziel and not URL_RE.match(ziel):
            out.append((bereinigt.count("\n", 0, pos) + 1, ziel))
    return out


def fehlende(md: Path) -> list[tuple[int, str]]:
    ordner = md.resolve().parent
    gesehen, fehlt = set(), []
    for nr, ziel in lokale_ressourcen(lade(md).text):
        if ziel in gesehen:
            continue
        gesehen.add(ziel)
        pfad = Path(entschluesseln(ziel))
        if not (pfad if pfad.is_absolute() else ordner / pfad).is_file():
            fehlt.append((nr, ziel))
    return fehlt


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Aufruf: check_ressourcen.py <datei.md>", file=sys.stderr)
        return 2
    try:
        fehlt = fehlende(Path(argv[1]))
    except LoadError as e:
        print(e, file=sys.stderr)
        return 2
    if not fehlt:
        return 0
    print(f"Export abgebrochen: {len(fehlt)} eingebundene Datei(en) fehlen. Nichts geschrieben.", file=sys.stderr)
    for nr, ziel in fehlt:
        print(f"Fehlende Datei (Zeile {nr}): {ziel}", file=sys.stderr)
    print("Datei an den genannten Pfad legen oder die Einbindung im Text entfernen und den Export wiederholen.",
          file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
