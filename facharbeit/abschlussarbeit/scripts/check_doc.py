#!/usr/bin/env python3
"""Mechanische Prüfung einer Facharbeit/Projektdokumentation (Markdown).

Prüft: offene Platzhalter, Floskeln, Quellenverweise und Abrufdaten, Absätze ohne prüfbaren Beleg, Überschriftennummerierung,
Abbildungs-/Tabellenbeschriftungen und Verweise, Summenzeilen in Tabellen,
Kunden- und Administratordokumentation als eigene Teile (nur bei einer Projektdokumentation),
mögliche Geheimnisse, Umfang (Wörter, geschätzte Seiten).

Ersetzt kein fachliches Review – liefert Befunde, die ein Mensch bewertet.

Eingabeformate: .md/.txt direkt; .docx/.odt/.rtf/.html über Pandoc; .pdf über pdftotext
(nur mit Textebene). Bei konvertierten Formaten steht eine Warnung in der Ausgabe: Tabellen,
Layout, Seitenzahlen und Bildbeschriftungen können verloren gehen oder sich ändern.

EXIT-CODE-VERTRAG (scripts/_bericht.py; mechanische Heuristik, kein Urteil über die Qualität):
  0  Lauf erfolgreich. Befunde stehen im Bericht; Exit 0 heißt NICHT "Dokument abgabefertig".
  1  Nur mit --strict: offene Platzhalter oder mögliche Geheimnisse gefunden (Gewicht „strict“).
  2  Eingabe- oder Umgebungsfehler. Es wurde nichts geprüft.
  Alle anderen Befunde haben das Gewicht „hinweis“ und ändern den Exit-Code nicht.

Aufruf:
  python3 check_doc.py dokument.md [--min-pages 15] [--max-pages 25] [--json] [--strict]
  python3 check_doc.py dokument.docx   # benötigt pandoc
  python3 check_doc.py dokument.pdf    # benötigt pdftotext (poppler)
"""
from __future__ import annotations

import argparse
import ipaddress
import json
import re
import sys
from collections import Counter
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _bericht import Befund, melde, nichts_geprueft  # noqa: E402
from _markdown import Dokument, LoadError, lade, summenart, zahl, zahl_option  # noqa: E402

PROFILDATEI = Path(__file__).resolve().parent.parent / "profiles" / "profile.json"

# Floskeln und Muster, die Inhalt vortäuschen. (Muster, Hinweis)
PHRASES = [
    (r"in der heutigen (digitalen )?(welt|zeit)", "Leerer Einstieg – direkt mit dem betrieblichen Problem beginnen"),
    (r"im zeitalter der digitalisierung", "Leerer Einstieg"),
    (r"spielt\b.{0,40}?\beine (entscheidende|zentrale|wichtige|immer größere) rolle", "Sagen, was es konkret bewirkt"),
    (r"\bnahtlos(e|en|er)?\b", "Messbare Eigenschaft statt Werbewort"),
    (r"\bganzheitlich(e|en|er)?\b", "Konkretisieren"),
    (r"\bzukunftssicher(e|en|er)?\b", "Begründen, wofür und wie lange"),
    (r"\bstate[- ]of[- ]the[- ]art\b", "Konkrete Version/Eigenschaft nennen"),
    (r"\bvollumfänglich\b", "Mit Soll-Ist-Vergleich belegen"),
    (r"\boptimal(e|en|er)?\b", "Optimal bezogen worauf? Kriterium nennen"),
    (r"\bsynergie", "Managementfloskel"),
    (r"mehrwert (schaffen|generieren|bieten)", "Konkreten Nutzen nennen"),
    (r"zusammenfassend lässt sich (sagen|festhalten)", "Aussage direkt formulieren"),
    (r"es lässt sich festhalten", "Aussage direkt formulieren"),
    (r"nicht nur .{3,60} sondern auch", "Stilmuster – sparsam verwenden"),
    (r"\brobust(e|en|er)?\b", "Belegen (Ausfallszenario, Test)"),
    (r"\bnachhaltig(e|en|er)?\b", "Konkretisieren"),
    (r"\bstakeholder\b", "Konkrete Personen/Rollen nennen"),
    (r"erfolgreich (umgesetzt|implementiert|abgeschlossen|durchgeführt)", "Erfolg mit Test/Nachweis belegen"),
    (r"reibungslos", "Belegen oder streichen"),
    (r"\bmehrwert\b", "Konkreten Nutzen nennen"),
    (r"(hohe|hoher|hohen) skalierbarkeit", "Skalierbar bis wohin? Messgröße nennen"),
    (r"\bäußerst\b", "Verstärker ohne Inhalt"),
    (r"erwartungen (übertroffen|übertrifft)", "Unbelegte Erfolgsbehauptung"),
    # Found in the first full trial run: text that reads like a summary of someone else's notes.
    (r"soweit (sie|es|er|dies) aus (dem projekt|den unterlagen|den notizen|der akte) hervorgeh",
     "Fremdperspektive – die eigene Begründung nennen oder die Lücke als [[OFFEN: …]] markieren"),
    (r"\b(wirtschaftlichkeit|check_doc|check_antrag|check_pdf)\.py\b",
     "Prüfhilfe im Fließtext – Rechenweg zeigen; Werkzeuge gehören in die KI-Kennzeichnung"),
    (r"\b(offenbar|anscheinend|vermutlich)\b", "Vermutung – Beobachtung belegen oder als [[PRÜFEN: …]] markieren"),
    (r"das (bedeutet|heißt) nicht,? dass|damit ist nicht gesagt", "Einwand, den niemand erhoben hat – streichen oder den Einwand nennen"),
]

