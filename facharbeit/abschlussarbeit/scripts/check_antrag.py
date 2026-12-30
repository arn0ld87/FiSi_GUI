#!/usr/bin/env python3
"""Mechanische Prüfung eines IHK-Projektantrags (Markdown, Text, DOCX, ODT, PDF mit Textebene).

Prüft: Stundensummen (Teilaufgaben -> Phase -> Gesamt), Überschreitung des Rahmens,
mehrere Gesamtsummen ("ODER"), Gesamtstunden im Fließtext, Pufferzeile, leere Felder, unmögliche Daten, Stichwort-Abdeckung der Punkte,
die in einen Antrag gehören (references/antragspruefung.md),
Präsentationsmittel, doppelte Wörter, Zweifel im Antragstext.

Profil: --kammer ist Pflicht (Schlüssel aus profiles/profile.json, "allgemein" für eine Kammer
ohne Profil). Ohne Angabe wird nichts geprüft: Das Skript rät keine Kammer und hat keinen Standard.
--beruf (fisi, fiae, fidp, fidv) ist ohne Angabe FISI, Rahmen "höchstens 40 Stunden"
inklusive Dokumentation (FIAusbV § 20). Der Stundenrahmen kommt aus der Verordnung und
hängt nur vom Beruf ab (FIAE: 80 h); --max-stunden überschreibt ihn. Weniger ist nur dort ein
Fehler, wo die Kammer eine Untergrenze vorgibt.
Die Stufen P-A und P-H gibt es nur, wenn die Kammer einen eigenen Katalog hat (antragskatalog im
Profil). Ohne Katalog sind Stichwort- und Textregeln Empfehlungen (Stufe E), verletzte Vorgaben
Stufe V, und die Regeln zu Geräten und Netz in der Prüfung entfallen: Sie stammen aus dem Katalog
einer Kammer. Hat die Kammer einen Katalog, aber nicht für diesen Beruf, gilt er als Empfehlung.

Eingabeformate: .md/.txt direkt; .docx/.odt/.rtf/.html über Pandoc; .pdf über pdftotext
(nur mit Textebene). Bei konvertierten Formaten steht eine Warnung in der Ausgabe:
Tabellen und Layout können verloren gehen.

Erkannte Stundenformate: "(2 h)", "– 12 Stunden", "5 Std.", "7,5 h" und Markdown-Tabellen
mit Stundenspalte (Teilaufgaben dort als Unterzeilen oder als "(2 h)" in der Tätigkeitszelle). Teilaufgaben sind Aufzählungszeilen, Phasen alle anderen Zeilen mit
Stunden, Gesamtzeilen beginnen mit "Gesamt", "Summe" oder "Zeitplanung:".

EXIT-CODE-VERTRAG (scripts/_bericht.py; die Stichwortprüfung ist eine Heuristik):
  0  Kein Rechen- und kein Rahmenbefund mit Gewicht „immer“. Das heißt NICHT "Antrag bestanden"
     oder "genehmigungsfähig": Inhalts-, Präsentations- und Textbefunde stehen trotzdem im
     Bericht und ändern den Exit-Code nur mit --strict.
  1  Mindestens ein Rechen- oder Rahmenbefund (Gewicht „immer“). Bei PDF-Eingabe
     sind Summenvergleiche nur Hinweise der Stufe E (Tabellen kommen als Fließtext an); die
     Rahmenprüfung gilt. Mit --strict zusätzlich bei jedem Befund der Stufen P-A, P-H oder V
     (Gewicht „strict“). Andere Befunde der Stufe E lösen nie Exit 1 aus.
  2  Keine Kammer angegeben, Eingabe- oder Umgebungsfehler, oder im extrahierten Text (PDF/DOCX) keine Gesamtzeile
     erkennbar. Es wurde nichts geprüft.

Aufruf:
  python3 check_antrag.py antrag.md --kammer <key> [--beruf fisi] [--max-stunden N] [--strict] [--json]
"""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass, replace
from datetime import date
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _bericht import Befund, melde, nichts_geprueft  # noqa: E402
from _markdown import PLACEHOLDER_RE, Dokument, LoadError, Platzhalter, aus_text, lade, summenart, zahl, zahl_option  # noqa: E402

PROFILDATEI = Path(__file__).resolve().parent.parent / "profiles" / "profile.json"
KAT_CALC = {"rechnen", "rahmen"}  # Feststellungen dieser Kategorien zählen auch ohne --strict
# Hinweise an abgewerteten Befunden: Kennung im Feld "hinweise", Wortlaut in der Textausgabe und in "hinweistexte".
HINWEISTEXT = {
    "nicht_uebertragbar": "(Prüferpraxis dieser Kammer, für diesen Beruf nicht belegt, daher Empfehlung.)",
    "pdf_unsicher": "Aus PDF-Text abgeleitet (Tabellen kommen als Fließtext an): am Original prüfen.",
}
# Im PDF-Text nicht belastbar: die Aussage hängt an Zeilen, die pdftotext zerlegt.
NUR_MIT_TABELLENSTRUKTUR = {"rechnen.puffer_fehlt"}


@dataclass(frozen=True)
class Profil:
    """Beruf und Kammer, gegen die geprüft wird (profiles/profile.json)."""
    beruf: str
    kammer: str
    kurz: str
    kammer_name: str
    max_stunden: float  # aus der Verordnung, hängt nur vom Beruf ab
    paragraf: str
    prueferpraxis_belegt: bool  # False: Befunde aus Prüferpraxis sind nur Empfehlungen
    katalog: bool = False  # eigener Beanstandungskatalog der Kammer; ohne ihn keine Stufen P-A/P-H
    kammer_hinweis: str = ""
    pruefungsordnung: str = ""  # Kurzangabe aus dem Kammerprofil, leer ohne Kammerprofil
    min_anteil: float = 0.0  # kleinster Anteil am Rahmen, den die Kammer zulässt; 0 = keine Vorgabe
    min_fundstelle: str = ""
    mittel_fundstelle: str = ""  # wo die Kammer Präsentationsmittel im Antrag verlangt; leer = keine Vorgabe belegt

    @property
    def text(self) -> str:
        return (f"{self.kurz}, {self.kammer_name} (FIAusbV 2020, Rahmen höchstens {fmt(self.max_stunden)} h "
                "inkl. Dokumentation)")

    @property
    def min_stunden(self) -> float:
        return self.max_stunden * self.min_anteil

    @property
    def grundlage(self) -> str:
        """Worauf sich die Befunde stützen: Verordnung und Prüfungsordnung sind fest, Prüferpraxis nicht."""
        ordnung = self.pruefungsordnung or "Prüfungsordnung der Kammer nicht hinterlegt (NV)"
        if self.prueferpraxis_belegt:
            praxis = "Prüfer-Checkliste der Kammer (P, keine strikte Vorgabe)"
        elif self.katalog:
            praxis = "Prüfer-Checkliste der Kammer, für diesen Beruf nicht belegt, nur als Empfehlung (E)"
        else:
            praxis = "keine belegte Prüferpraxis, Hinweise zum Inhalt sind eigene Empfehlungen (E)"
        return f"FIAusbV {self.paragraf} (V); {ordnung}; {praxis}. Über die Genehmigung entscheidet der Prüfungsausschuss."


