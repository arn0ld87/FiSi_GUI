#!/usr/bin/env python3
"""Mechanische Prüfung einer exportierten PDF: Seiten je Teil, Seitenformat, Dateigröße,
eingebettete Schriften und – mit --quelle – ob jedes Wort der Markdown-Quelle im PDF steht.

Aufruf: check_pdf.py <datei.pdf> [--quelle datei.md] [--max-mb N] [--min-pages N] [--max-pages N]
                                 [--strict] [--json]
Die Grenzwerte stehen in der Kammerdatei (references/kammer-<key>.md) und werden hier nicht fest eingebaut:
ohne --max-mb, --min-pages, --max-pages meldet das Skript nur die Messwerte.

Exit-Code (Vertrag in scripts/_bericht.py): 0 = keine Befunde der geprüften Art (nie „abgabefertig“),
1 = Platzhalter oder Befund mit --strict, 2 = nichts geprüft (Datei fehlt, keine PDF, keine Textebene, pdfinfo/pdftotext fehlt).
Braucht poppler (pdfinfo, pdftotext, pdffonts).
"""
import argparse
import collections
import itertools
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _bericht import Befund, melde, nichts_geprueft  # noqa: E402
from _markdown import (LoadError, PDF_TEXT_SCOPE, ersetze_kommentare, finde_programm, lauf_extern, pdf_seiten,
                       pdf_textwarnungen, pruefe_grenze, pruefe_groesse, zahl_option)  # noqa: E402
from check_doc import beendet_textteil  # noqa: E402

# Leave TODO: visible as a standalone marker if the opening bracket never closes.
# Same markers as _markdown.PLACEHOLDER_RE and EINFACH_RE; runs of X are redactions, not open questions.
KEYWORDS = ("OFFEN", "NACHWEIS", "QUELLE", "PRÜFEN", "PRUEFEN")
# The typesetter may hyphenate a keyword. In a table row the text of other columns stands between the
# halves: after the hyphen and before the rest of the word (bounded, so that long lines stay cheap).
LINE_BREAK = r"(?:[-‐\u00ad](?:[ \t]{2}[^\n]*)?\n[^\n]{0,400}?(?<!\S))?"
KEYWORD_RE = {word: LINE_BREAK.join(word) for word in (*KEYWORDS, "TODO")}
PLACEHOLDER_START = re.compile(rf"\[\[(?:{'|'.join(KEYWORD_RE[w] for w in KEYWORDS)})(?=[\s:\]])"
                               rf"|\[(?={KEYWORD_RE['TODO']}\b)|\b{KEYWORD_RE['TODO']}:|\?{{3,}}")
GRUENDE = {"immer": "offene Platzhalter im PDF",
           "strict": "--strict: mindestens ein Befund", "ok": "kein Befund der geprüften Art; kein Urteil über die Abgabe"}
SCHLUSS = ("Hinweis: Mechanische Prüfung. Exit-Code 0 heißt nicht „abgabefertig“; Grenzwerte und Reihenfolge der "
           "Teile stehen in der Datei der eigenen Kammer (references/kammer-<key>.md).")

A4 = (595.276, 841.89)
FUSS = re.compile(r"Seite\s+(\d+)\s+von\s+(\d+)")
MAX_SEITEN = 500   # Obergrenze für die Seitenformat-Prüfung je Seite (pdfinfo -f/-l)
EDGE_LINES = 4     # lines at the top and bottom of a page that can be running header or footer
MAX_SPLIT_LENGTH = 2000   # characters of a placeholder across a page break, layout spaces included
ALS_JSON = False   # von main() gesetzt, damit ein Abbruch in lauf() im gewählten Format meldet


def _placeholder_spans(text):
    """Yield (start, end) of non-overlapping markers in a single forward pass over a PDF page."""
    consumed = 0
    bracket = -1
    for match in PLACEHOLDER_START.finditer(text):
        if match.start() < consumed:
            continue
        token = match.group()
        if not token.startswith("["):
            yield match.span()
            continue

        # All openers before the next closing bracket share the same candidate.
        # Cache a missing bracket too, so malformed prefixes never rescan the tail.
        if bracket < match.end():
            bracket = text.find("]", match.end())
            if bracket == -1:
                bracket = len(text)
        closing = "]]" if token.startswith("[[") else "]"
        if text.startswith(closing, bracket):
            consumed = bracket + len(closing)
            yield match.start(), consumed