# Gruppe "wert" ist der mutmaßliche Geheimwert. Geprüft wird der Wert, nicht die ganze Zeile:
# „Passwort: <im Passwortmanager>“ ist ein Verweis, „Kennwort: Sommer2026! … <Tresor>“ ein Fund.
# Der Schlüsselname darf Teil eines Variablennamens sein (MYSQL_ROOT_PASSWORD, API_KEY_PROD) und
# in Markdown-Auszeichnung stehen (**Passwort:** …), aber kein längeres Wort (Passwortrichtlinie).
# Nach „:“ oder „=“ steht „[*_`\s]*“ ohne vorgeschaltetes „\s*“: Die Doppelung war mehrdeutig und
# kostete bei vielen Leerzeichen quadratisch.
_KEY = r"(?:passwor[td]|kennwort|pwd|secret|api[_-]?key|token|psk)"
SECRET_PATTERNS = [  # (Muster, Regel, Meldung)
    (r"-----BEGIN (RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----", "geheimnis.privater_schluessel", "Privater Schlüssel im Dokument"),
    (r"(?i)(?<![\w])(?:\w+_)?" + _KEY + r"(?:_\w+)?[*_`]*\s*[:=][*_`\s]*(?P<wert>\S{4,})",
     "geheimnis.klartext", "Mögliches Passwort/Secret im Klartext"),
    (r"://[^/\s:@]+:(?P<wert>[^@\s/]{4,})@", "geheimnis.url", "Zugangsdaten in einer URL"),
]
SECRET_COLUMN_RE = re.compile(r"(?i)^" + _KEY + r"$")
KEIN_WERT = {"siehe", "laut", "mindestens", "maximal", "keiner", "keine", "kein", "none", "null", "nicht",
             "wird", "über", "ueber", "per", "via", "vom", "nach", "gemäß", "gemaess", "liegt", "steht",
             "entfällt", "leer", "unbekannt", "geheim", "geschwärzt"}


IP_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
# Nur direkt davor: „Version 1.2.3.4“, „Firmware: 1.2.3.4“, „Build 1.2.3.4“, „v 1.2.3.4“.
VERSION_DAVOR_RE = re.compile(r"(?i)\b(?:version|firmware|build|v)\.?[:\s]*$")


def ist_verweis(wert: str) -> bool:
    """True, wenn der Wert ein Platzhalter oder eine Schwärzung ist und kein Geheimnis."""
    w = wert.lstrip("`\"'„“*_")
    if w.startswith(("[[", "<", "{{", "${", "$(")) or "***" in wert:
        return True
    kern = w.strip("`\"'“”.,;")
    if kern.lower() in KEIN_WERT:
        return True  # „Passwort: siehe Passwortmanager“, „Token: keiner“
    # $DB_PASSWORD ist eine Variable, $Sommer2026! ein Kennwort, das mit $ beginnt.
    return bool(re.fullmatch(r"\$[A-Za-z_][A-Za-z0-9_]*", kern)) or set(kern) <= set("xX*•·…-")

UNNUMBERED_OK = {
    "inhaltsverzeichnis", "abbildungsverzeichnis", "tabellenverzeichnis", "abkürzungsverzeichnis",
    "quellenverzeichnis", "literaturverzeichnis", "quellen", "literatur", "anhang", "anlagen",
    "glossar", "erklärung", "eigenständigkeitserklärung", "persönliche erklärung", "deckblatt",
    "änderungshistorie", "versionshistorie", "dokumentinformationen",
    "hilfsmittel", "anlagenverzeichnis", "kundendokumentation", "administratordokumentation",
    "glossar und abkürzungsverzeichnis",
}

MIN_WOERTER_ABSATZ = 40  # ab dieser Länge sollte ein Absatz etwas Prüfbares enthalten
WORDS_PER_PAGE = 330  # grobe Schätzung: 11–12 pt, 1,5-zeilig, mit Überschriften/Tabellen


def bild_alts(zeile: str) -> list[str]:
    """Alt-Texte der Markdown-Bilder „![alt](“ einer Zeile. Mit str.find statt Regex: Viele „![“ ohne
    „]“ kosteten mit „[^\\]]*“ je Treffer einen Lauf bis zum Zeilenende (quadratisch)."""
    out, pos = [], 0
    while (p := zeile.find("![", pos)) >= 0:
        e = zeile.find("]", p + 2)
        if e < 0:
            break                          # kein „]“ mehr: kein weiteres Bild möglich
        if zeile.startswith("(", e + 1):
            out.append(zeile[p + 2:e])
            pos = e + 2
        else:
            pos = p + 2
    return out


GEWICHT_RE = re.compile(r"(?i)^\W*(?:gewicht\w*|faktor)(?=\W|$)")
# Columns that already hold weight × points (templates/nutzwertanalyse.md: "A Teilnutzen"): plain sum, no second weighting.
GEWICHTET_RE = re.compile(r"(?i)teilnutz|nutzwert|gewichtet|ergebnis|produkt")


def check_tables(dok: Dokument) -> list[Befund]:
    """Rechnet Summen- und Zwischensummenzeilen der Tabellen nach."""
    findings = []
    for tab in dok.tabellen:
        data = tab.zeilen
        if len(data) < 2:
            continue
        # Beschriftung steht in der ersten Spalte, bei Tabellen mit Nr.-Spalte in der zweiten
        marks = [next((a for c in cells[:2] if (a := summenart(c))), None) for _, cells in data]
        sum_idx = [i for i, m in enumerate(marks) if m and i > 0]
        # Nutzwertanalyse: Mit Gewichtsspalte zählt Gewicht × Punkte, die Gewichtsspalte selbst wird schlicht summiert.
        gew = next((c for c, h in enumerate(tab.kopf[1]) if GEWICHT_RE.match(re.sub(r"[*_`]", "", h))), None)
        prev = -1
        for i in sum_idx:
            n, cells = data[i]
            teil = marks[i] == "teil" or i != sum_idx[-1]
            # Zwischensumme: nur die Zeilen seit der letzten Summenzeile. Endsumme: alle Wertzeilen.
            basis = [r for j, (_, r) in enumerate(data[:i]) if not marks[j] and (j > prev or not teil)]
            for col in range(len(cells)):
                total = zahl(cells[col])
                if total is None:
                    continue
                kopf = re.sub(r"[*_`]", "", tab.kopf[1][col]) if col < len(tab.kopf[1]) else ""
                if gew is not None and col != gew and not GEWICHTET_RE.search(kopf):
                    # Jede Wertzeile braucht ein lesbares Gewicht, sonst nicht prüfbar (lieber kein Befund als ein falscher).
                    paare = [(zahl(r[gew]) if gew < len(r) else None, zahl(r[col])) for r in basis if col < len(r)]
                    paare = [(g, v) for g, v in paare if v is not None] if all(g is not None for g, _ in paare) else []
                    vals = [g * v for g, v in paare]
                    gewichte = sum(g for g, _ in paare)
                    # A plain sum of the points is a valid total too (column of raw points with its own sum).
                    if paare and abs(sum(v for _, v in paare) - total) <= max(0.01, abs(total) * 0.001):
                        continue
                else:
                    vals = [v for r in basis if col < len(r) and (v := zahl(r[col])) is not None]
                    gewichte = None
                if len(vals) < 2:
                    continue
                s = sum(vals)
                # Kostentabellen enthalten gerundete Beträge, deshalb mit Spielraum.
                if gewichte and abs(s / gewichte - total) <= max(0.01, abs(total) * 0.001):
                    continue   # Nutzwert als gewichteter Durchschnitt statt als Summe
                if abs(s - total) > max(0.01, abs(total) * 0.001):
                    colname = tab.kopf[1][col] if col < len(tab.kopf[1]) else f"Spalte {col+1}"
                    findings.append(Befund("rechnen.summenzeile", zeile=n,
                                           befund=f"Spalte '{colname}' – angegeben {total}, berechnet {round(s, 2)}",
                                           daten={"spalte": colname, "angegeben": total, "berechnet": round(s, 2)}))
            prev = i
    return findings


