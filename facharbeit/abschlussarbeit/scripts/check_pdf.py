#!/usr/bin/env python3
"""Mechanische Prüfung einer exportierten PDF: Seiten je Teil, Seitenformat, Dateigröße,
eingebettete Schriften und – mit --quelle – ob jedes Wort der Markdown-Quelle im PDF steht.

Aufruf: check_pdf.py <datei.pdf> [--quelle datei.md] [--max-mb N] [--min-pages N] [--max-pages N]
                                 [--strict] [--json]
Die Grenzwerte stehen in references/ihk-anforderungen.md §4 und werden hier nicht fest eingebaut:
ohne --max-mb, --min-pages, --max-pages meldet das Skript nur die Messwerte.

Exit-Code (Vertrag in scripts/_bericht.py): 0 = keine Befunde der geprüften Art (nie „abgabefertig“),
1 = Befund (nur mit --strict), 2 = nichts geprüft (Datei fehlt, keine PDF, pdfinfo/pdftotext fehlt).
Braucht poppler (pdfinfo, pdftotext, pdffonts).
"""
import argparse
import collections
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _bericht import Befund, melde, nichts_geprueft  # noqa: E402
from _markdown import LoadError, zahl_option  # noqa: E402

GRUENDE = {"strict": "--strict: mindestens ein Befund", "ok": "kein Befund der geprüften Art; kein Urteil über die Abgabe"}
SCHLUSS = ("Hinweis: Mechanische Prüfung. Exit-Code 0 heißt nicht „abgabefertig“; Grenzwerte und Reihenfolge der "
           "Teile stehen in references/ihk-anforderungen.md §4.")

A4 = (595.276, 841.89)
FUSS = re.compile(r"Seite\s+(\d+)\s+von\s+(\d+)")


def lauf(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace")


def tokens(text):
    text = text.replace("­", "")                       # weiches Trennzeichen
    text = re.sub(r"(\w)[-‐‑](\w)", r"\1\2", text)          # „Linux-Server“ in beiden gleich lesen
    return re.findall(r"[0-9a-zäöü]+", text.replace("ß", "ss").lower())


def einheit_abtrennen(text):
    """„4h“ wie „4 h“ lesen, in Quelle und PDF gleich. Nicht vor einem Bindestrich: „802.1X-fähig“
    bleibt ein Wort, sonst hängt das Ergebnis davon ab, ob das PDF dort umbricht."""
    return re.sub(r"(\d)([a-zA-Z]{1,3})\b(?![-‐‑­]\s*\w)", r"\1 \2", text)


def quelle_woerter(md):
    """Wörter der Quelle, die im PDF als Text stehen müssen."""
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)                 # Front-Matter steht auf dem Deckblatt
    md = re.sub(r"<!--.*?-->", " ", md, flags=re.S)                        # Kommentare
    md = re.sub(r"^```mermaid\n.*?^```\s*$", " ", md, flags=re.S | re.M)   # Diagramme werden Bilder
    md = re.sub(r"^(```|~~~).*$", " ", md, flags=re.M)                     # Zaunzeilen samt Sprachangabe
    md = re.sub(r"(!?\[[^\]]*\])\([^)\s]*(\s+\"[^\"]*\")?\)", r"\1", md)   # Linkziele und Bildpfade
    md = re.sub(r"\{[#.][^}]*\}", " ", md)                                 # Pandoc-Attribute
    md = re.sub(r"^\s*\|?[\s:|-]+\|[\s:|-]*$", " ", md, flags=re.M)        # Tabellen-Trennzeilen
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
            teile.append({"ab": nr - (x - 1) if not teile and x > 1 else nr, "bis": nr, "summe_laut_fuss": int(m.group(2))})
        teile[-1]["bis"] = nr
        lauf_nr = x
    for t in teile:
        t["seiten"] = t["bis"] - t["ab"] + 1
    return teile