def placeholders(text):
    """Yield the markers of one PDF page as text."""
    for start, end in _placeholder_spans(text):
        yield text[start:end]


def _body_ranges(pages):
    """Return (start, end) of each page's text without running header and footer.

    A line at the page edge is a running line if another page has it at the same edge; digits are
    ignored because of the page number. Lines with an unbalanced bracket stay: they may open or
    close a split placeholder."""
    def key(line):
        return re.sub(r"\d+", "#", " ".join(line.split()))

    lines = [[m for m in re.finditer(r"[^\n]+", page) if m.group().strip()] for page in pages]
    tops = [found[:EDGE_LINES] for found in lines]
    bottoms = [found[:-EDGE_LINES - 1:-1] for found in lines]          # from the page end upwards
    top_count, bottom_count = (collections.Counter(k for edge in edges for k in {key(m.group()) for m in edge})
                               for edges in (tops, bottoms))

    def running(edge, count):
        def is_running(m):
            line = m.group()
            return count[key(line)] > 1 and line.count("[") == line.count("]")
        return list(itertools.takewhile(is_running, edge))

    for page, top, bottom in zip(pages, tops, bottoms):
        header, footer = running(top, top_count), running(bottom, bottom_count)
        start = header[-1].end() if header else 0
        yield start, max(start, footer[-1].start() if footer else len(page))


def _split_placeholder(page, body, following, following_body):
    """Return (start on page, end on following page) of a marker that a page break splits, or None."""
    # Only a marker without any closing bracket after it can continue on the next page.
    tail = max(body[0], page.rfind("]", *body) + 1)
    bracket = following.find("]", *following_body)
    if bracket == -1 or "[" in following[following_body[0]:bracket]:
        return None
    # Search across the break: it can fall inside the keyword.
    first = page[tail:body[1]].rstrip()
    joined = first + "\n" + following[following_body[0]:bracket + 1].lstrip()
    for match in PLACEHOLDER_START.finditer(joined):
        if match.start() >= len(first):
            break
        if not match.group().startswith("["):
            continue
        closing = "]]" if match.group().startswith("[[") else "]"
        if following.startswith(closing, bracket) and len(joined) - match.start() <= MAX_SPLIT_LENGTH:
            return tail + match.start(), bracket + len(closing)
    return None


def _marker_text(text):
    """Return a marker on one line with its keyword in one piece."""
    for word, pattern in KEYWORD_RE.items():
        match = re.match(rf"(\[{{0,2}}){pattern}", text)
        if match:
            text = match.group(1) + word + text[match.end():]
            break
    return " ".join(text.split())


def page_placeholders(pages):
    """Return (page number, marker) for all markers; one split by a page break counts for its first page."""
    spans = [list(_placeholder_spans(page)) for page in pages]
    texts = [{span: page[slice(*span)] for span in found} for page, found in zip(pages, spans)]
    bodies = list(_body_ranges(pages))
    for i in range(len(pages) - 1):
        split = _split_placeholder(pages[i], bodies[i], pages[i + 1], bodies[i + 1])
        if not split:
            continue
        start, end = split
        # Markers inside the split one („TODO:“, „???“) belong to it, as within a page.
        texts[i] = {s: t for s, t in texts[i].items() if not start <= s[0] < bodies[i][1]}
        texts[i + 1] = {s: t for s, t in texts[i + 1].items() if not bodies[i + 1][0] <= s[0] < end}
        texts[i][(start, bodies[i][1])] = (pages[i][start:bodies[i][1]].rstrip() + "\n"
                                           + pages[i + 1][bodies[i + 1][0]:end].lstrip())
    return [(nr, _marker_text(found[span])) for nr, found in enumerate(texts, 1) for span in sorted(found)]