# Chapter titles of the IHK project documentation (templates/ihk-projektdokumentation.md).
# check_doc has no document type, so a text counts as a project documentation only when its
# headings name it ("Projektdokumentation") or carry at least KOPF_MIN_KAPITEL of these distinct titles.
# Self-written files rarely use the template's chapter names, so the threshold is low.
KOPF_KAPITEL = ("projektumfeld", "projektziel", "projektabgrenzung", "projektplanung", "projektphasen",
                "analysephase", "ist-analyse", "wirtschaftlichkeitsanalyse", "entwurfsphase",
                "nutzwertanalyse", "soll-konzept", "testkonzept", "soll-ist-vergleich")
KOPF_MIN_KAPITEL = 3
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")


def ist_projektdokumentation(dok: Dokument) -> bool:
    titel = " ".join(m.group(2).lower() for z in dok.zeilen
                     if not z.code and not z.kopf and (m := HEADING_RE.match(z.text)))
    return "projektdokumentation" in titel or sum(1 for k in KOPF_KAPITEL if k in titel) >= KOPF_MIN_KAPITEL


def check_kopf(dok: Dokument) -> list[Befund]:
    """Hint for a project documentation without YAML front matter (no cover page, empty header)."""
    # Converted input (DOCX, ODT, HTML, the browser's Word import) never has YAML; that says nothing about its cover page.
    if dok.konvertiert or any(z.kopf for z in dok.zeilen):
        return []
    if not ist_projektdokumentation(dok):
        return []
    return [Befund("kopf.ohne_frontmatter",
                   "Kein Front-Matter am Dateianfang: Der PDF-Export hat dann kein Deckblatt und eine leere Kopfzeile. "
                   "Den Kopf aus templates/ihk-projektdokumentation.md übernehmen (Angaben wie „pruefnummer:“).",
                   zeile=1, gewicht="hinweis", daten={})]


# Separate parts many chambers ask for. Whether the own chamber does is in its profile (`doku_vorgaben`), never assumed.
_LESER = r"(?:kunden|benutzer|anwender|nutzer)"
_ART = r"(?:doku|handbuch|anleitung)"
TEILE = {
    "Kundendokumentation": re.compile(rf"\b{_LESER}(?:\w*{_ART}|-)|{_ART}\w* für (?:den |die |das )?{_LESER}"),
    "Administratordokumentation": re.compile(rf"\badmin\w*(?:{_ART}|-)|\bbetriebs(?:handbuch|doku)|{_ART}\w* für (?:den |die |das )?admin"),
}
# Only the customer documentation may be left out, and only with a reason.
ENTFALL_RE = re.compile(r"entfällt|entfallen|verzicht|nicht (?:erforderlich|nötig|notwendig)")
ENTFALL_VERNEINT_RE = re.compile(r"\b(?:nicht|nie|kein\w*) (?:\w+ )?(?:entf|verzicht)|entfällt (?:\w+ )?nicht")
GRUND_RE = re.compile(r"\b(?:weil|da|denn|ohne|kein\w*|grund|begründung)\b")


def entfall_begruendet(absatz: str) -> bool:
    """„Die Kundendokumentation entfällt, weil …“, but not „… darf nicht entfallen“ and not a waiver without a reason."""
    saetze = re.split(r"(?<=[.!?;])\s+", absatz.lower())
    return any(TEILE["Kundendokumentation"].search(s) and ENTFALL_RE.search(s) and not ENTFALL_VERNEINT_RE.search(s)
               and GRUND_RE.search(" ".join(saetze[i:i + 2])) for i, s in enumerate(saetze))


OHNE_VORGABE = {"teile": "Ob Deine Kammer sie als eigenen Teil verlangt, steht in ihrem Merkblatt.",
                "quellen": "Welche Form Deine Kammer verlangt, steht in ihrem Merkblatt."}


def lade_kammer(key: str | None) -> dict:
    """Eintrag der Kammer aus profiles/profile.json; ohne Angabe leer, dann bleiben die Hinweise neutral."""
    key = (key or "").strip().lower()
    if not key:
        return {}
    try:
        kammern = json.loads(PROFILDATEI.read_text(encoding="utf-8"))["kammern"]
    except (OSError, ValueError, KeyError) as e:
        raise LoadError(f"Profildatei nicht lesbar ({PROFILDATEI}): {e}") from e
    if key not in kammern:
        raise LoadError(f"Unbekannte Kammer „{key}“. Bekannt: {', '.join(sorted(kammern))}.")
    return {"key": key, **kammern[key]}


def check_teile(dok: Dokument, vorgaben: dict | None = None) -> list[Befund]:
    """Hint when the customer or administrator documentation is missing or has a heading without content."""
    if not ist_projektdokumentation(dok):
        return []
    # Without comments: the template's heading carries only a comment, which is no content.
    zeilen = [z for z in dok.ohne_kommentare().zeilen if not z.kopf]
    offen: list[tuple[str, int, int]] = []  # headings without content so far: (part, line, level)
    gefunden: dict[str, int] = {}  # part -> line of its first heading
    gefuellt: set[str] = set()
    for z in zeilen:
        if not z.code and (m := HEADING_RE.match(z.text)):
            ebene, titel = len(m.group(1)), m.group(2).lower()
            offen = [o for o in offen if o[2] < ebene]
            for teil, muster in TEILE.items():
                if muster.search(titel):
                    gefunden.setdefault(teil, z.nr)
                    offen.append((teil, z.nr, ebene))
        elif z.text.strip():
            gefuellt.update(o[0] for o in offen)
            offen = []
    kunde = "Kundendokumentation"
    absaetze = re.split(r"\n\s*\n", "\n".join("" if z.code or HEADING_RE.match(z.text) else z.text for z in zeilen))
    if kunde not in gefuellt and any(entfall_begruendet(a) for a in absaetze):
        gefuellt.add(kunde)
    out = []
    for teil in TEILE:
        vorlage = "kunden-dokumentation.md" if teil == kunde else "admin-dokumentation.md"
        entfall = " Sie entfällt nur bei einem rein technischen Projekt ohne Benutzer, mit Begründung." if teil == kunde else ""
        massstab = f"{(vorgaben or OHNE_VORGABE)['teile']} Vorlage: templates/{vorlage}.{entfall}"
        if teil in gefuellt:
            continue
        if teil in gefunden:
            out.append(Befund("teil.leer", f"Unter „{teil}“ steht noch kein Inhalt. {massstab}", zeile=gefunden[teil]))
        else:
            out.append(Befund("teil.fehlt", f"Die {teil} ist in dieser Datei nicht enthalten. {massstab}"))
    return out


