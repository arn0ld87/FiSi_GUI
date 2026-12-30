#!/usr/bin/env python3
"""Fault catalogue: every rule of check_doc.py and check_antrag.py has to find a fault planted for it.

Each entry changes one place of a document without findings. The rule must report the fault, and nothing else may be
reported. A rule without an entry fails test_every_rule_has_a_fault, so a new rule cannot arrive untested.
The second part runs the complete sample projects of the repository: their findings are pinned, so a rule that
starts to raise false alarms on good work is noticed.

Runs in the same process, so it takes a few seconds: python3 tests/test_fehlerkatalog.py
"""
import inspect
import re
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parent.parent
FIX = ROOT / "tests" / "fixtures"
sys.path.insert(0, str(ROOT / "scripts"))
import check_antrag  # noqa: E402
import check_doc  # noqa: E402
from _markdown import aus_text, lade  # noqa: E402

DOKU = (FIX / "doku-ohne-befund.md").read_text(encoding="utf-8")
ANTRAG = (FIX / "antrag-gut-nummeriert.md").read_text(encoding="utf-8")
PROFIL = check_antrag.lade_profil(None, "leipzig", None)  # the chamber with a catalogue of its own


def ersetze(alt, neu):
    def f(text):
        if text.count(alt) != 1:
            raise AssertionError(f"{alt!r} occurs {text.count(alt)} times in the document, expected once")
        return text.replace(alt, neu)
    return f


def einfuegen(absatz):
    """A new paragraph in the middle of the documentation."""
    return ersetze("# 4 Fazit\n", f"{absatz}\n\n# 4 Fazit\n")


def ohne(von, bis):
    """Removes everything from one heading up to the next one named."""
    def f(text):
        i = text.index(von)
        return text[:i] + text[text.index(bis, i):]
    return f


def anhaengen(absatz):
    return lambda text: f"{text}\n{absatz}\n"


def nacheinander(*schritte):
    def f(text):
        for schritt in schritte:
            text = schritt(text)
        return text
    return f


KEIN_BELEG = " ".join(["Die Kollegen haben den Ablauf besprochen und sich danach auf eine Lösung geeinigt."] * 4)
TABELLE_STUNDEN = """| Phase | Stunden |
|---|---|
| Analyse | 8 |
| Umsetzung | 20 |
| Test | 12 |
| Gesamt | 40 |"""
LISTE = ANTRAG[ANTRAG.index("Zeitplanung: 38 Stunden"):ANTRAG.index("Anlagen:\n")]


def zeitplan(neu):
    return ersetze(LISTE, neu + "\n\n")


def quellen(liste, satz="Das Werkzeug beschreibt der Hersteller [1]."):
    """The documentation with this list of sources and this sentence in the text."""
    return nacheinander(einfuegen(satz), ersetze("Microsoft: Robocopy, abgerufen am 12.04.2027.", liste))