def lauf(*cmd):
    """Poppler-Aufruf mit Zeitgrenze (120 s). Bei Zeitüberschreitung: Meldung und Exit 2."""
    try:
        return lauf_extern(list(cmd), cmd[0])
    except LoadError as e:
        sys.exit(nichts_geprueft(str(e), ALS_JSON))


def tokens(text):
    text = text.replace("­", "")                       # weiches Trennzeichen
    text = re.sub(r"(\w)[-‐‑](\w)", r"\1\2", text)          # „Linux-Server“ in beiden gleich lesen
    return re.findall(r"[0-9a-zäöü]+", text.replace("ß", "ss").lower())


def einheit_abtrennen(text):
    """„4h“ wie „4 h“ lesen, in Quelle und PDF gleich. Nicht vor einem Bindestrich: „802.1X-fähig“
    bleibt ein Wort, sonst hängt das Ergebnis davon ab, ob das PDF dort umbricht."""
    return re.sub(r"(\d)([a-zA-Z]{1,3})\b(?![-‐‑­]\s*\w)", r"\1 \2", text)


def _ohne_mermaid(md):
    """Mermaid-Blöcke („```mermaid“ bis zur Zeile „```“) durch ein Leerzeichen ersetzen. Zeilenweise
    statt mit Regex: Ein nicht geschlossener Block kostete dort je Block einen Lauf bis zum Ende."""
    zeilen, out, i, offen = md.split("\n"), [], 0, True
    while i < len(zeilen):
        z = zeilen[i]
        if offen and z == "```mermaid" and i < len(zeilen) - 1:
            ende = next((j for j in range(i + 1, len(zeilen))
                         if zeilen[j].startswith("```") and not zeilen[j][3:].strip()), None)
            if ende is not None:
                out.append(" ")
                i = ende + 1
                continue
            offen = False                     # kein Ende mehr: auch spätere Blöcke bleiben offen
        out.append(z)
        i += 1
    return "\n".join(out)


def _ohne_zaeune(md):
    """Geschlossene Codeblöcke (Zaun bis bare Zaunzeile) entfernen; ein nicht geschlossener bleibt."""
    zeilen, out, i, offen = md.split("\n"), [], 0, True
    while i < len(zeilen):
        z = zeilen[i]
        if offen and z.startswith(("```", "~~~")):
            ende = next((j for j in range(i + 1, len(zeilen))
                         if zeilen[j].startswith(("```", "~~~")) and not zeilen[j][3:].strip()), None)
            if ende is not None:
                out.append("")
                i = ende + 1
                continue
            offen = False
        out.append(z)
        i += 1
    return "\n".join(out)


def _ohne_linkziele(md):
    """„[text](ziel)“ und „![alt](pfad "titel")“ zu „[text]“ / „![alt]“. Gleiches Ergebnis wie das Regex
    `(!?\\[[^\\]]*\\])\\([^)\\s]*(\\s+"[^"]*")?\\)` → `\\1`, aber linear: Das Muster suchte bei „[a](“ ohne
    „)“ für jede Stelle bis zum Textende (quadratisch). Ein Ziel, das scheitert, scheitert für alle
    Stellen davor mit demselben Ende ebenso (`kein_ende`)."""
    out, pos, e, kein_ende = [], 0, -1, -1
    while (e := md.find("](", e + 1)) >= 0:
        zu = md.rfind("]", 0, e)
        if md.rfind("[", zu + 1, e) < 0 or e + 2 <= kein_ende:
            continue                                  # keine öffnende Klammer zum „]“ oder bekanntes Scheitern
        t = _RE_ZIELENDE.match(md, e + 2).end()       # Ziel: keine „)“, kein Leerraum
        if md.startswith(")", t):
            ende = t + 1
        else:
            m = _RE_TITEL.match(md, t)
            ende = m.end() if m else -1
        if ende < 0:
            kein_ende = t
            continue
        out += [md[pos:e + 1]]
        pos = ende
    return "".join(out) + md[pos:]


_RE_ZIELENDE = re.compile(r"[^)\s]*")
_RE_TITEL = re.compile(r'\s+"[^"]*"\)')


