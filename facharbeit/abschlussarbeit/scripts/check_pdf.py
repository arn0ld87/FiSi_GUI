#!/usr/bin/env python3
"""Mechanische Prüfung einer exportierten PDF: Seiten je Teil, Seitenformat, Dateigröße,
eingebettete Schriften und – mit --quelle – ob jedes Wort der Markdown-Quelle im PDF steht.

Aufruf: check_pdf.py <datei.pdf> [--quelle datei.md] [--max-mb N] [--min-pages N] [--max-pages N]
                                 [--strict] [--json]
Die Grenzwerte stehen in references/ihk-anforderungen.md §4 und werden hier nicht fest eingebaut:
ohne --max-mb, --min-pages, --max-pages meldet das Skript nur die Messwerte.

Exit-Code (Vertrag in scripts/_bericht.py): 0 = keine Befunde der geprüften Art (nie „abgabefertig“),
1 = Platzhalter oder Befund mit --strict, 2 = nichts geprüft (Datei fehlt, keine PDF, pdfinfo/pdftotext fehlt).
Braucht poppler (pdfinfo, pdftotext, pdffonts).
"""
import argparse
import collections
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _bericht import Befund, melde, nichts_geprueft  # noqa: E402
from _markdown import LoadError, ersetze_kommentare, lauf_extern, pruefe_groesse, zahl_option  # noqa: E402

# Leave TODO: visible as a standalone marker if the opening bracket never closes.
# Same markers as _markdown.PLACEHOLDER_RE and EINFACH_RE; runs of X are redactions, not open questions.
PLACEHOLDER_START = re.compile(r"\[\[(?:OFFEN|NACHWEIS|QUELLE|PRÜFEN|PRUEFEN)(?=[\s:\]])|\[(?=TODO\b)|\bTODO:|\?{3,}")
GRUENDE = {"immer": "offene Platzhalter im PDF",
           "strict": "--strict: mindestens ein Befund", "ok": "kein Befund der geprüften Art; kein Urteil über die Abgabe"}
SCHLUSS = ("Hinweis: Mechanische Prüfung. Exit-Code 0 heißt nicht „abgabefertig“; Grenzwerte und Reihenfolge der "
           "Teile stehen in references/ihk-anforderungen.md §4.")

A4 = (595.276, 841.89)
FUSS = re.compile(r"Seite\s+(\d+)\s+von\s+(\d+)")
MAX_SEITEN = 500   # Obergrenze für die Seitenformat-Prüfung je Seite (pdfinfo -f/-l)
ALS_JSON = False   # von main() gesetzt, damit ein Abbruch in lauf() im gewählten Format meldet


def placeholders(text):
    """Yield non-overlapping markers in a single forward pass over a PDF page."""
    consumed = 0
    bracket = -1
    for match in PLACEHOLDER_START.finditer(text):
        if match.start() < consumed:
            continue
        token = match.group()
        if not token.startswith("["):
            yield token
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
            yield text[match.start():consumed]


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


def nichts(grund):
    sys.exit(nichts_geprueft(grund, ALS_JSON))


def messe(pdf, quelle):
    """Messwerte aus der PDF (und der Quelle) lesen, ohne zu urteilen. Bricht mit Exit 2 ab, wenn nichts zu prüfen ist."""
    if not pdf.is_file():
        nichts(f"Datei nicht gefunden: {pdf}")
    for werkzeug in ("pdfinfo", "pdftotext", "pdffonts"):
        if not shutil.which(werkzeug):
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
    seiten = text.split("\f")[:seitenzahl]
    platzhalter = [(page, " ".join(p.split())) for page, content in enumerate(seiten, 1) for p in placeholders(content)]
    teile = teile_aus_fusszeilen(seiten)

    messung = {"pdf": pdf, "seitenzahl": seitenzahl, "mb": pdf.stat().st_size / 1_000_000, "fmt": fmt, "ist_a4": ist_a4,
               "seiteninfo_ok": seiteninfo.returncode == 0, "abweichend": abweichend,
               "schriften": schriften, "fonts_ok": fonts.returncode == 0,
               "platzhalter": platzhalter, "teile": teile, "quelle": bool(quelle)}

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
        nummeriert = [k for k in kapitel if re.match(r"\d", k["titel"]) and k["seite"]]
        danach = [k for k in kapitel if nummeriert and k["seite"] and not re.match(r"\d", k["titel"])
                  and kapitel.index(k) > kapitel.index(nummeriert[-1])]
        if nummeriert:
            # Der Textteil endet auf der Seite, auf der der erste unnummerierte Teil danach beginnt;
            # beginnt dieser auf einer neuen Seite, wird dennoch die Übergangsseite mitgezählt (vorsichtige Zählung).
            ende = danach[0]["seite"] if danach else (teile[0]["bis"] if teile else seitenzahl)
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
    kopf += [f"- Teil {i} mit eigener Zählung: PDF-Seiten {t['ab']}–{t['bis']} = {t['seiten']} Seiten"
             for i, t in enumerate(m["teile"], 1)]
    if "textteil" in ergebnis:
        t = ergebnis["textteil"]
        kopf.append(f"- Textteil (erste bis letzte nummerierte Hauptüberschrift): Seiten {t['ab']}–{t['bis']} = {t['seiten']} Seiten")
    if a.quelle:
        kopf.append(f"- Wortbestand: {ergebnis['woerter_quelle']} Wörter in der Quelle, "
                    f"{sum(ergebnis['woerter_fehlen'].values())} fehlen im PDF")
    return melde(befunde, datei=str(m["pdf"]), als_json=a.json, strict=a.strict, gruende=GRUENDE, schluss=SCHLUSS,
                 quelle={"format": "PDF", "konvertiert": False, "warnungen": []}, kennzahlen=ergebnis, kopf=kopf)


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