# (rule, change, further rules that rightly report the same fault)
DOKU_FEHLER = [
    ("platzhalter.offen", einfuegen("[[OFFEN: Screenshot einfügen]]")),
    ("geheimnis.klartext", einfuegen("Passwort: Winter2027!xy")),
    ("geheimnis.privater_schluessel", einfuegen("-----BEGIN OPENSSH PRIVATE " + "KEY-----")),
    ("geheimnis.url", einfuegen("Die Freigabe liegt unter ftp://admin:Winter2027@server.example/daten.")),
    ("geheimnis.oeffentliche_ip", einfuegen("Der Server ist unter 8.8.4.4 erreichbar.")),
    ("geheimnis.tabellenspalte", ersetze("| Posten | Betrag |\n|---|---|\n",
                                         "| Benutzer | Passwort |\n|---|---|\n| admin | Winter2027 |\n\n"
                                         "Tabelle 3: Posten\n\n| Posten | Betrag |\n|---|---|\n")),
    ("quelle.ungenutzt", quellen("[1] Microsoft: Robocopy, 2026.\n\n[2] Debian: Handbuch, 2026.")),
    ("quelle.verweis_ohne_ziel", quellen("[1] Microsoft: Robocopy, 2026.", "Das steht in den Anleitungen [1, 2].")),
    ("quelle.ohne_abrufdatum", quellen("[1] Microsoft: Robocopy. https://learn.example/robocopy, Stand 01.02.2027.")),
    ("beleg.kennzahl", einfuegen("Die Ladezeit wurde um 80 % reduziert.")),
    ("beleg.zitat", einfuegen("„Die neue Lösung spart uns jeden Tag Zeit“, sagte der Abteilungsleiter.")),
    ("beleg.quellenbehauptung", einfuegen("Studien zeigen, dass alte Server oft ausfallen.")),
    ("beleg.absatz", einfuegen(KEIN_BELEG)),
    ("rechnen.summenzeile", ersetze("| **Summe** | **40** |", "| **Summe** | **42** |")),
    ("kopf.ohne_frontmatter", ohne("---\ntitle", "# 1 Einleitung")),
    ("teil.fehlt", ohne("# Kundendokumentation", "# Administratordokumentation")),
    ("teil.leer", ersetze("Die Sicherung läuft täglich um 22 Uhr.\n", "")),
    ("kapitel.fazit_fehlt", ohne("# 4 Fazit", "# Quellenverzeichnis")),
    ("kapitel.quellen_fehlen", ohne("# Quellenverzeichnis", "# Anlagen")),
    ("gliederung.beginn", ohne("# 1 Einleitung", "# 2 Projektplanung")),
    ("gliederung.sprung", ersetze("# 3 Umsetzung", "# 5 Umsetzung")),
    ("gliederung.unnummeriert", ersetze("# 3 Umsetzung\n", "# 3 Umsetzung\n\n## Vorbereitung\n")),
    ("gliederung.einzelnes_unterkapitel", ersetze("## 1.2 Projektziel\n\n", "")),
    ("abbildung.ohne_beschriftung", einfuegen("![Netzplan](anlagen/plan2.png)")),
    ("abbildung.unreferenziert", ersetze("Abbildung 1 zeigt den neuen Netzplan. ", "")),
    ("abbildung.verweis_ohne_ziel", einfuegen("Abbildung 9 zeigt den Aufbau.")),
    ("tabelle.ohne_beschriftung", einfuegen("| Dienst | Port |\n|---|---|\n| SMB | 445 |")),
    ("tabelle.verweis_ohne_ziel", einfuegen("Die Ports stehen in Tabelle 9.")),
    ("floskel.treffer", einfuegen("In der heutigen digitalen Welt sind Daten wichtig.")),
]
ANTRAG_FEHLER = [
    ("rechnen.stunden_unlesbar", ersetze("Umsetzung des Skriptpakets – 10 h", "Umsetzung des Skriptpakets – 10,5,1 h")),
    ("rechnen.phase_teilaufgaben", ersetze("4. Umsetzung des Skriptpakets – 10 h",
                                           "4. Umsetzung des Skriptpakets – 10 h\n   - Anlage der Benutzer – 6 h\n   - Sperrung – 3 h")),
    ("rechnen.gesamtsumme", ersetze("Zeitplanung: 38 Stunden", "Zeitplanung:\n\nGesamt: 37 Stunden")),
    ("rechnen.gesamt_im_text", ersetze("Anlagen:\n", "Der Gesamtaufwand des Projekts beträgt 30 Stunden.\n\nAnlagen:\n")),
    ("rechnen.mehrere_summen", ersetze("Anlagen:\n", "Gesamt: 38 Stunden\n\nGesamt: 38 Stunden\n\nAnlagen:\n")),
    ("rechnen.puffer_fehlt", ersetze("Anlagen – 5 h\n", "Anlagen – 5 h\n8. Puffer – 2 h\n")),
    ("rechnen.tabelle_phase", zeitplan("Zeitplanung:\n\n| Phase | Stunden |\n|---|---|\n| **1. Analyse** | **8** |\n| 1.1 Aufnahme | 3 |\n"
                                       "| 1.2 Anforderungen | 4 |\n| **2. Umsetzung** | **30** |\n| 2.1 Skript | 20 |\n| 2.2 Test | 10 |\n| **Gesamt** | **38** |"),
     "rechnen.tabelle_summe"),  # the total is built from the same rows
    ("rechnen.tabelle_summe", zeitplan("Zeitplanung:\n\n" + TABELLE_STUNDEN.replace("| Gesamt | 40 |", "| Gesamt | 39 |"))),
    ("rechnen.zeitraum", ersetze("Ende: 12.11.2027", "Ende: 12.09.2027")),
    ("rahmen.keine_stunden", zeitplan("Zeitplanung:\nFolgt nach Absprache.")),
    ("rahmen.ueberschritten", nacheinander(
        ersetze("Umsetzung des Skriptpakets – 10 h", "Umsetzung des Skriptpakets – 20 h"), ersetze("38 Stunden", "48 Stunden"))),
    ("leeres_feld.abschnitt", anhaengen("## Datenschutz\n\n## Bemerkung\n\nKeine.")),
    ("leeres_feld.weitere", anhaengen("## Leer\n\n" * 1002 + "Text."), "leeres_feld.abschnitt"),
    ("inhalt.ziele_ohne_zahl", anhaengen("## Quantitative Ziele\n\nDie Anlage soll schneller gehen.")),
    ("inhalt.wirtschaftlichkeit_ohne_betrag", anhaengen("## Wirtschaftlichkeit\n\nDas Projekt lohnt sich.")),
    ("praesentation.mobilgeraet", ersetze("Eigener Laptop, Beamer", "Eigener Laptop, Tablet, Beamer")),
    ("praesentation.netz", ersetze("Eigener Laptop, Beamer", "Eigener Laptop, WLAN, Beamer")),
    ("text.doppeltes_wort", ersetze("Die Kanzlei hat", "Die Kanzlei hat hat")),
    ("text.zweifel", ersetze("Eigener Laptop, Beamer", "Eigener Laptop ODER Beamer")),
    ("text.datum_ungueltig", ersetze("Beginn: 01.10.2027", "Beginn: 31.09.2027")),
]
# Keyword rules: every occurrence of the keyword is taken out of the application.
for _key, _, _muster, _ in check_antrag.TOPICS:
    _mit = ["inhalt.kundendoku"] if _key == "intern_extern" else []  # "Kunde" is part of "Kundendokumentation"
    ANTRAG_FEHLER.append((f"inhalt.{_key}", lambda text, m=_muster: re.sub(m, "Punkt", text, flags=re.IGNORECASE), *_mit))