def _ohne_attribute(md):
    """Pandoc-Attribute „{#id .klasse}“ durch ein Leerzeichen ersetzen (linear, siehe _ohne_linkziele)."""
    out, pos, p = [], 0, -1
    while (p := md.find("{", p + 1)) >= 0:
        if md[p + 1:p + 2] not in ("#", "."):
            continue
        e = md.find("}", p + 2)
        if e < 0:
            break                                     # kein „}“ mehr: kein Attribut möglich
        out += [md[pos:p], " "]
        p, pos = e, e + 1
    return "".join(out) + md[pos:]


def _titel(zeile):
    """Titel einer Überschrift der Ebene 1 oder None. Gleich dem Regex `^# (.+?)\\s*(\\{.*\\})?$` je Zeile
    (kürzester Titel, dahinter nur Leerraum oder ein „{…}“-Attribut), aber ohne dessen Backtracking."""
    if not zeile.startswith("# ") or len(zeile) < 3:
        return None
    rest = zeile[2:]
    k = max(1, len(rest.rstrip()))                     # Rest nur Leerraum
    if rest.endswith("}"):
        j = rest.find("{", 1)
        if j > 0:
            i = j
            while i > 1 and rest[i - 1].isspace():
                i -= 1
            k = min(k, i)
    return rest[:k].strip()


def quelle_woerter(md):
    """Wörter der Quelle, die im PDF als Text stehen müssen."""
    md = md.replace("\r\n", "\n").replace("\r", "\n")                          # CRLF-Quellen
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)                 # Front-Matter steht auf dem Deckblatt
    md = ersetze_kommentare(md, lambda _: " ")                             # Kommentare (linear)
    md = _ohne_mermaid(md)                                                 # Diagramme werden Bilder
    md = re.sub(r"^(```|~~~).*$", " ", md, flags=re.M)                     # Zaunzeilen samt Sprachangabe
    md = _ohne_linkziele(md)                                               # Linkziele und Bildpfade
    md = _ohne_attribute(md)                                               # Pandoc-Attribute
    md = re.sub(r"^[ \t\r\f\v:|-]*\|[ \t\r\f\v:|-]*$", " ", md, flags=re.M)   # Tabellen-Trennzeilen
    return collections.Counter(tokens(md))


def pdf_woerter(text):
    text = text.replace("\f", "\n")
    # Silbentrennung zurücknehmen. Nach einem weichen Trennzeichen geht das Wort klein weiter;
    # liegt ein Seitenwechsel dazwischen, stehen Fuß- und Kopfzeile im Weg und werden übersprungen.
    # Nur dann Zeilen überspringen, wenn die nächste Zeile das Wort nicht fortsetzt: Ein groß
    # geschriebenes Wort („[[QUEL-LE“) geht groß weiter, und ohne diese Prüfung fielen die
    # folgenden Zeilen als vermeintliche Fuß- und Kopfzeile weg.
    # Endet das Bruchstück klein, kann eine groß beginnende Zeile nur Kopf- oder Fußzeile sein
    # („IHK …“) und hält das Überspringen nicht auf.
    text = re.sub(r"(?:(?<=[a-zäöüß])­[ \t]*\n|­[ \t]*\n(?![ \t]*[A-ZÄÖÜ]{2}))"
                  r"(?:[^\n]*\n){0,6}?[ \t]*(?=[a-zäöüß])", "", text)
    text = re.sub(r"[-‐‑­]\n\s*(?=\w)", "", text)
    return collections.Counter(tokens(einheit_abtrennen(text)))


def fehlende_woerter(soll, texte):
    """Ein Wort fehlt nur, wenn es in keiner Textentnahme steht und sich auch nicht aus zwei
    überzähligen Bruchstücken zusammensetzen lässt (Trennung in einer Tabellenzelle)."""
    ist = collections.Counter()
    for t in texte:
        ist |= pdf_woerter(t)                               # je Wort die höchste Anzahl
    fehlt, rest = soll - ist, ist - soll
    for wort in list(fehlt):
        for _ in range(fehlt[wort]):
            for i in range(2, len(wort) - 1):
                a, b = wort[:i], wort[i:]
                if rest[a] > 0 and rest[b] > (1 if a == b else 0):
                    rest[a] -= 1
                    rest[b] -= 1
                    fehlt[wort] -= 1
                    break
    return +fehlt