# Chapters every project documentation ends with. Any usual title counts, a missed synonym would be a false alarm.
KAPITEL = (
    ("kapitel.fazit_fehlt",
     re.compile(r"\bfazit|\bausblick|\bschluss(?:betrachtung|bemerkung|folgerung|wort|teil)?\b|zusammenfassung|resümee|reflexion"
                r"|rückblick|lessons learned|projektabschluss|projektbewertung|bewertung des projekt|soll-ist-vergleich"),
     "Kein Fazit gefunden. Es sagt je Projektziel, ob es erreicht wurde, und passt zu den Testergebnissen (Empfehlung)."),
    ("kapitel.quellen_fehlen",
     re.compile(r"quellen|literatur|referenzen"),
     "Kein Quellen- oder Literaturverzeichnis gefunden. {quellen}"),
)


def check_kapitel(dok: Dokument, vorgaben: dict | None = None) -> list[Befund]:
    """Hint when the conclusion or the list of sources is missing from a project documentation."""
    if not ist_projektdokumentation(dok):
        return []
    titel = [m.group(2).lower() for z in dok.zeilen if not z.code and not z.kopf and (m := HEADING_RE.match(z.text))]
    return [Befund(regel, text.replace("{quellen}", (vorgaben or OHNE_VORGABE)["quellen"]))
            for regel, muster, text in KAPITEL if not any(muster.search(t) for t in titel)]


GRUPPEN = {
    "platzhalter": "Offene Platzhalter",
    "kapitel": "Fehlende Kapitel",
    "teil": "Eigene Teile der Projektdokumentation (Kunden- und Administratordokumentation)",
    "geheimnis": "Mögliche Geheimnisse / sensible Daten",
    "quelle": "Quellenverzeichnis und Verweise darauf",
    "beleg": "Behauptungen und Absätze ohne prüfbaren Beleg (Heuristik: Was ist die Aussage, was der Beleg?)",
    "rechnen": "Rechenfehler in Summenzeilen",
    "kopf": "Kopf der Dokumentation (Front-Matter)",
    "gliederung": "Gliederung",
    "abbildung": "Abbildungen",
    "tabelle": "Tabellen",
    "floskel": "Floskeln",
    "umfang": "Umfang",
}
GRUENDE = {"strict": "--strict: offene Platzhalter oder mögliche Geheimnisse",
           "ok": "kein Befund, der den Exit-Code ändert; kein Urteil über die Qualität"}
SCHLUSS = ("Hinweis: Mechanische Prüfung. Exit-Code 0 heißt nicht „abgabefertig“. Fachliche Richtigkeit, "
           "Eigenleistung und Vorgabenkonformität prüft das Review.")


# What a finding rests on, by rule or by its category. No rule here comes from the regulation. "heuristik" has no source
# and therefore no stufe; what the own chamber demands is added in belegt().
HERKUNFT = {
    "platzhalter": "markierung",   # [[OFFEN: …]] and the like, put there by the templates of this skill
    "rechnen": "arithmetik",
    "umfang": "eingabe",           # limits the user typed in
    "quelle.ungenutzt": "abgleich",   # two places of the same document contradict each other
    "quelle.verweis_ohne_ziel": "abgleich",
    "abbildung.verweis_ohne_ziel": "abgleich",
    "tabelle.verweis_ohne_ziel": "abgleich",
    **dict.fromkeys(("abbildung", "tabelle", "quelle", "beleg", "floskel", "geheimnis", "gliederung", "kapitel", "kopf", "teil"), "heuristik"),
}


def belegt(b: Befund, vorgaben: dict | None) -> Befund:
    """The finding with its basis. Chapters and parts are a rule of the chamber only if its profile says so."""
    if vorgaben and (b.kategorie == "teil" or b.regel == "kapitel.quellen_fehlen"):
        return replace(b, stufe="V", herkunft="kammervorgabe")
    return replace(b, herkunft=HERKUNFT.get(b.regel) or HERKUNFT[b.kategorie])


def _befund(regel: str, zeile: int | None, befund: str, gewicht: str = "hinweis", **daten) -> Befund:
    return Befund(regel, befund, zeile=zeile, gewicht=gewicht, daten=daten)


def regel_platzhalter(dok: Dokument, prose: list[tuple[int, str]]):
    """Offene Platzhalter (auch in Code relevant)."""
    for p in dok.platzhalter:
        yield _befund("platzhalter.offen", p.zeile, f"[[{p.typ}]] {p.text[:100]}".rstrip(), "strict", typ=p.typ)


def regel_geheimnisse(dok: Dokument, prose: list[tuple[int, str]]):
    """Geheimnisse und öffentliche IPs."""
    rows = [(z.nr, z.text) for z in dok.zeilen]
    geheim: list[tuple[int, str, str]] = []
    for n, l in rows:
        for pat, regel, hint in SECRET_PATTERNS:
            if any((wert := m.groupdict().get("wert")) is None or not ist_verweis(wert) for m in re.finditer(pat, l)):
                geheim.append((n, regel, hint))
                break
        for mip in IP_RE.finditer(l):
            ip = mip.group(0)
            if VERSION_DAVOR_RE.search(l, max(0, mip.start() - 20), mip.start()):
                continue  # „Version 1.2.3.4“ ist eine Versionsnummer, keine Adresse
            try:
                addr = ipaddress.ip_address(ip)
            except ValueError:
                continue
            if addr.is_global and not ip.startswith(("192.0.2.", "198.51.100.", "203.0.113.")):
                geheim.append((n, "geheimnis.oeffentliche_ip",
                               f"Öffentliche IP {ip} – anonymisieren? (Doku-Netze: 192.0.2.0/24 u. a.)"))
    # Geheimnisse in Tabellenspalten („| Benutzer | Passwort |“)
    for tbl in dok.tabellen:
        cols = [k for k, c in enumerate(tbl.kopf[1]) if SECRET_COLUMN_RE.match(re.sub(r"[*_`]", "", c).strip())]
        for n, cells in tbl.zeilen:
            for k in cols:
                wert = cells[k].strip() if k < len(cells) else ""
                if len(wert) >= 4 and not ist_verweis(wert.split()[0]) and not any(g[0] == n for g in geheim):
                    geheim.append((n, "geheimnis.tabellenspalte", "Mögliches Passwort in einer Tabellenspalte"))
    for n, regel, hint in sorted(geheim, key=lambda g: g[0]):
        yield _befund(regel, n, hint, "strict")