# Complete invented projects with their findings. Fewer or more: check by hand whether the rule got better or worse,
# then change the number here.
GUTE_ARBEITEN = {
    "docs/testpaket-monitoring-2026-12-22/projekt/projektantrag.md": {},
    "docs/testpaket-monitoring-2026-12-22/projekt/projektdokumentation.md": {
        "abbildung.unreferenziert": 1, "beleg.absatz": 10, "beleg.kennzahl": 1, "floskel.treffer": 1, "platzhalter.offen": 2},
    "docs/testpaket-softwareverteilung-2026-12-22/projekt/projektantrag.md": {},
    "docs/testpaket-softwareverteilung-2026-12-22/projekt/projektdokumentation.md": {},
    "facharbeit/abschlussarbeit/examples/beispiel-4-projektantrag-logging.md": {},
    "facharbeit/probelauf-8021x/projektantrag.md": {},
    "facharbeit/probelauf-8021x/projektdokumentation.md": {
        "beleg.absatz": 1, "floskel.treffer": 5, "platzhalter.offen": 129},
}


def regeln_doku(text, **grenzen):
    return Counter(b.regel for b in check_doc.pruefe(aus_text(text), **grenzen)[0])


def regeln_antrag(text):
    return Counter(b.regel for b in check_antrag.pruefe(aus_text(text), PROFIL)[0])


def kennungen_doku():
    """All rule ids check_doc.py can report, read from its source."""
    return set(re.findall(r'"([a-z]+\.[a-z_]+)"', inspect.getsource(check_doc))) - {"profile.json"}


def kennungen_antrag():
    """The same for check_antrag.py, where some ids are put together from a prefix and a name."""
    quelle = inspect.getsource(check_antrag)
    ids = set(re.findall(r'Befund\("([a-z_]+\.[a-z_]+)"', quelle))
    for m in re.finditer(r'Befund\(f"([a-z_]+)\.\{(\w+)\}"', quelle):
        rumpf = quelle[quelle.rindex("\ndef ", 0, m.start()):]
        rumpf = rumpf[:rumpf.index("\n\n\n")]
        if m.group(2) == "key":
            namen = [t[0] for t in check_antrag.TOPICS]
        else:
            namen = re.findall(r'\bb\("(\w+)"|\(\(?"(\w+)", \w+_RE', rumpf)
            namen = [a or b for a, b in namen]
        if not namen:
            raise AssertionError(f"no names found for {m.group(0)}; extend kennungen_antrag()")
        ids |= {f"{m.group(1)}.{name}" for name in namen}
    return ids