def teile_aus_fusszeilen(seiten):
    """Leitet aus „Seite x von y“ die Teile mit eigener Zählung ab."""
    teile, lauf_nr = [], None
    for nr, text in enumerate(seiten, 1):
        m = None
        for m in FUSS.finditer(text):
            pass                                    # letzte Fundstelle der Seite = Fußzeile
        x = int(m.group(1)) if m else None
        if x is None:
            if lauf_nr is not None:
                teile[-1]["bis"] = nr
                lauf_nr += 1
            continue
        if lauf_nr is None or x != lauf_nr + 1:
            teile.append({"ab": max(nr - (x - 1), 1) if not teile and x > 1 else nr, "bis": nr, "summe_laut_fuss": int(m.group(2))})
        teile[-1]["bis"] = nr
        lauf_nr = x
    for t in teile:
        t["seiten"] = t["bis"] - t["ab"] + 1
    return teile


def ueberschrift_seiten(md, seiten):
    """Seite, auf der jede Überschrift der Ebene 1 beginnt (erste Fundstelle nach dem Verzeichnis)."""
    md = md.replace("\r\n", "\n").replace("\r", "\n")
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    md = _ohne_zaeune(md)
    titel = [t for t in map(_titel, md.split("\n")) if t is not None]
    fund, ab = [], 0
    # Leerraum je Zeile und Leerzeilen entfernen: Das Muster „^\s*…“ lief über lange Leerzeilenfolgen
    # je Zeilenanfang bis zum Ende (quadratisch); die Treffer ändern sich dadurch nicht.
    glatt = ["\n".join(z for z in (x.strip() for x in seite.split("\n")) if z) for seite in seiten]
    for t in titel:
        muster = re.compile(r"^\s*" + r"\s+".join(map(re.escape, t.split())) + r"\s*$", re.M)
        for nr in range(ab, len(seiten)):
            if "Inhaltsverzeichnis" in seiten[nr][:400] and nr < len(seiten) - 1 and not fund:
                continue
            if muster.search(glatt[nr]):
                fund.append({"titel": t, "seite": nr + 1})
                ab = nr
                break
        else:
            fund.append({"titel": t, "seite": None})
    return fund


def textteil_kapitel(kapitel):
    """(nummerierte Kapitel des Textteils, unnummerierte dahinter), beide nur mit gefundener Seite.

    Gleiche Grenze wie check_doc.textteil: Nach Anhang, Verzeichnis oder eigenem Teil zählt nichts mehr mit,
    auch wenn dort die Nummern neu beginnen.
    """
    nummeriert, danach = [], []
    for k in kapitel:
        if re.match(r"\d", k["titel"]):
            if k["seite"]:
                nummeriert.append(k)
                danach = []
        elif nummeriert:
            if k["seite"]:
                danach.append(k)
            if beendet_textteil(k["titel"]):
                break
    return nummeriert, danach


def nichts(grund):
    sys.exit(nichts_geprueft(grund, ALS_JSON))