def lade_profil(beruf: str | None = None, kammer: str | None = None, max_stunden: float | None = None) -> Profil:
    """Profil aus profiles/profile.json. Unbekanntes oder Unlesbares ist ein Umgebungsfehler (Exit 2)."""
    try:
        daten = json.loads(PROFILDATEI.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise LoadError(f"Profildatei nicht lesbar ({PROFILDATEI}): {e}") from e
    try:
        return _profil(daten, beruf, kammer, max_stunden)
    except (KeyError, TypeError, AttributeError, ValueError) as e:
        raise LoadError(f"Profildatei beschädigt ({PROFILDATEI}): {type(e).__name__} {e}") from e


def _profil(daten: dict, beruf: str | None, kammer: str | None, max_stunden: float | None) -> Profil:
    beruf = (beruf or daten["standard"]["beruf"]).lower()
    kammer = (kammer or "").strip().lower()
    if not kammer:
        raise LoadError("Keine Kammer festgelegt. Mit --kammer die zuständige IHK angeben: "
                        f"{', '.join(sorted(k for k in daten['kammern'] if k != 'allgemein'))}. "
                        "Für eine Kammer ohne Profil --kammer allgemein verwenden.")
    if beruf not in daten["berufe"]:
        raise LoadError(f"Unbekannter Beruf „{beruf}“. Bekannt: {', '.join(sorted(daten['berufe']))}.")
    if kammer not in daten["kammern"]:
        raise LoadError(f"Unbekannte Kammer „{kammer}“. Bekannt: {', '.join(sorted(daten['kammern']))}. "
                        "Für eine Kammer ohne Profil --kammer allgemein verwenden.")
    b, k = daten["berufe"][beruf], daten["kammern"][kammer]
    max_h = float(b["max_stunden"]) if max_stunden is None else max_stunden
    if not 0 < max_h < 10000:  # auch NaN und inf fallen hier durch
        raise LoadError("--max-stunden muss eine positive, endliche Zahl sein.")
    mindest = k.get("mindeststunden") or {}
    if beruf not in mindest.get("berufe", []):
        mindest = {}
    mittel = k.get("praesentationsmittel") or {}
    if beruf not in mittel.get("berufe", []):
        mittel = {}
    return Profil(beruf, kammer, b["kurz"], k["name"], max_h, b["projekt_paragraf"],
                  beruf in k["prueferpraxis_berufe"], bool(k.get("antragskatalog")), k.get("hinweis", ""),
                  k.get("pruefungsordnung", ""),
                  float(mindest.get("anteil", 0)), mindest.get("fundstelle", ""), mittel.get("fundstelle", ""))


def abgewertet(f: Befund, hinweis: str) -> Befund:
    """Befund als Empfehlung: Stufe E, ursprüngliche Stufe und Grund bleiben sichtbar."""
    return replace(f, stufe="E", stufe_katalog=f.stufe_katalog or f.stufe, hinweise=[*f.hinweise, hinweis])


def gewichtet(befunde: list[Befund]) -> list[Befund]:
    """Gewicht für den Exit-Code: Rechnen und Rahmen zählen immer, andere Feststellungen mit --strict."""
    def gewicht(f: Befund) -> str:
        if f.kategorie in KAT_CALC and f.stufe in ("P-A", "P-H", "V"):
            return "immer"
        return "strict" if f.stufe in ("P-A", "P-H", "V") else "hinweis"
    return [replace(f, gewicht=gewicht(f)) for f in befunde]


def praxis_abwerten(befunde: list[Befund]) -> list[Befund]:
    """Prüferpraxis der eigenen Kammer, die nur für einen anderen Beruf belegt ist, ist keine Feststellung.

    Arithmetik und Verordnung gelten überall; nur was aus der Prüferpraxis stammt, wird zur Empfehlung.
    """
    return [abgewertet(f, "nicht_uebertragbar") if f.herkunft == "prueferpraxis" and f.stufe in ("P-A", "P-H") else f
            for f in befunde]


def ohne_katalog(befunde: list[Befund]) -> list[Befund]:
    """Kammer ohne eigenen Katalog: keine Prüferstufen, nichts aus dem Katalog einer anderen Kammer.

    Läuft nach gewichtet(): Rechen- und Rahmenbefunde behalten ihr Gewicht, nur die Stufe ändert sich.
    """
    ergebnis = []
    for f in befunde:
        if f.herkunft == "prueferpraxis":
            if f.kategorie == "praesentation":  # was in der Prüfung erlaubt ist, regelt jede Kammer selbst
                continue
            f = replace(f, stufe="E", herkunft="heuristik", gewicht="hinweis")
        elif f.stufe in ("P-A", "P-H"):
            f = replace(f, stufe="V" if f.herkunft == "verordnung" else "E")
        ergebnis.append(replace(f, stufe_katalog=None))
    return ergebnis


def pdf_abwerten(befunde: list[Befund]) -> list[Befund]:
    """Rechenbefunde aus PDF-Text sind Hinweise, keine Feststellungen.

    pdftotext liefert Tabellenzeilen als Bruchstücke; Phasen- und Teilsummen daraus können
    doppelt zählen (z. B. 78 h statt 40 h). Die Gesamtzeile und die Rahmenprüfung bleiben
    gültig, Summenvergleiche werden auf Stufe E gesetzt und lösen keinen Exit 1 aus.
    """
    return [abgewertet(f, "pdf_unsicher") if f.kategorie == "rechnen" else f
            for f in befunde if f.regel not in NUR_MIT_TABELLENSTRUKTUR]


HOURS_RE = re.compile(r"(?<!\d)(\d+(?:[.,]\d+)?)\s*(?:h\b|std\b\.?|stunden?\b)", re.IGNORECASE)
BULLET_RE = re.compile(r"^\s*(?:[-*•–]\s+|\d+\)\s+)")
# Gesamtzeile: „Gesamt: 40 Stunden“, „Summe“, „Total“, „Insgesamt“, „∑ 40 h“, „Gesamtaufwand …“.
# „Gesamttest und Abnahme – 4 Stunden“ ist eine Phase, deshalb nur bekannte Zusammensetzungen.
_TOTAL_WORT = r"(?:gesamt(?:summe|aufwand|stunden|zeit|dauer)?|summe|total|insgesamt)"
TOTAL_RE = re.compile(r"^\W*(?:[∑Σ]|" + _TOTAL_WORT + r"\b|zeitplanung\s*:)", re.IGNORECASE)
# Gesamtzeile ohne Einheit („Gesamt: 45“): nur wenn die Zeile aus Beschriftung und Zahl besteht.
TOTAL_OHNE_EINHEIT_RE = re.compile(r"^\W*(?:[∑Σ]|" + _TOTAL_WORT + r")\W*(\d+(?:[.,]\d+)?)\W*$", re.IGNORECASE)
# Gesamtstunden mitten im Fließtext („Der Gesamtaufwand beträgt 55 Stunden“). Bewusst eng: „insgesamt“ nur mit
# Projektbezug, und keine Obergrenzen, Raten, Ist-Zustände oder Einsparungen.
TEXT_GESAMT_RE = re.compile(r"\b(?:gesamt(?:aufwand|stunden|zeit|dauer|summe)|(?P<insgesamt>insgesamt))\b[^\d|]{0,60}?"
                            r"(?<![\d.,])(?P<std>\d+(?:[.,]\d+)?)\s*(?:h\b|std\b|stunden?\b)", re.IGNORECASE)
TEXT_VERB_RE = re.compile(r"\b(?:ist|sind|wird|werden|beträgt|betragen|umfasst|umfassen|liegt|dauert|benötigt|ergibt|"
                          r"ergeben|beläuft|belaufen|plane|geplant|veranschlagt|vorgesehen)\b", re.IGNORECASE)
TEXT_PROJEKT_RE = re.compile(r"\b(?:(?:abschluss)?projekt(?:e?s)?|vorhaben|zeitplan(?:ung)?)\b", re.IGNORECASE)
TEXT_KEIN_PLAN_RE = re.compile(r"\b(?:höchstens|maximal|max|darf|dürfen|bis zu|unter|rahmen|stundenrahmen|obergrenze|"
                               r"überschr\w+|pro|je|jede\w*|jährlich|monatlich|wöchentlich|täglich|"
                               r"im (?:jahr|monat)|bisher\w*|derzeit\w*|aktuell\w*|heute|"
                               r"\w*(?:spart|sparen|sparung(?:en)?)|ausf[aä]ll\w*)\b", re.IGNORECASE)
# „Gesamtdauer der Datensicherung“: Ein Bezug direkt hinter dem Gesamtwort, der nicht das Projekt meint.
TEXT_BEZUG_RE = re.compile(r"\b(?:der|des|dieser|dieses|einer|eines|für|ohne)\s+[^\W\d_]", re.IGNORECASE)
TEXT_PROJEKTBEZUG_RE = re.compile(r"\b(?:(?:abschluss)?projekt(?!dok)\w*|abschlussarbeit|vorhabens?|zeitplan(?:ung)?|phasen|aller)\b",
                                  re.IGNORECASE)
# Stunden, die im selben Satzteil dem Puffer zugeordnet sind: „2 Stunden Puffer“, „eine Reserve von 4 Stunden“.
PUFFER_STUNDEN_RES = (
    re.compile(r"(?<![\d.,])(\d+(?:[.,]\d+)?)\s*(?:h|std\.?|stunden?)\s+(?:[^\W\d]+\s+){0,2}(?:puffer|reserve)", re.IGNORECASE),
    re.compile(r"(?:puffer|reserve)[^\d.!?|]{0,60}?(\d+(?:[.,]\d+)?)\s*(?:h|std|stunden?)\b", re.IGNORECASE))
KEIN_PHASENNAME = {"stunden", "projekt", "projekts", "projektes", "phase", "gesamtaufwand", "insgesamt"}
AUSLASSUNG_RE = re.compile(r"[*_`\s]*(?:…|\.{3})[*_`\s]*")  # Zelle, die nur aus „…“ besteht
DATUM_RE = re.compile(r"(?<![\w.])(\d{1,2})\.(\d{1,2})\.((?:19|20)\d{2})(?!\w|\.\d)")
# Zeitraum: nur beschriftete Paare („Beginn: … Ende: …“, „Zeitraum: … – …“) und „… bis …“ mit zwei vollen Daten.
_TAG = r"(?<![\w.])(?:\d{1,2}\.\d{1,2}\.(?:19|20)\d{2}|(?:19|20)\d{2}-\d{2}-\d{2})(?!\w|\.\d)"
ZEITRAUM_RES = tuple(re.compile(muster, re.IGNORECASE) for muster in (
    rf"\b(?:projekt)?(?:beginn|start)\b[\s:|*_]{{0,20}}(?:am\s+)?(?P<von>{_TAG})[^\d]{{0,80}}?"
    rf"\b(?:projekt)?ende\b[\s:|*_]{{0,20}}(?:am\s+)?(?P<bis>{_TAG})",
    rf"(?P<von>{_TAG})\s+bis\s+(?:zum\s+)?(?P<bis>{_TAG})",
    rf"zeitraum\b[^\d\n]{{0,40}}(?P<von>{_TAG})\s*[-−–]\s*(?P<bis>{_TAG})"))
VERSION_DAVOR_RE = re.compile(r"(?:version|release|build|v)\W*$", re.IGNORECASE)
TEILSUMME_RE = re.compile(r"^\W*(?:zwischensumme|teilsumme)\b", re.IGNORECASE)
STUNDENSPALTE_RE = re.compile(r"stunden|std|aufwand|dauer|zeit(?!raum|punkt|plan)|^h$|\(h\)", re.IGNORECASE)
GELD_RE = re.compile(r"€|\b(?:eur|euro)\b", re.IGNORECASE)
KOSTENWORT_RE = re.compile(r"kosten|(?:stunden|verrechnungs)satz", re.IGNORECASE)
KOSTENABSCHNITT_RE = re.compile(r"wirtschaftlichkeit|kosten|amortisation", re.IGNORECASE)
KEINE_STUNDENSPALTE_RE = re.compile(r"satz|kosten|preis|€|\beur\b", re.IGNORECASE)
# Teilaufgabe mit Stunden in Klammern innerhalb einer Tabellenzelle: „Ist-Prozess aufnehmen (2 h)“.
# Nur Klammerangaben, damit „Wiederherstellung in unter 2 Stunden“ nicht als Teilaufgabe zählt.
ZELLEN_TEILAUFGABE_RE = re.compile(r"\((\d+(?:[.,]\d+)?\s*(?:h|std\.?|stunden?|min\.?|minuten?))\)", re.IGNORECASE)
# Stundenspalte einer Tabelle: erste Zahl der Zelle und was direkt danach steht.
STUNDENZAHL_RE = re.compile(r"\d+(?:[.,]\d+)?")
NEGATIV_RE = re.compile(r"[-−–]\s*\d")
BEREICH_ODER_UHRZEIT_RE = re.compile(r"\s*(?:[-−–]|bis)\s*\d|:\d")  # „8-10 h“, „8 bis 10“, „1:30“
MINUTEN_RE = re.compile(r"\s*min(?:uten?)?\b", re.IGNORECASE)
STUNDEN_RE = re.compile(r"\s*(?:h|std|stunden?)\b\.?", re.IGNORECASE)
UND_MINUTEN_RE = re.compile(r"\s*(?:und\s*)?(\d+)\s*min(?:uten?)?\b", re.IGNORECASE)  # „1 h 30 min“
FREMDE_EINHEIT_RE = re.compile(r"\s*(?:(?:arbeits|werk|personen)?tag(?:en?)?|pt|wochen?|monat(?:en?)?|sek(?:unden?)?|s)\b",
                              re.IGNORECASE)
BRUCH_RE = re.compile(r"[¼½¾⅓⅔⅛]")
BRUCHREST_RE = re.compile(r"\s*(?:[¼½¾⅓⅔⅛]|/\s*\d|\d+\s*/\s*\d)")  # „1½“, „1/2“, „1 1/2“
MINUTENSPALTE_RE = re.compile(r"\bmin(?:uten?)?\b", re.IGNORECASE)
DOKU_RE = re.compile(r"dokumentation", re.IGNORECASE)
NUMMER_RE = re.compile(r"(\d+(?:\.\d+)*)[.)]?(?=\s|$)")  # „1 Analyse“, „1.1 Ist“, „1.1.“
LEERZEILE_RE = re.compile(r"\s*(?:([-*_])\s*){3,}")  # Trennlinie zählt nicht als Inhalt
PUFFER_RE = re.compile(r"puffer|reserve", re.IGNORECASE)
DOUBLE_WORD_RE = re.compile(r"\b([A-Za-zÄÖÜäöüß]{3,})\s+\1\b", re.IGNORECASE)
# Pfeile („Ausgangswert → Zielwert“) und Fragezeichen sind keine Zweifel und stehen auch in der Vorlage.
DOUBT_RE = re.compile(r"ich weiß nicht|weiß ich nicht|unsicher,? ob|\bODER\b")
NEG_RE = re.compile(r"\b(kein(e[nmrs]?)?|ohne|nicht|weder)\b", re.IGNORECASE)
MOBIL_RE = re.compile(r"smartphone|handy|tablet|ipad|iphone", re.IGNORECASE)
NETZ_RE = re.compile(r"\b(wlan|wifi|internet|online|cloud)", re.IGNORECASE)

# (Schlüssel, Beschriftung, Muster, Stufe). V ist eine Vorgabe der Kammer, P-H stammt aus dem Katalog der IHK zu Leipzig
# (antragspruefung-leipzig.md). Ohne eigenen Katalog der Kammer wird P-H zur Empfehlung, siehe ohne_katalog().
TOPICS = [
    ("abgrenzung", "Abgrenzung / nicht Bestandteil", r"abgrenz|nicht bestandteil|nicht teil|außerhalb des projekts", "P-H"),
    ("schnittstellen", "Projektschnittstellen", r"schnittstelle", "P-H"),
    ("alternativen", "Alternativen / Variantenvergleich", r"alternativ|variante|gegenüberstell|nutzwert|vergleich", "P-H"),
    ("wirtschaftlichkeit", "Wirtschaftlichkeitsbetrachtung", r"wirtschaftlich|amortisation|kosten-nutzen|kostenvergleich", "P-H"),
    ("testdoku", "Testdokumentation / Testprotokoll", r"testprotokoll|testdokumentation|testfälle|testplan", "P-H"),
    ("kundendoku", "Admin-/Benutzer-/Kundendokumentation", r"runbook|anwenderanleitung|benutzerdokumentation|administratordokumentation|admindoku|betriebshandbuch|kundendokumentation|endbenutzer", "P-H"),
    ("intern_extern", "Intern/extern bzw. Auftraggeber", r"\bintern(e[rsnm]?)?\b|\bextern(e[rsnm]?)?\b|auftraggeber|\bkunde", "P-H"),
    ("mengengeruest", "Mengengerüst (Zahl der Nutzer/Geräte/Server …)",
     r"\b\d+\s*(nutzer|benutzer|anwender|clients?|server|vms?|hosts?|standorte?|mitarbeiter|beschäftigte|geräte|endgeräte|endpunkte"
     r"|knoten|arbeitsplätze|arbeitsplatzrechner|pcs?|notebooks?|switch(e[sn]?)?|access[- ]?points?|ports?|drucker|telefone"
     r"|postfächer|lizenzen|accounts?)", "P-H"),
    # § 20 FIAusbV verlangt die Angabe nicht. Sie zählt nur, wo die Kammer sie im Antrag vorschreibt (Profil).
    ("praesentationsmittel", "Präsentationsmittel angegeben", r"präsentationsmittel", "V"),
]


# Activity texts the guided form and the template prefill in the schedule table (templates/ihk-projektantrag.md,
# section 5). They are not the candidate's words: entering hours next to them is no evidence for a keyword (#81).
VORBELEGT = frozenset(x.lower() for x in (
    "Ist-Aufnahme, Anforderungen, Abnahmekriterien",
    "Alternativen, Nutzwertanalyse, Wirtschaftlichkeit, Entscheidung",
    "Architektur, Mengengerüst, Testplan",
    "Testfälle, Testprotokoll, Fehlerbehebung",
    "Einweisung, Kunden-/Administratordokumentation, Abnahme",
    "Textteil, Anlagen, Soll-Ist-Vergleich",
    "benannte Reserve innerhalb des Rahmens",
))
AUSGANG_RE = re.compile(r"ausgangs(?:situation|lage)|\bist-(?:zustand|analyse|situation|stand)|problemstellung", re.IGNORECASE)
ZIEL_RE = re.compile(r"\bprojektziele?\b|\bzielsetzung|\bsoll-(?:zustand|konzept)|\bziele?\b", re.IGNORECASE)
ZIELE_RE = r"quantitative ziele"
WIRTSCHAFT_RE = r"wirtschaftlichkeit"
ZAHL_RE = re.compile(r"\d")
# An announced analysis satisfies the Leipzig catalogue (antragspruefung-leipzig.md: "Wirtschaftlichkeit nicht angekündigt").
VERGLEICH_RE = re.compile(r"vergleich|gegenüber|günstiger|teurer|\bstatt\b|kosten-nutzen|amortisation|wirtschaftlichkeitsbetrachtung",
                          re.IGNORECASE)

def ohne_vorbelegung(text: str) -> str:
    """Only submitted text is evidence: no headings, no placeholders, no open rows, no prefilled activity cells."""
    lines = []
    # Collapse multiline prompts before deciding whether a table row is complete.
    for line in PLACEHOLDER_RE.sub("[[OFFEN]]", text).splitlines():
        line = line.strip()
        if re.match(r"^#{1,6}\s", line):
            continue
        if "[[OFFEN]]" in line and (line.startswith("|") or line.count("|") >= 2):
            continue
        # The template also mentions alternatives and scope outside its placeholders.
        if line.startswith("Die Summe darf den Stundenrahmen aus `references/ihk-anforderungen.md`"):
            continue
        if line == "Nicht Bestandteil ist: [[OFFEN]]":
            continue
        if line.startswith("|"):
            cells = re.split(r"(?<!\\)\|", line)
            line = "|".join("" if " ".join(c.split()).lower() in VORBELEGT else c for c in cells)
        lines.append(line.replace("[[OFFEN]]", " "))
    return "\n".join(lines)


def feld_text(text: str, titel: str) -> str:
    """Inhalt des Felds, dessen Überschrift `titel` enthält, bis zur nächsten Überschrift; Platzhalter entfernt."""
    m = re.search(r"^#{1,6}[^\n]*" + titel + r"[^\n]*\n(.*?)(?=^#{1,6}\s|\Z)", text, re.I | re.S | re.M)
    return PLACEHOLDER_RE.sub("", m.group(1)).strip() if m else ""


def fmt(x: float) -> str:
    # Überlange Ziffernfolgen ergeben inf; int(inf) würde abstürzen.
    return str(int(x)) if math.isfinite(x) and x == int(x) else f"{x:g}"


COMMENT_START_RE = re.compile(r"^\W*(?:→|>|hinweis\b|anmerkung\b|anm\.|notiz\b)", re.IGNORECASE)


def _wortzeichen(c: str) -> bool:
    return c.isalnum() or c == "_"   # wie \w


def _ist_klammerzusatz(rest: str) -> bool:
    """Gleich `re.fullmatch(r"\\W*[(\\[].*[)\\]]\\W*", rest)` für eine Zeile, aber linear: Das Muster
    probierte bei vielen „(“ jede Aufteilung des führenden \\W* (quadratisch). Öffnende Klammer im
    führenden Nichtwort-Lauf, schließende im abschließenden, die schließende dahinter."""
    n = len(rest)
    if "\n" in rest:
        return bool(re.fullmatch(r"\W*[(\[].*[)\]]\W*", rest))   # „.“ stoppt am Zeilenende; nie bei Zeilen
    p = 0
    while p < n and not _wortzeichen(rest[p]):
        p += 1
    q = n
    while q > 0 and not _wortzeichen(rest[q - 1]):
        q -= 1
    auf = next((i for i in range(p) if rest[i] in "(["), None)
    zu = next((j for j in range(n - 1, max(q, 0) - 1, -1) if rest[j] in ")]"), None)
    if p == n:
        q = 0                                  # nur Nichtwortzeichen: ein Lauf für beide
        zu = next((j for j in range(n - 1, -1, -1) if rest[j] in ")]"), None)
    return auf is not None and zu is not None and zu > auf


def is_prose(text: str, m: re.Match) -> bool:
    """True, wenn eine Zeile mit Stundenangabe Fließtext ist und keine Phase.

    Sonst würden Zweifels- und Kommentarsätze („Ich weiß nicht, ob man … 35 Stunden
    schreibt“) als eigene Phase mitgezählt und die Summen verfälscht (Doppelzählung).
    Fließtext ist: Zeile beginnt mit Pfeil/Hinweis-Marker, beginnt klein (Fortsetzung
    eines umbrochenen Satzes) oder der Text läuft nach der Stundenangabe mit mindestens
    zwei weiteren Wörtern weiter. Phasenzeilen enden dagegen auf die Stundenangabe
    („– 12 Stunden“, „(5 h)“) oder haben höchstens ein Wort dahinter.
    """
    if COMMENT_START_RE.match(text):
        return True
    first = re.search(r"[^\W\d_]", text)
    if first and first.group(0).islower():
        return True
    rest = text[m.end():]
    if _ist_klammerzusatz(rest):
        return False  # „Analyse – 8 Stunden (Ist-Analyse, Soll-Konzept)“ ist eine Phase mit Zusatz
    return len(re.findall(r"[^\W\d_]+", rest)) >= 2


def gesamt_im_text(lines: list[str]) -> list[dict]:
    """Sätze im Fließtext, die den Gesamtaufwand des Projekts nennen, auch über einen Zeilenumbruch hinweg."""
    absaetze, block = [], []
    for no, line in enumerate([*lines, ""], 1):
        if line.strip() and not line.lstrip().startswith(("|", "#")) and not TOTAL_RE.match(line.strip()):
            if BULLET_RE.match(line) and block:
                absaetze.append(block)
                block = []
            block.append((no, line))
        elif block:
            absaetze.append(block)
            block = []
    out = []
    for block in absaetze:
        text, start = "\n".join(line for _, line in block), 0
        # „36 Stunden. Zusätzlich 4 Stunden Reserve“: Der Puffer steht oft im selben Absatz daneben.
        # Höchstens 20 verschiedene Werte, sonst wächst der Vergleich in langen Absätzen quadratisch.
        puffer: dict[float, set[int]] = {}  # Stunden -> bis zu zwei Fundstellen
        for m in (m for muster in PUFFER_STUNDEN_RES for m in muster.finditer(text)):
            stellen = puffer.setdefault(zahl(m.group(1)), set())
            if len(stellen) < 2:
                stellen.add(m.start(1))
            if len(puffer) == 20:
                break
        for ende in [*(m.end() for m in re.finditer(r"[.!?](?=\s)", text)), len(text)]:
            satz = text[start:ende]
            m = TEXT_GESAMT_RE.search(satz)
            if (m and TEXT_VERB_RE.search(satz) and not TEXT_KEIN_PLAN_RE.search(satz)
                    and (not m.group("insgesamt") or TEXT_PROJEKT_RE.search(satz))):
                stelle = start + m.start("std")
                zeile = block[0][0] + text.count("\n", 0, stelle)
                bezug = satz[m.start():m.start("std")]
                fremd = bool(TEXT_BEZUG_RE.search(bezug)) and not TEXT_PROJEKTBEZUG_RE.search(bezug)
                zuschlag = [x for x, stellen in puffer.items() if stellen - {stelle}]
                out.append({"line": zeile, "hours": zahl(m.group("std")), "text": " ".join(satz.split()),
                            "puffer": zuschlag, "fremd": fremd, "ohne": bool(re.search(r"\bohne\b", bezug, re.IGNORECASE))})
            start = ende
    return out


def stunden_in_zeile(line: str, m: re.Match) -> float | None:
    """An hour value from a phase/total line, without silently taking the end of a range.
    A spaced dash separating the title from the hours is not a minus sign.
    """
    before = line[max(0, m.start(1) - 120):m.start(1)]
    after = line[m.end():]
    if (re.search(r"[-−–]$|−\s*$|[:(\[]\s*[-−–]\s*$", before)
            or re.search(r"\d\s*(?:[-−–—:/.,]|bis)\s*$", before, re.I)
            or re.match(r"\s*(?:[-−–—]|bis)\s*\d", after, re.I)):
        return None
    h = zahl(m.group(1))
    if h is None:
        return None
    minuten = UND_MINUTEN_RE.match(after)
    return h + (int(minuten.group(1)) / 60 if minuten else 0)


def parse_hours(lines: list[str]) -> dict:
    """Sammelt Phasen, Teilaufgaben und Gesamtzeilen aus Listen-/Fließtextformat.

    Aufzählungen: Steht die Aufzählung unter einer Phasenzeile („Analyse – 8 Stunden“), sind die
    Punkte ihre Teilaufgaben. Besteht der Zeitplan nur aus einer Aufzählung („- Analyse (8 h)“,
    „- Planung (10 h)“) oder stehen die Punkte unter Überschriften ohne Stunden, ist jeder Punkt
    eine eigene Phase. Tiefer eingerückte Unterpunkte erläutern ihre Teilaufgabe und zählen nicht mit.

    Kostenzeilen („- Personalkosten: 6 h × 65 €/h“) sind eine Rechnung und keine Phase: Zeilen mit einem
    Geldbetrag, die in einem Kostenabschnitt stehen oder selbst von Kosten sprechen.
    """
    phases: list[dict] = []
    totals: list[dict] = []
    unlesbar: list[dict] = []
    im_text = gesamt_im_text(lines)
    satzzeilen = {t["line"] for t in im_text}
    kostenabschnitt = 0  # Ebene der Überschrift, unter der gerechnet wird; 0 = kein Kostenabschnitt
    neu_beginnen = True  # nach einer Überschrift ohne Stunden gehört ein Punkt nicht zur vorigen Phase

    def phase(no, hours, text, bullet, indent):
        phases.append({"line": no, "hours": hours, "text": text, "children": [],
                       "bullet": bullet, "indent": indent, "child_indent": None})

    for no, line in enumerate(lines, 1):
        if line.lstrip().startswith("|"):
            continue  # Tabellen separat
        if ueberschrift := re.match(r"^(#{1,6})\s", line):
            ebene = len(ueberschrift.group(1))
            if not kostenabschnitt or ebene <= kostenabschnitt:
                # Der Dokumenttitel (Ebene 1) darf „Kosten“ enthalten; eine Überschrift mit Stunden ist eine Phase.
                ist_kosten = ebene > 1 and KOSTENABSCHNITT_RE.search(line) and not HOURS_RE.search(line)
                kostenabschnitt = ebene if ist_kosten else 0
        if re.match(r"^#\s", line):
            continue  # Dokumenttitel (Überschrift Ebene 1) ist keine Phase
        if no in satzzeilen:
            continue  # „Der Gesamtaufwand beträgt 40 Stunden.“ ist keine Phase
        text = line.strip()
        geld = GELD_RE.search(line)
        if geld and kostenabschnitt:
            continue  # Rechnung in der Wirtschaftlichkeit, auch deren Summenzeile
        if TEILSUMME_RE.match(text):
            continue  # Zwischensumme: weder Phase noch Gesamtzeile
        m = HOURS_RE.search(line)
        if TOTAL_RE.match(text):
            if m or (m := TOTAL_OHNE_EINHEIT_RE.match(text)):
                hours = stunden_in_zeile(text if m.re is TOTAL_OHNE_EINHEIT_RE else line, m)
                if hours is None:
                    unlesbar.append({"line": no, "text": text})
                else:
                    totals.append({"line": no, "hours": hours, "text": text})
            continue
        if geld and KOSTENWORT_RE.search(line):
            continue  # Kostenzeile außerhalb eines erkannten Abschnitts, z. B. aus PDF oder Word
        if not m:
            if re.match(r"^#{2,6}\s", line):
                neu_beginnen = True
            continue
        hours = stunden_in_zeile(line, m)
        if hours is None:
            # Never guess an ambiguous value in a line that looks like a phase.
            if BULLET_RE.match(line) or not is_prose(text, m):
                unlesbar.append({"line": no, "text": text})
            continue
        if BULLET_RE.match(line):
            indent = len(line.expandtabs(4)) - len(line.expandtabs(4).lstrip())
            ph = phases[-1] if phases and not neu_beginnen else None
            if ph is None or (ph["bullet"] and indent <= ph["indent"]):
                # Ein Punkt wird nur dann zur Phase, wenn er wie eine Phasenzeile aussieht.
                # „- Wiederherstellung in unter 2 Stunden, nachgewiesen …“ ist ein Ziel, kein Zeitplan.
                if not ((text.endswith(".") and len(text) > 60) or is_prose(text, m)):
                    phase(no, hours, text, True, indent)
                    neu_beginnen = False
            else:
                if ph["child_indent"] is None:
                    ph["child_indent"] = indent
                if indent <= ph["child_indent"]:
                    ph["children"].append({"line": no, "hours": hours, "text": text})
        elif (text.endswith(".") and len(text) > 60) or is_prose(text, m):
            continue  # Fließtext mit Stundenangabe, keine Phase
        else:
            phase(no, hours, text, False, -1)
            neu_beginnen = False
    return {"phases": phases, "totals": totals, "im_text": im_text, "unlesbar": unlesbar}


def empty_sections(lines: list[str]) -> list[tuple[int, str]]:
    """Überschriften ohne Inhalt bis zur nächsten Überschrift gleicher oder höherer Ebene.

    Ein Kapitel, das nur aus Unterkapiteln besteht, ist nicht leer.
    """
    heads = [(i, len(m.group(1))) for i, l in enumerate(lines) if (m := re.match(r"^(#{1,4})\s+\S", l))]
    # Linear statt je Überschrift über alle Zeilen: Ende über einen Stapel, Inhalt über Teilsummen.
    inhalt = [0]
    for l in lines:
        inhalt.append(inhalt[-1] + bool(l.strip() and not LEERZEILE_RE.fullmatch(l)))
    ende, stapel = {}, []
    for i, lvl in reversed(heads):
        while stapel and stapel[-1][1] > lvl:
            stapel.pop()
        ende[i] = stapel[-1][0] if stapel else len(lines)
        stapel.append((i, lvl))
    out = []
    for i, lvl in heads:
        if inhalt[ende[i]] - inhalt[i + 1] == 0:
            out.append((i + 1, lines[i].lstrip("# ").strip()))
    return out


def praesentation_abschnitt(text: str) -> str:
    """Text des Felds „Präsentationsmittel“ bis zur nächsten Überschrift (sonst bis zum Ende)."""
    m = re.search(r"^#{1,6}[^\n]*präsentationsmittel[^\n]*\n(.*?)(?=^#{1,6}\s|\Z)", text, re.I | re.S | re.M)
    if m:
        return m.group(1)
    m = re.search(r"präsentationsmittel(.*)", text, re.I | re.S)
    return m.group(1) if m else ""


BRECHER_RE = re.compile(r"^(mit|aber|sondern|jedoch|dafür|stattdessen|nur)$", re.IGNORECASE)
BINDER_RE = re.compile(r"^(und|oder|noch|sowie|bzw)$", re.IGNORECASE)
NACH_NEG_RE = re.compile(r"^(nicht|kein(e[nmrs]?)?|verboten|untersagt|ausgeschlossen)$", re.IGNORECASE)


def _woerter(s: str) -> list[str]:
    return re.findall(r"[^\W\d_]+", s)


def _ist_geraet(wort: str) -> bool:
    return bool(MOBIL_RE.search(wort) or NETZ_RE.search(wort))


def _verneint(satz: str, m: re.Match) -> bool:
    """Gilt die Verneinung im Satz für genau diesen Treffer?

    Vorangestellt („kein Smartphone“, „weder … noch Tablet“, „kein Smartphone, Handy oder
    Tablet“): Zwischen Verneinung und Treffer dürfen höchstens vier Wörter stehen, kein
    Wort wie „mit“/„aber“ („ohne Beamer und mit Smartphone“ ist nicht verneint), und über
    ein Komma hinweg nur weitere Geräte und Bindewörter („Kein Beamer nötig, Smartphone …“
    ist nicht verneint).
    Nachgestellt („Smartphone nutzen wir nicht“, „Smartphone: nicht erlaubt“): die
    Verneinung folgt nach höchstens zwei Wörtern, ohne Komma dazwischen.
    """
    davor = satz[:m.start()]
    negs = list(NEG_RE.finditer(davor))
    if negs:
        luecke = davor[negs[-1].end():]
        woerter = _woerter(luecke)
        frei = not any(BRECHER_RE.match(w) for w in woerter) and len(woerter) <= 4
        if frei and ("," not in luecke or all(_ist_geraet(w) or BINDER_RE.match(w) for w in woerter)):
            return True
    danach = satz[m.end():].split(",")[0]
    woerter = _woerter(danach)
    for i, w in enumerate(woerter[:4]):
        if NACH_NEG_RE.match(w):
            return i <= 3 and not any(_ist_geraet(x) for x in woerter[1:i])
    return False


def unverneint(abschnitt: str, muster: re.Pattern) -> bool:
    """True, wenn das Muster mindestens einmal ohne zugehörige Verneinung vorkommt."""
    for satz in re.split(r"[.;\n]", abschnitt):
        for m in muster.finditer(satz):
            if not _verneint(satz, m):
                return True
    return False


def stunden_aus_zelle(zelle: str, minutenspalte: bool = False) -> tuple[float | None, bool]:
    """(Stunden, lesbar) einer Zelle der Stundenspalte.

    Ohne Zahl (leer, Platzhalter) ist die Zelle lesbar und ohne Stunden. Negatives, Bereiche, Brüche,
    Uhrzeitform und andere Einheiten sind nicht lesbar: Dann wird gemeldet statt geraten.
    """
    t = re.sub(r"[*_`]", "", zelle).strip()
    m = STUNDENZAHL_RE.search(t)
    if not m:
        return None, not BRUCH_RE.search(t)
    rest = t[m.end():]
    if (NEGATIV_RE.match(t) or BEREICH_ODER_UHRZEIT_RE.match(rest) or FREMDE_EINHEIT_RE.match(rest)
            or BRUCHREST_RE.match(rest)):
        return None, False
    x = zahl(m.group())
    if x is None:
        return None, False
    if MINUTEN_RE.match(rest):
        return x / 60, True
    if (std := STUNDEN_RE.match(rest)):
        minuten = UND_MINUTEN_RE.match(rest, std.end())
        return x + (int(minuten.group(1)) / 60 if minuten else 0), True
    return (x / 60 if minutenspalte else x), True


def _auswerten(knoten: dict, subtotals: list[dict]) -> dict:
    """Stunden einer Zeitplanzeile samt Unterzeilen; Abweichungen landen in subtotals.

    „hours“ zählt für die Phase, „summe“ für die Tabelle (bei einer Zwischensumme die Unterzeilen),
    „teil“ ist die Summe der Teilaufgaben, „blaetter“ sind die nummerierten Zeilen ohne eigene Teilung.
    Eine Phase „Dokumentation“ bleibt ganz: „2.1 Korrektur“ allein verrät nicht, wozu sie gehört.
    """
    unter = [_auswerten(k, subtotals) for k in knoten["children"]]
    werte = [u["summe"] for u in unter if u["summe"] is not None]
    lesbar = knoten["lesbar"] and all(u["lesbar"] for u in unter)
    h, teil, art = knoten["hours"], None, "Unterzeilen"
    if werte and knoten["eigene_aufgabe"]:
        h = summe = sum(werte) + (h or 0)
    elif werte:
        summe = teil = sum(werte)
        h = teil if h is None else h
    else:
        summe = h
        if h is not None and knoten["zellen"]:
            teil, art = sum(knoten["zellen"]), "Teilaufgaben"
    if teil is not None and lesbar and abs(h - teil) > 1e-9:
        subtotals.append({"line": knoten["line"], "label": knoten["label"], "hours": h, "sum": teil, "art": art})
    blaetter = [b for u in unter for b in u["blaetter"]] if (
        knoten["nummeriert_geteilt"] and not DOKU_RE.search(knoten["label"])) else [
        {"text": knoten["label"], "hours": h}] if h is not None else []
    return {"hours": h, "summe": summe, "teil": teil, "lesbar": lesbar, "blaetter": blaetter}


def parse_tables(dok: Dokument) -> list[dict]:
    """Findet Tabellen mit Stundenspalte und Summenzeile.

    Liefert je Tabelle auch die Phasen (eine je Gruppe) mit Stunden und, falls vorhanden, der
    Summe der Teilaufgaben: aus Unterzeilen oder aus Klammerangaben in den Textzellen der
    Phasenzeile („| Analyse | Ist-Aufnahme (2 h), Anforderungen (1 h) | 3 h |“).
    „1.1 Ist“ ist eine Unterzeile von „1 Analyse“, wenn die Oberzeile in derselben Tabelle steht.
    """
    out = []
    for tab in dok.tabellen:
        col = next((k for k, c in enumerate(tab.kopf[1])
                    if STUNDENSPALTE_RE.search(c) and not KEINE_STUNDENSPALTE_RE.search(c)), None)
        if col is None or not tab.trennzeile:
            continue
        # Gruppen bilden: Zeile mit Beschriftung in Spalte 1, darunter Unterzeilen ohne Beschriftung.
        # Zwei übliche Schreibweisen:
        #   a) Phasenzeile nur mit Zahl („| **Analyse** | | **8** |“): die Zahl ist eine
        #      Zwischensumme der Unterzeilen und zählt nicht doppelt.
        #   b) Phasenzeile nennt schon die erste Aufgabe („| Analyse | Ist-Aufnahme | 5 |“):
        #      die Zahl gehört zu dieser Aufgabe und zählt mit.
        groups, total, unlesbar = [], None, []
        nummern: dict[str, dict] = {}
        letzte = None  # Zeile mit Beschriftung, zu der Unterzeilen ohne Beschriftung gehören
        minutenspalte = bool(MINUTENSPALTE_RE.search(tab.kopf[1][col]))
        for no, cells in tab.zeilen:
            if col >= len(cells):
                continue
            label = re.sub(r"[*_]", "", cells[0]).strip()
            arten = {summenart(c) for k, c in enumerate(cells) if k != col}
            if "teil" in arten and "gesamt" not in arten:
                continue  # Zwischensumme: keine Phase, zählt nicht mit
            hours, lesbar = stunden_aus_zelle(cells[col], minutenspalte)
            if not lesbar:
                unlesbar.append({"line": no, "text": re.sub(r"[*_`]", "", cells[col]).strip()})
            if "gesamt" in arten:
                if hours is not None:
                    total = {"line": no, "hours": hours}
                continue
            knoten = {"line": no, "label": label, "hours": hours, "lesbar": lesbar, "children": [],
                      "eigene_aufgabe": False, "zellen": [], "nummeriert_geteilt": False}
            if not label and letzte is not None:
                if hours is not None or not lesbar:
                    letzte["children"].append(knoten)
                continue
            knoten["eigene_aufgabe"] = any(c.strip(" *_") for k, c in enumerate(cells) if k not in (0, col))
            knoten["zellen"] = [stunden_aus_zelle(m.group(1))[0] for k, c in enumerate(cells) if k not in (0, col)
                                for m in ZELLEN_TEILAUFGABE_RE.finditer(c)]
            letzte = knoten
            nummer = NUMMER_RE.match(label)
            ober = nummern.get(nummer.group(1).rpartition(".")[0]) if nummer else None
            if nummer:
                nummern[nummer.group(1)] = knoten
            if ober is None:
                groups.append(knoten)
            else:
                # Die Nummerierung macht die Oberzeile zur Zwischensumme, auch mit Text in der Tätigkeitsspalte.
                ober["children"].append(knoten)
                ober["eigene_aufgabe"], ober["nummeriert_geteilt"] = False, True
        body, subtotals, phases = [], [], []
        for g in groups:
            w = _auswerten(g, subtotals)
            if w["hours"] is None:
                continue
            body.append(w["summe"])
            phases.append({"line": g["line"], "text": g["label"], "hours": w["hours"], "teil": w["teil"],
                           "blaetter": w["blaetter"]})
        if body or unlesbar:
            out.append({"start": tab.kopf[0], "sum": sum(body), "total": total, "subtotals": subtotals,
                        "phases": phases, "unlesbar": unlesbar})
    return out


@dataclass
class Antrag:
    """Gelesener Antrag: sichtbarer Text und der Zeitplan in beiden Schreibweisen (Liste, Tabelle)."""
    dok: Dokument  # ohne Kommentare und Codeblöcke, Zeilennummern wie im Original
    platzhalter: list
    phasen: list[dict]
    gesamtzeilen: list[dict]
    tabellen: list[dict]
    im_text: list[dict]  # Gesamtstunden, die ein Satz im Fließtext nennt
    unlesbar: list[dict]  # uneindeutige Stunden in Listen und Gesamtzeilen

    @property
    def tabellensummen(self) -> list[float]:
        """Summen des Zeitplans aus Tabellen: Summenzeile, errechnete Summe und diese ohne Puffer."""
        out = []
        for t in self.tabellen:
            if t["total"]:
                out.append(t["total"]["hours"])
            if t["phases"] and not t["unlesbar"]:
                puffer = sum(ph["hours"] for ph in t["phases"] if PUFFER_RE.search(ph["text"]))
                out += [t["sum"], t["sum"] - puffer]
        return out

    @property
    def puffer(self) -> list[dict]:
        return [p for p in self.phasen if PUFFER_RE.search(p["text"])]

    @property
    def summe(self) -> float:
        return sum(p["hours"] for p in self.phasen)

    @property
    def summe_ohne_puffer(self) -> float:
        return self.summe - sum(p["hours"] for p in self.puffer)

    @property
    def gesamt(self) -> float | None:
        """Der Aufwand, der gegen den Rahmen zählt: die größte genannte Summe, sonst die errechnete."""
        kandidaten = [t["hours"] for t in self.gesamtzeilen] + [t["total"]["hours"] for t in self.tabellen if t["total"]]
        if not kandidaten and self.phasen:
            kandidaten = [self.summe]
        if not kandidaten and self.tabellen:
            kandidaten = [t["sum"] for t in self.tabellen if t["phases"]]
        return max(kandidaten) if kandidaten else None

    @property
    def abdeckung(self) -> dict[str, bool]:
        klein = ohne_vorbelegung(self.dok.text).lower()
        found = {key: bool(re.search(pat, klein)) for key, _, pat, _ in TOPICS}
        # A filled scope section need not repeat the word "Abgrenzung".
        scope = feld_text(self.dok.text, "abgrenzung")
        if re.sub(r"(?im)^(?:Zum Projekt gehört|Nicht Bestandteil ist):[ \t]*", "", scope).strip():
            found["abgrenzung"] = True
        # A list of equipment answers the presentation field without repeating its name.
        if feld_text(self.dok.text, "präsentationsmittel"):
            found["praesentationsmittel"] = True
        # The interface list answers under fixed labels ("- Personell: …") without repeating the word.
        if not found["schnittstellen"]:
            for line in feld_text(self.dok.text, "schnittstellen").splitlines():
                if re.sub(r"^\s*[-*]?\s*[^:\n]{0,40}:", "", line).strip():
                    found["schnittstellen"] = True
                    break
        return found


def lies_antrag(dok: Dokument) -> Antrag:
    sichtbar = dok.ohne_kommentare()
    text = sichtbar.ohne_code()
    stunden = parse_hours(text.text.splitlines())
    offen = [Platzhalter(no, "OFFEN", c.strip(" *_`")) for t in text.tabellen for no, cells in t.zeilen for c in cells
             if AUSLASSUNG_RE.fullmatch(c)]
    return Antrag(text, sorted([*sichtbar.platzhalter, *offen], key=lambda x: x.zeile), stunden["phases"],
                  stunden["totals"], parse_tables(text), stunden["im_text"], stunden["unlesbar"])


# --- Regeln: jede liefert Befunde aus Antrag und Profil. Die Herkunft entscheidet, ob ein Befund
# --- für ein Profil ohne belegte Prüferpraxis zur Empfehlung wird (praxis_abwerten).
def regel_summen(a: Antrag, p: Profil):
    """Teilaufgaben gegen Phase, Phasen gegen Gesamt, Tabellenzeilen gegen Summenzeile."""
    def b(regel, stufe, zeile, text):
        return Befund(f"rechnen.{regel}", text, zeile=zeile, stelle="Zeitplanung", stufe=stufe, herkunft="arithmetik")

    for u in a.unlesbar:
        yield b("stunden_unlesbar", "P-H", u["line"],
                f"Stundenangabe „{u['text']}“ ist nicht eindeutig und zählt nicht mit. "
                "Eine nichtnegative Zahl in Stunden eintragen (z. B. 1,5).")
    for ph in a.phasen:
        if ph["children"] and not a.unlesbar:
            s = sum(c["hours"] for c in ph["children"])
            if abs(s - ph["hours"]) > 1e-9:
                yield b("phase_teilaufgaben", "P-H", ph["line"],
                        f"Phase „{ph['text']}“ nennt {fmt(ph['hours'])} h, die Teilaufgaben ergeben {fmt(s)} h.")
    def passt(hours, summen):
        return any(abs(hours - x) <= 1e-9 for x in summen)

    for t in a.gesamtzeilen:
        if a.unlesbar:
            continue  # the missing values prevent a reliable sum of these phases
        if not a.phasen and a.tabellensummen:
            if not passt(t["hours"], a.tabellensummen):
                yield b("gesamtsumme", "P-H", t["line"],
                        f"Gesamtsumme {fmt(t['hours'])} h passt nicht zur Tabelle ({fmt(a.tabellensummen[0])} h).")
        elif abs(t["hours"] - a.summe) > 1e-9 and abs(t["hours"] - a.summe_ohne_puffer) > 1e-9:
            erwartet = f"{fmt(a.summe_ohne_puffer)} h" + (f" (mit Puffer {fmt(a.summe)} h)" if a.puffer else "")
            yield b("gesamtsumme", "P-H", t["line"],
                    f"Gesamtsumme {fmt(t['hours'])} h passt nicht zu den Phasen ({erwartet}).")
    if a.gesamt is not None:
        genannt = {a.gesamt, *a.tabellensummen, *(t["hours"] for t in a.gesamtzeilen)}
        if a.phasen:
            genannt |= {a.summe, a.summe_ohne_puffer}
        phasen = [({w for w in re.findall(r"[^\W\d_]{4,}", ph["text"].lower())} - KEIN_PHASENNAME, ph["hours"])
                  for ph in [*a.phasen, *(ph for t in a.tabellen for ph in t["phases"])]]
        for t in a.im_text:
            # Nennt der Satz Phasen beim Namen („Gesamtaufwand der Umsetzung“), darf er deren Stunden meinen.
            worte = set(re.findall(r"[^\W\d_]{4,}", t["text"].lower()))
            gemeint = [h for namen, h in phasen if namen & worte]
            erlaubt = genannt | ({*gemeint, sum(gemeint)} if gemeint else set())
            if gemeint and t["ohne"]:
                erlaubt.add(a.gesamt - sum(gemeint))
            if not any(passt(t["hours"] + x, erlaubt) for x in [0, *t["puffer"]]):
                if t["fremd"]:
                    yield b("gesamt_im_text", "E", t["line"],
                            f"Im Text stehen {fmt(t['hours'])} h. Falls damit der Gesamtaufwand des Projekts gemeint ist: "
                            f"Der Zeitplan ergibt {fmt(a.gesamt)} h.")
                else:
                    yield b("gesamt_im_text", "P-H", t["line"],
                            f"Im Text stehen {fmt(t['hours'])} h Gesamtaufwand, der Zeitplan ergibt {fmt(a.gesamt)} h.")
    if len(a.gesamtzeilen) > 1:
        yield b("mehrere_summen", "E", None,
                "Mehrere Gesamtsummen (" + ", ".join(fmt(t["hours"]) + " h" for t in a.gesamtzeilen) +
                "). Der Antrag braucht eine eindeutige Summe.")
    if a.puffer and len(a.gesamtzeilen) == 1 and abs(a.gesamtzeilen[0]["hours"] - a.summe) > 1e-9:
        yield b("puffer_fehlt", "E", None, "Puffer steht im Plan, ist aber nicht in der Gesamtsumme enthalten.")
    for t in a.tabellen:
        for st in t["subtotals"]:
            yield b("tabelle_phase", "P-H", st["line"],
                    f"Tabelle: Phase „{st['label']}“ nennt {fmt(st['hours'])} h, die {st['art']} ergeben {fmt(st['sum'])} h.")
        # Ohne Summenzeile ist die Tabelle nur dann der Zeitplan, wenn es auch sonst keine Gesamtsumme gibt.
        if t["total"] or not (a.gesamtzeilen or a.phasen or any(x["total"] for x in a.tabellen)):
            for u in t["unlesbar"]:
                yield b("stunden_unlesbar", "P-H", u["line"],
                        f"Tabelle: Stundenangabe „{u['text']}“ ist nicht eindeutig und zählt nicht mit. "
                        "Eine Zahl in Stunden eintragen (z. B. 1,5).")
        if t["total"] and not t["unlesbar"] and abs(t["total"]["hours"] - t["sum"]) > 1e-9:
            yield b("tabelle_summe", "P-H", t["total"]["line"],
                    f"Tabelle: Summenzeile {fmt(t['total']['hours'])} h, Zeilen ergeben {fmt(t['sum'])} h.")


def regel_rahmen(a: Antrag, p: Profil):
    """Stundenrahmen der Verordnung. Weniger ist nur dort ein Fehler, wo die Kammer eine Untergrenze vorgibt."""
    def b(regel, text):
        return Befund(f"rahmen.{regel}", text, stelle="Zeitplanung", stufe="P-A", herkunft="verordnung")

    if a.gesamt is None:
        yield b("keine_stunden",
                f"Keine Stundenangaben erkannt. Pflicht ist eine Zeitplanung (FIAusbV {p.paragraf} Abs. 2); ohne Stunden ist der Rahmen nicht prüfbar. "
                "Bei PDF/DOCX: Stunden mit Einheit (h, Std., Stunden) angeben oder Quelldatei prüfen.")
    elif a.gesamt > p.max_stunden + 1e-9:
        yield b("ueberschritten",
                f"Gesamtaufwand {fmt(a.gesamt)} h überschreitet den Rahmen von {fmt(p.max_stunden)} h.")
    elif a.gesamt < p.min_stunden - 0.01:
        yield Befund("rahmen.unterschritten",
                     f"Gesamtaufwand {fmt(a.gesamt)} h liegt unter der Untergrenze der Kammer von "
                     f"{fmt(round(p.min_stunden, 1))} h ({p.min_fundstelle}).",
                     stelle="Zeitplanung", stufe="V", herkunft="kammervorgabe")


def regel_leere_felder(a: Antrag, p: Profil):
    empty = empty_sections(a.dok.text.splitlines())
    limit = 1000
    for no, title in empty[:limit]:
        yield Befund("leeres_feld.abschnitt", f"Feld „{title}“ ist leer.", zeile=no, stelle=title, stufe="E",
                     herkunft="heuristik")
    if len(empty) > limit:
        yield Befund("leeres_feld.weitere", f"{len(empty) - limit} weitere leere Abschnitte. "
                     "Die Liste ist begrenzt; Datei aufteilen und erneut prüfen.",
                     stelle="Inhalt", stufe="E", herkunft="heuristik")


def themen_der_kammer(a: Antrag, p: Profil) -> dict[str, bool]:
    """Abdeckung ohne Themen, die diese Kammer im Antrag nicht verlangt."""
    return {k: v for k, v in a.abdeckung.items() if k != "praesentationsmittel" or p.mittel_fundstelle}


def regel_themen(a: Antrag, p: Profil):
    """Stichwort-Abdeckung der Punkte, die in einen Antrag gehören."""
    abdeckung = themen_der_kammer(a, p)
    for key, label, _, stufe in TOPICS:
        if abdeckung.get(key, True):
            continue
        if key == "praesentationsmittel":
            yield Befund(f"inhalt.{key}", f"Kein Hinweis gefunden: {label} ({p.mittel_fundstelle}).", stelle="Inhalt",
                         stufe=stufe, herkunft="kammervorgabe")
        else:
            yield Befund(f"inhalt.{key}", f"Kein Hinweis gefunden: {label}.", stelle="Inhalt", stufe=stufe,
                         herkunft="prueferpraxis")


def regel_pflichtinhalt(a: Antrag, p: Profil):
    """Starting situation and project goal: with the schedule all that the regulation itself demands of an application.

    §§ 12, 20, 28 and 36 Abs. 2 FIAusbV say so in the same words. Headings count, an empty field is reported by regel_leere_felder.
    """
    def fehlt(was):
        return f"Kein Hinweis gefunden: {was}. Die Verordnung verlangt die Angabe in der Projektbeschreibung (FIAusbV {p.paragraf} Abs. 2)."

    if not AUSGANG_RE.search(a.dok.text):
        yield Befund("inhalt.ausgangssituation", fehlt("Ausgangssituation"), stelle="Inhalt", stufe="V", herkunft="verordnung")
    if not ZIEL_RE.search(a.dok.text):
        yield Befund("inhalt.projektziel", fehlt("Projektziel"), stelle="Inhalt", stufe="V", herkunft="verordnung")


def regel_feldqualitaet(a: Antrag, p: Profil):
    """Grobe Muster in Feldern, die das Stichwort-Raster nicht prüft (ausgefüllt, aber ohne Zahl).

    In keinem Katalog belegt, daher Stufe E (Empfehlung): kein Einfluss auf den Exit-Code.
    """
    ziele = feld_text(a.dok.text, ZIELE_RE)
    if ziele and not ZAHL_RE.search(ziele):
        yield Befund("inhalt.ziele_ohne_zahl",
                     "Die quantitativen Ziele nennen keine Zahl. Ein messbares Ziel braucht Ausgangswert und Zielwert "
                     "(z. B. „von 30 min auf unter 5 min“).", stelle="Quantitative Ziele", stufe="E",
                     herkunft="heuristik")
    wirtschaft = feld_text(a.dok.text, WIRTSCHAFT_RE)
    if wirtschaft and not ZAHL_RE.search(wirtschaft) and not VERGLEICH_RE.search(wirtschaft):
        yield Befund("inhalt.wirtschaftlichkeit_ohne_betrag",
                     "Die Wirtschaftlichkeit nennt weder einen Betrag noch einen Vergleich. Kosten und Nutzen mit Zahlen "
                     "belegen (z. B. Projektkosten in Euro, eingesparte Stunden).", stelle="Wirtschaftlichkeit",
                     stufe="E", herkunft="heuristik")


def regel_praesentation(a: Antrag, p: Profil):
    abschnitt = praesentation_abschnitt(a.dok.text)
    for regel, muster, text in (
            ("mobilgeraet", MOBIL_RE, "Mobile Geräte außer dem Laptop sind in der Prüfung zu deaktivieren."),
            ("netz", NETZ_RE, "Kein Internet/WLAN in der Prüfung. Offline-Variante vorsehen.")):
        if unverneint(abschnitt, muster):
            yield Befund(f"praesentation.{regel}", text, stelle="Präsentationsmittel", stufe="P-H",
                         herkunft="prueferpraxis")


def regel_text(a: Antrag, p: Profil):
    for m in DOUBLE_WORD_RE.finditer(a.dok.text):
        yield Befund("text.doppeltes_wort", f"Doppeltes Wort „{m.group(1)}“.", zeile=a.dok.zeile_von(m.start()),
                     stelle="Antragstext", stufe="P-H", herkunft="prueferpraxis")
    for m in DOUBT_RE.finditer(a.dok.text):
        yield Befund("text.zweifel", f"Zweifel/Alternative im Antragstext („{m.group(0).strip()}“). Vor Einreichung klären.",
                     zeile=a.dok.zeile_von(m.start()), stelle="Antragstext", stufe="E", herkunft="heuristik")


def als_datum(s: str) -> date | None:
    """Datum aus TT.MM.JJJJ oder JJJJ-MM-TT, None bei unmöglichen Tagen."""
    try:
        return date(*map(int, s.split("-") if "-" in s else reversed(s.split("."))))
    except ValueError:
        return None


def regel_datum(a: Antrag, p: Profil):
    """Kalendertage, die es nicht gibt (Hinweis), und ein Ende vor dem Beginn (Rechenbefund)."""
    gemeldet = set()
    for m in (m for muster in ZEITRAUM_RES for m in muster.finditer(a.dok.text)):
        von, bis = als_datum(m.group("von")), als_datum(m.group("bis"))
        if von and bis and bis < von and m.start("bis") not in gemeldet:
            gemeldet.add(m.start("bis"))
            yield Befund("rechnen.zeitraum", f"Das Ende {m.group('bis')} liegt vor dem Beginn {m.group('von')}.",
                         zeile=a.dok.zeile_von(m.start("von")), stelle="Durchführungszeitraum", stufe="P-H",
                         herkunft="arithmetik")
    for m in DATUM_RE.finditer(a.dok.text):
        tag, monat, jahr = map(int, m.groups())
        if not tag or not monat or VERSION_DAVOR_RE.search(a.dok.text[max(0, m.start() - 12):m.start()]):
            continue
        try:
            date(jahr, monat, tag)
        except ValueError:
            yield Befund("text.datum_ungueltig", f"Das Datum „{m.group()}“ gibt es nicht.",
                         zeile=a.dok.zeile_von(m.start()), stelle="Antragstext", stufe="E", herkunft="heuristik")


REGELN = [regel_summen, regel_rahmen, regel_leere_felder, regel_pflichtinhalt, regel_themen, regel_feldqualitaet, regel_praesentation, regel_text,
          regel_datum]


def kennzahlen(a: Antrag, p: Profil) -> dict:
    tab_phasen = [ph for t in a.tabellen for ph in t["phases"]]
    tab_blaetter = [bl for ph in tab_phasen for bl in ph["blaetter"]]
    blaetter = [c for ph in a.phasen for c in (ph["children"] or [ph])]
    doku = sum(c["hours"] for c in [*blaetter, *tab_blaetter] if DOKU_RE.search(c["text"]))
    return {
        "gesamt_stunden": a.gesamt,
        "rahmen_stunden": p.max_stunden,
        "mindest_stunden": round(p.min_stunden, 1) or None,
        # Listen- und Tabellenformat nebeneinander werden beide gezeigt
        "phasen": [{"zeile": ph["line"], "text": ph["text"], "stunden": ph["hours"],
                    "teilaufgaben_summe": sum(c["hours"] for c in ph["children"]) if ph["children"] else None}
                   for ph in a.phasen] +
                  [{"zeile": ph["line"], "text": ph["text"], "stunden": ph["hours"], "teilaufgaben_summe": ph["teil"]}
                   for ph in tab_phasen],
        "gesamtzeilen": [{"zeile": t["line"], "stunden": t["hours"]} for t in a.gesamtzeilen],
        "tabellen_gesamt": [t["total"]["hours"] for t in a.tabellen if t["total"]],
        "doku_stunden": doku or None,  # nur Information
        "abdeckung": themen_der_kammer(a, p),
        "platzhalter": [{"typ": x.typ, "text": x.text, "zeile": x.zeile} for x in a.platzhalter],
        "beruf": p.beruf,
        "kammer": p.kammer,
        "prueferpraxis_belegt": p.prueferpraxis_belegt,
        "grundlage": p.grundlage,
    }


def pruefe(dok: Dokument | str, profil: Profil) -> tuple[list[Befund], dict]:
    """Befunde (bereits abgewertet und gewichtet) und Kennzahlen eines Antrags."""
    if isinstance(dok, str):
        dok = aus_text(dok)
    antrag = lies_antrag(dok)
    befunde = [b for regel in REGELN for b in regel(antrag, profil)]
    if dok.fmt == "PDF":
        befunde = pdf_abwerten(befunde)
    if profil.katalog and not profil.prueferpraxis_belegt:
        befunde = praxis_abwerten(befunde)
    befunde = gewichtet(befunde)
    return befunde if profil.katalog else ohne_katalog(befunde), kennzahlen(antrag, profil)


def rechnung_belastbar(kz: dict, konvertiert: bool) -> bool:
    """False, wenn die Stundensumme nur aus Bruchstücken eines extrahierten Textes stammt.

    Aus PDFs kommen Tabellen als Fließtext an. Ohne erkannte Gesamt- oder Summenzeile wäre der
    gemeldete Gesamtaufwand eine Zufallssumme einzelner Zeilen (z. B. 15 h statt 40 h) – dann
    lieber nichts behaupten als falsch entwarnen.
    """
    return not konvertiert or bool(kz["gesamtzeilen"]) or bool(kz["tabellen_gesamt"])


NICHT_BELASTBAR = ("Im extrahierten Text wurde keine Gesamt- oder Summenzeile mit Stunden erkannt; "
                   "eine Stundensumme wäre nicht belastbar. Quelldatei (Markdown oder DOCX) prüfen "
                   "oder die Gesamtzeile mit Einheit schreiben („Gesamt: 40 Stunden“).")
GRUENDE = {"immer": "Rechen- oder Rahmenbefund",
           "strict": "--strict: Befund der Stufe P-A, P-H oder V",
           "ok": "kein Rechen-/Rahmenbefund; kein Urteil über die Genehmigungsfähigkeit"}
SCHLUSS = "Exit-Code 0 bedeutet NICHT „Antrag bestanden“. Heuristik – ersetzt weder /fisi-ihk noch ein Review."


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("datei")
    ap.add_argument("--beruf", default=None, help="Berufsprofil aus profiles/profile.json (Standard dort)")
    ap.add_argument("--kammer", default=None, help="Pflicht: Schlüssel der Kammer aus profiles/profile.json, ohne Profil „allgemein“")
    ap.add_argument("--max-stunden", default=None, help="Stundenrahmen; ohne Angabe aus dem Berufsprofil")
    ap.add_argument("--strict", action="store_true", help="Exit 1 auch bei Befunden der Stufen P-A, P-H, V")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    try:
        profil = lade_profil(args.beruf, args.kammer, zahl_option(args.max_stunden, "--max-stunden"))
        dok = lade(Path(args.datei))
    except LoadError as e:
        return nichts_geprueft(str(e), args.json)
    befunde, kz = pruefe(dok, profil)
    if not rechnung_belastbar(kz, dok.konvertiert):
        return nichts_geprueft(NICHT_BELASTBAR, args.json, dok.quelle)
    g = kz["gesamt_stunden"]
    kopf = [f"Profil: {profil.text}. Anderer Beruf: --beruf setzen.",
            f"Grundlage: {profil.grundlage}"]
    if not profil.prueferpraxis_belegt:
        kopf.append(f"HINWEIS: {profil.kammer_hinweis}")
    kopf += [f"WARNUNG: {w}" for w in dok.warnungen]
    untergrenze = (f"Untergrenze der Kammer {fmt(round(profil.min_stunden, 1))} h" if profil.min_stunden
                   else "weniger ist kein Fehler")
    kopf.append(f"Gesamtaufwand: {fmt(g) + ' h' if g is not None else 'nicht erkannt'} "
                f"(Rahmen {fmt(profil.max_stunden)} h; {untergrenze})")
    for ph in kz["phasen"]:
        extra = f", Teilaufgaben {fmt(ph['teilaufgaben_summe'])} h" if ph["teilaufgaben_summe"] is not None else ""
        kopf.append(f"  Z{ph['zeile']}: {fmt(ph['stunden'])} h{extra} – {ph['text'][:70]}")
    if kz["doku_stunden"]:
        kopf.append(f"Dokumentation im Zeitplan: {fmt(kz['doku_stunden'])} h (nur Information)")
    if kz["platzhalter"]:
        kopf.append(f"Offene Platzhalter: {len(kz['platzhalter'])}")
    kopf.append("\nStufen der Befunde nach references/antragspruefung.md.")
    return melde(befunde, datei=args.datei, als_json=args.json, strict=args.strict, gruende=GRUENDE, schluss=SCHLUSS,
                 quelle=dok.quelle, profil=profil.text, kopf=kopf, hinweistexte=HINWEISTEXT, kennzahlen=kz)


if __name__ == "__main__":
    sys.exit(main())