# "laut einer Studie", "Studien zeigen". Not the singular "die Umfrage zeigt": that may be the candidate's own survey.
QUELLENBEHAUPTUNG_RE = re.compile(
    r"\blaut (?:(?:einer|der|dieser|aktueller|aktuellen|neuer|neuen) ){0,2}(?:gartner|studien?\b|umfragen?\b|statistik)"
    r"|\b(?:studien|umfragen|experten) (?:\w+ )?(?:zeigen|belegen|beweisen|bestätigen|besagen|sagen)\b"
    r"|\b(?:studien?|umfragen?) zufolge\b", re.IGNORECASE)
# A source named in the same line: footnote "[^1]", number "[1]", "(vgl. …)" or a link.
QUELLENANGABE_RE = re.compile(r"\[\^?\w{1,40}\]|\bvgl\.|https?://", re.IGNORECASE)


def regel_belege(dok: Dokument, prose: list[tuple[int, str]]):
    """Ergebnisbehauptungen ohne Belegverweis (Heuristik)."""
    evidence_ref = re.compile(r"\[\[|Abb\.|Abbildung|Tabelle|Tab\.|Anlage|Anhang|Testprotokoll|\bT\d{2}\b|\(\w[^)]{0,300}\d{4}\)")
    for n, l in prose:
        if l.lstrip().startswith(("|", "#", "!")) or evidence_ref.search(l):
            continue
        # „\d\s*%“ genügt: Ob die Zahl Dezimalstellen hat, ändert nichts (und „\d+(…)?“ war bei langen Ziffernfolgen quadratisch).
        if re.search(r"\d\s*(%|prozent)", l, re.I) and \
                re.search(r"reduziert|gesenkt|gesteigert|verbessert|stieg|sank|erhöht|verringert|beschleunigt", l, re.I):
            yield _befund("beleg.kennzahl", n, "Kennzahl/Verbesserung ohne Verweis auf Messung oder Quelle")
        if re.search(r"[„\"][^“\"]{15,}[“\"]\s*,?\s*(so|sagte|erklärte|laut)\b", l):
            yield _befund("beleg.zitat", n, "Wörtliche Aussage einer Person ohne Beleg (Protokoll, E-Mail)")
        if QUELLENBEHAUPTUNG_RE.search(l) and not QUELLENANGABE_RE.search(l):
            yield _befund("beleg.quellenbehauptung", n, "Quellenbehauptung ohne Quellenangabe")


QUELLENTITEL_RE = re.compile(
    r"(?:\d+(?:\.\d+)*\.?\s+)?(?:verzeichnis der\s+)?(?:internet|online)?(?:quellen|literatur|referenzen)"
    r"(?:verzeichnis|angaben?|nachweise?|liste)?(?:\s*$|\s*[-–,/(:]|\s+(?:und|sowie)\b)", re.IGNORECASE)
_DATUM = (r"(?:\d{1,2}\.\s?\d{1,2}\.\s?(?:\d{4}|\d{2})\b|\b\d{4}-\d{2}-\d{2}\b|(?:\d{1,2}\.\s?)?"
          r"(?:Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember)\s\d{4})")
DATUM_RE = re.compile(_DATUM, re.IGNORECASE)
# „Stand 01.02.2027“ is the version of the page, not the day it was read.
STAND_RE = re.compile(r"\b(?:stand|vom|fassung|version|veröffentlicht|erschienen|aktualisiert)\s*(?::|am|vom)?\s*" + _DATUM, re.IGNORECASE)
ABRUF_RE = re.compile(r"abruf|abgerufen|zugriff|zugegriffen|aufgerufen|eingesehen", re.IGNORECASE)
ALLE_RE = re.compile(r"\b(?:alle|sämtliche|jeweils)\b", re.IGNORECASE)
URL_RE = re.compile(r"(?:https?://|\bwww\.)[^\s<>|]+", re.IGNORECASE)
EINTRAG_RE = re.compile(r" {0,3}(?:[-*+]\s+|\|\s*)?(?:\[(\d{1,3})\](?![:(])|(\d{1,3})[.)]\s)")
VERWEIS_RE = re.compile(r"(?<![\[!])\[(\d{1,3}(?:\s?(?:[,;–-]|bis)\s?\d{1,3}){0,20})(?:,\s?(?:S\.|Seite|Kap|Abschn|§)[^\]]{0,60})?\](?![(\]])")
LINKZIEL_RE = re.compile(r" {0,3}\[(\d{1,3})\]:\s")


def quellenverzeichnis(zeilen: list[tuple[int, str]]) -> tuple[list[tuple[int, str]], set[int]]:
    """Lines of the list of sources without its headings and without „Hilfsmittel“, and all line numbers of that chapter."""
    drin, nummern, ebene, aus = [], set(), 0, 0
    for n, l in zeilen:
        if m := HEADING_RE.match(l):
            tiefe = len(m.group(1))
            if ebene and tiefe <= ebene:
                ebene = 0
            if not ebene and QUELLENTITEL_RE.match(m.group(2).strip()):
                ebene = tiefe
                aus = 0
            elif ebene and (not aus or tiefe <= aus):
                aus = tiefe if "hilfsmittel" in m.group(2).lower() else 0
        if ebene:
            nummern.add(n)
            if not aus:
                drin.append((n, "" if HEADING_RE.match(l) else l))
    return drin, nummern


def quelleneintraege(zeilen: list[tuple[int, str]]) -> list[tuple[int, int | None, str]]:
    """Entries as (line, number, text). An ordered list counts on from its first number, as Pandoc prints it."""
    out: list[tuple[int, int | None, str]] = []
    neu, vorige = True, None
    for n, l in zeilen:
        if not l.strip():
            neu = True
            continue
        m = EINTRAG_RE.match(l)
        if m:
            vorige = int(m.group(1)) if m.group(1) else int(m.group(2)) if vorige is None else vorige + 1
            out.append((n, vorige, l))
        elif neu and not l.startswith("  ") or re.match(r" {0,3}(?:[-*+]\s|\||\[\^)", l) or not out:
            out.append((n, None, l))
        else:
            out[-1] = (*out[-1][:2], f"{out[-1][2]} {l.strip()}")
        neu = False
    return out