def messe(pdf, quelle):
    """Messwerte aus der PDF (und der Quelle) lesen, ohne zu urteilen. Bricht mit Exit 2 ab, wenn nichts zu prüfen ist."""
    try:
        for pfad in filter(None, (pdf, quelle)):
            pruefe_grenze(Path(pfad))
    except LoadError as e:
        nichts(str(e))
    if not pdf.is_file():
        nichts(f"Datei nicht gefunden: {pdf}")
    for werkzeug in ("pdfinfo", "pdftotext", "pdffonts"):
        if not finde_programm(werkzeug):
            nichts(f"{werkzeug} (poppler) fehlt")
    # Absoluter Pfad an poppler: Ein Name mit „-“ am Anfang wäre sonst eine Option.
    pdfarg = str(pdf.resolve())
    info = lauf("pdfinfo", pdfarg)
    m = re.search(r"^Pages:\s+(\d+)", info.stdout, re.M)
    if info.returncode != 0 or not m:
        nichts(f"{pdf} ist keine lesbare PDF")
    if len(m.group(1)) > 9:
        nichts(f"{pdf}: pdfinfo meldet eine nicht plausible Seitenzahl")
    if quelle and not Path(quelle).is_file():
        nichts(f"Quelle nicht gefunden: {quelle}")
    if quelle:
        try:
            pruefe_groesse(Path(quelle))
        except LoadError as e:
            nichts(str(e))

    seitenzahl = int(m.group(1))
    groesse = re.search(r"^Page size:\s+([\d.]+) x ([\d.]+)", info.stdout, re.M)
    fmt = (float(groesse.group(1)), float(groesse.group(2))) if groesse else None
    ist_a4 = bool(fmt) and abs(fmt[0] - A4[0]) < 1.5 and abs(fmt[1] - A4[1]) < 1.5
    seiteninfo = lauf("pdfinfo", "-f", "1", "-l", str(min(seitenzahl, MAX_SEITEN)), pdfarg)
    abweichend = [z for z in re.findall(r"^Page\s+\d+ size:\s+([\d.]+ x [\d.]+)", seiteninfo.stdout, re.M)
                  if abs(float(z.split(" x ")[0]) - A4[0]) > 1.5 or abs(float(z.split(" x ")[1]) - A4[1]) > 1.5]

    schriften = []
    fonts = lauf("pdffonts", pdfarg)
    for z in fonts.stdout.splitlines()[2:]:
        m2 = re.match(r"^(.+?)\s+(Type 1C?|Type 3|TrueType|CID \S+(?: \S+)?|OpenType)?\s+\S.*?\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", z)
        if m2:
            schriften.append({"name": re.sub(r"^[A-Z]{6}\+", "", m2.group(1).strip()), "eingebettet": m2.group(3) == "yes"})

    gelesen = lauf("pdftotext", "-layout", pdfarg, "-")
    if gelesen.returncode != 0:
        nichts(f"pdftotext konnte {pdf.name} nicht lesen: {gelesen.stderr.strip()[:300] or 'unbekannter Fehler'}")
    text = gelesen.stdout
    if not text.strip():
        nichts(f"{pdf.name} hat keine Textebene (vermutlich ein Scan)")
    seiten = pdf_seiten(text)[:seitenzahl]
    platzhalter = page_placeholders(seiten)
    teile = teile_aus_fusszeilen(seiten)

    messung = {"pdf": pdf, "seitenzahl": seitenzahl, "mb": pdf.stat().st_size / 1_000_000, "fmt": fmt, "ist_a4": ist_a4,
               "seiteninfo_ok": seiteninfo.returncode == 0, "abweichend": abweichend,
               "schriften": schriften, "fonts_ok": fonts.returncode == 0,
               "platzhalter": platzhalter, "teile": teile, "quelle": bool(quelle),
               "warnungen": [PDF_TEXT_SCOPE, *pdf_textwarnungen(seiten)]}
    if len(seiten) != seitenzahl:
        messung["warnungen"].append(f"Nur {len(seiten)} von {seitenzahl} Seiten des PDFs konnten als Text abgegrenzt werden.")

    if quelle:
        md = Path(quelle).read_text(encoding="utf-8", errors="replace")
        soll = quelle_woerter(einheit_abtrennen(md))
        roh = lauf("pdftotext", "-raw", pdfarg, "-")
        if roh.returncode != 0:
            nichts(f"pdftotext (-raw) konnte {pdf.name} nicht lesen: {roh.stderr.strip()[:300] or 'unbekannter Fehler'}")
        messung["woerter_quelle"] = sum(soll.values())
        messung["fehlt"] = fehlende_woerter(soll, [text, roh.stdout])
        kapitel = ueberschrift_seiten(md, seiten)
        messung["kapitel"] = kapitel
        nummeriert, danach = textteil_kapitel(kapitel)
        if nummeriert:
            # Include a shared transition page; omit a clearly separate page when its first
            # text line is the next section's heading and it is not also a main-text page.
            ende = danach[0]["seite"] if danach else (teile[0]["bis"] if teile else seitenzahl)
            if danach and ende > nummeriert[-1]["seite"]:
                first = next((z.strip() for z in seiten[ende - 1].splitlines() if z.strip()), "")
                if " ".join(first.split()) == " ".join(danach[0]["titel"].split()):
                    ende -= 1
            messung["textteil"] = {"ab": nummeriert[0]["seite"], "bis": ende, "seiten": ende - nummeriert[0]["seite"] + 1}
    return messung