class Quellen(unittest.TestCase):
    """What the source rule must leave alone, and how it reads ranges and lists (#241)."""

    def befunde(self, liste, satz):
        return [(b.regel, b.zeile) for b in check_doc.pruefe(aus_text(f"# 1 Text\n\n{satz}\n\n# Quellenverzeichnis\n\n{liste}\n"))[0]
                if b.regel.startswith("quelle.")]

    def test_case_from_the_issue(self):
        liste = ("[1] A. https://a.example/2026-01-01 (Abruf: 02.03.2027)\n[4] B. https://b.example\n[6] C: Buch, 2025")
        self.assertEqual(self.befunde(liste, "Erst [1], dann [2]."), [
            ("quelle.ungenutzt", 8), ("quelle.ungenutzt", 9), ("quelle.verweis_ohne_ziel", 3), ("quelle.ohne_abrufdatum", 8)])

    def test_good_lists_stay_without_a_finding(self):
        drei = "1. A, 2025\n2. B, 2025\n3. C, 2025"
        for name, liste, satz in (
            ("range", drei, "Siehe [1–3]."), ("list", drei, "Siehe [1, 2; 3]."), ("words", drei, "Siehe [1 bis 3]."),
            ("neighbours", drei, "Siehe [1][2][3]."), ("page", drei, "Siehe [1, S. 12] und [2][3]."), ("no space", drei, "Installiert[1], [2], [3]."),
            ("Pandoc counts 1. 1. 1.", "1. A, 2025\n1. B, 2025", "Siehe [1] und [2]."),
            ("Word", "\\[1\\] A, 2025", "Siehe \\[1\\]."),
            ("author and year", "Müller (2024): Netze. Verlag.", "Siehe (Müller 2024)."),
            ("numbered list, other style", drei, "Siehe (Müller 2024)."),
            ("links, code, tasks, footnote", "[1] A, 2025", "[1] und [7](https://x.example), `a[8]`, a[9], [^4], [[NACHWEIS: 5]].\n\n- [x] fertig\n\n```\nb[6]\n```"),
            ("interval", "[1] A, 2025", "Werte in [0, 5], siehe [1]."),
            ("one date for all", "Alle Internetquellen wurden am 22.12.2026 abgerufen.\n\n1. A. https://a.example\n2. B. https://b.example", "[1], [2]"),
            ("ISO date", "- A. https://a.example, abgerufen 2027-03-02", "Text."), ("month", "- A. www.a.example, Zugriff am 2. März 2027", "Text."),
            ("next line", "- A. https://a.example\n  Abruf: 02.03.2027", "Text."),
            ("tools are no sources", "[1] A, 2025\n\n## Hilfsmittel\n\n- Claude, https://claude.example", "Siehe [1]."),
        ):
            with self.subTest(name):
                self.assertEqual(self.befunde(liste, satz), [])

    def test_a_status_of_the_page_or_the_list_is_no_access_date(self):
        for liste in ("- A. https://a.example, Stand 01.02.2027", "- A. https://a.example/2027-01-02/x", "Stand des Verzeichnisses: 01.02.2027\n\n- A. https://a.example"):
            with self.subTest(liste):
                self.assertEqual([r for r, _ in self.befunde(liste, "Text.")], ["quelle.ohne_abrufdatum"])

    def test_only_a_chapter_of_sources_counts(self):
        text = "# 1 Datenquellen\n\nDie Seite https://a.example liefert Daten.\n"
        self.assertEqual([b.regel for b in check_doc.pruefe(aus_text(text))[0] if b.regel.startswith("quelle.")], [])