def ueberschrift_seiten(md, seiten):
    """Seite, auf der jede Überschrift der Ebene 1 beginnt (erste Fundstelle nach dem Verzeichnis)."""
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    md = re.sub(r"^(```|~~~).*?^(```|~~~)\s*$", "", md, flags=re.S | re.M)
    titel = [m.group(1).strip() for m in re.finditer(r"^# (.+?)\s*(\{.*\})?$", md, flags=re.M)]
    fund, ab = [], 0
    for t in titel:
        muster = re.compile(r"^\s*" + r"\s+".join(map(re.escape, t.split())) + r"\s*$", re.M)
        for nr in range(ab, len(seiten)):
            if "Inhaltsverzeichnis" in seiten[nr][:400] and nr < len(seiten) - 1 and not fund:
                continue
            if muster.search(seiten[nr]):
                fund.append({"titel": t, "seite": nr + 1})
                ab = nr
                break
        else:
            fund.append({"titel": t, "seite": None})
    return fund


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pdf")
    ap.add_argument("--quelle", help="Markdown-Quelle für den Wortbestand und die Kapitelseiten")
    ap.add_argument("--max-mb", type=float, help="Dateigröße, ab der ein Befund gemeldet wird")
    ap.add_argument("--min-pages", help="Mindestumfang des Textteils (braucht --quelle)")
    ap.add_argument("--max-pages", help="Höchstumfang des Textteils (braucht --quelle)")
    ap.add_argument("--strict", action="store_true", help="Exit 1 bei Befunden")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    def nichts(grund):
        sys.exit(nichts_geprueft(grund, a.json))

    try:
        a.min_pages = zahl_option(a.min_pages, "--min-pages", ganz=True)
        a.max_pages = zahl_option(a.max_pages, "--max-pages", ganz=True)
    except LoadError as e:
        nichts(str(e))

    pdf = Path(a.pdf)
    if not pdf.is_file():
        nichts(f"Datei nicht gefunden: {pdf}")
    for werkzeug in ("pdfinfo", "pdftotext", "pdffonts"):
        if not shutil.which(werkzeug):
            nichts(f"{werkzeug} (poppler) fehlt")
    info = lauf("pdfinfo", str(pdf))
    m = re.search(r"^Pages:\s+(\d+)", info.stdout, re.M)
    if info.returncode != 0 or not m:
        nichts(f"{pdf} ist keine lesbare PDF")
    if a.quelle and not Path(a.quelle).is_file():
        nichts(f"Quelle nicht gefunden: {a.quelle}")

    befunde = []

    def add(regel, text, gewicht="strict"):
        befunde.append(Befund(regel, text, gewicht=gewicht))

    def hinweis(regel, text):
        add(regel, text, "hinweis")  # etwas war nicht prüfbar; ändert den Exit-Code nie

    seitenzahl = int(m.group(1))
    mb = pdf.stat().st_size / 1_000_000
    groesse = re.search(r"^Page size:\s+([\d.]+) x ([\d.]+)", info.stdout, re.M)
    fmt = (float(groesse.group(1)), float(groesse.group(2))) if groesse else None
    ist_a4 = bool(fmt) and abs(fmt[0] - A4[0]) < 1.5 and abs(fmt[1] - A4[1]) < 1.5
    if not ist_a4:
        add("format.nicht_a4", f"Seitenformat ist nicht A4 hoch: {fmt}")
    alle = lauf("pdfinfo", "-f", "1", "-l", str(seitenzahl), str(pdf)).stdout
    abweichend = [z for z in re.findall(r"^Page\s+\d+ size:\s+([\d.]+ x [\d.]+)", alle, re.M)
                  if abs(float(z.split(" x ")[0]) - A4[0]) > 1.5 or abs(float(z.split(" x ")[1]) - A4[1]) > 1.5]
    if ist_a4 and abweichend:
        add("format.seiten_abweichend", f"{len(abweichend)} Seite(n) weichen von A4 hoch ab")
    if a.max_mb is not None and mb > a.max_mb:
        add("groesse.ueberschritten", f"Datei hat {mb:.2f} MB, Grenze {a.max_mb:g} MB")

    schriften = []
    for z in lauf("pdffonts", str(pdf)).stdout.splitlines()[2:]:
        m2 = re.match(r"^(.+?)\s+(Type 1C?|Type 3|TrueType|CID \S+(?: \S+)?|OpenType)?\s+\S.*?\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", z)
        if m2:
            schriften.append({"name": re.sub(r"^[A-Z]{6}\+", "", m2.group(1).strip()), "eingebettet": m2.group(3) == "yes"})
    fehlend = sorted({s["name"] for s in schriften if not s["eingebettet"]})
    if fehlend:
        add("schrift.nicht_eingebettet", "Nicht eingebettete Schriften: " + ", ".join(fehlend))
    if not schriften:
        hinweis("schrift.keine", "Keine Schriften gefunden – die PDF enthält vermutlich nur Bilder (keine Textebene).")

    text = lauf("pdftotext", "-layout", str(pdf), "-").stdout
    seiten = text.split("\f")[:seitenzahl]
    teile = teile_aus_fusszeilen(seiten)
    for i, t in enumerate(teile, 1):
        if t["summe_laut_fuss"] != t["seiten"]:
            add("zaehlung.fusszeile", f"Teil {i} (PDF-Seiten {t['ab']}–{t['bis']}): Fußzeile nennt {t['summe_laut_fuss']} Seiten, gezählt {t['seiten']}")
    if not teile:
        hinweis("zaehlung.keine_fusszeile", "Keine Fußzeile „Seite x von y“ gefunden – Teile und Seitenzählung nicht prüfbar.")

    ergebnis = {"seiten": seitenzahl, "mb": round(mb, 2), "a4": ist_a4,
                "schriften": sorted({s["name"] for s in schriften}), "teile": teile}

    if a.quelle:
        md = Path(a.quelle).read_text(encoding="utf-8", errors="replace")
        soll = quelle_woerter(einheit_abtrennen(md))
        fehlt = fehlende_woerter(soll, [text, lauf("pdftotext", "-raw", str(pdf), "-").stdout])
        ergebnis["woerter_quelle"] = sum(soll.values())
        ergebnis["woerter_fehlen"] = dict(sorted(fehlt.items()))
        if fehlt:
            liste = ", ".join(f"{w} ({n}×)" if n > 1 else w for w, n in sorted(fehlt.items())[:25])
            add("wortbestand.fehlt", f"{sum(fehlt.values())} Wort/Wörter der Quelle fehlen im PDF: {liste}")
        kapitel = ueberschrift_seiten(md, seiten)
        ergebnis["kapitel"] = kapitel
        nummeriert = [k for k in kapitel if re.match(r"\d", k["titel"]) and k["seite"]]
        danach = [k for k in kapitel if nummeriert and k["seite"] and not re.match(r"\d", k["titel"])
                  and kapitel.index(k) > kapitel.index(nummeriert[-1])]
        if nummeriert:
            # Der Textteil endet auf der Seite, auf der der erste unnummerierte Teil danach beginnt;
            # beginnt dieser auf einer neuen Seite, wird dennoch die Übergangsseite mitgezählt (vorsichtige Zählung).
            ende = danach[0]["seite"] if danach else (teile[0]["bis"] if teile else seitenzahl)
            umfang = ende - nummeriert[0]["seite"] + 1
            ergebnis["textteil"] = {"ab": nummeriert[0]["seite"], "bis": ende, "seiten": umfang}
            if a.max_pages is not None and umfang > a.max_pages:
                add("umfang.ueber", f"Textteil hat {umfang} Seiten, Höchstwert {a.max_pages}")
            if a.min_pages is not None and umfang < a.min_pages:
                add("umfang.unter", f"Textteil hat {umfang} Seiten, Mindestwert {a.min_pages}")
        elif a.min_pages is not None or a.max_pages is not None:
            hinweis("umfang.nicht_bestimmbar", "Textteil nicht bestimmbar: keine nummerierte Überschrift der Ebene 1 im PDF gefunden.")
    elif a.min_pages is not None or a.max_pages is not None:
        hinweis("umfang.quelle_fehlt", "--min-pages/--max-pages brauchen --quelle, um den Textteil abzugrenzen.")

    kopf = [f"# PDF-Prüfung: {pdf.name}",
            f"- Seiten gesamt: {seitenzahl} · Dateigröße: {mb:.2f} MB · Format: {'A4 hoch' if ist_a4 else fmt}",
            f"- Schriften: {', '.join(ergebnis['schriften']) or 'keine'}"
            + ("" if fehlend else " (alle eingebettet)" if schriften else "")]
    kopf += [f"- Teil {i} mit eigener Zählung: PDF-Seiten {t['ab']}–{t['bis']} = {t['seiten']} Seiten"
             for i, t in enumerate(teile, 1)]
    if "textteil" in ergebnis:
        t = ergebnis["textteil"]
        kopf.append(f"- Textteil (erste bis letzte nummerierte Hauptüberschrift): Seiten {t['ab']}–{t['bis']} = {t['seiten']} Seiten")
    if a.quelle:
        kopf.append(f"- Wortbestand: {ergebnis['woerter_quelle']} Wörter in der Quelle, "
                    f"{sum(ergebnis['woerter_fehlen'].values())} fehlen im PDF")
    sys.exit(melde(befunde, datei=str(pdf), als_json=a.json, strict=a.strict, gruende=GRUENDE, schluss=SCHLUSS,
                   quelle={"format": "PDF", "konvertiert": False, "warnungen": []}, kennzahlen=ergebnis, kopf=kopf))


if __name__ == "__main__":
    main()