# Urteil: Jede Regel liest die Messwerte und die Optionen und liefert Befunde (Reihenfolge = Reihenfolge von REGELN).

def _befund(regel, text, gewicht="strict"):
    return Befund(regel, text, gewicht=gewicht)


def _hinweis(regel, text):
    return _befund(regel, text, "hinweis")  # etwas war nicht prüfbar; ändert den Exit-Code nie


def regel_format(m, a):
    if not m["ist_a4"]:
        yield _befund("format.nicht_a4", f"Seitenformat ist nicht A4 hoch: {m['fmt']}")
    if not m["seiteninfo_ok"]:
        yield _hinweis("format.seiten_nicht_pruefbar", "Seitenformat je Seite nicht lesbar (pdfinfo schlug fehl) – Abweichungen nicht geprüft.")
    elif m["seitenzahl"] > MAX_SEITEN:
        yield _hinweis("format.seiten_gekuerzt", f"Die PDF hat {m['seitenzahl']} Seiten; das Seitenformat wurde nur für die ersten {MAX_SEITEN} Seiten je Seite geprüft.")
    if m["ist_a4"] and m["abweichend"]:
        yield _befund("format.seiten_abweichend", f"{len(m['abweichend'])} Seite(n) weichen von A4 hoch ab")


def regel_groesse(m, a):
    if a.max_mb is not None and m["mb"] > a.max_mb:
        yield _befund("groesse.ueberschritten", f"Datei hat {m['mb']:.2f} MB, Grenze {a.max_mb:g} MB")


def regel_schriften(m, a):
    if not m["fonts_ok"]:
        yield _hinweis("schrift.nicht_pruefbar", "Schriften nicht lesbar (pdffonts schlug fehl) – Einbettung nicht geprüft.")
    fehlend = sorted({s["name"] for s in m["schriften"] if not s["eingebettet"]})
    if fehlend:
        yield _befund("schrift.nicht_eingebettet", "Nicht eingebettete Schriften: " + ", ".join(fehlend))
    if not m["schriften"] and m["fonts_ok"]:
        yield _hinweis("schrift.keine", "Keine Schriften gefunden – die PDF enthält vermutlich nur Bilder (keine Textebene).")


def regel_platzhalter(m, a):
    for page, marker in m["platzhalter"]:
        yield Befund("platzhalter.offen", f"Offener Platzhalter: {marker}", stelle=f"Seite {page}", gewicht="immer")


def regel_zaehlung(m, a):
    for i, t in enumerate(m["teile"], 1):
        if t["summe_laut_fuss"] != t["seiten"]:
            yield _befund("zaehlung.fusszeile", f"Teil {i} (PDF-Seiten {t['ab']}–{t['bis']}): Fußzeile nennt {t['summe_laut_fuss']} Seiten, gezählt {t['seiten']}")
    if not m["teile"]:
        yield _hinweis("zaehlung.keine_fusszeile", "Keine Fußzeile „Seite x von y“ gefunden – Teile und Seitenzählung nicht prüfbar.")


def regel_wortbestand(m, a):
    fehlt = m.get("fehlt")
    if fehlt:
        liste = ", ".join(f"{w} ({n}×)" if n > 1 else w for w, n in sorted(fehlt.items())[:25])
        yield _befund("wortbestand.fehlt", f"{sum(fehlt.values())} Wort/Wörter der Quelle fehlen im PDF: {liste}")


def regel_umfang(m, a):
    grenzen = a.min_pages is not None or a.max_pages is not None
    t = m.get("textteil")
    if not m["quelle"]:
        if grenzen:
            yield _hinweis("umfang.quelle_fehlt", "--min-pages/--max-pages brauchen --quelle, um den Textteil abzugrenzen.")
    elif t:
        if a.max_pages is not None and t["seiten"] > a.max_pages:
            yield _befund("umfang.ueber", f"Textteil hat {t['seiten']} Seiten, Höchstwert {a.max_pages}")
        if a.min_pages is not None and t["seiten"] < a.min_pages:
            yield _befund("umfang.unter", f"Textteil hat {t['seiten']} Seiten, Mindestwert {a.min_pages}")
    elif grenzen:
        yield _hinweis("umfang.nicht_bestimmbar", "Textteil nicht bestimmbar: keine nummerierte Überschrift der Ebene 1 im PDF gefunden.")