def regel_quellen(dok: Dokument, prose: list[tuple[int, str]]):
    """Numbered references against the list of sources, and web sources without the day they were read.

    Only the style „[1]“ is compared, and only if both sides use it; any other style stays without a finding.
    """
    # Word files arrive through Pandoc as „\\[1\\]“. Comments and inline code name no source.
    text = [(z.nr, re.sub(r"`[^`]*`", "", z.text).replace("\\[", "[").replace("\\]", "]"))
            for z in dok.ohne_kommentare().zeilen if not z.code and not z.kopf]
    liste, kapitel = quellenverzeichnis(text)
    eintraege = quelleneintraege(liste)
    linkziele = {int(m.group(1)) for _, l in text if (m := LINKZIEL_RE.match(l))}
    genannt: dict[int, int | None] = {}   # number -> line of the first clear reference
    for n, l in text:
        if n in kapitel:
            continue
        for m in VERWEIS_RE.finditer(l):
            zahlen = {int(x) for x in re.findall(r"\d+", m.group(1))}
            for a, b in re.findall(r"(\d+)\s?(?:bis|[-–])\s?(\d+)", m.group(1)):
                if 0 < int(b) - int(a) <= 50:
                    zahlen.update(range(int(a), int(b)))
            if 0 in zahlen or zahlen & linkziele:
                continue                   # an interval such as [0, 5], or a Markdown link
            # „liste[3]“ may be code outside of backticks: enough to count as used, too little to report a missing entry.
            klar = m.start() == 0 or not l[m.start() - 1].isalnum()
            for x in zahlen:
                if genannt.get(x) is None:
                    genannt[x] = n if klar else None
    nummern = {nr: n for n, nr, _ in reversed(eintraege) if nr is not None}
    if nummern and genannt:
        for nr in sorted(set(nummern) - set(genannt)):
            yield _befund("quelle.ungenutzt", nummern[nr], f"Quelle [{nr}] steht im Verzeichnis, wird im Text aber nicht genannt")
        for nr in sorted(set(genannt) - set(nummern)):
            if genannt[nr] is not None:
                yield _befund("quelle.verweis_ohne_ziel", genannt[nr], f"Verweis auf Quelle [{nr}], aber kein Eintrag mit dieser Nummer")

    def abgerufen(eintrag: str) -> bool:
        return bool(DATUM_RE.search(STAND_RE.sub("", URL_RE.sub("", eintrag))))

    if any(ALLE_RE.search(t) and ABRUF_RE.search(t) and abgerufen(t) for _, nr, t in eintraege if nr is None):
        return                             # one date given for all sources
    for n, _, t in eintraege:
        if URL_RE.search(t) and "[[" not in t and not abgerufen(t):
            yield _befund("quelle.ohne_abrufdatum", n, "Internetquelle ohne Abrufdatum. Empfehlung: den Tag ergänzen, an dem Du die Seite gelesen hast; "
                          "was Deine Kammer verlangt, steht in ihrem Merkblatt")


def regel_absaetze(dok: Dokument, prose: list[tuple[int, str]]):
    """Absätze ohne prüfbaren Beleg: Kandidaten für „Was ist die Aussage, was der Beleg?“
    (Vorgehen in references/schreibstil.md). Hinweis, kein Urteil: Definitionen und
    Überleitungen dürfen ohne Beleg stehen."""
    beleg = re.compile(r"\d|`|\[\[|\b(Abb\.|Abbildung|Tab\.|Tabelle|Anlage|Anhang|Testprotokoll|Protokoll)\b")
    block: list[tuple[int, str]] = []
    for n, l in prose + [(0, "")]:
        if l.strip():
            block.append((n, l))
            continue
        if block and not re.match(r"\s*([|#>!<]|[-*+]\s|\d+[.)]\s)", block[0][1]):
            absatz = " ".join(x.strip() for _, x in block)
            woerter = len(absatz.split())
            if woerter >= MIN_WOERTER_ABSATZ and not beleg.search(absatz):
                yield _befund("beleg.absatz", block[0][0], f"{woerter} Wörter – „{absatz[:80]}…“", woerter=woerter)
        block = []


def regel_tabellen(dok: Dokument, prose: list[tuple[int, str]]):
    yield from check_tables(dok)


def regel_kopf(dok: Dokument, prose: list[tuple[int, str]]):
    yield from check_kopf(dok)


def regel_teile(dok: Dokument, prose: list[tuple[int, str]], vorgaben: dict | None = None):
    yield from check_teile(dok, vorgaben)


def regel_kapitel(dok: Dokument, prose: list[tuple[int, str]], vorgaben: dict | None = None):
    yield from check_kapitel(dok, vorgaben)


def regel_gliederung(dok: Dokument, prose: list[tuple[int, str]]):
    """Überschriften: Nummerierung, Sprünge, einzelne Unterkapitel.

    A separate part (TEILE) under an unnumbered heading may restart at 1, as its template does.
    """
    headings = [(n, len(m.group(1)), m.group(2).strip()) for n, l in prose if (m := re.match(r"^(#{1,6})\s+(.*)$", l))]
    numbered = []  # (line, numbers, part whose heading stands directly before this number)
    neuer_teil = None
    for n, lvl, title in headings:
        mm = re.match(r"^(\d+(?:\.\d+)*)\.?\s+", title)
        if mm:
            numbered.append((n, [int(x) for x in mm.group(1).split(".")], neuer_teil))
            neuer_teil = None
            continue
        neuer_teil = next((teil for teil, muster in TEILE.items() if muster.search(title.lower())), neuer_teil)
        if lvl > 1 and title.lower().strip(" :") not in UNNUMBERED_OK and numbered:
            yield _befund("gliederung.unnummeriert", n, f"Unnummerierte Überschrift: '{title[:60]}'")
    prev, zaehlung = None, ""  # zaehlung: part with its own numbering, "" for the main text
    parents: Counter[tuple[str, tuple[int, ...]]] = Counter()
    for n, nums, teil in numbered:
        if prev is not None and teil and set(nums) == {1}:
            zaehlung = teil
        elif prev is not None:
            ok = len(nums) == len(prev) + 1 and nums[:-1] == prev and nums[-1] == 1
            for depth in range(min(len(prev), len(nums))):
                if nums[:depth] == prev[:depth] and len(nums) == depth + 1 and nums[depth] == prev[depth] + 1:
                    ok = True
            if not ok:
                yield _befund("gliederung.sprung", n, f"Nummerierungssprung: {'.'.join(map(str, prev))} → {'.'.join(map(str, nums))}")
        elif nums != [1] and nums[-1] != 1:
            yield _befund("gliederung.beginn", n, f"Gliederung beginnt bei {'.'.join(map(str, nums))} – Auszug? Sonst Nummerierung prüfen")
        prev = nums
        if len(nums) > 1:
            parents[zaehlung, tuple(nums[:-1])] += 1
    for (teil, parent), cnt in parents.items():
        if cnt == 1:
            wo = f" ({teil})" if teil else ""
            yield _befund("gliederung.einzelnes_unterkapitel", None,
                          f"Kapitel {'.'.join(map(str, parent))}{wo} hat nur ein Unterkapitel (Gliederungsregel: mind. zwei)")