class Fehlerkatalog(unittest.TestCase):
    maxDiff = None

    def test_source_claims(self):
        """A claim about foreign studies needs a source; a named source or the candidate's own survey is no finding."""
        for satz in ["Laut einer Studie fallen alte Server oft aus.", "Laut Gartner wächst der Markt.",
                     "Umfragen belegen den Bedarf.", "Einer aktuellen Studie zufolge sinkt der Aufwand."]:
            self.assertEqual(set(regeln_doku(einfuegen(satz)(DOKU))), {"beleg.quellenbehauptung"}, satz)
        for satz in ["Studien zeigen, dass alte Server oft ausfallen [1].", "Studien zeigen das (vgl. BSI, Lagebericht).",
                     "Studien zeigen das.[^2]", "Die Umfrage zeigt, dass 12 von 15 Kollegen zufrieden sind.",
                     "Laut Studienordnung gilt das nicht."]:
            self.assertEqual(regeln_doku(einfuegen(satz)(DOKU)), Counter(), satz)

    def test_usual_titles_count_as_conclusion_and_sources(self):
        for titel in ["Ausblick", "Schlussbetrachtung", "Zusammenfassung", "Projektabschluss", "Soll-Ist-Vergleich"]:
            self.assertEqual(regeln_doku(DOKU.replace("# 4 Fazit", f"# 4 {titel}")), Counter(), titel)
        for titel in ["Literaturverzeichnis", "Quellen", "Literatur"]:
            self.assertEqual(regeln_doku(DOKU.replace("# Quellenverzeichnis", f"# {titel}")), Counter(), titel)
        # "Anschluss" is no conclusion.
        self.assertEqual(set(regeln_doku(DOKU.replace("# 4 Fazit", "# 4 Anschluss der Clients"))), {"kapitel.fazit_fehlt"})

    def test_single_chapter_is_not_a_whole_documentation(self):
        self.assertEqual(regeln_doku("# 1 Projektumfeld\n\nDie Firma hat 40 Mitarbeiter.\n"), Counter())

    def test_base_documents_are_clean(self):
        self.assertEqual(regeln_doku(DOKU), Counter())
        self.assertEqual(regeln_antrag(ANTRAG), Counter())

    def test_every_rule_has_a_fault(self):
        self.assertEqual(kennungen_doku(), {r for r, *_ in DOKU_FEHLER} | {"umfang.ueber", "umfang.unter"})
        self.assertEqual(kennungen_antrag(), {r for r, *_ in ANTRAG_FEHLER} | {"rahmen.unterschritten"})

    def test_every_documentation_rule_names_its_basis(self):
        for regel in kennungen_doku():
            self.assertTrue(regel in check_doc.HERKUNFT or regel.split(".")[0] in check_doc.HERKUNFT, regel)
        ohne_teil = aus_text(ohne("# Kundendokumentation", "# Administratordokumentation")(DOKU))
        for kammer, erwartet in (("leipzig", ("V", "kammervorgabe")), ("koeln", ("", "heuristik"))):
            befund, = check_doc.pruefe(ohne_teil, kammer=check_doc.lade_kammer(kammer))[0]
            self.assertEqual((befund.regel, befund.stufe, befund.herkunft), ("teil.fehlt", *erwartet))

    def pruefe_katalog(self, katalog, text, regeln):
        for regel, aendern, *mit in katalog:
            with self.subTest(regel=regel):
                gefunden = set(regeln(aendern(text)))
                self.assertIn(regel, gefunden, "planted fault not found")
                self.assertEqual(gefunden - {regel, *mit}, set(), "unexpected findings beside the planted fault")

    def test_documentation(self):
        self.pruefe_katalog(DOKU_FEHLER, DOKU, regeln_doku)

    def test_application(self):
        self.pruefe_katalog(ANTRAG_FEHLER, ANTRAG, regeln_antrag)

    def test_length_limits(self):
        self.assertEqual(set(regeln_doku(DOKU, max_pages=0.1)), {"umfang.ueber"})
        self.assertEqual(set(regeln_doku(DOKU, min_pages=15)), {"umfang.unter"})

    def test_minimum_hours_only_where_the_chamber_sets_them(self):
        def regeln(stunden, beruf, kammer):
            text = nacheinander(ersetze("Umsetzung des Skriptpakets – 10 h", f"Umsetzung des Skriptpakets – {stunden - 28} h"),
                                ersetze("38 Stunden", f"{stunden} Stunden"))(ANTRAG)
            profil = check_antrag.lade_profil(beruf, kammer, None)
            return {b.regel for b in check_antrag.pruefe(aus_text(text), profil)[0]}
        for kammer in ("muenster", "nuernberg"):
            self.assertEqual(regeln(35, "fisi", kammer), {"rahmen.unterschritten"}, kammer)
            self.assertEqual(regeln(36, "fisi", kammer), set(), kammer)
        for beruf in ("fisi", "fidv"):  # Stuttgart: genau 40 h ohne Puffer
            self.assertEqual(regeln(39, beruf, "stuttgart"), {"rahmen.unterschritten"}, beruf)
            self.assertEqual(regeln(40, beruf, "stuttgart"), set(), beruf)
        for beruf, kammer in (("fisi", "leipzig"), ("fisi", "hamburg"), ("fidv", "nuernberg")):
            self.assertEqual(regeln(35, beruf, kammer), set(), f"{beruf} {kammer}")

    def test_sample_projects_keep_their_findings(self):
        if not (REPO / "facharbeit/probelauf-8021x").is_dir():
            self.skipTest("sample projects are only in the full repository")
        for pfad, erwartet in GUTE_ARBEITEN.items():
            with self.subTest(datei=pfad):
                dok = lade(REPO / pfad)
                befunde = (check_antrag.pruefe(dok, PROFIL) if "antrag" in Path(pfad).name else check_doc.pruefe(dok))[0]
                self.assertEqual(dict(Counter(b.regel for b in befunde)), erwartet)


if __name__ == "__main__":
    unittest.main()