REGELN = [regel_format, regel_groesse, regel_schriften, regel_platzhalter, regel_zaehlung, regel_wortbestand, regel_umfang]


def urteile(m, a):
    return [b for regel in REGELN for b in regel(m, a)]


def kennzahlen(m):
    ergebnis = {"seiten": m["seitenzahl"], "mb": round(m["mb"], 2), "a4": m["ist_a4"],
                "schriften": sorted({s["name"] for s in m["schriften"]}), "teile": m["teile"]}
    if m["quelle"]:
        ergebnis["woerter_quelle"] = m["woerter_quelle"]
        ergebnis["woerter_fehlen"] = dict(sorted(m["fehlt"].items()))
        ergebnis["kapitel"] = m["kapitel"]
        if "textteil" in m:
            ergebnis["textteil"] = m["textteil"]
    return ergebnis


def gib_aus(befunde, m, ergebnis, a):
    """Kopfzeilen aufbauen und den Bericht ausgeben; liefert den Exit-Code."""
    nicht_eingebettet = any(not s["eingebettet"] for s in m["schriften"])
    kopf = [f"# PDF-Prüfung: {m['pdf'].name}",
            f"- Seiten gesamt: {m['seitenzahl']} · Dateigröße: {m['mb']:.2f} MB · Format: {'A4 hoch' if m['ist_a4'] else m['fmt']}",
            f"- Schriften: {', '.join(ergebnis['schriften']) or 'keine'}"
            + ("" if nicht_eingebettet else " (alle eingebettet)" if m["schriften"] else "")]
    kopf += [f"WARNUNG: {w}" for w in m["warnungen"]]
    kopf += [f"- Teil {i} mit eigener Zählung: PDF-Seiten {t['ab']}–{t['bis']} = {t['seiten']} Seiten"
             for i, t in enumerate(m["teile"], 1)]
    if "textteil" in ergebnis:
        t = ergebnis["textteil"]
        kopf.append(f"- Textteil (erste bis letzte nummerierte Hauptüberschrift): Seiten {t['ab']}–{t['bis']} = {t['seiten']} Seiten")
    if a.quelle:
        kopf.append(f"- Wortbestand: {ergebnis['woerter_quelle']} Wörter in der Quelle, "
                    f"{sum(ergebnis['woerter_fehlen'].values())} fehlen im PDF")
    return melde(befunde, datei=str(m["pdf"]), als_json=a.json, strict=a.strict, gruende=GRUENDE, schluss=SCHLUSS,
                 quelle={"format": "PDF", "konvertiert": False, "warnungen": m["warnungen"]}, kennzahlen=ergebnis, kopf=kopf)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pdf")
    ap.add_argument("--quelle", help="Markdown-Quelle für den Wortbestand und die Kapitelseiten")
    ap.add_argument("--max-mb", type=float, help="Dateigröße, ab der ein Befund gemeldet wird")
    ap.add_argument("--min-pages", help="Mindestumfang des Textteils (braucht --quelle)")
    ap.add_argument("--max-pages", help="Höchstumfang des Textteils (braucht --quelle)")
    ap.add_argument("--strict", action="store_true", help="Exit 1 auch bei Befunden mit Gewicht strict")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    global ALS_JSON
    ALS_JSON = a.json

    try:
        a.min_pages = zahl_option(a.min_pages, "--min-pages", ganz=True)
        a.max_pages = zahl_option(a.max_pages, "--max-pages", ganz=True)
    except LoadError as e:
        nichts(str(e))

    messung = messe(Path(a.pdf), a.quelle)
    sys.exit(gib_aus(urteile(messung, a), messung, kennzahlen(messung), a))


if __name__ == "__main__":
    main()