# Caption at the start of a line: "Abbildung 1: Titel" or, as Word users often write it, "Abbildung 1 - Titel".
# A dash before a plain number is a range ("Abbildung 1 - 3 zeigen"), one before "802.1X" is a title.
_TITEL_TRENNER = r"(?:\s*:|\s+[-–—]\s+(?!\d+\b(?!\.\d))(?=\S))"
ABB_TITEL_RE = re.compile(r"^\s*(?:\*\*)?Abb(?:\.|ildung)\s*(\d+)" + _TITEL_TRENNER)
TAB_TITEL_RE = re.compile(r"^\s*(?::\s*|\*\*)?Tab(?:\.|elle)\s*(\d+)" + _TITEL_TRENNER)
# (?!\d) keeps the number whole: without it "Abbildung 12:" would count as a reference to figure 1.
ABB_VERWEIS_RE = re.compile(r"(?:Abb\.|Abbildung)\s*(\d+)(?!\d|\s*:)")
TAB_VERWEIS_RE = re.compile(r"(?:Tab\.|Tabelle)\s*(\d+)(?!\d|\s*:)")
# "Abbildung 3 und 4", "Abbildungen 8, 9 und 10", "Abbildungen 2 bis 5"; not the chapter in "Abbildung 1, 7.2.2"
# and not a caption inside an image ("![Abbildung 3: Netzplan](…)").
ABB_LISTE_RE = re.compile(r"(?:Abb\.|Abbildung(?:en)?)\s*(\d+(?:\s*(?:,|und|bis|[-–])\s*\d+\b(?!\.\d))*)(?!\d|\s*:)")


def aufgezaehlte_abbildungen(zeile: str, explizit: bool = False) -> set[int]:
    """All figure numbers of a list or range. Only explicit plural lists can report missing targets:
    "Abbildung 1 und 3 Server" names no figure 3.
    """
    nummern: set[int] = set()
    for m in ABB_LISTE_RE.finditer(zeile):
        if explizit and not m.group().startswith("Abbildungen"):
            continue
        nummern.update(int(x) for x in re.findall(r"\d+", m.group(1)))
        for a, b in re.findall(r"(\d+)\s*(?:bis|[-–])\s*(\d+)", m.group(1)):
            if 0 < int(b) - int(a) <= 50:
                nummern.update(range(int(a), int(b)))
    return nummern


def regel_abbildungen_tabellen(dok: Dokument, prose: list[tuple[int, str]]):
    """Abbildungen und Tabellen: Beschriftungen und Verweise."""
    figures: set[int] = set()
    for n, l in prose:
        for alt in bild_alts(l):
            m = re.match(r"\s*Abb(?:\.|ildung)\s*(\d+)", alt)
            if m:
                figures.add(int(m.group(1)))
            else:
                yield _befund("abbildung.ohne_beschriftung", n, "Bild ohne Beschriftung 'Abb. N: …'")
        if m := ABB_TITEL_RE.match(l):
            figures.add(int(m.group(1)))
    tables_cap = {int(m.group(1)) for _, l in prose if (m := TAB_TITEL_RE.match(l))}
    tbl_count, in_tbl = 0, False
    for _, l in prose:
        is_row = l.strip().startswith("|")
        tbl_count += is_row and not in_tbl
        in_tbl = is_row
    # A caption is not a reference to itself.
    ohne_titel = [ABB_TITEL_RE.sub("", l) for _, l in prose]
    refs_fig = {int(x) for l in ohne_titel for x in ABB_VERWEIS_RE.findall(l)}
    genannt = refs_fig.union(*map(aufgezaehlte_abbildungen, ohne_titel))
    refs_fig.update(*(aufgezaehlte_abbildungen(l, explizit=True) for l in ohne_titel))
    refs_tab = {int(x) for _, l in prose for x in TAB_VERWEIS_RE.findall(TAB_TITEL_RE.sub("", l))}
    for f in sorted(refs_fig - figures):
        yield _befund("abbildung.verweis_ohne_ziel", None, f"Verweis auf Abb. {f}, aber keine Abbildung mit dieser Nummer")
    for f in sorted(figures - genannt):
        yield _befund("abbildung.unreferenziert", None, f"Abb. {f} wird im Text nicht referenziert")
    for t in sorted(refs_tab - tables_cap):
        yield _befund("tabelle.verweis_ohne_ziel", None, f"Verweis auf Tabelle {t}, aber keine Tabelle mit dieser Beschriftung")
    if tbl_count > len(tables_cap):
        yield _befund("tabelle.ohne_beschriftung", None,
                      f"{tbl_count} Tabellen, aber nur {len(tables_cap)} mit Beschriftung 'Tabelle N: …' (bei IHK-Doku empfohlen)")


def regel_floskeln(dok: Dokument, prose: list[tuple[int, str]]):
    for n, l in prose:
        low = l.lower()
        for pat, hint in PHRASES:
            if (m := re.search(pat, low)):
                yield _befund("floskel.treffer", n, f"„{m.group(0)}“ – {hint}", treffer=m.group(0))


REGELN = [regel_platzhalter, regel_geheimnisse, regel_quellen, regel_belege, regel_absaetze, regel_tabellen, regel_kopf,
          regel_teile, regel_kapitel, regel_gliederung, regel_abbildungen_tabellen, regel_floskeln]
KAMMERREGELN = (regel_teile, regel_kapitel)  # sie nennen, was die eigene Kammer verlangt


def beendet_textteil(titel: str) -> bool:
    """Directories, appendices and separate parts end the main text for good; check_pdf.py uses the same rule."""
    klein = titel.lower().strip(" :")
    return klein in UNNUMBERED_OK or any(muster.search(klein) for muster in TEILE.values())


def textteil(prose: list[tuple[int, str]]) -> list[tuple[int, str]]:
    """Lines of the numbered level-1 chapters, or [] without such a chapter.

    Same span as in check_pdf.py: from the first numbered chapter to the first unnumbered heading after the last one.
    Directories, appendices and separate parts end it for good, even if their own chapters are numbered on level 1.
    """
    start = ende = None
    for i, (_, zeile) in enumerate(prose):
        if not (m := re.match(r"^#\s+(.*)$", zeile)):
            continue
        titel = m.group(1).strip()
        if re.match(r"\d+(?:\.\d+)*\.?\s", titel):
            start, ende = i if start is None else start, None
        elif start is not None:
            ende = i if ende is None else ende
            if beendet_textteil(titel):
                break
    return [] if start is None else prose[start:ende]


def zaehle_woerter(prose: list[tuple[int, str]]) -> int:
    return len(re.findall(r"\b\w+\b", re.sub(r"[#|*_`>\-]", " ", "\n".join(l for _, l in prose))))


def regel_umfang(pages: float, bezug: str, min_pages: float | None, max_pages: float | None):
    """Umfang gegen die Grenzen; die Grenzen gehören nicht zum Dokument, daher nicht in REGELN."""
    if max_pages and pages > max_pages:
        yield _befund("umfang.ueber", None, f"{bezug}: geschätzt {pages} Seiten > Limit {max_pages} (Schätzung, im exportierten PDF prüfen)")
    if min_pages and pages < min_pages:
        yield _befund("umfang.unter", None,
                      f"{bezug}: geschätzt {pages} Seiten, unter dem Mindestumfang {min_pages} (Schätzung, im exportierten PDF prüfen)")


PDF_OHNE_UEBERSCHRIFTEN = (
    "Im PDF-Text sind keine Überschriften erkennbar. Nicht geprüft wurden deshalb die Gliederung und ob Fazit, "
    "Quellenverzeichnis, Kunden- und Administratordokumentation enthalten sind. Dafür die Markdown- oder Word-Fassung prüfen.")


def pdf_ohne_ueberschriften(dok: Dokument) -> bool:
    """True if the checks that need headings had nothing to look at; silence would read as "all parts present"."""
    return dok.fmt == "PDF" and not any(HEADING_RE.match(z.text) for z in dok.zeilen if not z.code)


def pruefe(dok: Dokument, min_pages: float | None = None, max_pages: float | None = None,
           kammer: dict | None = None) -> tuple[list[Befund], dict]:
    """Alle Befunde und die Kennzahlen (Wörter, geschätzte Seiten, Perspektive) eines Dokuments."""
    prose = [(z.nr, z.text) for z in dok.zeilen if not z.code and not z.kopf]
    vorgaben = (kammer or {}).get("doku_vorgaben")
    befunde = [b for regel in REGELN for b in (regel(dok, prose, vorgaben) if regel in KAMMERREGELN else regel(dok, prose))]
    body_text = "\n".join(l for _, l in prose)
    words = zaehle_woerter(prose)
    pages = round(words / WORDS_PER_PAGE, 1)
    umfang = {"woerter": words, "seiten_geschaetzt": pages}
    # The chambers limit the main text, not appendices, directories and separate parts (references/kammer-<key>.md).
    if haupt := textteil(prose):
        umfang["seiten_textteil"] = round(zaehle_woerter(haupt) / WORDS_PER_PAGE, 1)
        befunde += regel_umfang(umfang["seiten_textteil"], "Textteil (nummerierte Hauptkapitel)", min_pages, max_pages)
    else:
        befunde += regel_umfang(pages, "Textteil nicht abgrenzbar, ganze Datei", min_pages, max_pages)
    befunde = [belegt(b, vorgaben) for b in befunde]
    ich = len(re.findall(r"\b(ich|mir|mich|meine?[nmrs]?)\b", body_text, re.I))
    neutral = len(re.findall(r"\b(der prüfling|der auszubildende|die auszubildende|der umschüler|die umschülerin|der autor)\b", body_text, re.I))
    return befunde, {**umfang, "perspektive": {"ich_form": ich, "neutral": neutral}}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--max-pages", help="Seitenlimit des Textteils (nur wenn verifiziert/vorgegeben)")
    ap.add_argument("--min-pages", help="Mindestumfang des Textteils (nur wenn verifiziert/vorgegeben)")
    ap.add_argument("--kammer", help="Schlüssel der Kammer aus profiles/profile.json; ohne Angabe nennt das Skript keine Kammervorgabe")
    ap.add_argument("--json", action="store_true", help="Ausgabe als JSON")
    ap.add_argument("--strict", action="store_true", help="Exit 1 bei offenen Platzhaltern oder Geheimnissen")
    args = ap.parse_args()

    path = Path(args.file)
    try:
        min_pages = zahl_option(args.min_pages, "--min-pages")
        max_pages = zahl_option(args.max_pages, "--max-pages")
        kammer = lade_kammer(args.kammer)
        dok = lade(path)
    except LoadError as e:
        return nichts_geprueft(str(e), args.json)
    if pdf_ohne_ueberschriften(dok):
        dok.warnungen.append(PDF_OHNE_UEBERSCHRIFTEN)
    befunde, kz = pruefe(dok, min_pages, max_pages, kammer)
    if kammer:
        kz |= {"kammer": kammer["key"], "kammer_name": kammer["name"]}
    p = kz["perspektive"]
    kopf = [f"# check_doc: {path.name}\n", *(f"WARNUNG: {w}" for w in dok.warnungen),
            *([f"Kammer: {kammer['name']}"] if kammer else []),
            f"Umfang: {kz['woerter']} Wörter, ca. {kz['seiten_geschaetzt']} Seiten Fließtext "
            f"(Schätzung, {WORDS_PER_PAGE} Wörter/Seite)"
            + (f", davon Textteil ca. {kz['seiten_textteil']}" if "seiten_textteil" in kz else ""),
            f"Perspektive: Ich-Form {p['ich_form']}× / neutrale Form {p['neutral']}×"
            + (" – uneinheitlich?" if p["ich_form"] and p["neutral"] else "")]
    return melde(befunde, datei=str(path), als_json=args.json, strict=args.strict, gruende=GRUENDE, schluss=SCHLUSS,
                 quelle=dok.quelle, kennzahlen=kz, kopf=kopf, gruppen=GRUPPEN)


if __name__ == "__main__":
    sys.exit(main())
