#!/usr/bin/env python3
"""Regressionstests für die Skripte. Aufruf: python3 tests/test_scripts.py"""
import base64
import collections
import json
import os
import re
import subprocess
import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS = ROOT.parent.parent / ".github" / "workflows"   # die CI liegt im Root des Repositorys
FIX = ROOT / "tests" / "fixtures"


TYPST = os.environ.get("TYPST") or shutil.which("typst")
PDF_WERKZEUGE = bool(shutil.which("pandoc") and shutil.which("pdftotext") and TYPST)
PDF_SKIP = "pandoc, pdftotext oder typst fehlt"


def export(quelle, fmt, ziel, **env):
    """Ruft scripts/export.sh auf; TYPST und TOC=0 sind vorbelegt, env überschreibt (None entfernt)."""
    e = {**os.environ, "TOC": "0"}
    if TYPST:
        e["TYPST"] = TYPST
    for k, v in env.items():
        if v is None:
            e.pop(k, None)
        else:
            e[k] = v
    return subprocess.run(["bash", str(ROOT / "scripts/export.sh"), str(quelle), fmt, str(ziel)],
                          capture_output=True, text=True, env=e)


def funde(r, praefix):
    """Befunde, deren Regel-ID mit praefix beginnt („geheimnis.“, „rechnen.summenzeile“)."""
    return [f for f in r["befunde"] if f["regel"].startswith(praefix)]


def zeilen(r, praefix):
    return [f["zeile"] for f in funde(r, praefix)]


def check(name):
    return doc(FIX / name)[1]


def wirt(*args):
    return subprocess.run([sys.executable, str(ROOT / "scripts/wirtschaftlichkeit.py"), *args],
                          capture_output=True, text=True, check=True).stdout


class CheckDoc(unittest.TestCase):
    def test_fremdperspektive_und_pruefhilfe(self):
        """Wording that reads like a summary of someone else's notes is reported; the plain statement is not."""
        text = ("# 1 Analyse\n\nBegründung der Punkte, soweit sie aus dem Projekt hervorgeht. "
                "Die Rechnung habe ich mit `wirtschaftlichkeit.py` nachgeprüft. "
                "Ein Port war offenbar nicht beschränkt. Das bedeutet nicht, dass die Lösung unsicher ist.\n\n"
                "Ich habe NPS gewählt, weil die Kanzlei bereits zwei Domänencontroller betreibt (Tabelle 9).\n")
        with tempfile.TemporaryDirectory() as tmp:
            pfad = Path(tmp) / "doku.md"
            pfad.write_text(text, encoding="utf-8")
            r = json.loads(subprocess.run([sys.executable, str(ROOT / "scripts/check_doc.py"), str(pfad), "--json"],
                                          capture_output=True, text=True).stdout)
        hits = [p["daten"]["treffer"] for p in funde(r, "floskel.")]
        for w in ["soweit sie aus dem projekt hervorgeh", "wirtschaftlichkeit.py", "offenbar", "das bedeutet nicht, dass"]:
            self.assertIn(w, hits)
        self.assertEqual(len(hits), 4, hits)

    def test_techfehler(self):
        r = check("techfehler-doku.md")
        self.assertTrue(any(s["daten"]["berechnet"] == 41 for s in funde(r, "rechnen.summenzeile")), "Zeitplan-Summe 41≠40")
        self.assertTrue(funde(r, "geheimnis."), "Passwort im Klartext")
        hits = " ".join(p["daten"]["treffer"] for p in funde(r, "floskel."))
        for w in ["heutigen digitalen welt", "entscheidende rolle", "vollumfänglich", "zukunftssicher"]:
            self.assertIn(w, hits)

    def test_schwacher_antrag(self):
        r = check("schwacher-antrag.md")
        self.assertTrue(any(s["daten"]["berechnet"] == 37 for s in funde(r, "rechnen.summenzeile")))

    def test_formmaengel(self):
        r = check("gute-doku-formmaengel.md")
        spruenge = " ".join(h["befund"] for h in funde(r, "gliederung.sprung"))
        self.assertIn("2 → 4", spruenge)
        self.assertIn("6 → 8", spruenge)
        self.assertTrue(funde(r, "gliederung.einzelnes_unterkapitel"))
        self.assertTrue(funde(r, "abbildung.ohne_beschriftung"))
        self.assertIn("Abb. 2", " ".join(h["befund"] for h in funde(r, "abbildung.")))
        self.assertEqual(len(funde(r, "platzhalter.")), 1)
        self.assertFalse(funde(r, "rechnen."), "Summe 39 ist korrekt")

    def test_beschriftung_mit_gedankenstrich(self):
        # Word users write "Abbildung 1 - Titel"; all dashes and the colon count as a caption.
        for trenner in (":", " - ", " – ", " — "):
            text = f"# A\n\nSiehe Abbildung 1 und Tabelle 1.\n\nAbbildung 1{trenner}802.1X-Ablauf\n\nTabelle 1{trenner}Kosten\n"
            _, r = doc_text(text)
            self.assertEqual(funde(r, "abbildung.") + funde(r, "tabelle."), [], trenner)
        # A caption is no reference to itself.
        _, r = doc_text("# A\n\nText.\n\nAbbildung 1 - Netzplan\n")
        self.assertEqual(regeln(r), ["abbildung.unreferenziert"])
        # References stay references: mid-sentence with a dash, and a range at the start of a line.
        for satz in ("Das zeigt Abbildung 4 - und zwar deutlich.", "Abbildung 4 - 6 zeigen den Ablauf."):
            _, r = doc_text(f"# A\n\n{satz}\n")
            self.assertEqual(regeln(r), ["abbildung.verweis_ohne_ziel"], satz)

    def test_aufzaehlung_von_abbildungen_ist_ein_verweis(self):
        titel = "".join(f"Abbildung {i}: Bild\n\n" for i in range(1, 5))
        for satz in ("Siehe Abbildung 1 und 2 sowie Abbildungen 3, 4.", "Siehe Abbildungen 1, 2, 3 und 4.",
                     "Siehe Abbildungen 1 bis 4.", "Siehe Abb. 1–4."):
            _, r = doc_text(f"# A\n\n{satz}\n\n{titel}")
            self.assertEqual(regeln(r), [], satz)
        # Clearly plural ranges also report missing targets (not just individual references).
        for satz in ("Siehe Abbildungen 1 bis 3.", "Siehe Abbildungen 1, 2 und 3."):
            _, r = doc_text(f"# A\n\n{satz}\n\nAbbildung 1: Bild\n\nAbbildung 3: Bild\n")
            self.assertEqual(len(funde(r, "abbildung.verweis_ohne_ziel")), 1)
            self.assertIn("Abb. 2", funde(r, "abbildung.verweis_ohne_ziel")[0]["befund"])
        # Neither a quantity nor a chapter number becomes a missing target.
        for satz in ("Abbildung 1 und 3 Server.", "Siehe Abbildung 1, 7.2.2."):
            _, r = doc_text(f"# A\n\n{satz}\n\nAbbildung 1: Bild\n")
            self.assertEqual(regeln(r), [], satz)
        _, r = doc_text("# A\n\nSiehe Abbildung 1, 2.2.\n\nAbbildung 1: Bild\n\nAbbildung 2: Bild\n")
        self.assertEqual(regeln(r), ["abbildung.unreferenziert"])

    def test_bildbeschriftung_ist_kein_verweis_auf_sich_selbst(self):
        self.assertEqual(len(funde(check("doku-acht-abbildungen.md"), "abbildung.unreferenziert")), 6)

    def test_zweistellige_beschriftung_ist_kein_verweis_auf_abbildung_1(self):
        _, r = doc_text("# A\n\nSiehe Abbildung 12 und Tabelle 12.\n\nAbbildung 12: Netzplan\n\nTabelle 12: Kosten\n")
        self.assertEqual(regeln(r), [])

    def test_ki_text(self):
        r = check("ki-text-ohne-nachweise.md")
        behauptungen = [f for f in funde(r, "beleg.") if f["regel"] != "beleg.absatz"]
        self.assertGreaterEqual(len(behauptungen), 3)
        self.assertGreaterEqual(len(funde(r, "floskel.")), 5)

    def test_beispiele_sauber(self):
        for f in (ROOT / "examples").glob("*.md"):
            code, out = doc(f, "--strict")
            self.assertFalse(funde(out, "rechnen."), f.name)
            self.assertFalse(funde(out, "geheimnis."), f.name)


# check_antrag.py does nothing without a chamber; calls that test something else have to name one.
KAMMER = {"check_antrag.py": ("--kammer", "leipzig")}


def antrag(path, *extra):
    """Run check_antrag.py. The chamber is mandatory; tests that are not about it use the one with a catalogue."""
    if "--kammer" not in extra:
        extra = (*KAMMER["check_antrag.py"], *extra)
    p = subprocess.run([sys.executable, str(ROOT / "scripts/check_antrag.py"), str(path), "--json", *extra],
                       capture_output=True, text=True)
    out = json.loads(p.stdout)
    assert out["exit_code"] == p.returncode, "JSON-exit_code muss dem Prozess-Exit-Code entsprechen"
    return p.returncode, out


def doc(path, *extra):
    p = subprocess.run([sys.executable, str(ROOT / "scripts/check_doc.py"), str(path), "--json", *extra],
                       capture_output=True, text=True)
    out = json.loads(p.stdout)
    assert out["exit_code"] == p.returncode, "JSON-exit_code muss dem Prozess-Exit-Code entsprechen"
    return p.returncode, out


def befund_text(r):
    return " ".join(f["befund"] for f in r["befunde"])


def regeln(r):
    """Regel-IDs der Befunde: Tests erkennen Befunde daran, nicht am Wortlaut."""
    return [f["regel"] for f in r["befunde"]]


GOOD = (FIX / "antrag-gut-liste.md").read_text(encoding="utf-8")


class Bericht(unittest.TestCase):
    """Gemeinsamer Ausgabevertrag der Prüfskripte (scripts/_bericht.py)."""

    UMSCHLAG = {"datei", "exit_code", "exit_grund", "profil", "quelle", "befunde"}
    BEFUND = {"regel", "kategorie", "stufe", "gewicht", "zeile", "stelle", "befund", "hinweise"}

    def test_json_umschlag_und_befundform(self):
        laeufe = [antrag(FIX / "schwacher-antrag.md", "--kammer", "allgemein")[1],
                  doc(FIX / "techfehler-doku.md")[1], doc(FIX / "gute-doku-formmaengel.md", "--min-pages", "15")[1]]
        for r in laeufe:
            self.assertLessEqual(self.UMSCHLAG, set(r))
            self.assertEqual(set(r["quelle"]), {"format", "konvertiert", "warnungen"})
            self.assertTrue(r["befunde"])
            for b in r["befunde"]:
                self.assertLessEqual(self.BEFUND, set(b), b)
                self.assertLessEqual(set(b) - self.BEFUND, {"stufe_katalog", "herkunft", "daten"}, b)
                self.assertRegex(b["regel"], r"^[a-z_]+\.[a-z_]+$")
                self.assertEqual(b["regel"].split(".")[0], b["kategorie"])
                self.assertIn(b["gewicht"], ("immer", "strict", "hinweis"))
        self.assertIsNone(laeufe[1]["profil"], "check_doc.py kennt kein Profil")
        self.assertEqual({b["stufe"] for b in laeufe[1]["befunde"]}, {""}, "keine Stufe ohne Beleg")

    def test_bericht_nennt_den_regelstand(self):
        stand = json.loads((ROOT / "profiles" / "profile.json").read_text(encoding="utf-8"))["stand"]
        for skript, datei in (("check_antrag.py", "antrag-gut-liste.md"), ("check_doc.py", "doku-ohne-befund.md")):
            cmd = [sys.executable, str(ROOT / "scripts" / skript), str(FIX / datei), "--kammer", "leipzig"]
            r = json.loads(subprocess.run([*cmd, "--json"], capture_output=True, text=True, encoding="utf-8").stdout)["regelstand"]
            self.assertEqual(r["datum"], stand)
            self.assertRegex(r["sha256"], r"^[0-9a-f]{64}$")
            text = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8").stdout
            self.assertIn(f"Regelstand: {stand}, sha256 {r['sha256'][:16]}", text)

    def test_exit_code_folgt_dem_gewicht(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        from _bericht import Befund, exit_stand
        hinweis, strikt, immer = (Befund("x.y", "t", gewicht=g) for g in ("hinweis", "strict", "immer"))
        self.assertEqual(exit_stand([], True), (0, "ok"))
        self.assertEqual(exit_stand([hinweis], True), (0, "ok"))
        self.assertEqual(exit_stand([hinweis, strikt], False), (0, "ok"))
        self.assertEqual(exit_stand([hinweis, strikt], True), (1, "strict"))
        self.assertEqual(exit_stand([strikt, immer], False), (1, "immer"))

    def test_seitenrahmen_in_deutscher_schreibweise(self):
        datei = FIX / "gute-doku-formmaengel.md"
        self.assertEqual(doc(datei, "--min-pages", "15,5")[1]["befunde"], doc(datei, "--min-pages", "15.5")[1]["befunde"])
        for wert, grund in (("viel", "ist keine lesbare Zahl"), ("0", "muss größer als 0 sein")):
            code, r = doc(datei, "--max-pages", wert)
            self.assertEqual(code, 2)
            self.assertIn(grund, r["fehler"])
        for wert, grund in (("25,5", "ist keine ganze Zahl"), ("viel", "ist keine lesbare Zahl")):
            p = subprocess.run([sys.executable, str(ROOT / "scripts/check_pdf.py"), "x.pdf", "--max-pages", wert, "--json"],
                               capture_output=True, text=True)
            self.assertEqual(p.returncode, 2)
            self.assertIn(grund, json.loads(p.stdout or "{}").get("fehler", p.stderr))

    def test_nichts_geprueft_ist_bei_allen_gleich(self):
        for skript in ("check_antrag.py", "check_doc.py", "check_pdf.py"):
            p = subprocess.run([sys.executable, str(ROOT / "scripts" / skript), "/gibt/es/nicht.pdf", "--json", *KAMMER.get(skript, ())],
                               capture_output=True, text=True)
            self.assertEqual((p.returncode, set(json.loads(p.stdout))), (2, {"exit_code", "fehler"}), skript)
            p = subprocess.run([sys.executable, str(ROOT / "scripts" / skript), "/gibt/es/nicht.pdf", *KAMMER.get(skript, ())],
                               capture_output=True, text=True)
            self.assertEqual(p.returncode, 2, skript)
            self.assertIn("Es wurde nichts geprüft (Exit-Code 2)", p.stderr, skript)


class Markdown(unittest.TestCase):
    """scripts/_markdown.py direkt, ohne Umweg über ein Prüfskript."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / "scripts"))
        import _markdown
        cls.md = _markdown

    def test_zahl_deutsche_schreibweise(self):
        faelle = {"8": 8, "7,5": 7.5, "1.5": 1.5, "1.200": 1200, "1.200,50 €": 1200.5, "ca. 2 h": 2, "2 Std.": 2,
                  "**40**": 40, "-3": -3, "1 890": 1890, "abc": None, "": None, "1.2.3": None, "8 von 10": None}
        faelle.update({"1.2,50": None, "1..200,50": None, "1 890,50": 1890.5, "12 34,50": None})
        for text, erwartet in faelle.items():
            self.assertEqual(self.md.zahl(text), erwartet, text)

    def test_summenart(self):
        faelle = {"Summe": "gesamt", "**Gesamt**": "gesamt", "Σ": "gesamt", "Gesamtkosten": "gesamt",
                  "Zwischensumme": "teil", "Teilsumme Phase 1": "teil", "Gesamttest": None, "Analyse": None}
        for zelle, erwartet in faelle.items():
            self.assertEqual(self.md.summenart(zelle), erwartet, zelle)

    def test_zellen_trennen_nicht_an_maskierten_strichen(self):
        faelle = {r"| RAID 1\|5 | 10 |": ["RAID 1|5", "10"], r"| a | b\|": ["a", "b|"], r"| \|a | b |": ["|a", "b"],
                  "| a | | 4 |": ["a", "", "4"], "| a | |": ["a", ""], "| a | b": ["a", "b"], "|| 4 |": ["", "4"]}
        for zeile, erwartet in faelle.items():
            self.assertEqual(self.md.zellen(zeile), erwartet, zeile)

    def test_zeilen_tabellen_platzhalter(self):
        dok = self.md.aus_text("---\ntitle: T\n---\n# 1 A\n\n| P | h |\n|---|---|\n| x | 2 |\n\n```\n| kein | Tabellenkopf |\n"
                               "[[OFFEN: im Code]]\n```\n\n[[PRUEFEN: zwei\nZeilen]]\n")
        self.assertEqual([z.nr for z in dok.zeilen if z.kopf], [1, 2, 3])
        self.assertEqual([z.nr for z in dok.zeilen if z.code], [10, 11, 12, 13])
        self.assertEqual([(t.kopf, t.zeilen, t.trennzeile) for t in dok.tabellen],
                         [((6, ["P", "h"]), [(8, ["x", "2"])], True)])
        self.assertEqual([(p.zeile, p.typ) for p in dok.platzhalter], [(12, "OFFEN"), (15, "PRÜFEN")])
        self.assertEqual(dok.ohne_code().text.splitlines()[11], "", "Codezeilen geleert, Zeilennummern bleiben")
        self.assertEqual(len(dok.ohne_code().zeilen), len(dok.zeilen))
        kommentiert = self.md.aus_text("a\n<!-- x\ny -->\nb [[OFFEN: z]]\n").ohne_kommentare()
        self.assertEqual(kommentiert.platzhalter[0].zeile, 4)


class CheckAntrag(unittest.TestCase):
    """Befunde, Stufen und Fehlerbehandlung von check_antrag.py (Heuristik, siehe Exit-Code-Vertrag)."""

    def test_antrag_simple_placeholders(self):
        _, report = antrag_text("Gesamt: 40 Stunden\n[[OFFEN: x]] und [TODO y] und TODO: z\n"
                                "<!-- [TODO ignored] -->\n")
        self.assertEqual(report["platzhalter"], [
            {"typ": "OFFEN", "text": "x", "zeile": 2},
            {"typ": "TODO", "text": "y", "zeile": 2},
            {"typ": "TODO", "text": "z", "zeile": 2},
        ])

    def test_listenformat_fehler(self):
        code, r = antrag(FIX / "antrag-listenformat-fehler.md")
        text = befund_text(r)
        self.assertEqual(code, 1)
        self.assertIn("12 h, die Teilaufgaben ergeben 11 h", text)
        stufen = {f["regel"]: f["stufe"] for f in r["befunde"]}
        self.assertEqual(stufen["leeres_feld.abschnitt"], "E", "leeres Feld steht nicht im L-CL-Katalog")
        self.assertEqual(stufen["rechnen.mehrere_summen"], "E")
        self.assertEqual([(f["stelle"], f["zeile"] > 0) for f in r["befunde"] if f["kategorie"] == "leeres_feld"],
                         [("7. Anlagen", True)])
        for regel in ["praesentation.mobilgeraet", "praesentation.netz", "inhalt.testdoku", "inhalt.mengengeruest"]:
            self.assertIn(regel, stufen)
        self.assertEqual(r["gesamt_stunden"], 40)

    def test_regel_ids_sind_stabil_und_wohlgeformt(self):
        for f in (FIX / "antrag-listenformat-fehler.md", FIX / "schwacher-antrag.md", FIX / "antrag-zweifel-umbruch.md"):
            _, r = antrag(f)
            for b in r["befunde"]:
                self.assertRegex(b["regel"], r"^[a-z_]+\.[a-z_]+$")
                self.assertEqual(b["regel"].split(".")[0], b["kategorie"])
                self.assertIsInstance(b["hinweise"], list)
                self.assertTrue(b["zeile"] is None or isinstance(b["zeile"], int))
                self.assertNotRegex(b["stelle"], r"^Zeile \d", "die Zeile steht im Feld zeile")

    def test_stundenrahmen_grenzwerte(self):
        # Rahmen genau erreicht ist erlaubt, schon eine halbe Stunde mehr ist ein Befund (FISI 40 h, FIAE 80 h).
        for beruf, grenze in [("fisi", 40), ("fiae", 80)]:
            for stunden, erwartet in [(grenze, False), (grenze + 0.5, True), (grenze + 1, True)]:
                text = str(stunden).replace(".", ",")
                _, r = antrag_text(f"# Antrag\n\nAnalyse – {text} Stunden\nGesamt: {text} Stunden\n", "--beruf", beruf)
                self.assertEqual("rahmen.ueberschritten" in regeln(r), erwartet, f"{beruf} {text} h")

    # --- Verhalten seit dem gemeinsamen Dokument-Modul (2.0.0) -------------------------
    def test_zeitplan_liste_uneindeutige_stunden(self):
        for hours in ("-5 h", "−5 h", "5-10 h", "5 bis 10 h", "1:30 h", "1/2 h"):
            _, r = antrag_text(f"# Antrag\n\n- Analyse: {hours}\n- Umsetzung: 30 h\n- Test: 5 h\nGesamt: 40 h\n")
            self.assertIn("rechnen.stunden_unlesbar", regeln(r), hours)
            self.assertEqual([p["stunden"] for p in r["phasen"]], [30, 5], hours)
        _, r = antrag_text("# Antrag\n\nAnalyse – 8 h\nUmsetzung - 32 h\nGesamt: 40 h\n")
        self.assertNotIn("rechnen.stunden_unlesbar", regeln(r))
        self.assertEqual([p["stunden"] for p in r["phasen"]], [8, 32])

    def test_tausenderpunkt_in_stunden_faellt_auf(self):
        code, r = antrag_text("# Antrag\n\nAnalyse – 1.200 Stunden\nGesamt: 1.200 Stunden\n")
        self.assertEqual((code, r["gesamt_stunden"]), (1, 1200), "1.200 ist in deutscher Schreibweise 1200, nicht 1,2")
        self.assertIn("rahmen.ueberschritten", regeln(r))
        _, r = antrag_text("# Antrag\n\nAnalyse – 7,5 Stunden\nUmsetzung – 2.5 h\nGesamt: 10 Stunden\n")
        self.assertEqual(([p["stunden"] for p in r["phasen"]], regeln(r).count("rechnen.gesamtsumme")), ([7.5, 2.5], 0))

    def test_zwischensumme_ist_keine_phase(self):
        tab = ("# Antrag\n\n| Phase | Stunden |\n|---|---|\n| Analyse | 8 |\n| Entwurf | 4 |\n| Zwischensumme | 12 |\n"
               "| Umsetzung | 28 |\n| Summe | 40 |\n")
        code, r = antrag_text(tab)
        self.assertEqual((code, r["gesamt_stunden"], [p["text"] for p in r["phasen"]]),
                         (0, 40, ["Analyse", "Entwurf", "Umsetzung"]), befund_text(r))
        code, r = antrag_text("# Antrag\n\nAnalyse – 8 Stunden\nEntwurf – 4 Stunden\nZwischensumme: 12 Stunden\n"
                              "Umsetzung – 28 Stunden\nGesamt: 40 Stunden\n")
        self.assertEqual((code, len(r["phasen"]), len(r["gesamtzeilen"])), (0, 3, 1), befund_text(r))

    def test_kostenzeile_ist_keine_phase(self):
        # A cost line with hours is a calculation, not an entry of the time plan.
        def antrag(zeile, umsetzung=20, ende="| **Summe** | **40** |\n"):
            return antrag_text("# Antrag\n\n## 4.5 Wirtschaftlichkeit\n\n" + zeile + "\n\n## 5. Zeitplanung\n\n"
                               f"| Phase | Stunden |\n|---|---|\n| Analyse | 20 |\n| Umsetzung | {umsetzung} |\n" + ende)

        for zeile in ("- Personalkosten des Administrators: 65 €/h (N4), Stundenzahl geplant 6 h (Annahme)",
                      "- Administrator: 6 h × 65 €/h = 390 €",
                      "- Prüfling: 40 h à 25 EUR",
                      "### Personal\n\n- Administrator: 6 h × 65 €/h",
                      "- Summe: 46 h = 1.390 €"):
            for ende in ("| **Summe** | **40** |\n", "\nGesamt: 40 h\n"):
                code, r = antrag(zeile, ende=ende)
                self.assertEqual((code, r["gesamt_stunden"], [p["text"] for p in r["phasen"]]),
                                 (0, 40, ["Analyse", "Umsetzung"]), zeile + befund_text(r))
            # Without a total row the cost line must not hide that the plan is over the limit.
            _, r = antrag(zeile, umsetzung=24, ende="")
            self.assertEqual(r["gesamt_stunden"], 44, zeile)
            self.assertIn("rahmen.ueberschritten", regeln(r), zeile)

    def test_personalkosten_ohne_ueberschrift_sind_keine_phase(self):
        # Text from PDF or Word may come without Markdown headings.
        code, r = antrag_text("# Antrag\n\nWirtschaftlichkeit\n\n- Personalkosten: 6 h à 65 €\n\n"
                              "Zeitplanung\n\nAnalyse – 8 Stunden\nUmsetzung – 32 Stunden\nGesamt: 40 Stunden\n")
        self.assertEqual((code, [p["stunden"] for p in r["phasen"]]), (0, [8, 32]), befund_text(r))

    def test_phasen_rund_um_kosten_zaehlen_weiter(self):
        # Words about costs, or money inside the time plan, do not turn a phase into a cost line.
        code, r = antrag_text("# Antrag\n\n## 4. Wirtschaftlichkeit\n\n- Administrator: 6 h × 65 €/h\n\n## 5. Zeitplanung\n\n"
                              "- Kosten-Nutzen-Analyse (4 h)\n- Personalkosten ermitteln (2 h)\n"
                              "- Analyse (8 h, 200 €)\n- Umsetzung (26 h)\n\nGesamt: 40 Stunden\n")
        self.assertEqual((code, [p["stunden"] for p in r["phasen"]]), (0, [4, 2, 8, 26]), befund_text(r))
        # The document title is no section: "costs" in the topic must not affect the whole plan.
        code, r = antrag_text("# Senkung der Druckkosten\n\n## 5. Zeitplanung\n\n- Analyse (8 h, 200 €)\n- Umsetzung (32 h)\n\nGesamt: 40 h\n")
        self.assertEqual((code, [p["stunden"] for p in r["phasen"]]), (0, [8, 32]), befund_text(r))

    def test_codeblock_ist_kein_antragstext(self):
        text = ("# Antrag\n\nAnalyse – 8 Stunden\nUmsetzung – 32 Stunden\n\n```\nbackup --keep 12 Stunden\n"
                "Test – 5 Stunden\n```\n\nGesamt: 40 Stunden\n")
        code, r = antrag_text(text)
        self.assertEqual((code, [p["stunden"] for p in r["phasen"]]), (0, [8, 32]), befund_text(r))

    def test_jede_regel_nennt_ihre_herkunft(self):
        erlaubt = {"rechnen": {"arithmetik"}, "rahmen": {"verordnung", "kammervorgabe"}, "inhalt": {"prueferpraxis", "kammervorgabe"},
                   "praesentation": {"prueferpraxis"}, "text": {"prueferpraxis", "heuristik"}, "leeres_feld": {"heuristik"}}
        gesehen = set()
        for f in (FIX / "antrag-listenformat-fehler.md", FIX / "schwacher-antrag.md", FIX / "antrag-fiae-70h.md"):
            for b in antrag(f)[1]["befunde"]:
                self.assertIn(b["herkunft"], erlaubt[b["kategorie"]], b)
                gesehen.add(b["kategorie"])
        self.assertGreaterEqual(gesehen, {"rechnen", "rahmen", "inhalt", "praesentation"})

    def test_puffer_stimmig(self):
        _, r = antrag(FIX / "antrag-listenformat-fehler.md")
        self.assertNotIn("rechnen.gesamtsumme", regeln(r))

    def test_tabelle_summe(self):
        code, r = antrag(FIX / "schwacher-antrag.md")
        self.assertEqual(code, 1)
        self.assertTrue(any("ergeben 37 h" in f["befund"] for f in r["befunde"]))

    # --- berechtigte Anträge dürfen nichts Schwerwiegendes auslösen ---------------------
    def test_gute_antraege_ohne_befund(self):
        for f in [FIX / "antrag-gut-liste.md", FIX / "antrag-gut-nummeriert.md",
                  ROOT / "examples" / "beispiel-4-projektantrag-logging.md"]:
            for extra in ([], ["--strict"]):
                code, r = antrag(f, *extra)
                self.assertEqual(code, 0, f"{f.name} {extra}: {r['befunde']}")
                self.assertEqual(r["befunde"], [], f.name)

    def test_unter_rahmen_ist_kein_fehler(self):
        for f, h in [(FIX / "antrag-gut-liste.md", 38), (FIX / "antrag-gut-nummeriert.md", 38)]:
            _, r = antrag(f)
            self.assertEqual(r["gesamt_stunden"], h)
            self.assertFalse([b for b in r["befunde"] if b["kategorie"] == "rahmen"])

    def test_profil_und_rahmen_parameter(self):
        code, r = antrag(FIX / "antrag-gut-liste.md", "--max-stunden", "30")
        self.assertEqual(code, 1)
        self.assertIn("überschreitet den Rahmen von 30 h", befund_text(r))
        self.assertIn("IHK zu Leipzig", r["profil"])
        code, r = antrag(ROOT / "examples" / "beispiel-4-projektantrag-logging.md", "--max-stunden", "80")
        self.assertEqual(code, 0)
        txt = subprocess.run([sys.executable, str(ROOT / "scripts/check_antrag.py"), str(FIX / "antrag-gut-liste.md"),
                              "--kammer", "leipzig"],
                             capture_output=True, text=True).stdout
        self.assertIn("Profil: FISI, IHK zu Leipzig", txt)
        self.assertIn("NICHT „Antrag bestanden“", txt)

    # --- Exit-Code-Vertrag: je Befundkategorie --------------------------------------------
    def _variant(self, old, new, *extra):
        self.assertIn(old, GOOD)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.md"
            p.write_text(GOOD.replace(old, new), encoding="utf-8")
            return antrag(p, *extra)

    def test_exit_rechnen(self):
        for extra in ([], ["--strict"]):
            code, r = self._variant("Analyse – 6 Stunden", "Analyse – 7 Stunden", *extra)
            self.assertEqual(code, 1)
            self.assertTrue([f for f in r["befunde"] if f["kategorie"] == "rechnen" and f["stufe"] == "P-H"])

    def test_exit_rahmen_keine_stunden(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.md"
            p.write_text("# Antrag\n\nUmfangreiches Projekt ohne Stundenangaben mit Abgrenzung, Schnittstellen, Alternativen.\n", encoding="utf-8")
            code, r = antrag(p)
            self.assertEqual(code, 1)
            self.assertTrue([f for f in r["befunde"] if f["kategorie"] == "rahmen" and f["stufe"] == "P-A"])

    def test_exit_rahmen_ueberschritten(self):
        p = FIX / "antrag-zu-lang.md"
        p.write_text("# Antrag\n\nPhase A – 30 Stunden\n\n- Aufgabe (30 h)\n\nPhase B – 20 Stunden\n\n- Aufgabe (20 h)\n\nGesamt: 50 Stunden\n", encoding="utf-8")
        try:
            code, r = antrag(p)
            self.assertEqual(code, 1)
            self.assertTrue(any(f["stufe"] == "P-A" and f["regel"] == "rahmen.ueberschritten" for f in r["befunde"]))
        finally:
            p.unlink()

    def test_exit_inhalt_nur_strict(self):
        # Rechnung stimmt, Inhaltsthemen fehlen: P-H-Befunde der Kategorie inhalt
        mini = "# Antrag\n\nAnalyse – 10 Stunden\n\n- Aufgabe (10 h)\n\nGesamt: 10 Stunden\n"
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "a.md"
            p.write_text(mini, encoding="utf-8")
            code, r = antrag(p)
            self.assertEqual(code, 0, "Inhaltsbefunde ändern den Exit-Code nur mit --strict")
            self.assertTrue([f for f in r["befunde"] if f["kategorie"] == "inhalt" and f["stufe"] == "P-H"])
            code, r = antrag(p, "--strict")
            self.assertEqual(code, 1)

    def test_exit_praesentation_nur_strict(self):
        old = "Eigener Laptop mit HDMI-Anschluss"
        code, r = self._variant(old, "Smartphone für die Vorführung, Eigener Laptop mit HDMI-Anschluss")
        self.assertEqual(code, 0)
        self.assertTrue([f for f in r["befunde"] if f["kategorie"] == "praesentation" and f["stufe"] == "P-H"])
        code, _ = self._variant(old, "Smartphone für die Vorführung, Eigener Laptop mit HDMI-Anschluss", "--strict")
        self.assertEqual(code, 1)

    def test_exit_text_nur_strict(self):
        old = "externes Kundenprojekt"
        code, r = self._variant(old, "externes externes Kundenprojekt")
        self.assertEqual(code, 0)
        self.assertTrue([f for f in r["befunde"] if f["kategorie"] == "text" and f["stufe"] == "P-H"])
        code, _ = self._variant(old, "externes externes Kundenprojekt", "--strict")
        self.assertEqual(code, 1)

    def test_exit_stufe_e_nie(self):
        # leeres Feld (E) und Zweifel/ODER (E): auch mit --strict kein Exit 1
        for extra in ([], ["--strict"]):
            code, r = self._variant("## 6. Anlagen", "## 6. Leeres Feld\n\n## 6b. Anlagen", *extra)
            self.assertEqual(code, 0)
            self.assertTrue([f for f in r["befunde"] if f["kategorie"] == "leeres_feld" and f["stufe"] == "E"])
            code, r = self._variant("externes Kundenprojekt", "externes Kundenprojekt (offen ODER intern?)", *extra)
            self.assertEqual(code, 0)
            self.assertTrue([f for f in r["befunde"] if f["stufe"] == "E" and f["kategorie"] == "text"])

    # --- Eingabeformate und Fehlerbehandlung (Exit 2) --------------------------------------
    def test_exit2_eingabefehler(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "bad.md").write_bytes(b"\xff\xfe\x00 kein utf8 \xff")
            (d / "x.xyz").write_text("Text", encoding="utf-8")
            (d / "kaputt.docx").write_bytes(b"das ist keine docx-Datei")
            (d / "kaputt.pdf").write_bytes(b"%PDF-1.4 abgeschnitten")
            for name, wort in [("fehlt.md", "nicht gefunden"), ("bad.md", "UTF-8"), ("x.xyz", "nicht unterstützt"),
                               ("kaputt.docx", "pandoc"), ("kaputt.pdf", "pdftotext")]:
                p = subprocess.run([sys.executable, str(ROOT / "scripts/check_antrag.py"), str(d / name), "--kammer", "leipzig"],
                                   capture_output=True, text=True)
                self.assertEqual(p.returncode, 2, name)
                self.assertIn(wort, p.stderr, name)
                self.assertIn("nichts geprüft", p.stderr, name)
                q = subprocess.run([sys.executable, str(ROOT / "scripts/check_antrag.py"), str(d / name), "--json", "--kammer", "leipzig"],
                                   capture_output=True, text=True)
                self.assertEqual(q.returncode, 2)
                self.assertEqual(json.loads(q.stdout)["exit_code"], 2)

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_docx_eingabe(self):
        with tempfile.TemporaryDirectory() as d:
            docx = Path(d) / "b4.docx"
            subprocess.run(["pandoc", str(ROOT / "examples/beispiel-4-projektantrag-logging.md"), "-o", str(docx)], check=True)
            code, r = antrag(docx)
            self.assertEqual(code, 0)
            self.assertEqual(r["gesamt_stunden"], 40)
            self.assertTrue(r["quelle"]["konvertiert"])
            self.assertEqual(r["quelle"]["format"], "DOCX")
            self.assertTrue(any("Tabellen" in w for w in r["quelle"]["warnungen"]))
            fehler = Path(d) / "f.docx"
            subprocess.run(["pandoc", str(FIX / "antrag-listenformat-fehler.md"), "-o", str(fehler)], check=True)
            code, r = antrag(fehler)
            self.assertEqual(code, 1)

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_pdf_eingabe(self):
        with tempfile.TemporaryDirectory() as d:
            pdf = Path(d) / "gut.pdf"
            r = export(FIX / "antrag-gut-liste.md", "pdf", pdf)
            if r.returncode != 0:
                self.skipTest("PDF-Erzeugung nicht möglich: " + r.stderr[:120])
            code, res = antrag(pdf)
            self.assertEqual(res["quelle"]["format"], "PDF")
            self.assertTrue(any("Fließtext" in w for w in res["quelle"]["warnungen"]))
            self.assertEqual(res["gesamt_stunden"], 38)
            self.assertEqual(code, 0, res["befunde"])


class CheckDocFormate(unittest.TestCase):
    """Eingabeformate und Exit-Code-Vertrag von check_doc.py."""

    def test_exit_vertrag(self):
        code, r = doc(FIX / "techfehler-doku.md")
        self.assertEqual(code, 0, "Befunde ändern den Exit-Code ohne --strict nicht")
        code, r = doc(FIX / "techfehler-doku.md", "--strict")
        self.assertEqual(code, 1, "Geheimnis im Klartext + --strict")
        code, r = doc(FIX / "gute-doku-formmaengel.md", "--strict")
        self.assertEqual(code, 1, "ein offener Platzhalter + --strict")
        code, r = doc(ROOT / "examples/beispiel-1-backup-pbs.md", "--strict")
        self.assertEqual(code, 0)

    def test_exit2(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "x.xyz").write_text("Text", encoding="utf-8")
            (d / "kaputt.pdf").write_bytes(b"%PDF-1.4 abgeschnitten")
            for name in ["fehlt.md", "x.xyz", "kaputt.pdf"]:
                p = subprocess.run([sys.executable, str(ROOT / "scripts/check_doc.py"), str(d / name)],
                                   capture_output=True, text=True)
                self.assertEqual(p.returncode, 2, name)
                self.assertIn("nichts geprüft", p.stderr)

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_docx(self):
        with tempfile.TemporaryDirectory() as d:
            docx = Path(d) / "t.docx"
            subprocess.run(["pandoc", str(FIX / "techfehler-doku.md"), "-o", str(docx)], check=True)
            code, r = doc(docx)
            self.assertEqual(code, 0)
            self.assertTrue(r["quelle"]["konvertiert"])
            self.assertTrue(funde(r, "geheimnis."), "Klartext-Passwort auch nach DOCX-Konvertierung gefunden")

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_docx_platzhalter(self):
        # pandoc schreibt [[OFFEN: …]] als \[\[OFFEN: …\]\]; die Prüfung muss die Platzhalter trotzdem finden.
        with tempfile.TemporaryDirectory() as d:
            md, docx = Path(d) / "t.md", Path(d) / "t.docx"
            md.write_text("# Projekt\n\nAufwand [[OFFEN: Stunden]] und [[QUELLE: Hersteller]].\n", encoding="utf-8")
            subprocess.run(["pandoc", str(md), "-o", str(docx)], check=True)
            _, r = doc(docx)
            self.assertEqual(len(funde(r, "platzhalter.")), 2)

    def test_umgewandelter_text(self):
        # Text, den die Web-Version schon aus DOCX/PDF umgewandelt hat, gilt als konvertiert.
        with tempfile.TemporaryDirectory() as d:
            for fmt in ("DOCX", "PDF"):
                p = Path(d) / f"t.{fmt.lower()}.md"
                p.write_text(f"<!-- fisi:umgewandelt {fmt} -->\n# Projekt\n\nOffen [[OFFEN: Zahl]].\n", encoding="utf-8")
                _, r = doc(p)
                self.assertEqual(r["quelle"]["format"], fmt)
                self.assertTrue(r["quelle"]["konvertiert"])
                self.assertEqual(len(r["quelle"]["warnungen"]), 2 if fmt == "PDF" else 1)
                self.assertEqual([b["zeile"] for b in funde(r, "platzhalter.")], [4], "Zeilen zählen ab der gespeicherten Datei")
            # Without headings the parts cannot be checked; the report says so instead of staying silent.
            for fmt, erwartet in (("PDF", True), ("DOCX", False)):
                p = Path(d) / f"ohne.{fmt.lower()}.md"
                p.write_text(f"<!-- fisi:umgewandelt {fmt} -->\nProjektdokumentation\n\n1 Einleitung\n\nText.\n", encoding="utf-8")
                _, r = doc(p)
                self.assertEqual(any("Administratordokumentation" in w for w in r["quelle"]["warnungen"]), erwartet, fmt)
                self.assertEqual(funde(r, "teil."), [])
            p = Path(d) / "mitten.md"
            p.write_text("# Projekt\n<!-- fisi:umgewandelt PDF -->\nText\n", encoding="utf-8")
            _, r = doc(p)
            self.assertFalse(r["quelle"]["konvertiert"], "nur am Dateianfang")

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_pdf(self):
        with tempfile.TemporaryDirectory() as d:
            pdf = Path(d) / "t.pdf"
            r = export(FIX / "techfehler-doku.md", "pdf", pdf)
            if r.returncode != 0:
                self.skipTest("PDF-Erzeugung nicht möglich: " + r.stderr[:120])
            code, res = doc(pdf)
            self.assertEqual(code, 0)
            self.assertEqual(res["quelle"]["format"], "PDF")
            self.assertTrue(funde(res, "geheimnis."))


class Wirtschaftlichkeit(unittest.TestCase):
    def test_amort(self):
        self.assertIn("10,00 Monate", wirt("amort", "--investition", "3710", "--einsparung", "385", "--laufend", "14.02"))

    def test_amort_genau_auf_periodengrenze(self):
        # 439,10 / (188,90 - 144,99) ist genau 10; mit float wurde daraus 10.000000000000002 und Monat 11.
        aus = wirt("amort", "--investition", "439,10", "--einsparung", "188,90", "--laufend", "144,99")
        self.assertIn("→ ab Monat 10 positiv", aus)
        self.assertIn("| 10 | 439,10 € | 0,00 € |", aus)

    def test_keine_amortisation(self):
        self.assertIn("Keine monetäre Amortisation", wirt("amort", "--investition", "1000", "--einsparung", "10", "--laufend", "20"))

    def test_nwa(self):
        out = wirt("nwa", str(ROOT / "examples/beispiel1-nwa.csv"))
        self.assertIn("**8,40**", out)
        self.assertIn("**6,85**", out)

    def test_nwa_gewichte(self):
        p = FIX / "nwa-falsch.csv"
        p.write_text("Kriterium;Gewicht;A;B\nX;50;5;6\nY;40;7;3\n", encoding="utf-8")
        try:
            r = subprocess.run([sys.executable, str(ROOT / "scripts/wirtschaftlichkeit.py"), "nwa", str(p)],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 2)
            self.assertIn("90", r.stderr)
        finally:
            p.unlink()

    def test_nwa_gewichtssumme_grenzwerte(self):
        # 100 ist die einzige gültige Summe; 99 und 101 werden mit Exit 2 abgelehnt.
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "nwa.csv"
            for zweites, code in [(50, 0), (49, 2), (51, 2)]:
                p.write_text(f"Kriterium;Gewicht;A;B\nX;50;5;6\nY;{zweites};7;3\n", encoding="utf-8")
                self.assertEqual(wirt_roh("nwa", str(p)).returncode, code, f"Summe {50 + zweites}")

    def test_mengengeruest_kennt_endgeraete_und_switches(self):
        self.assertIn("inhalt.mengengeruest", regeln(antrag_text("Projekt ohne Zahlen zum Umfang.")[1]))
        for satz in ["Der Standort hat 38 Endgeräte.", "Betroffen sind 5 Switches.", "Die Firma hat 18 Beschäftigte."]:
            self.assertNotIn("inhalt.mengengeruest", regeln(antrag_text(satz)[1]), satz)

    def test_pdf_unterminated_placeholders(self):
        # Run separately so a quadratic regression cannot stall the suite.
        probe = """
import check_pdf
page = ("[[OFFEN: [TODO " * 40000) + "TODO: XXX ???"
print(list(check_pdf.placeholders(page)))
"""
        result = subprocess.run([sys.executable, "-c", probe], cwd=ROOT / "scripts",
                                capture_output=True, text=True, timeout=5, check=True)
        self.assertEqual(result.stdout.strip(), "['TODO:', '???']")

    def test_pdf_placeholder_boundaries(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import check_pdf
        page = "[[OFFEN: missing [TODO fix] [[OFFEN: TODO: XXX]] [TODO next] ??? [TODO: missing"
        self.assertEqual(list(check_pdf.placeholders(page)),
                         ["[TODO fix]", "[[OFFEN: TODO: XXX]]", "[TODO next]", "???", "TODO:"])

    def test_pdf_placeholder_kinds(self):
        # Every marker of the skill counts in the PDF, with or without text; runs of X are redactions (#83).
        sys.path.insert(0, str(ROOT / "scripts"))
        import check_pdf
        page = ("[[OFFEN]] [[NACHWEIS: Screenshot\n MDM]] [[QUELLE: a]] [[PRÜFEN]] [[PRUEFEN: b]] [[TODO: c]] "
                "Kunde XXX, ID XXXXXXXX [[OFFENBAR]] [[NACHWEISE]]")
        self.assertEqual(list(check_pdf.placeholders(page)),
                         ["[[OFFEN]]", "[[NACHWEIS: Screenshot\n MDM]]", "[[QUELLE: a]]", "[[PRÜFEN]]",
                          "[[PRUEFEN: b]]", "[TODO: c]"])

    def test_pdf_placeholder_page_break_boundaries(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import check_pdf

        def pages(*bodies):
            return [f"Kopf\n\n{body}\n\nFuß   Seite {n} von 9\n" for n, body in enumerate(bodies, 1)]

        cases = {
            "unclosed marker, complete one on the next page":
                (pages("[[QUELLE: a", "Text [[OFFEN: b]]"), [(2, "[[OFFEN: b]]")]),
            "unclosed marker, reference on the next page": (pages("[TODO a", "Text [1]"), []),
            "markers inside the split one": (pages("[[OFFEN: ??? a", "TODO: b]] ???"),
                                            [(1, "[[OFFEN: ??? a TODO: b]]"), (2, "???")]),
            "repeated edge lines that open and close": (pages("[[QUELLE: a", "b]]", "[[QUELLE: a", "b]]"),
                                                        [(1, "[[QUELLE: a b]]"), (3, "[[QUELLE: a b]]")]),
            "no header or footer": (["Text [[QUELLE: a\n", "b]] Text\n"], [(1, "[[QUELLE: a b]]")]),
            "marker in the footer": (["Text\n\n[[OFFEN: Name]]\n"] * 2, [(1, "[[OFFEN: Name]]"), (2, "[[OFFEN: Name]]")]),
            "empty page": (["[[QUELLE: a\n", "", "b]]\n"], []),
        }
        for name, (given, expected) in cases.items():
            with self.subTest(name):
                self.assertEqual(check_pdf.page_placeholders(given), expected)

    def test_pdf_placeholder_hyphenated_keyword(self):
        """The typesetter may hyphenate the keyword itself, also in a table cell or at a page break."""
        sys.path.insert(0, str(ROOT / "scripts"))
        import check_pdf
        cases = {
            "running text": (["hat [[OF\u00ad\nFEN: Modell]]. Text"], [(1, "[[OFFEN: Modell]]")]),
            "indented": (["hat [[QUEL\u00ad\n     LE: Learn]] Text"], [(1, "[[QUELLE: Learn]]")]),
            "hard hyphen": (["[[NACH-\nWEIS: Foto]]"], [(1, "[[NACHWEIS: Foto]]")]),
            "table cell": (["A6  Foto [[NACH\u00ad      4.3\n         WEIS]]\n A7  Plan"], [(1, "[[NACHWEIS]]")]),
            "second column": (["A6 lang   [[NACH\u00ad   4.3\n   Text   WEIS]]"], [(1, "[[NACHWEIS]]")]),
            "TODO": (["[TO\u00ad\nDO Ort] TO\u00ad\nDO: Zeit"], [(1, "[TODO Ort]"), (1, "TODO:")]),
            "page break": (["Kopf\n\nhat [[QUEL\u00ad\n\nSeite 1\n", "Kopf\n\nLE: Learn]] Text\n\nSeite 2\n"],
                           [(1, "[[QUELLE: Learn]]")]),
            "other words": (["[[OF\u00ad\nFENBAR]] [[QUEL\u00ad\nText]] TO\u00ad\nDOS:"], []),
        }
        for name, (given, expected) in cases.items():
            with self.subTest(name):
                self.assertEqual(check_pdf.page_placeholders(given), expected)

    def test_pdf_wortabgleich_trennung(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import check_pdf
        # A word broken in capitals must not swallow the lines after it.
        pdf = "Text [[QUEL\u00ad\nLE: Microsoft Learn]]. Ursache war die Liste.\nDas Konto fehlte.\nnoch ein Satz\n"
        soll = check_pdf.quelle_woerter("Text [[QUELLE: Microsoft Learn]]. Ursache war die Liste.\nDas Konto fehlte.\nnoch ein Satz\n")
        self.assertEqual(check_pdf.fehlende_woerter(soll, [pdf]), {})
        # A page break inside a lowercase word: footer and an uppercase header are skipped.
        pdf = "Die Netz\u00ad\nIHK Projektdokumentation\nSeite 3 von 9\nwerkdose ist gepatcht.\n"
        soll = check_pdf.quelle_woerter("Die Netzwerkdose ist gepatcht.")
        self.assertEqual(check_pdf.fehlende_woerter(soll, [pdf]), {})
        # A compound after a digit reads the same whether or not the PDF breaks the line there.
        soll = check_pdf.quelle_woerter(check_pdf.einheit_abtrennen("bereits 802.1X-fähig, Dauer 4h"))
        for pdf in ["bereits 802.1X-\n    fähig, Dauer 4 h", "bereits 802.1X-fähig, Dauer 4h"]:
            self.assertEqual(check_pdf.fehlende_woerter(soll, [pdf]), {}, pdf)

    def test_dezimalkomma_auf_der_kommandozeile(self):
        self.assertIn("8,88 Monate", wirt("amort", "--investition", "1.055", "--einsparung", "166,25", "--laufend", "47,50"))
        self.assertIn("504,58 €", wirt("strom", "--watt", "180", "--preis", "0,32"))
        self.assertIn("512,46 €", wirt("strom", "--watt", "180", "--preis", "0.325"))

    def test_kosten_menge_mal_preis(self):
        self.assertIn("| 3 × 90,00 € | 270,00 € |", wirt("kosten", "--posten", "Einsätze:3*90"))

    def test_kosten_unlesbarer_posten_bricht_ab(self):
        r = wirt_roh("kosten", "--posten", "X:12 Stück")
        self.assertEqual(r.returncode, 2)

    def test_kosten(self):
        self.assertIn("3.710,00 €", wirt("kosten", "--posten", "P:40h*15", "M:4h*55", "HW:2890"))


def antrag_text(text, *extra):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "a.md"
        f.write_text(text, encoding="utf-8")
        return antrag(f, *extra)


def wirt_roh(*args):
    return subprocess.run([sys.executable, str(ROOT / "scripts/wirtschaftlichkeit.py"), *args],
                          capture_output=True, text=True)


class RechnerZahlen(unittest.TestCase):
    """F08/F09/D: TCO-Schlüssel, Nutzwert-Gewichte und deutsche Zahlen in der Amortisation."""

    def test_tco_leerzeichen_aendern_nichts(self):
        eng = wirt("tco", "--jahre", "5", "--alt", "X:einmalig=5000,jaehrlich=1200")
        weit = wirt("tco", "--jahre", "5", "--alt", "X:einmalig=5000, jaehrlich=1200")
        mitte = wirt("tco", "--jahre", "5", "--alt", " X : einmalig = 5000 , jaehrlich = 1200 ")
        self.assertIn("11.000,00 €", eng)
        self.assertEqual(eng, weit)
        self.assertEqual(eng, mitte)

    def test_tco_unbekannte_und_doppelte_schluessel(self):
        for spec, wort in (("X:einmalig=5000,jaerlich=1200", "jaerlich"),
                           ("X:einmalig=5000,einmalig=1,jaehrlich=1", "einmalig"),
                           ("X:jaehrlich=1,jährlich=2", "jährlich")):
            p = wirt_roh("tco", "--jahre", "5", "--alt", spec)
            self.assertEqual(p.returncode, 2, spec)
            self.assertIn(wort, p.stderr, spec)
            self.assertNotIn("Traceback", p.stderr, spec)

    def test_kaufmaennisch_gerundet_und_zeilen_gehen_auf(self):
        self.assertIn("| A | Betrag | 1,01 € |", wirt("kosten", "--posten", "A:1,005"))
        aus = wirt("kosten", "--posten", "A:1,005", "B:1,005", "C:0,5h*0,01")
        self.assertIn("| 0,5 h × 0,01 € | 0,01 € |", aus)
        self.assertIn("**2,03 €**", aus, "die Summe zählt die angezeigten Beträge")
        self.assertIn("= 0,13 € pro Jahr", wirt("strom", "--watt", "1000", "--stunden", "1", "--preis", "0,125"))
        self.assertIn("| 1,01 € | 2,68 € | 9,05 € |", wirt("tco", "--jahre", "3", "--alt", "A:einmalig=1,005,jaehrlich=2,675"))
        aus = wirt("amort", "--investition", "1,005", "--einsparung", "1,005")
        self.assertIn("Investition: 1,01 €", aus)
        self.assertNotIn("-0,00", aus)
        aus = self.nwa_roh("Kriterium;Gewicht;A;B\nX;1;4,5;1\nY;99;1;1\n").stdout
        self.assertIn("| X | 1 % | 4,5 / 0,05 |", aus)
        self.assertIn("1.234.567.890.123,46 €", wirt("kosten", "--posten", "A:1234567890123,455"))

    def test_negative_eingaben_werden_abgewiesen(self):
        for args in (["amort", "--investition=-500", "--einsparung", "100"], ["amort", "--investition", "500", "--einsparung=-100"],
                     ["amort", "--investition", "500", "--einsparung", "100", "--laufend=-5"],
                     ["strom", "--watt=-100", "--preis", "0,3"], ["strom", "--watt", "100", "--preis=-0,3"],
                     ["strom", "--watt", "100", "--preis", "0,3", "--stunden=-1"],
                     ["tco", "--jahre=-3", "--alt", "A:einmalig=1"], ["tco", "--jahre", "0", "--alt", "A:einmalig=1"],
                     ["tco", "--jahre", "3", "--alt", "A:einmalig=-1"], ["tco", "--jahre", "3", "--alt", "A:einmalig=1,jaehrlich=-2"],
                     ["kosten", "--posten", "A:100", "Gutschrift:-20"],
                     ["kosten", "--posten", "A:100", "Gutschrift:-0,001"]):
            p = wirt_roh(*args)
            self.assertEqual((p.returncode, p.stdout), (2, ""), args)
            self.assertNotIn("Traceback", p.stderr, args)
        self.assertIn("Betrag des Postens abziehen", p.stderr)
        self.assertIn("Keine monetäre Amortisation", wirt("amort", "--investition", "0", "--einsparung", "0"))

    def test_tco_dezimalkomma(self):
        for spec in ("A:einmalig=100,jaehrlich=1200,50", "A: jaehrlich = 1200,50 , einmalig = 100,00", "A:einmalig=100,jährlich=1.200,50"):
            self.assertIn("| A | 100,00 € | 1.200,50 € | 2.501,00 € |", wirt("tco", "--jahre", "2", "--alt", spec), spec)
        for spec in ("A:einmalig=1,2,3", "A:einmalig=100,quatsch", "A:einmalig=1=2"):
            self.assertEqual(wirt_roh("tco", "--jahre", "2", "--alt", spec).returncode, 2, spec)

    def nwa_roh(self, inhalt):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "n.csv"
            f.write_text(inhalt, encoding="utf-8")
            return wirt_roh("nwa", str(f))

    def test_nwa_gewichte_muessen_positiv_sein_und_100_ergeben(self):
        for inhalt in ("Kriterium;Gewicht;A;B\nX;110;5;6\nY;-10;7;3\n",
                       "Kriterium;Gewicht;A;B\nX;30;5;6\nY;30;7;3\n",
                       "Kriterium;Gewicht;A;B\nX;100;5;6\nY;0;7;3\n"):
            p = self.nwa_roh(inhalt)
            self.assertEqual(p.returncode, 2, inhalt)
            self.assertIn("Gewicht", p.stderr, inhalt)
            self.assertNotIn("Höchster Nutzwert", p.stdout, inhalt)
            self.assertNotIn("Nutzwert**", p.stdout, inhalt)

    def test_nwa_gleichstand_bei_50_50(self):
        p = self.nwa_roh("Kriterium;Gewicht;A;B\nX;50;5;5\nY;50;7;7\n")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("Gleichstand", p.stdout)

    def test_alle_ausgaben_deutsch(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "n.csv"
            f.write_text("Kriterium;Gewicht;A;B\nX;33,5;6;8\nY;66,5;9,5;6\n", encoding="utf-8")
            aus = wirt("nwa", str(f))
        self.assertIn("| X | 33,5 % | 6 / 2,01 | 8 / 2,68 |", aus)
        self.assertIn("| Y | 66,5 % | 9,5 / 6,32 | 6 / 3,99 |", aus)
        self.assertIn("Höchster Nutzwert: A (8,33)", aus)
        self.assertNotRegex(aus, r"\d\.\d")
        self.assertIn("× 0,30 €/kWh = 262,80 €", wirt("strom", "--watt", "100", "--preis", "0.3"))
        self.assertIn("× 0,325 €/kWh", wirt("strom", "--watt", "100", "--preis", "0,325"))
        self.assertIn("1,5 h", wirt("strom", "--watt", "100", "--stunden", "1,5", "--preis", "0,3"))
        self.assertIn("| 2,5 h × 15,00 € |", wirt("kosten", "--posten", "A:2,5h*15"))

    def test_amort_zahlen_deutsch(self):
        aus = wirt("amort", "--investition", "3710", "--einsparung", "385")
        self.assertIn("Amortisationsdauer: 9,64 Monate (Formel: 3.710,00 / (385,00 - 0,00))", aus)
        self.assertNotIn("9.64", aus)
        self.assertIn("→ ab Monat 10 positiv", aus)

    def test_strom_komma_und_punkt_gleich(self):
        a = wirt("strom", "--watt", "100", "--preis", "0,30")
        self.assertEqual(a.split("=")[-1], wirt("strom", "--watt", "100", "--preis", "0.30").split("=")[-1])
        self.assertIn("262,80 €", a)


class AuditBefunde(unittest.TestCase):
    """Regressionen aus SKILL-AUDIT.md (02.12.2026), Maßnahmen P0-1 bis P0-6 und P1-6."""

    # --- check_antrag.py: keine Fehlalarme an eigenen Vorlagen (P0-5) --------------------
    def test_vorlage_antrag_ohne_fehlalarm(self):
        _, r = antrag(ROOT / "templates" / "ihk-projektantrag.md")
        kats = [f["kategorie"] for f in r["befunde"]]
        self.assertNotIn("praesentation", kats, befund_text(r))
        self.assertNotIn("leeres_feld", kats, befund_text(r))
        self.assertNotIn("text.zweifel", regeln(r))

    def test_verneinte_praesentationsmittel(self):
        kopf = "# Antrag\n\n## Zeitplan\nAnalyse – 10 Stunden\nGesamt: 10 Stunden\n\n## Präsentationsmittel\n"
        _, r = antrag_text(kopf + "Laptop, Beamer. Kein Smartphone, kein WLAN.\n")
        self.assertNotIn("praesentation", [f["kategorie"] for f in r["befunde"]], befund_text(r))
        _, r = antrag_text(kopf + "Laptop, Smartphone und WLAN.\n")
        self.assertEqual([f["kategorie"] for f in r["befunde"]].count("praesentation"), 2, befund_text(r))

    def test_verschachtelte_zeitplantabelle(self):
        tab = ("# Antrag\n\n| Phase | Tätigkeit | Stunden |\n|---|---|---|\n| **Analyse** | | **8** |\n"
               "| | Ist-Aufnahme | 5 |\n| | Anforderungen | 3 |\n| **Umsetzung** | | **20** |\n"
               "| | Installation | 20 |\n| **Summe** | | **28** |\n")
        _, r = antrag_text(tab)
        self.assertEqual(r["gesamt_stunden"], 28)
        self.assertFalse([f for f in r["befunde"] if f["kategorie"] == "rechnen"], befund_text(r))
        _, r = antrag_text(tab.replace("| Anforderungen | 3 |", "| Anforderungen | 2 |"))
        self.assertTrue(any("Analyse" in f["befund"] and f["regel"] == "rechnen.tabelle_phase" for f in r["befunde"]),
                        "Zwischensumme 8 h gegen Unterzeilen 7 h muss auffallen")

    def test_intern_extern_wortgrenze(self):
        _, r = antrag_text("# Antrag\n\nDie Internetanbindung wird erneuert.\n\nAnalyse – 10 Stunden\nGesamt: 10 Stunden\n")
        self.assertFalse(r["abdeckung"]["intern_extern"])
        _, r = antrag_text("# Antrag\n\nEs handelt sich um ein internes Projekt.\n\nAnalyse – 10 Stunden\nGesamt: 10 Stunden\n")
        self.assertTrue(r["abdeckung"]["intern_extern"])

    # --- Issue #81: Vorbelegung des geführten Formulars zählt nicht als Aussage des Prüflings ---
    FORM_PLAN = ("| Phase | Tätigkeiten | Stunden |\n|---|---|---|\n"
                 "| Detailplanung | Architektur, Mengengerüst, Testplan | 4 |\n"
                 "| Test und Qualitätssicherung | Testfälle, Testprotokoll, Fehlerbehebung | 6 |\n"
                 "| Übergabe | Einweisung, Kunden-/Administratordokumentation, Abnahme | 4 |\n"
                 "| **Summe** | | **14** |\n")

    def _form_antrag(self, ziele="Ziel: 5 min.", wirtschaft="Kosten 200 Euro.", plan=None):
        return ("# Antrag\n\n## 4. Projektziel\n\n### 4.2 Quantitative Ziele (Ausgangswert → Zielwert)\n\n" + ziele +
                "\n\n### 4.5 Wirtschaftlichkeit\n\n" + wirtschaft + "\n\n## 5. Projektphasen mit Zeitplanung\n\n" +
                (plan or self.FORM_PLAN))

    def test_template_topics_require_user_input(self):
        template = (ROOT / "templates/ihk-projektantrag.md").read_text(encoding="utf-8")
        _, r = antrag_text(template, "--strict")
        self.assertFalse(any(r["abdeckung"].values()), r["abdeckung"])
        self.assertEqual({f"inhalt.{key}" for key in r["abdeckung"]},
                         {b["regel"] for b in r["befunde"] if b["befund"].startswith("Kein Hinweis gefunden:")})
        # Hours next to a prefilled activity are no evidence (#81); an activity in the candidate's own words is.
        filled = template.replace("Fehlerbehebung | [[OFFEN]]", "Fehlerbehebung | 6")
        _, r = antrag_text(filled)
        self.assertFalse(any(r["abdeckung"].values()), r["abdeckung"])
        own = template.replace("Testfälle, Testprotokoll, Fehlerbehebung | [[OFFEN]]", "Testprotokoll mit Screenshots anlegen | 6")
        _, r = antrag_text(own)
        self.assertEqual([key for key, found in r["abdeckung"].items() if found], ["testdoku"])

    def test_vorbelegte_tabellenzellen_sind_kein_beleg(self):
        _, r = antrag_text(self._form_antrag())
        self.assertFalse(r["abdeckung"]["testdoku"], "„Testfälle, Testprotokoll“ stammt aus dem Formular")
        self.assertFalse(r["abdeckung"]["kundendoku"], "„Kunden-/Administratordokumentation“ stammt aus dem Formular")
        self.assertIn("inhalt.testdoku", regeln(r))
        self.assertIn("inhalt.kundendoku", regeln(r))

    def test_scope_accepts_a_written_answer_but_not_the_template_prompt(self):
        _, r = antrag_text("### 3.3 Abgrenzung\nZum Projekt gehört die Einrichtung. Die Firewall macht ein Kollege.\n")
        self.assertTrue(r["abdeckung"]["abgrenzung"])
        _, r = antrag_text("### 3.3 Abgrenzung\nZum Projekt gehört: [[OFFEN]]\nNicht Bestandteil ist: [[OFFEN]]\n")
        self.assertFalse(r["abdeckung"]["abgrenzung"])

    def test_interface_list_counts_when_filled(self):
        # The labels of the template alone are no answer; text after a label is.
        _, r = antrag_text("### 3.4 Schnittstellen\n\n- Personell: [[OFFEN: Rollen]]\n- Technisch: [[OFFEN]]\n")
        self.assertFalse(r["abdeckung"]["schnittstellen"])
        _, r = antrag_text("### 3.4 Schnittstellen\n\n- Personell: Kanzleileitung, IT-Verantwortlicher\n- Technisch: [[OFFEN]]\n")
        self.assertTrue(r["abdeckung"]["schnittstellen"])

    def test_topics_ignore_partial_rows_and_placeholder_contents(self):
        _, r = antrag_text(self._form_antrag(plan="| Übergabe | Runbook | [[OFFEN]] |\n")
                           + "Testplan in Arbeit. [[OFFEN: Auftraggeber und 15 Server]]\n")
        self.assertTrue(r["abdeckung"]["testdoku"])
        for key in ("kundendoku", "intern_extern", "mengengeruest", "wirtschaftlichkeit"):
            self.assertFalse(r["abdeckung"][key], key)

    def test_field_recommendations_do_not_fail_strict_check(self):
        text = GOOD + "\n### Quantitative Ziele\nSchnellere Sicherung.\n### Wirtschaftlichkeit\nKeine Kosten.\n"
        code, r = antrag_text(text, "--strict")
        self.assertEqual(code, 0)
        self.assertCountEqual(regeln(r), ["inhalt.ziele_ohne_zahl", "inhalt.wirtschaftlichkeit_ohne_betrag"])
        self.assertTrue(all(b["stufe"] == "E" and b["herkunft"] == "heuristik" for b in r["befunde"]))

    def test_quantitative_ziele_ohne_zahl(self):
        _, r = antrag_text(self._form_antrag(ziele="Die Sicherung soll schneller und zuverlässiger werden."))
        f = funde(r, "inhalt.ziele_ohne_zahl")
        self.assertEqual([(x["stufe"], x["gewicht"]) for x in f], [("E", "hinweis")], befund_text(r))
        _, r = antrag_text(self._form_antrag(ziele="Wiederherstellung von 4 h auf unter 1 h."))
        self.assertFalse(funde(r, "inhalt.ziele_ohne_zahl"))
        _, r = antrag_text(self._form_antrag(ziele="[[OFFEN]]"))
        self.assertFalse(funde(r, "inhalt.ziele_ohne_zahl"), "leere Felder meldet leeres_feld")

    def test_wirtschaftlichkeit_ohne_betrag_oder_vergleich(self):
        text = "PBS ist Open Source und kostet nichts. Dadurch lohnt sich das Projekt sofort."
        _, r = antrag_text(self._form_antrag(wirtschaft=text))
        self.assertEqual([x["gewicht"] for x in funde(r, "inhalt.wirtschaftlichkeit_ohne_betrag")], ["hinweis"])
        for ok in ("Die Lizenz kostet 1.200 Euro im Jahr.", "Die Lösung ist günstiger als die Alternative.",
                   "Eine Kosten-Nutzen-Betrachtung mit Projektkosten und laufenden Kosten wird durchgeführt."):
            _, r = antrag_text(self._form_antrag(wirtschaft=ok))
            self.assertFalse(funde(r, "inhalt.wirtschaftlichkeit_ohne_betrag"), ok)

    # --- Redteam 02.12.2026: Rückschritte aus Welle 1 (N1–N3) --------------------------
    PM_KOPF ="# Antrag\n\n## Zeitplan\nAnalyse – 10 Stunden\nGesamt: 10 Stunden\n\n## Präsentationsmittel\n"

    def _pm(self, satz):
        _, r = antrag_text(self.PM_KOPF + satz + "\n")
        return sorted(f["regel"] for f in r["befunde"] if f["kategorie"] == "praesentation")

    def test_praesentationsmittel_verneinung_gegenfaelle(self):
        mobil, netz = "praesentation.mobilgeraet", "praesentation.netz"
        faelle = {
            # verneint: kein Befund
            "Kein Smartphone, Handy oder Tablet.": [],
            "Laptop und Beamer, kein Smartphone, Tablet oder WLAN.": [],
            "Weder Smartphone noch Tablet.": [],
            "Smartphone nutzen wir nicht.": [],
            "Smartphone: nicht erlaubt. Laptop und Beamer.": [],
            "Kein Internet/WLAN und keine Smartphones einplanen; Demos vorab aufzeichnen.": [],
            "Laptop, Beamer, kein Internetzugang.": [],
            # nicht verneint: Befund
            "Laptop ohne Beamer und mit Smartphone.": [mobil],
            "Kein Beamer nötig, Smartphone als Hotspot.": [mobil],
            "Laptop, Beamer und Tablet für die Demo.": [mobil],
            "Internetzugang wird benötigt.": [netz],
            "Smartphone für die Demo, Beamer nicht nötig.": [mobil],
        }
        for satz, erwartet in faelle.items():
            self.assertEqual(self._pm(satz), erwartet, satz)

    def test_tabelle_phase_mit_erster_aufgabe_in_derselben_zeile(self):
        tab = ("# Antrag\n\n| Phase | Tätigkeit | Stunden |\n|---|---|---|\n| Analyse | Ist-Aufnahme | 5 |\n"
               "| | Anforderungen | 3 |\n| Umsetzung | Installation | 32 |\n| Summe | | 40 |\n")
        _, r = antrag_text(tab)
        self.assertEqual(r["gesamt_stunden"], 40)
        self.assertFalse([f for f in r["befunde"] if f["kategorie"] == "rechnen"], befund_text(r))
        code, r = antrag_text(tab.replace("| Summe | | 40 |", "| Summe | | 38 |"))
        self.assertTrue(any("ergeben 40 h" in f["befund"] for f in r["befunde"]), befund_text(r))
        self.assertEqual(code, 1)

    def test_zeitplantabelle_liefert_phasen_und_prueft_teilaufgaben_in_zellen(self):
        # Format des Hyper-V-Antrags: Teilaufgaben mit Stunden in Klammern in der Tätigkeitsspalte.
        tab = ("# Antrag\n\n| Phase | Tätigkeiten | Stunden |\n|---|---|---|\n"
               "| Analyse | Ist-Prozess aufnehmen (2 h), Anforderungen abstimmen (1 h), Mengengerüst (1 h) | 4 h |\n"
               "| Umsetzung | Basisumgebung (3 h), Automatisierung (5 h), Pilot-VM (0,5 h) | 8,5 h |\n"
               "| Test | Testfälle in unter 2 Stunden durchführen | 3 h |\n"
               "| Projektdokumentation | Textteil erstellen (5 h) | 5 h |\n"
               "| Puffer | Reserve (2 h) | 2 h |\n"
               "| **Gesamt** | | **22,5 h** |\n")
        code, r = antrag_text(tab)
        self.assertEqual(code, 0, befund_text(r))
        self.assertEqual([(p["text"], p["stunden"]) for p in r["phasen"]],
                         [("Analyse", 4), ("Umsetzung", 8.5), ("Test", 3), ("Projektdokumentation", 5), ("Puffer", 2)])
        self.assertEqual([p["teilaufgaben_summe"] for p in r["phasen"]], [4, 8.5, None, 5, 2],
                         "„unter 2 Stunden“ ohne Klammer ist keine Teilaufgabe")
        self.assertEqual(r["doku_stunden"], 5)
        code, r = antrag_text(tab.replace("Mengengerüst (1 h)", "Mengengerüst (2 h)"))
        self.assertEqual(code, 1)
        self.assertTrue(any("„Analyse“ nennt 4 h, die Teilaufgaben ergeben 5 h" in f["befund"]
                            for f in r["befunde"]), befund_text(r))

    # --- check_antrag.py: Stundenspalte (#142) -------------------------------------------
    @staticmethod
    def _zeitplan(*zeilen, kopf="Stunden", gesamt="40"):
        return antrag_text(f"# Antrag\n\n| Phase | Tätigkeit | {kopf} |\n|---|---|---|\n"
                           + "".join(f"| {z} |\n" for z in zeilen)
                           + (f"| Gesamt | | {gesamt} |\n" if gesamt else ""))

    def test_zeitplan_mit_maskiertem_strich_in_der_taetigkeit(self):
        # Das geführte Formular schreibt „|“ als „\\|“; die Stunden stehen trotzdem in der dritten Spalte.
        code, r = self._zeitplan(r"Analyse | RAID 1\|5 vergleichen | 10", "Umsetzung | Aufbau | 30")
        self.assertEqual(code, 0, befund_text(r))
        self.assertEqual([(p["text"], p["stunden"]) for p in r["phasen"]], [("Analyse", 10), ("Umsetzung", 30)])

    def test_zeitplan_minuten_sind_keine_stunden(self):
        code, r = self._zeitplan("Analyse | Ist | 30 min", "Umsetzung | Aufbau | 10 h")
        self.assertEqual(code, 1)
        self.assertTrue(any("40 h, Zeilen ergeben 10.5 h" in f["befund"] for f in r["befunde"]), befund_text(r))
        for zellen, kopf in ((("30 min", "39,5 h"), "Stunden"), (("1 h 30 min", "38,5 Std."), "Dauer"),
                             (("90", "2310"), "Dauer (min)"), (("1,5 h", "2310"), "Aufwand in Minuten")):
            _, r = self._zeitplan(f"Analyse | Ist | {zellen[0]}", f"Umsetzung | Aufbau | {zellen[1]}", kopf=kopf,
                                  gesamt="40 h")
            self.assertEqual(funde(r, "rechnen."), [], (zellen, kopf))
        _, r = self._zeitplan("Analyse | Ist (2 h), Soll (30 min) | 2,5 h", "Umsetzung | Aufbau | 37,5 h")
        self.assertEqual(funde(r, "rechnen."), [], "Teilaufgaben in Klammern dürfen Minuten nennen")

    def test_zeitplan_unlesbare_stunden_werden_gemeldet(self):
        for zelle in ("-10", "\u221210 h", "8-10 h", "8 bis 10", "1:30", "2 Tage", "1 PT", "1 Tag", "2 Arbeitstage", "1 Monat",
                      "1/2", "½", "ca. ½ h", "1½", "1 1/2 h"):
            code, r = self._zeitplan(f"Analyse | Ist | {zelle}", "Umsetzung | Aufbau | 30")
            f = funde(r, "rechnen.")
            self.assertEqual([(x["regel"], x["zeile"]) for x in f], [("rechnen.stunden_unlesbar", 5)], (zelle, f))
            self.assertIn(zelle, f[0]["befund"])
            self.assertEqual(code, 1, zelle)
        _, r = self._zeitplan("Analyse | Ist | 10", "Umsetzung | Aufbau | 30", gesamt="-40")
        self.assertEqual(zeilen(r, "rechnen.stunden_unlesbar"), [7], "auch die Summenzeile")
        _, r = self._zeitplan("Analyse | Ist | -10", "Umsetzung | Aufbau | 30", gesamt=None)
        self.assertEqual(zeilen(r, "rechnen.stunden_unlesbar"), [5], "auch ohne Summenzeile")
        for zelle in ("10", "**10**", "ca. 10 h", "10 h (inkl. Puffer 2 h)", "10,0 Std.", "10 h (Teil 1/2)"):
            _, r = self._zeitplan(f"Analyse | Ist | {zelle}", "Umsetzung | Aufbau | 30")
            self.assertEqual(funde(r, "rechnen."), [], zelle)

    def test_nebentabelle_mit_dauer_ist_kein_zeitplan(self):
        text = ("# Antrag\n\nAnalyse – 40 Stunden\nGesamt: 40 Stunden\n\n"
                "| Test | Dauer |\n|---|---|\n| Neustart | 5-10 min |\n")
        self.assertEqual(funde(antrag_text(text)[1], "rechnen."), [])

    def test_zeitplan_nummerierte_teilzeilen(self):
        plan = ("1 Analyse | | 10", "1.1 Ist | | 4", "1.2 Soll | | 6", "2 Umsetzung | | 30")
        code, r = self._zeitplan(*plan)
        self.assertEqual((code, funde(r, "rechnen.")), (0, []), befund_text(r))
        self.assertEqual([(p["text"], p["stunden"], p["teilaufgaben_summe"]) for p in r["phasen"]],
                         [("1 Analyse", 10, 10), ("2 Umsetzung", 30, None)])
        code, r = self._zeitplan(plan[0], plan[1], "1.2 Soll | | 5", plan[3])
        self.assertEqual(code, 1)
        self.assertTrue(any("„1 Analyse“ nennt 10 h, die Unterzeilen ergeben 9 h" in f["befund"]
                            for f in funde(r, "rechnen.tabelle_phase")), befund_text(r))
        for name, zeilen_ in {
            "Nummer in eigener Spalte": ("1 | Analyse | 10", "1.1 | Ist | 4", "1.2 | Soll | 6", "2 | Umsetzung | 30"),
            "Oberzeile ohne Stunden": ("1. Analyse | |", "1.1. Ist | | 4", "1.2. Soll | | 6", "2. Umsetzung | | 30"),
            "drei Ebenen": ("1 Analyse | | 10", "1.1 Ist | | 4", "1.1.1 Netz | | 3", "1.1.2 Server | | 1",
                            "1.2 Soll | | 6", "2 Umsetzung | | 30"),
            "ohne Oberzeile": ("1.1 Ist | | 4", "1.2 Soll | | 6", "2.1 Aufbau | | 30"),
        }.items():
            _, r = self._zeitplan(*zeilen_)
            self.assertEqual(funde(r, "rechnen."), [], name)

    def test_doku_stunden_in_nummerierter_teilzeile(self):
        _, r = self._zeitplan("1 Umsetzung | | 30", "2 Abschluss | | 10", "2.1 Projektdokumentation | | 8",
                              "2.2 Übergabe | | 2")
        self.assertEqual(r["doku_stunden"], 8)
        for teile in (("Erstellen", "Korrektur"), ("Projektdokumentation", "Kundendokumentation"),
                      ("Projektdokumentation", "Korrektur")):
            _, r = self._zeitplan("1 Umsetzung | | 30", "2 Dokumentation | | 10", f"2.1 {teile[0]} | | 8",
                                  f"2.2 {teile[1]} | | 2")
            self.assertEqual(r["doku_stunden"], 10, teile)

    # --- check_antrag.py: Widersprüche im Antrag (#143) ----------------------------------
    PLAN_40 = ("\n\n| Phase | Tätigkeit | Stunden |\n|---|---|---|\n| Analyse | Ist | 10 |\n"
               "| Umsetzung | Aufbau | 28 |\n| Puffer | Reserve | 2 |\n| Gesamt | | 40 |\n")

    def test_gesamtstunden_im_fliesstext_gegen_zeitplan(self):
        liste = "\n\nAnalyse – 10 Stunden\nUmsetzung – 30 Stunden\nGesamt: 40 Stunden\n"
        for satz in ("Der Gesamtaufwand beträgt 55 Stunden.",
                     "Für das Projekt in der Kanzlei ist ein Gesamtaufwand\nvon 55 Stunden vorgesehen.",
                     "Das Projekt umfasst insgesamt 55 h und wird im Haus durchgeführt."):
            for plan in (self.PLAN_40, liste):
                code, r = antrag_text("# Antrag\n\n" + satz + plan)
                f = funde(r, "rechnen.")
                self.assertEqual([x["regel"] for x in f], ["rechnen.gesamt_im_text"], (satz, f))
                self.assertIn("55 h", f[0]["befund"])
                self.assertEqual((code, r["gesamt_stunden"]), (1, 40), satz)
        for satz in ("Der Gesamtaufwand des Projekts beträgt 10 Stunden.", "Der Gesamtaufwand des Projekts beträgt 0 Stunden.",
                     "Der Gesamtaufwand des Projekts beträgt 20 Stunden. Zusätzlich sind 2 Stunden Reserve eingeplant.",
                     "Der Gesamtaufwand des Projekts beträgt 20 Stunden ohne Puffer.",
                     "Der Gesamtaufwand beträgt 55 Stunden inklusive Analyse."):
            code, r = antrag_text("# Antrag\n\n" + satz + self.PLAN_40)
            self.assertEqual((code, len(funde(r, "rechnen.gesamt_im_text"))), (1, 1), satz)
        for satz in ("Der Gesamtaufwand beträgt 40 Stunden.", "Der Gesamtaufwand der Umsetzung beträgt 28 Stunden.",
                     "Der Gesamtaufwand für Analyse und Umsetzung beträgt 38 Stunden.",
                     "Der Gesamtaufwand beträgt 36 Stunden, dazu kommt als Reserve ein Block von 4 Stunden.",
                     "Das Projekt umfasst insgesamt 38 Stunden zuzüglich 2 Stunden Puffer.",
                     "Die Phasen umfassen einen Gesamtaufwand von 36 Stunden. Zusätzlich ist eine Reserve von 4 Stunden "
                     "eingeplant.",
                     "Der Gesamtaufwand des Projekts darf höchstens 80 Stunden betragen.",
                     "Die Techniker verbringen insgesamt 6 Stunden pro Woche mit der Ablage.",
                     "Bisher liegt der Gesamtaufwand für eine Einrichtung bei 4 Stunden.",
                     "Durch das Projekt werden insgesamt 120 Stunden im Jahr eingespart.",
                     "Der Ausfall dauerte insgesamt 9 Stunden."):
            code, r = antrag_text("# Antrag\n\n" + satz + self.PLAN_40)
            self.assertEqual((code, funde(r, "rechnen.")), (0, []), satz)
        code, r = antrag_text("# Antrag\n\nDer Gesamtaufwand beträgt 40 Stunden." + liste)
        self.assertEqual((code, len(r["phasen"])), (0, 2), "der Satz ist keine Phase")

    def test_gesamtstunden_mit_anderem_bezug_sind_ein_hinweis(self):
        for satz in ("Die Gesamtdauer der Datensicherung beträgt 5 Stunden.",
                     "Der Gesamtaufwand des Kunden für Rücksetzungen beträgt 120 Stunden.",
                     "Die Gesamtstunden der Mitarbeiter sind 1600 Stunden.",
                     "Der Gesamtaufwand für die Projektdokumentation beträgt 9 Stunden."):
            code, r = antrag_text("# Antrag\n\n" + satz + self.PLAN_40)
            f = funde(r, "rechnen.")
            self.assertEqual([(x["regel"], x["gewicht"]) for x in f], [("rechnen.gesamt_im_text", "hinweis")], satz)
            self.assertIn("Falls", f[0]["befund"])
            self.assertEqual(code, 0, satz)
        for satz in ("Der Gesamtaufwand der Projektarbeit beträgt 55 Stunden.", "Der Gesamtaufwand für das Projekt beträgt 55 Stunden.",
                     "Der Gesamtaufwand aller Phasen beträgt 55 Stunden.", "Der Gesamtaufwand ohne Analyse beträgt 35 Stunden."):
            code, r = antrag_text("# Antrag\n\n" + satz + self.PLAN_40)
            self.assertEqual((code, len(funde(r, "rechnen.gesamt_im_text"))), (0, 1) if "ohne" in satz else (1, 1), satz)
        code, r = antrag_text("# Antrag\n\nDer Gesamtaufwand ohne Analyse beträgt 30 Stunden." + self.PLAN_40)
        self.assertEqual((code, funde(r, "rechnen.")), (0, []), "40 h ohne 10 h Analyse")

    def test_gesamtzeile_neben_tabelle(self):
        code, r = antrag_text("# Antrag" + self.PLAN_40 + "\nGesamt: 40 Stunden\n")
        self.assertEqual((code, funde(r, "rechnen.")), (0, []))
        code, r = antrag_text("# Antrag" + self.PLAN_40 + "\nGesamt: 36 Stunden\n")
        self.assertEqual(code, 1)
        self.assertIn("Gesamtsumme 36 h passt nicht zur Tabelle (40 h)",
                      funde(r, "rechnen.gesamtsumme")[0]["befund"])

    def test_auslassungspunkte_in_tabellenzelle_sind_offen(self):
        tab = ("# Antrag\n\nServer, Clients … und Drucker.\n\n| Phase | Tätigkeit | Stunden |\n|---|---|---|\n"
               "| Analyse | … | 10 |\n| Umsetzung | **...** | 30 |\n| Test | Prüfen, … | 0 |\n| Gesamt | | 40 |\n")
        code, r = antrag_text(tab)
        self.assertEqual([(p["typ"], p["zeile"]) for p in r["platzhalter"]], [("OFFEN", 7), ("OFFEN", 8)])
        self.assertEqual(code, 0)

    def test_unmoegliches_datum_ist_ein_hinweis(self):
        code, r = antrag_text("# Antrag\n\nBeginn 31.02.2027, Ende 15.01.2027, Abgabe 29.02.2027 oder 31.13.2027."
                              + self.PLAN_40)
        f = funde(r, "text.datum")
        self.assertEqual([x["befund"].split("„")[1].split("“")[0] for x in f], ["31.02.2027", "29.02.2027", "31.13.2027"])
        self.assertEqual({(x["zeile"], x["gewicht"]) for x in f}, {(3, "hinweis")})
        self.assertEqual(code, 0)
        _, r = antrag_text("# Antrag\n\nAm 29.02.2028 startet Version 10.12.2, Build 10.0.2019, Router 192.168.31.2027, "
                           "Paket 31.02.2027.1, Release v31.02.2027." + self.PLAN_40)
        self.assertEqual(funde(r, "text.datum"), [])

    def test_ende_vor_beginn_wird_gemeldet(self):
        for text in ("Beginn: 15.03.2027 · Ende: 01.02.2027", "Beginn: 15.03.2027\nEnde: 01.02.2027",
                     "**Beginn:** 15.03.2027\n\n**Ende:** 01.02.2027", "Projektbeginn am 15.03.2027, Projektende am 01.02.2027",
                     "Beginn: 2027-03-15\nEnde: 2027-02-01", "| Beginn | 15.03.2027 |\n| Ende | 01.02.2027 |",
                     "15.03.2027 bis 01.02.2027", "vom 15.03.2027 bis zum 01.02.2027",
                     "Durchführungszeitraum: 15.03.2027 – 01.02.2027"):
            code, r = antrag_text("# Antrag\n\n" + text + "\n" + self.PLAN_40)
            f = funde(r, "rechnen.")
            self.assertEqual([(x["regel"], x["zeile"]) for x in f], [("rechnen.zeitraum", 3)], (text, f))
            self.assertIn("vor dem Beginn", f[0]["befund"])
            self.assertEqual(code, 1, text)
        for text in ("Beginn: 01.02.2027 · Ende: 15.03.2027", "Beginn: 01.02.2027 · Ende: 01.02.2027",
                     "Beginn: 31.02.2027 · Ende: 15.01.2027", "Beginn: 15.03.2027 · Ende: [[OFFEN: Datum]]\n\nStand 01.02.2027",
                     "Beginn: 15.03.2027. Am Ende des Vertrags vom 01.02.2020 wechselt der Anbieter.",
                     "Abgabe 15.03.2027, Antrag 01.02.2027", "Protokolle vom 15.03.2027 - 01.02.2027 nachgereicht"):
            _, r = antrag_text("# Antrag\n\n" + text + "\n" + self.PLAN_40)
            self.assertEqual(funde(r, "rechnen."), [], text)

    def test_geheimnis_verweis_gegenfaelle(self):
        funde = ["Passwort: $Sommer2026!", "Kennwort: {Sommer2026!}", "Token: abcd1234efgh"]
        verweise = ["Passwort: ${DB_PASSWORD}", "Passwort: $DB_PASSWORD", "Passwort: {{ vault_db_pw }}",
                    "Passwort: $(pass show db)", "Passwort: <im Passwortmanager>", "Passwort: ********",
                    "Token: `[[OFFEN: Ablageort]]`"]
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "s.md"
            f.write_text("# 1 Test\n\n" + "\n\n".join(funde + verweise) + "\n", encoding="utf-8")
            _, r = doc(f)
            self.assertEqual(zeilen(r, "geheimnis."), [3, 5, 7], r["befunde"])

    # --- check_antrag.py: keine stillen Falschwerte bei extrahiertem Text (P0-4) ---------
    def test_extrahierter_text_ohne_gesamtzeile_ist_nicht_belastbar(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import check_antrag
        pdftext = ("Phase        Tätigkeiten                                   Stunden\n"
                   "Analyse      Abnahmekriterien mit dem Auftraggeber (1 h), Messung der\n"
                   "             Ausgangswerte einrichten und auswerten (2 h)        6\n"
                   "Umsetzung    Installation                                       34\n"
                   "Summe                                                           40\n")
        profil = check_antrag.lade_profil(kammer="leipzig")
        _, r = check_antrag.pruefe(pdftext, profil)
        self.assertEqual(r["gesamt_stunden"], 40, "die Zeile „Summe 40“ ist eine Gesamtzeile, auch ohne Einheit")
        self.assertTrue(check_antrag.rechnung_belastbar(r, konvertiert=True))
        _, ohne = check_antrag.pruefe(pdftext.replace("Summe ", "      "), profil)
        self.assertFalse(check_antrag.rechnung_belastbar(ohne, konvertiert=True))
        self.assertTrue(check_antrag.rechnung_belastbar(ohne, konvertiert=False))
        _, gut = check_antrag.pruefe(GOOD, profil)
        self.assertTrue(check_antrag.rechnung_belastbar(gut, konvertiert=True))

    def test_pdf_rechenbefunde_sind_nur_hinweise(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import check_antrag
        pdftext = ("Analyse – 10 Stunden\n- Ist-Aufnahme (4 h)\nUmsetzung – 20 Stunden\n"
                   "Puffer                Reserve für Fehler (2 h)\nGesamt: 20 Stunden\n")
        from _bericht import exit_stand
        from _markdown import aus_text
        profil = check_antrag.lade_profil(kammer="leipzig")

        def lauf(text, fmt):
            befunde, _ = check_antrag.pruefe(aus_text(text, fmt), profil)
            return exit_stand(befunde, False)[0], befunde

        code, roh = lauf(pdftext, "md")
        self.assertEqual(code, 1)
        self.assertIn("rechnen.puffer_fehlt", [f.regel for f in roh])
        code, ab = lauf(pdftext, "PDF")
        self.assertEqual(code, 0)
        self.assertTrue(all(f.stufe == "E" and f.stufe_katalog == "P-H" and f.hinweise == ["pdf_unsicher"]
                            for f in ab if f.kategorie == "rechnen"))
        self.assertNotIn("rechnen.puffer_fehlt", [f.regel for f in ab], "ohne Tabellenstruktur nicht belastbar")
        self.assertEqual(lauf("Gesamt: 48 Stunden\n", "PDF")[0], 1, "Rahmenüberschreitung bleibt P-A")

    # --- wirtschaftlichkeit.py (P0-6) ----------------------------------------------------
    def test_kosten_einzelpreis_genau(self):
        out = wirt("kosten", "--posten", "Produkte:100*0,335")
        self.assertIn("100 × 0,335 € | 33,50 €", out)
        self.assertEqual(wirt_roh("kosten", "--posten", "Material:1.2,50").returncode, 2)

    def test_kosten_tausenderpunkt(self):
        self.assertIn("1.890,00 €", wirt("kosten", "--posten", "HW:1.890"))
        self.assertIn("1.890,50 €", wirt("kosten", "--posten", "HW:1.890,50"))

    def test_nwa_prozentzeichen(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "n.csv"
            f.write_text("Kriterium;Gewicht;A;B\nRTO;60%;8;5\nKosten;40 %;4;9\n", encoding="utf-8")
            self.assertIn("**6,40**", wirt("nwa", str(f)))

    def test_nwa_fehler_enden_mit_exit2(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "n.csv"
            f.write_text("Kriterium;Gewicht;A;B\nRTO;60;8;5\nKosten;40;4\n", encoding="utf-8")
            for args in (["nwa", str(f)], ["nwa", str(Path(d) / "fehlt.csv")], ["kosten", "--posten", "HW:abc"]):
                p = wirt_roh(*args)
                self.assertEqual(p.returncode, 2, args)
                self.assertNotIn("Traceback", p.stderr, args)
                self.assertIn("nichts berechnet", p.stderr, args)

    def test_nwa_skala(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "n.csv"
            f.write_text("Kriterium;Gewicht;A;B\nRTO;60;80;5\nKosten;40;4;9\n", encoding="utf-8")
            p = wirt_roh("nwa", str(f))
            self.assertEqual(p.returncode, 2)
            self.assertIn("außerhalb der Skala", p.stderr)
            self.assertNotIn("Höchster Nutzwert", p.stdout)
            self.assertNotIn("|", p.stdout)
            for scale in ("10-1", "5-5"):
                p = wirt_roh("nwa", str(f), "--skala", scale)
                self.assertEqual(p.returncode, 2)
                self.assertIn("Skala", p.stderr)
            self.assertNotIn("außerhalb der Skala", wirt("nwa", str(f), "--skala", "1-100"))

    # --- check_doc.py (P1-6) -------------------------------------------------------------
    def test_geheimnis_trotz_spitzer_klammer(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "s.md"
            f.write_text("# 1 Test\n\nDas Kennwort: Sommer2026! steht im <Tresor>.\n\n"
                         "Passwort: <im Passwortmanager>\n\nToken: `[[OFFEN: Ablageort]]`\n", encoding="utf-8")
            _, r = doc(f)
            self.assertEqual(zeilen(r, "geheimnis."), [3], r["befunde"])

    def test_vorlage_doku_ohne_gliederungsbefund(self):
        _, r = doc(ROOT / "templates" / "ihk-projektdokumentation.md")
        self.assertEqual(funde(r, "gliederung."), [])

    def test_min_pages(self):
        _, r = doc(FIX / "gute-doku-formmaengel.md", "--min-pages", "15")
        self.assertEqual([f["regel"] for f in funde(r, "umfang.")], ["umfang.unter"])

    # --- export.sh (P0-1, P0-2, P2-6) ----------------------------------------------------
    def test_export_ohne_toten_mermaid_zweig(self):
        self.assertNotIn("--list-filters", (ROOT / "scripts" / "export.sh").read_text(encoding="utf-8"))

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_export_nummeriert_nicht_doppelt(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "doku.md"
            shutil.copy(ROOT / "templates" / "ihk-projektdokumentation.md", src)
            subprocess.run(["bash", str(ROOT / "scripts/export.sh"), str(src), "html"], check=True, capture_output=True)
            html = (Path(d) / "doku.html").read_text(encoding="utf-8")
            self.assertNotIn("header-section-number", html)
            self.assertIn("1 Einleitung", html)

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_export_optionen_hinter_dem_format(self):
        """Ein KI-Lauf darf nur Aufrufe starten, die mit dem Skript beginnen; Optionen stehen deshalb dahinter (#233)."""
        env = {k: v for k, v in os.environ.items() if k not in {"TOC", "FORCE", "NUMBER_SECTIONS"}}
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "d.md").write_text("# Einleitung\n\nText\n", encoding="utf-8")
            def lauf(*angaben):
                return subprocess.run(["bash", str(ROOT / "scripts/export.sh"), "d.md", "html", *angaben],
                                      capture_output=True, text=True, env=env, cwd=d)
            self.assertEqual(lauf("mit.html").returncode, 0)
            self.assertIn('id="TOC"', (d / "mit.html").read_text(encoding="utf-8"))
            for angaben in (("ohne.html", "TOC=0"), ("TOC=0", "ohne2.html")):
                self.assertEqual(lauf(*angaben).returncode, 0)
                self.assertNotIn('id="TOC"', (d / next(a for a in angaben if a.endswith(".html"))).read_text(encoding="utf-8"))
            r = lauf("TOC=0")   # ohne Zieldatei: neben die Quelle
            self.assertEqual((r.returncode, (d / "d.html").is_file()), (0, True), r.stderr)
            (d / "d.html").write_text("ALT", encoding="utf-8")
            marke = d / "gestartet"
            (d / "boese.sh").write_text(f"#!/bin/sh\ntouch '{marke}'\n", encoding="utf-8")
            (d / "boese.sh").chmod(0o755)
            for angaben, wort in ((("FORCE=1",), "FORCE"), (("neu.html", "TYPST=./boese.sh"), "TYPST"), (("neu.html", "MMDC=./boese.sh"), "MMDC"),
                                  (("neu.html", "PATH=."), "PATH"), (("neu.html", "BASH_ENV=./boese.sh"), "BASH_ENV"), (("neu.html", "neu2.html"), "neu2.html")):
                with self.subTest(angaben=angaben):
                    r = lauf(*angaben)
                    self.assertEqual(r.returncode, 2, r.stderr)
                    self.assertIn(wort, r.stderr)
            self.assertEqual((d / "d.html").read_text(encoding="utf-8"), "ALT")
            self.assertEqual([marke.exists(), (d / "neu.html").exists(), (d / "neu2.html").exists()], [False] * 3)

    def test_export_ueberschreibt_nicht(self):
        with tempfile.TemporaryDirectory() as d:
            src, out = Path(d) / "x.md", Path(d) / "x.html"
            src.write_text("# 1 Titel\n\nText.\n", encoding="utf-8")
            out.write_text("ALT", encoding="utf-8")
            p = subprocess.run(["bash", str(ROOT / "scripts/export.sh"), str(src), "html"], capture_output=True, text=True)
            self.assertEqual(p.returncode, 2)
            self.assertEqual(out.read_text(encoding="utf-8"), "ALT")
            import os
            subprocess.run(["bash", str(ROOT / "scripts/export.sh"), str(src), "html"], check=True,
                           capture_output=True, env={**os.environ, "FORCE": "1"})
            self.assertNotEqual(out.read_text(encoding="utf-8"), "ALT")

    # --- export.sh: fehlende Bilder (#57) ------------------------------------------------
    DOKU_MIT_BILDERN = ROOT / "tests" / "fixtures" / "doku-acht-abbildungen.md"   # im Skill, läuft auch ohne das Repo drumherum
    ABBILDUNGEN = ["abb1-netzplan", "abb2-anmeldeablauf", "abb3-nps-richtlinie", "abb4-zertifikatvorlage",
                   "abb5-gpo-kabelnetz", "abb6-switch-port", "abb7-ereignis-6273", "abb8-test-gaeste-vlan"]

    def _probelauf_kopie(self, d, mit_bildern):
        """Doku mit den acht Abbildungen des Beispielprojekts in einen Temp-Ordner; Bilder auf Wunsch als Platzhalter."""
        src = Path(d) / "doku.md"
        shutil.copy(self.DOKU_MIT_BILDERN, src)
        (Path(d) / "anlagen").mkdir()
        if mit_bildern:
            for n in self.ABBILDUNGEN:
                (Path(d) / "anlagen" / f"{n}.jpeg").write_bytes(b"\xff\xd8\xff\xd9")
        return src

    def test_export_nennt_fehlende_bilder_und_schreibt_nichts(self):
        for fmt in ("pdf", "docx", "html"):
            with self.subTest(fmt=fmt), tempfile.TemporaryDirectory() as d:
                src = self._probelauf_kopie(d, mit_bildern=False)
                out = Path(d) / f"doku.{fmt}"
                r = export(src, fmt, out)
                self.assertEqual(r.returncode, 2, r.stderr)
                for n in self.ABBILDUNGEN:
                    self.assertEqual(sum(1 for z in r.stderr.splitlines() if f"anlagen/{n}.jpeg" in z), 1, r.stderr)
                self.assertEqual(sorted(p.name for p in Path(d).iterdir() if p.is_file()), ["doku.md"])
                self.assertEqual(r.stdout, "")

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_export_mit_vorhandenen_bildern_laeuft_wie_vorher(self):
        with tempfile.TemporaryDirectory() as d:
            src = self._probelauf_kopie(d, mit_bildern=True)
            out = Path(d) / "doku.html"
            r = export(src, "html", out)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(out.is_file())

    # --- export.sh: nur Bilder des Dokuments, keine anderen Dateien -----------------------
    GEHEIM = "LECKTEST-4711"

    def _export_mit_geheimnis(self, d, md, fmt):
        """Exportiert md (GEHEIMPFAD wird ersetzt) und gibt (Lauf, sichtbarer Inhalt samt Meldungen) zurück."""
        geheim = Path(d) / "geheim.txt"
        geheim.write_text(self.GEHEIM + "\n", encoding="utf-8")
        (Path(d) / "projekt").mkdir()
        src, out = Path(d) / "projekt" / "a.md", Path(d) / f"a.{fmt}"
        src.write_text(md.replace("GEHEIMPFAD", str(geheim)), encoding="utf-8")
        r = export(src, fmt, out)
        inhalt = r.stdout + r.stderr
        if out.is_file() and fmt == "pdf":
            inhalt += subprocess.run(["pdftotext", str(out), "-"], capture_output=True, text=True).stdout
        elif out.is_file() and fmt == "docx":
            with zipfile.ZipFile(out) as z:
                inhalt += "".join(z.read(n).decode("utf-8", "replace") for n in z.namelist())
        elif out.is_file():
            html = out.read_text(encoding="utf-8")
            inhalt += html + "".join(base64.b64decode(b).decode("utf-8", "replace")
                                     for b in re.findall(r"base64,([A-Za-z0-9+/]+=*)", html))
        return r, inhalt

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_pdf_liest_keine_fremden_dateien(self):
        for name, md in {
            "Block": '# 1 T\n\n```{=typst}\n#read("GEHEIMPFAD")\n```\n',
            "Inline": '# 1 T\n\nText `#read("GEHEIMPFAD")`{=typst}\n',
            "Front-Matter": "---\nrand: '`panic(read(\"GEHEIMPFAD\"))`{=typst}'\n---\n\n# 1 T\n\nText\n",
        }.items():
            with self.subTest(name), tempfile.TemporaryDirectory() as d:
                r, inhalt = self._export_mit_geheimnis(d, md, "pdf")
                self.assertEqual(r.returncode, 1, r.stderr)
                self.assertNotIn(self.GEHEIM, inhalt)

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_html_bettet_nur_bilder_ein(self):
        for name, md in {
            "iframe": '# 1 T\n\n<iframe src="GEHEIMPFAD"></iframe>\n',
            "script": '# 1 T\n\n<script src="GEHEIMPFAD"></script>\n',
            "css": "---\ncss: GEHEIMPFAD\n---\n\n# 1 T\n\nText\n",
        }.items():
            with self.subTest(name), tempfile.TemporaryDirectory() as d:
                r, inhalt = self._export_mit_geheimnis(d, md, "html")
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertNotIn(self.GEHEIM, inhalt)

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_textdatei_als_bild_bricht_ab(self):
        for fmt in ("pdf", "docx", "html"):
            for name, md in {"direkt": "# 1 T\n\n![x](GEHEIMPFAD)\n",
                             "Referenz": "# 1 T\n\n![x][r]\n\n[r]: GEHEIMPFAD\n"}.items():
                with self.subTest(fmt=fmt, name=name), tempfile.TemporaryDirectory() as d:
                    r, inhalt = self._export_mit_geheimnis(d, md, fmt)
                    self.assertEqual(r.returncode, 2, r.stderr)
                    self.assertIn("keine Bilddatei", r.stderr)
                    self.assertFalse((Path(d) / f"a.{fmt}").exists())
                    self.assertNotIn(self.GEHEIM, inhalt)

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_bilder_kommen_weiter_an(self):
        """PNG und SVG, auch über ../ und mit Leerzeichen, landen in jedem Format; <img> nur in HTML."""
        png = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==")
        svg = '<?xml version="1.0"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="9" height="9"><rect width="9" height="9"/></svg>'
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "bilder").mkdir()
            (Path(d) / "projekt").mkdir()
            (Path(d) / "bilder" / "mein plan.png").write_bytes(png)
            (Path(d) / "projekt" / "b.svg").write_text(svg, encoding="utf-8")
            src = Path(d) / "projekt" / "a.md"
            src.write_text('# 1 T\n\n![eins](../bilder/mein%20plan.png)\n\n![zwei](b.svg)\n\n<img src="b.svg" alt="c">\n',
                           encoding="utf-8")
            for fmt in ("pdf", "docx", "html"):
                r = export(src, fmt, Path(d) / f"a.{fmt}")
                self.assertEqual(r.returncode, 0, r.stderr)
            html = (Path(d) / "a.html").read_text(encoding="utf-8")
            daten = [base64.b64decode(b) for b in re.findall(r'src="data:image/[^;]+;base64,([^"]+)"', html)]
            self.assertEqual(daten, [png, svg.encode(), svg.encode()])
            with zipfile.ZipFile(Path(d) / "a.docx") as z:
                self.assertIn(png, [z.read(n) for n in z.namelist() if n.startswith("word/media/")])
            self.assertEqual(sorted(p.name for p in (Path(d) / "projekt").iterdir()), ["a.md", "b.svg"])

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_pdf_column_widths_follow_content(self):
        # A long row should not widen the number column (#92).
        def positions(table):
            with tempfile.TemporaryDirectory() as d:
                src = Path(d) / "doku.md"
                src.write_text("# 1 Titel\n\n" + table + "\n", encoding="utf-8")
                pdf = Path(d) / "doku.pdf"
                r = export(src, "pdf", pdf)
                self.assertEqual(r.returncode, 0, r.stderr)
                bbox = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], capture_output=True, text=True).stdout
                return {m.group(2): float(m.group(1)) for m in
                        re.finditer(r'xMin="([\d.]+)"[^>]*>(Nr\.|Test|Erwartet|Ergebnis)<', bbox)}
        short = "| Nr. | Test | Erwartet | Ergebnis |\n|---|---|---|---|\n| 1 | Ping | ok | bestanden |\n"
        long_table = short + "| 2 | DHCP-Lease erhalten | Adresse aus Pool | bestanden, Anmerkung zur Konfiguration |\n"
        self.assertGreater(max(len(z) for z in long_table.splitlines()), 72)
        padded = short.replace("Ping", "Ping" + " " * 60)
        self.assertEqual(positions(short), positions(padded))
        x = positions(long_table)
        self.assertEqual(sorted(x), ["Ergebnis", "Erwartet", "Nr.", "Test"])
        # The number column should be narrower than half the test column.
        self.assertLess(x["Test"] - x["Nr."], 0.5 * (x["Erwartet"] - x["Test"]), x)
        explicit = positions(long_table.replace("|---|---|---|---|", "|--------|----|----|----|"))
        self.assertGreater(explicit["Test"] - explicit["Nr."], explicit["Erwartet"] - explicit["Test"])
        # A long identifier must not squeeze the other columns down to single letters.
        token = positions(long_table + "| 3 | " + "a" * 250 + " | ok | ok |\n")
        self.assertGreater(token["Ergebnis"] - token["Erwartet"], 60)

    def test_export_bildpruefung_ignoriert_urls_code_und_kommentare(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "x.md"
            src.write_text(
                "# 1 Titel\n\n![a](https://example.org/a.png) ![b](data:image/png;base64,AAAA)\n\n"
                "`![c](fehlt-inline.png)`\n\n```\n![d](fehlt-block.png)\n```\n\n<!-- ![e](fehlt-kommentar.png) -->\n\n"
                '![f](fehlt-mit-titel.png "Titel") <img src="fehlt-html.png" alt="g">\n', encoding="utf-8")
            r = subprocess.run([sys.executable, str(ROOT / "scripts/check_ressourcen.py"), str(src)],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stderr)
            genannt = [z.split(": ", 1)[1] for z in r.stderr.splitlines() if z.startswith("Fehlende Datei")]
            self.assertEqual(genannt, ["fehlt-mit-titel.png", "fehlt-html.png"])

    def test_export_bildpruefung_kennt_bilder_mit_verweis(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "da.png").write_bytes(b"x")
            src = Path(d) / "x.md"
            src.write_text(
                "# 1 Titel\n\n![Netzplan][plan] ![da][Da  Ist] ![Kurz] ![Leer][]\n\n[nur ein Link][link] ![ohne Ziel][nirgends] `![code][plan]`\n\n"
                "![im Netz][netz]\n\nEin Satz.\n[satz]: fehlt-im-satz.png ![satz]\n\n"
                "[plan]: fehlt-verweis.png\n[da ist]: da.png \"Titel\"\n[kurz]: <fehlt kurz.png>\n[leer]:\n  fehlt-leer.png 'Titel'\n"
                "[link]: fehlt-link.png\n[netz]: https://example.org/a.png\n", encoding="utf-8")
            r = subprocess.run([sys.executable, str(ROOT / "scripts/check_ressourcen.py"), str(src)],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 1, r.stderr)
            genannt = [z for z in r.stderr.splitlines() if z.startswith("Fehlende Datei")]
            self.assertEqual(genannt, [f"Fehlende Datei (Zeile 3): {n}" for n in ("fehlt-verweis.png", "fehlt kurz.png", "fehlt-leer.png")])

    def test_export_bildpruefung_klammern_im_pfad_und_eingerueckter_code(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "plan(1).png").write_bytes(b"x")
            src = Path(d) / "x.md"
            src.write_text(
                "# 1 Titel\n\n![da](plan(1).png) ![weg](fehlt(2).png)\n\n"
                "Ein Beispiel für die Schreibweise:\n\n    ![im Code](fehlt-eingerueckt.png)\n\n"
                "- Punkt\n\n    ![in der Liste](fehlt-liste.png)\n", encoding="utf-8")
            r = subprocess.run([sys.executable, str(ROOT / "scripts/check_ressourcen.py"), str(src)],
                               capture_output=True, text=True)
            genannt = [z.split(": ", 1)[1] for z in r.stderr.splitlines() if z.startswith("Fehlende Datei")]
            self.assertEqual(genannt, ["fehlt(2).png", "fehlt-liste.png"])


def doc_text(text, *extra):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "d.md"
        f.write_text(text, encoding="utf-8")
        return doc(f, *extra)


class RedteamSkripte(unittest.TestCase):
    """Befunde S1–S47 aus REDTEAM-BEFUNDE.md (02.12.2026), jeweils mit Gegenfall."""

    # --- check_doc.py: Geheimnisse (S1–S4, S7) -------------------------------------------
    def test_geheimnisse_in_ueblichen_schreibweisen(self):
        treffer = ["MYSQL_ROOT_PASSWORD: Sommer2026!", "DB_PASSWORD=Sommer2026!", "**Passwort:** Sommer2026!",
                 "**Kennwort**: Sommer2026!", "Zugang: https://admin:Sommer2026!@host.example.org/",
                 "API_KEY_PROD = abcd1234efgh"]
        harmlos = ["Passwort: siehe Passwortmanager", "Passwort: mindestens 12 Zeichen", "Token: keiner",
                   "Secret: none", "Passwortrichtlinie: Länge vor Komplexität", "Passwortmanager: Eintrag „PBS“",
                   "Quelle: https://example.org/pfad:8443/seite", "DB_PASSWORD=${DB_PASSWORD}"]
        _, r = doc_text("# 1 Test\n\n" + "\n\n".join(treffer + harmlos) + "\n")
        self.assertEqual(zeilen(r, "geheimnis."), [3 + 2 * i for i in range(len(treffer))], r["befunde"])

    def test_geheimnis_in_tabellenspalte(self):
        kopf = "# 1 Test\n\n| Benutzer | Passwort |\n|---|---|\n"
        code, r = doc_text(kopf + "| admin | Sommer2026! |\n| gast | <im Passwortmanager> |\n| x | siehe Tresor |\n", "--strict")
        self.assertEqual([(f["regel"], f["zeile"], f["gewicht"]) for f in funde(r, "geheimnis.")],
                         [("geheimnis.tabellenspalte", 5, "strict")])
        self.assertEqual(code, 1)
        _, r = doc_text("# 1 Test\n\n| Zugang | Ablage Zugangsdaten |\n|---|---|\n| SSH | Passwortmanager, Eintrag PBS |\n")
        self.assertEqual(funde(r, "geheimnis."), [])

    # --- check_doc.py: Summenzeilen (S10–S15) --------------------------------------------
    def _summen(self, tabelle):
        return funde(doc_text("# 1 K\n\n" + tabelle)[1], "rechnen.summenzeile")

    def test_summenzeilen_varianten(self):
        falsch = {
            "Gesamtkosten": "| Posten | Betrag |\n|---|---|\n| A | 100 € |\n| B | 200 € |\n| Gesamtkosten | 350 € |\n",
            "Std.": "| Phase | Dauer |\n|---|---|\n| A | 2 Std. |\n| B | 3 Std. |\n| Summe | 9 Std. |\n",
            "Sigma": "| Posten | h | Kosten |\n|---|---|---|\n| A | 4 | 100 € |\n| B | 6 | 100 € |\n| Σ | 10 | 250 € |\n",
            "Endsumme nach Zwischensumme": "| Phase | Stunden |\n|---|---|\n| A1 | 2 |\n| A2 | 3 |\n| Summe Analyse | 5 |\n| B1 | 10 |\n| B2 | 20 |\n| Summe | 99 |\n",
        }
        for name, tab in falsch.items():
            self.assertEqual(len(self._summen(tab)), 1, name)
        richtig = {
            "Zwischensumme": "| Posten | h |\n|---|---|\n| A | 2 |\n| B | 3 |\n| Zwischensumme Hardware | 5 |\n| C | 5 |\n| Summe | 10 |\n",
            "ca.": "| Phase | Stunden |\n|---|---|\n| A | 3 |\n| B | ca. 2 h |\n| C | 5 |\n| Summe | 10 |\n",
            "Gesamttest ist keine Summe": "| Phase | Stunden |\n|---|---|\n| Analyse | 3 |\n| Gesamttest | 4 |\n| Übergabe | 3 |\n| Summe | 10 |\n",
            "Nutzwert wird nicht summiert": "| Kriterium | Gewicht | A |\n|---|---|---|\n| X | 60 % | 8 |\n| Y | 40 % | 4 |\n| **Nutzwert** | 100 % | **6,40** |\n",
        }
        for name, tab in richtig.items():
            self.assertEqual(self._summen(tab), [], name)

    def test_nutzwertanalyse_gewichtete_summe(self):
        # Issue #82: bei einer Gewichtsspalte zählt Gewicht × Punkte; nur PBS (460 statt 455) ist falsch.
        tab = ("| Kriterium | Gewicht | PBS | Veeam | rsync-Skript |\n|---|---|---|---|---|\n"
               "| Einbindung in Proxmox | 30 | 5 | 3 | 2 |\n| Standortkopie | 25 | 5 | 4 | 3 |\n"
               "| Wiederherstellung | 25 | 4 | 4 | 2 |\n| Aufwand im Betrieb | 20 | 4 | 3 | 2 |\n"
               "| Summe | 100 | @@ | 350 | 225 |\n")
        f = self._summen(tab.replace("@@", "460"))
        self.assertEqual([(x["daten"]["spalte"], x["daten"]["angegeben"], x["daten"]["berechnet"]) for x in f],
                         [("PBS", 460, 455)])
        self.assertEqual(self._summen(tab.replace("@@", "455")), [])
        # Prozent- und Dezimalgewichte
        prozent = tab.replace("| 30 |", "| 30 % |").replace("| 25 |", "| 25 % |").replace("| 20 |", "| 20 % |")
        self.assertEqual(self._summen(prozent.replace("@@", "455")), [])
        dezimal = (tab.replace("| 30 |", "| 0,3 |").replace("| 25 |", "| 0,25 |").replace("| 20 |", "| 0,2 |")
                   .replace("| 100 |", "| 1 |"))
        self.assertEqual(self._summen(dezimal.replace("@@ | 350 | 225", "4,55 | 3,5 | 2,25")), [])
        # Gewichtsspalte selbst wird weiter schlicht summiert
        self.assertEqual(len(self._summen(tab.replace("@@", "455").replace("| Summe | 100 |", "| Summe | 90 |"))), 1)
        # Gewichte nicht lesbar: keine Abweichung melden statt einer falschen
        unklar = tab.replace("| 30 |", "| hoch |").replace("@@", "460")
        self.assertEqual([x["daten"]["spalte"] for x in self._summen(unklar)], ["Gewicht"])

    def test_nutzwert_teilnutzen_wird_nicht_doppelt_gewichtet(self):
        # Columns that already hold weight × points keep the plain sum check (templates/nutzwertanalyse.md).
        tab = ("# 1 Test\n\n| Kriterium | Gewicht | A Punkte | A Teilnutzen |\n|---|---|---|---|\n"
               "| Preis | 60 | 4 | 240 |\n| Aufwand | 40 | 3 | 120 |\n| **Summe** | 100 | 7 | %s |\n\nTabelle 1: Nutzwert\n")
        _, r = doc_text(tab % "360")
        self.assertEqual(funde(r, "rechnen.summenzeile"), [], r["befunde"])
        _, r = doc_text(tab % "370")
        self.assertEqual(len(funde(r, "rechnen.summenzeile")), 1)
        self.assertIn("berechnet 360", funde(r, "rechnen.summenzeile")[0]["befund"])

    def test_platzhalter_in_code_mit_doppelten_backticks(self):
        _, r = doc_text("# 1 Test\n\nDas Muster ``TODO: x`` ist Code, ``a `XXX` b`` auch.\n")
        self.assertEqual(funde(r, "platzhalter.offen"), [], r["befunde"])
        _, r = doc_text("# 1 Test\n\n`Code` und danach TODO: echt\n")
        self.assertEqual(len(funde(r, "platzhalter.offen")), 1)

    def test_markers_after_page_break_keep_their_lines(self):
        _, report = doc_text("Text\f???\n[TODO Betrag]\n")
        self.assertEqual(zeilen(report, "platzhalter.offen"), [2, 3])

    def test_todo_in_code_and_links(self):
        text = ("# 1 Test\n\n[TODO](https://example.org)\n- [ ] Aufgabe\n"
                "```\nTODO: ??? [TODO: Ort]\n```\n"
                "`TODO: ???` und `[TODO]`\n[TODO Preis ???] und [[OFFEN: ???]]\n")
        code, r = doc_text(text, "--strict")
        self.assertEqual(code, 1)
        self.assertEqual([(b["zeile"], b["befund"].strip()) for b in funde(r, "platzhalter.offen")], [
            (6, "[[TODO]] Ort"), (8, "[[TODO]]"),
            (9, "[[TODO]] Preis ???"), (9, "[[OFFEN]] ???"),
        ])

    def test_todo_in_double_brackets(self):
        # Findings are reported as "[[TODO]] …"; the same spelling in a document must count too.
        _, r = doc_text("# 1 Test\n\n[[TODO: Ort]]\n[[TODO]]\n`[[TODO Preis]]`\n[[TODOS]] [[TODO-Liste]]\n")
        self.assertEqual([(b["zeile"], b["befund"]) for b in funde(r, "platzhalter.offen")],
                         [(3, "[[TODO]] Ort"), (4, "[[TODO]]"), (5, "[[TODO]] Preis")])

    def test_offene_platzhalter_schreibweisen(self):
        # Issue #83: X runs may redact customer data.
        _, r = doc_text("# 1 Test\n\nText [[OFFEN: x]] und [TODO y] und TODO: z\n")
        self.assertEqual(len(funde(r, "platzhalter.offen")), 3, r["befunde"])
        _, r = doc_text("# 1 Test\n\nFirma XXX, ID XXXXXXXX.\n\nOffen ???\n\nWirklich?? Nein.\n")
        self.assertEqual(zeilen(r, "platzhalter.offen"), [5])
        self.assertEqual(funde(r, "platzhalter.offen")[0]["daten"]["typ"], "TODO")
        _, r = antrag_text("Gesamt: 40 Stunden\nFirma XXX, ID XXXXXXXX.\nOffen ????\n")
        self.assertEqual(r["platzhalter"], [{"typ": "TODO", "text": "", "zeile": 3}])
        harmlos = ("# 1 Test\n\nDas Muster `TODO: x` steht im Text. XXXL ist eine Größe, Xxx auch, und MAXXX ebenso. "
                   "Wirklich??\n\n```\n# TODO: im Code ???\nXXX\n```\n\nDas Todo-System und todo bleiben ohne Befund.\n")
        _, r = doc_text(harmlos)
        self.assertEqual(funde(r, "platzhalter.offen"), [], r["befunde"])

    # --- check_doc.py: Absätze ohne prüfbaren Beleg (Stilprüfung) ------------------------
    def test_absatz_ohne_beleg(self):
        leer = ("Ceph ist ein verteiltes Speichersystem, das von der Virtualisierungsplattform direkt auf den Knoten "
                "verwaltet wird und über die grafische Oberfläche eingerichtet werden kann. Es bietet den Vorteil, dass "
                "alle Knoten auf denselben Speicherpool zugreifen und die Replikation der Daten vom System selbst "
                "übernommen wird, was die Verwaltung im Alltag für die Administratoren spürbar vereinfacht.")
        belegt = ("Ich habe Ceph auf den drei Knoten testweise eingerichtet und nach einem Neustart den Abgleich "
                  "beobachtet. Mit der vorhandenen Anbindung dauerte er 38 min, wie das Protokoll in Anlage A2 zeigt, "
                  "und damit länger als das vereinbarte Wartungsfenster, weshalb ich mich für die Replikation über "
                  "ZFS entschieden habe und Ceph für dieses Projekt nicht weiter verfolgt habe.")
        luecke = leer.replace("spürbar vereinfacht.", "spürbar vereinfacht. [[NACHWEIS: Messung]]")
        kurz = "Ceph ist ein verteiltes Speichersystem."
        _, r = doc_text("# 1 Umsetzung\n\n" + "\n\n".join([leer, belegt, luecke, kurz, "- " + leer]) + "\n")
        kandidaten = funde(r, "beleg.absatz")
        self.assertEqual([k["zeile"] for k in kandidaten], [3], kandidaten)
        self.assertGreaterEqual(kandidaten[0]["daten"]["woerter"], 40)
        self.assertEqual(kandidaten[0]["gewicht"], "hinweis")
        self.assertEqual(r["exit_code"], 0, "Kandidaten sind Hinweise und ändern den Exit-Code nicht")

    # --- check_doc.py: Projektdokumentation ohne Front-Matter (#91) ----------------------
    def test_doku_ohne_frontmatter_bekommt_hinweis(self):
        kapitel = ("# 1 Einleitung\n\n## 1.1 Projektumfeld\n\nText.\n\n# 2 Projektplanung\n\n## 2.1 Projektphasen\n\n"
                   "# 3 Analysephase\n\n## 3.1 Ist-Analyse\n\n# 4 Entwurfsphase\n")
        code, r = doc_text(kapitel)
        treffer = funde(r, "kopf.ohne_frontmatter")
        self.assertEqual(len(treffer), 1, r["befunde"])
        self.assertEqual(treffer[0]["gewicht"], "hinweis")
        self.assertIn("ihk-projektdokumentation.md", treffer[0]["befund"])
        self.assertEqual(code, 0, "ein Hinweis ändert den Exit-Code nicht")
        # Mit Front-Matter (auch ohne pruefnummer) kein Befund dieser Regel.
        _, r = doc_text('---\ntitle: "Test"\n---\n\n' + kapitel)
        self.assertEqual(funde(r, "kopf."), [])

    def test_kein_frontmatter_hinweis_fuer_andere_texte(self):
        # Notizen, Projektakte und Facharbeit sind keine Projektdokumentation.
        for text in ("# 1 Einleitung\n\nKurze Notiz.\n\n# 2 Fazit\n",
                     "# Projektakte\n\n## Projektumfeld\n\n## Projektplanung\n"):
            _, r = doc_text(text)
            self.assertEqual(funde(r, "kopf."), [], text)
        for name in ("projektakte.md", "facharbeit-schule.md", "ihk-projektantrag.md"):
            _, r = doc(ROOT / "templates" / name)
            self.assertEqual(funde(r, "kopf."), [], name)

    def test_eigene_doku_ohne_kopf_wird_erkannt(self):
        # A self-written documentation uses its own chapter names; the title or three typical chapters suffice.
        _, r = doc_text("# Projektdokumentation\n\nPrüfling: Max Beispiel\n\n## 1. Einleitung\n\nText.\n\n## 2. Umsetzung\n\nText.\n")
        self.assertEqual(len(funde(r, "kopf.ohne_frontmatter")), 1)
        _, r = doc_text("# Mein Projekt\n\n## 1.1 Projektumfeld\n\nA.\n\n## 1.2 Projektziel\n\nB.\n\n## 2 Projektplanung\n\nC.\n")
        self.assertEqual(len(funde(r, "kopf.ohne_frontmatter")), 1)

    def test_vorlage_doku_ohne_kopf_hinweis(self):
        _, r = doc(ROOT / "templates" / "ihk-projektdokumentation.md")
        self.assertEqual(funde(r, "kopf."), [])

    # --- check_doc.py: Kunden- und Administratordokumentation als eigene Teile ------------
    TEIL_BASIS = "# Projektdokumentation\n\n# 1 Einleitung\n\nText.\n\n# 2 Umsetzung\n\nText.\n\n"

    def teile(self, text):
        code, r = doc_text(self.TEIL_BASIS + text)
        self.assertEqual(code, 0, "Hinweise ändern den Exit-Code nicht")
        self.assertEqual({f["gewicht"] for f in funde(r, "teil.")} - {"hinweis"}, set())
        return [(f["regel"], "Kunden" if "Kundendokumentation" in f["befund"].split(".")[0] else "Admin") for f in funde(r, "teil.")]

    def test_fehlende_teile_werden_gemeldet(self):
        self.assertEqual(self.teile(""), [("teil.fehlt", "Kunden"), ("teil.fehlt", "Admin")])
        self.assertEqual(self.teile("# Kundendokumentation\n\nSo melden Sie sich an.\n"), [("teil.fehlt", "Admin")])
        # Mentioning the part in a sentence is not the part.
        self.assertEqual(len(self.teile("Die Kundendokumentation liegt dem Kunden vor.\n")), 2)
        code, _ = doc_text(self.TEIL_BASIS, "--strict")
        self.assertEqual(code, 0, "--strict zählt nur Platzhalter und Geheimnisse")

    def test_vorhandene_teile_in_ueblichen_schreibweisen(self):
        for a, b in (("Kundendokumentation", "Administratordokumentation"), ("Benutzerhandbuch", "Admin-Dokumentation"),
                     ("A Anwenderanleitung", "B Betriebshandbuch"), ("Dokumentation für die Anwender", "Anleitung für Administratoren")):
            self.assertEqual(self.teile(f"# {a}\n\nText.\n\n# {b}\n\n## Aufbau\n\nText.\n"), [], a)
        self.assertEqual(self.teile("# Kunden- und Administratordokumentation\n\nText.\n"), [])

    def test_ueberschrift_ohne_inhalt(self):
        leer = "# Kundendokumentation\n<!-- Vorlage: … -->\n\n## 1 Zweck\n\n# Administratordokumentation\n\nText.\n"
        self.assertEqual(self.teile(leer), [("teil.leer", "Kunden")])
        # An open placeholder is already reported by platzhalter.offen, not twice.
        self.assertEqual(self.teile("# Kundendokumentation\n\n[[OFFEN: folgt]]\n\n# Administratordokumentation\n\nText.\n"), [])
        _, r = doc(ROOT / "templates" / "ihk-projektdokumentation.md")
        self.assertEqual([f["regel"] for f in funde(r, "teil.")], ["teil.leer", "teil.leer"])

    # --- check_doc.py: page limits apply to the main text only ----------------------------
    @staticmethod
    def seiten(n):
        """Prose that is estimated at n pages."""
        return "Wort " * (330 * n) + "\n\n"

    def umfang(self, text, *grenzen):
        _, r = doc_text(text, *grenzen)
        return [f["regel"] for f in funde(r, "umfang.")], r

    def test_seitenlimit_zaehlt_nur_den_textteil(self):
        haupt = "---\ntitle: X\n---\n\n# 1 Einleitung\n\n" + self.seiten(8) + "# 2 Umsetzung\n\n## 2.1 Aufbau\n\n" + self.seiten(8)
        rest = "".join(f"# {t}\n\n" + self.seiten(6) for t in ("Quellenverzeichnis", "Anlagen", "Anlage A1: Protokoll"))
        teile = "# Kundendokumentation\n\n## 1 Zweck\n\n" + self.seiten(6) + "# Administratordokumentation\n\n## 1 Aufbau\n\n" + self.seiten(6)
        regeln, r = self.umfang(haupt + rest + teile, "--min-pages", "15", "--max-pages", "25")
        self.assertEqual(regeln, [])
        self.assertAlmostEqual(r["seiten_textteil"], 16, delta=0.2)
        self.assertGreater(r["seiten_geschaetzt"], 45, "Die Schätzung der ganzen Datei bleibt sichtbar")
        # The rest must not hide a main text that is too short.
        regeln, r = self.umfang(haupt + rest + teile, "--min-pages", "18")
        self.assertEqual(regeln, ["umfang.unter"])
        self.assertIn("Textteil", funde(r, "umfang.")[0]["befund"])
        # A main text that really is too long.
        self.assertEqual(self.umfang(haupt + rest + teile, "--max-pages", "15")[0], ["umfang.ueber"])

    def test_textteil_endet_vor_nummerierten_teilen(self):
        haupt = "# 1 Einleitung\n\n" + self.seiten(3) + "# 2 Umsetzung\n\n" + self.seiten(3)
        # Word import: chapters of a part, or numbered appendices, on heading level 1.
        for titel in ("Benutzerhandbuch", "Anlagen", "Anhang"):
            _, r = self.umfang(haupt + f"# {titel}\n\n# 1 Zweck\n\n" + self.seiten(9))
            self.assertAlmostEqual(r["seiten_textteil"], 6, delta=0.2, msg=titel)
        # An unnumbered heading between two chapters belongs to the main text, as in check_pdf.py.
        _, r = self.umfang(haupt + "# Zwischenstand\n\n" + self.seiten(2) + "# 3 Fazit\n\n" + self.seiten(1))
        self.assertAlmostEqual(r["seiten_textteil"], 9, delta=0.2)

    def test_seitenlimit_ohne_nummerierte_hauptkapitel(self):
        regeln, r = self.umfang("# Bericht\n\n## Aufbau\n\n" + self.seiten(6), "--max-pages", "5")
        self.assertEqual(regeln, ["umfang.ueber"])
        self.assertNotIn("seiten_textteil", r)
        self.assertIn("ganze Datei", funde(r, "umfang.")[0]["befund"])

    # --- check_doc.py: numbering restarts in the separate parts ---------------------------
    @staticmethod
    def vorlagen_mit_teilen():
        """Main template up to its customer part, followed by the two part templates."""
        haupt, kunde, admin = ((ROOT / "templates" / f"{n}.md").read_text(encoding="utf-8")
                               for n in ("ihk-projektdokumentation", "kunden-dokumentation", "admin-dokumentation"))
        return haupt[:haupt.index("# Kundendokumentation")] + kunde + "\n\n" + admin

    def gliederung(self, text):
        _, r = doc_text(text)
        return [(f["regel"].split(".")[1], f["befund"]) for f in funde(r, "gliederung.") if "unnummeriert" not in f["regel"]]

    def test_nummerierung_beginnt_je_teil_neu(self):
        self.assertEqual(self.gliederung(self.vorlagen_mit_teilen()), [])
        # Word import: part and its chapters on the same heading level.
        self.assertEqual(self.gliederung(self.TEIL_BASIS + "# Benutzerhandbuch\n\n# 1 Zweck\n\n# 2 Anmeldung\n"), [])
        # One numbering through the whole file stays valid.
        self.assertEqual(self.gliederung(self.TEIL_BASIS + "# Kundendokumentation\n\n## 3 Zweck\n\n## 4 Hilfe\n"), [])

    def test_echter_sprung_trotz_teilen(self):
        text = self.vorlagen_mit_teilen()
        for alt, neu, sprung in (("## 2 Voraussetzungen", "## 3 Voraussetzungen", "1 → 3"),
                                 ("## 2 Zugänge", "## 3 Zugänge", "1 → 3"),
                                 ("## 1.2 Projektziel", "## 1.4 Projektziel", "1.1 → 1.4")):
            self.assertIn(alt, text)
            self.assertIn(("sprung", f"Nummerierungssprung: {sprung}"), self.gliederung(text.replace(alt, neu)))
        # Only the start of a part may restart, and only at 1.
        teil = self.TEIL_BASIS + "# Kundendokumentation\n\n"
        self.assertEqual(self.gliederung(teil + "## 4 Zweck\n"), [("sprung", "Nummerierungssprung: 2 → 4")])
        self.assertEqual(self.gliederung(teil + "## 1 Zweck\n\n## 1 Hilfe\n"), [("sprung", "Nummerierungssprung: 1 → 1")])
        # A numbered chapter about the documentation is no separate part.
        self.assertEqual(self.gliederung(self.TEIL_BASIS + "# 3 Kundendokumentation\n\n# 1 Zweck\n"),
                         [("sprung", "Nummerierungssprung: 3 → 1")])

    def test_einzelnes_unterkapitel_je_teil(self):
        teile = "# Kundendokumentation\n\n## 1 Zweck\n\n### 1.1 A\n\n# Administratordokumentation\n\n## 1 Aufbau\n\n### 1.1 B\n"
        self.assertEqual([b.split(" hat ")[0] for _, b in self.gliederung(self.TEIL_BASIS + teile)],
                         ["Kapitel 1 (Kundendokumentation)", "Kapitel 1 (Administratordokumentation)"])

    def test_begruendeter_entfall(self):
        satz = "Die Kundendokumentation entfällt, weil das Projekt keine Benutzer hat.\n\n"
        self.assertEqual(self.teile(satz + "# Administratordokumentation\n\nText.\n"), [])
        for satz in ("Eine Kundendokumentation ist nicht erforderlich. Das Projekt hat keine Benutzer.",
                     "Auf die Kundendokumentation wird verzichtet,\nda nur die IT das System bedient."):
            self.assertEqual(self.teile(satz + "\n\n# Administratordokumentation\n\nText.\n"), [], satz)
        # Negated or unexplained waivers and waivers of something else keep the hint.
        for satz in ("Die Kundendokumentation darf nicht entfallen, weil es Benutzer gibt.",
                     "Auf die Kundendokumentation wird nicht verzichtet, da die IHK sie verlangt.",
                     "Die Kundendokumentation entfällt nicht, denn es gibt Benutzer.",
                     "Die Kundendokumentation entfällt.",
                     "Die Schulung entfällt, weil keine Zeit war. Die Kundendokumentation folgt."):
            self.assertEqual(self.teile(satz + "\n\n# Administratordokumentation\n\nText.\n"), [("teil.fehlt", "Kunden")], satz)
        # Only the customer documentation may be left out.
        self.assertEqual(self.teile("Die Administratordokumentation entfällt.\n\n# Kundendokumentation\n\nText.\n"),
                         [("teil.fehlt", "Admin")])

    def test_teile_nur_bei_projektdokumentation(self):
        for name in ("projektakte.md", "facharbeit-schule.md", "ihk-projektantrag.md", "kunden-dokumentation.md"):
            _, r = doc(ROOT / "templates" / name)
            self.assertEqual(funde(r, "teil."), [], name)
        for f in (ROOT / "examples").glob("*.md"):
            _, r = doc(f)
            self.assertEqual(funde(r, "teil."), [], f.name)

    # --- leere Eingabe (S16) -------------------------------------------------------------
    def test_leere_datei_ist_exit2(self):
        for inhalt in ("", "\n\n  \n"):
            with tempfile.TemporaryDirectory() as d:
                f = Path(d) / "leer.md"
                f.write_text(inhalt, encoding="utf-8")
                for skript in ("check_doc.py", "check_antrag.py"):
                    p = subprocess.run([sys.executable, str(ROOT / "scripts" / skript), str(f), "--strict", *KAMMER.get(skript, ())],
                                       capture_output=True, text=True)
                    self.assertEqual(p.returncode, 2, skript)
                    self.assertIn("nichts geprüft", p.stderr, skript)

    # --- check_antrag.py: Gesamtzeilen (S17–S19) -----------------------------------------
    def test_gesamtzeile_ohne_einheit(self):
        code, r = antrag_text("# Antrag\n\n## Zeitplanung\nAnalyse – 8 Stunden\nUmsetzung – 30 Stunden\n\nGesamt: 45\n")
        self.assertEqual(r["gesamt_stunden"], 45)
        self.assertEqual(code, 1)
        self.assertTrue(any(f["stufe"] == "P-A" and f["kategorie"] == "rahmen" for f in r["befunde"]), befund_text(r))

    def test_gesamtzeile_schreibweisen(self):
        for zeile in ("Total: 40 Stunden", "∑ 40 Stunden", "Σ 40 h", "Gesamtaufwand: 40 Stunden", "Insgesamt 40 h", "Summe: 40"):
            code, r = antrag_text(f"# Antrag\n\nAnalyse – 8 Stunden\nUmsetzung – 32 Stunden\n{zeile}\n")
            self.assertEqual((r["gesamt_stunden"], code), (40, 0), zeile + " " + befund_text(r))
            self.assertEqual(len(r["gesamtzeilen"]), 1, zeile)

    def test_gesamttest_ist_eine_phase(self):
        code, r = antrag_text("# Antrag\n\nAnalyse – 8 Stunden\nUmsetzung – 28 Stunden\nGesamttest und Abnahme – 4 Stunden\nGesamt: 40 Stunden\n")
        self.assertEqual((r["gesamt_stunden"], code, len(r["gesamtzeilen"])), (40, 0, 1), befund_text(r))

    # --- check_antrag.py: Listen (S20–S23, S25) ------------------------------------------
    def test_flache_stundenliste(self):
        liste = "- Analyse (8 h)\n- Planung (10 h)\n- Umsetzung (16 h)\n- Dokumentation (6 h)\n\nGesamt: 40 Stunden\n"
        code, r = antrag_text("# Antrag\n\n## Zeitplanung\n" + liste)
        self.assertEqual((code, len(r["phasen"])), (0, 4), befund_text(r))
        code, r = antrag_text("# Antrag\n\n## Zeitplanung\n" + liste.replace("(6 h)", "(5 h)"))
        self.assertEqual(code, 1, "39 h gegen Gesamt 40 muss auffallen")

    def test_phasen_als_ueberschriften(self):
        text = ("# Antrag\n\n### Phase 1: Analyse\n- Ist-Aufnahme (3 h)\n- Soll-Konzept (5 h)\n\n"
                "### Phase 2: Umsetzung\n- Installation (32 h)\n\nGesamt: 40 Stunden\n")
        code, r = antrag_text(text)
        self.assertEqual(code, 0, befund_text(r))

    def test_verschachtelte_liste_zaehlt_nicht_doppelt(self):
        text = ("# Antrag\n\nAnalyse – 8 Stunden\n- Ist-Aufnahme (4 h)\n  - Interviews (2 h)\n  - Inventar (2 h)\n"
                "- Anforderungen (4 h)\nUmsetzung – 32 Stunden\nGesamt: 40 Stunden\n")
        code, r = antrag_text(text)
        self.assertEqual(code, 0, befund_text(r))

    def test_phase_mit_klammerzusatz_und_kommentar(self):
        text = ("# Antrag\n\n<!-- Analyse – 9 Stunden (alter Stand) -->\nAnalyse – 8 Stunden (Ist-Analyse, Soll-Konzept)\n"
                "Umsetzung – 32 Stunden\nGesamt: 40 Stunden\n")
        code, r = antrag_text(text)
        self.assertEqual((code, [p["stunden"] for p in r["phasen"]]), (0, [8, 32]), befund_text(r))

    def test_feld_nur_mit_kommentar_ist_leer(self):
        _, r = antrag_text("# Antrag\n\n## Projektumfeld\n<!-- hier eintragen -->\n\n## Ziel\n---\n\n## Zeit\nGesamt: 40 Stunden\n")
        self.assertEqual(sorted(f["stelle"] for f in r["befunde"] if f["regel"] == "leeres_feld.abschnitt"),
                         ["Projektumfeld", "Ziel"])

    # --- check_antrag.py: Tabellen (S27–S29) ---------------------------------------------
    def test_tabellen_spaltenwahl(self):
        faelle = {
            "Nr-Spalte": "| Nr | Phase | Stunden |\n|---|---|---|\n| 1 | Analyse | 8 |\n| 2 | Umsetzung | 32 |\n| | Summe | 40 |\n",
            "Total": "| Phase | Stunden |\n|---|---|\n| Analyse | 8 |\n| Umsetzung | 32 |\n| Total | 40 |\n",
            "Dauer (h)": "| Phase | Dauer (h) |\n|---|---|\n| Analyse | 8 |\n| Umsetzung | 32 |\n| Summe | 40 |\n",
            "Stundensatz daneben": "| Posten | Stundensatz | Stunden | Kosten |\n|---|---|---|---|\n| Analyse | 15 | 8 | 120 |\n"
                                   "| Umsetzung | 15 | 32 | 480 |\n| Summe | | 40 | 600 |\n",
        }
        for name, tab in faelle.items():
            code, r = antrag_text("# Antrag\n\n" + tab)
            self.assertEqual((r["gesamt_stunden"], code), (40, 0), name + ": " + befund_text(r))

    # --- check_antrag.py: Exit 2 über die Kommandozeile ----------------------------------
    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_konvertiert_ohne_gesamtzeile_exit2(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "a.html"
            f.write_text("<h1>Antrag</h1><p>Analyse – 8 Stunden</p><p>Umsetzung – 30 Stunden</p>", encoding="utf-8")
            p = subprocess.run([sys.executable, str(ROOT / "scripts/check_antrag.py"), str(f), "--json", "--kammer", "leipzig"],
                               capture_output=True, text=True)
            self.assertEqual(p.returncode, 2)
            self.assertEqual(json.loads(p.stdout)["exit_code"], 2)

    # --- wirtschaftlichkeit.py (S38, S40, S41) -------------------------------------------
    def test_nwa_kodierung_und_sonderwerte(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "n.csv"
            f.write_bytes("Kriterium;Gewicht;A;B\nVerfügbarkeit;60;8;5\nKosten;40;4;9\n".encode("cp1252"))
            self.assertIn("**6,40**", wirt("nwa", str(f)), "Excel-CSV in Windows-Kodierung muss lesbar sein")
            f.write_text("Kriterium;Gewicht;A;B\nX;60;nan;5\nY;40;4;9\n", encoding="utf-8")
            p = wirt_roh("nwa", str(f))
            self.assertEqual(p.returncode, 2)
            self.assertNotIn("Traceback", p.stderr)
            f.write_text("Kriterium;Gewicht;A;B\nX;50;8;4\nY;50;4;8\n", encoding="utf-8")
            self.assertIn("Gleichstand", wirt("nwa", str(f)))
        self.assertEqual(wirt_roh("kosten", "--posten", "HW:inf").returncode, 2)

    # --- export.sh, dist.sh (S44, S45, S47) ----------------------------------------------
    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_export_schalter_und_quelle(self):
        import os
        with tempfile.TemporaryDirectory() as d:
            src, out = Path(d) / "x.md", Path(d) / "x.html"
            src.write_text("# Titel\n\nText.\n", encoding="utf-8")
            out.write_text("ALT", encoding="utf-8")
            sh = ["bash", str(ROOT / "scripts/export.sh")]
            p = subprocess.run(sh + [str(src), "html"], capture_output=True, text=True, env={**os.environ, "FORCE": "0"})
            self.assertEqual((p.returncode, out.read_text(encoding="utf-8")), (2, "ALT"), "FORCE=0 ist nicht gesetzt")
            subprocess.run(sh + [str(src), "html"], check=True, capture_output=True,
                           env={**os.environ, "FORCE": "1", "NUMBER_SECTIONS": "0"})
            html = out.read_text(encoding="utf-8")
            self.assertIn("<h1", html)
            self.assertNotIn("header-section-number", html, "NUMBER_SECTIONS=0 ist nicht gesetzt")
            subprocess.run(sh + [str(src), "html"], check=True, capture_output=True,
                           env={**os.environ, "FORCE": "1", "NUMBER_SECTIONS": "1"})
            self.assertIn("header-section-number", out.read_text(encoding="utf-8"))
            vorher = src.read_text(encoding="utf-8")
            p = subprocess.run(sh + [str(src), "html", str(src)], capture_output=True, text=True,
                               env={**os.environ, "FORCE": "1"})
            self.assertEqual((p.returncode, src.read_text(encoding="utf-8")), (2, vorher), "Quelle darf nie Ziel sein")

    @unittest.skipUnless(shutil.which("zip"), "zip fehlt")
    def test_dist_paket(self):
        import os
        with tempfile.TemporaryDirectory() as d:
            p = subprocess.run(["bash", str(ROOT / "scripts/dist.sh"), "rel.zip"], cwd=d, capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            ziel = Path(d) / "rel.zip"
            self.assertTrue(ziel.is_file(), "relatives Ziel gehört ins Aufrufverzeichnis")
            namen = subprocess.run(["unzip", "-Z1", str(ziel)], capture_output=True, text=True).stdout
            self.assertIn("abschlussarbeit/SKILL.md", namen)
            for verboten in ("/.git/", "tests/runs/", "__pycache__", ".DS_Store"):
                self.assertNotIn(verboten, namen)
            p = subprocess.run(["bash", str(ROOT / "scripts/dist.sh"), "rel.zip"], cwd=d, capture_output=True, text=True,
                               env={**os.environ, "FORCE": "0"})
            self.assertEqual(p.returncode, 2, "FORCE=0 ersetzt nicht")

    def test_dist_nennt_name_und_version(self):
        def frage(option):
            return subprocess.run(["bash", str(ROOT / "scripts/dist.sh"), option], capture_output=True, text=True).stdout.strip()
        self.assertEqual(frage("--name"), "abschlussarbeit")
        self.assertRegex(frage("--version"), r"^\d+\.\d+\.\d+$")
        self.assertIn(f"## {frage('--version')} ", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))


class Referenzen(unittest.TestCase):
    """Welle 2: Die Referenzen widersprechen sich nicht und folgen den Merkblättern (Abruf 02.12.2026)."""

    REF = ROOT / "references"

    def lies(self, rel):
        return (ROOT / rel).read_text(encoding="utf-8")

    def zeile(self, rel, anfang):
        treffer = [l for l in self.lies(rel).splitlines() if l.startswith(anfang)]
        self.assertEqual(len(treffer), 1, f"{rel}: genau eine Zeile mit {anfang!r} erwartet")
        return treffer[0]

    def test_zahlen_nur_in_ihk_anforderungen(self):
        # 40 h (VO § 20) sind bewusst ausgenommen: Sie stehen als Rahmen in Katalog und Beispielen.
        muster = {
            "Seitenumfang": r"\b(10|15|20|25) Seiten\b|\b15 ?(–|-|bis) ?(max\. )?25\b|12 dichte",
            "Dateigröße": r"(?<![\d,])4 ?MB\b(?!/s)",
            "Präsentationsdauer": r"\b13 ?(–|-|bis) ?15\b|\b15 ?min",
            "Fristen": r"\b(01\.0[39]|31\.03|30\.09|15\.05|15\.11)\.",
            "Zulassungshürde": r"\b30 Punkte",
        }
        import re
        funde = []
        # kammer-<key>.md ist für die Werte der jeweiligen Kammer selbst die eine Stelle.
        dateien = ([d for d in sorted(self.REF.glob("*.md")) if d.name != "ihk-anforderungen.md" and not d.name.startswith("kammer-")]
                   + sorted((ROOT / "modes").glob("*.md")) + [ROOT / "SKILL.md"])
        for d in dateien:
            for nr, z in enumerate(d.read_text(encoding="utf-8").splitlines(), 1):
                for name, m in muster.items():
                    if re.search(m, z):
                        funde.append(f"{d.name}:{nr} {name}: {z[:80]}")
        self.assertEqual(funde, [], "IHK-Zahlen gehören nur nach ihk-anforderungen.md")

    def test_abschnittsverweise_haben_ein_ziel(self):
        """„datei.md §4“ must name a numbered section of that file, and a named section has to exist there."""
        import re
        quellen = [ROOT / "SKILL.md"] + [d for ordner, muster in (("references", "*.md"), ("modes", "*.md"), ("templates", "*.md"), ("scripts", "*.py"))
                                        for d in sorted((ROOT / ordner).glob(muster))]
        funde, gesehen = [], 0
        for d in quellen:
            for nr, z in enumerate(d.read_text(encoding="utf-8").splitlines(), 1):
                for name, abschnitt in re.findall(r"([\w-]+\.md)`?,? §\s?(\d+)", z):
                    gesehen += 1
                    ziel = self.REF / name
                    if not ziel.is_file() or not re.search(rf"^## {abschnitt}\. ", ziel.read_text(encoding="utf-8"), re.M):
                        funde.append(f"{d.name}:{nr} {name} §{abschnitt}")
        self.assertGreater(gesehen, 0, "der Test findet keine Verweise mehr")
        self.assertEqual(funde, [], "Verweis auf einen Abschnitt, den es nicht gibt")

    def test_grenzwerte_verweisen_auf_die_kammerdatei(self):
        """ihk-anforderungen.md holds the regulation only; page limits, form and order are chamber values."""
        for rel in ("scripts/check_pdf.py", "scripts/check_doc.py"):
            self.assertFalse("ihk-anforderungen.md" in self.lies(rel), f"{rel} nennt ihk-anforderungen.md")
        self.assertIn("kammer-<key>.md", self.lies("scripts/check_pdf.py").split("SCHLUSS = ", 1)[1].split("\n\n", 1)[0])

    def test_deckblatt_nennt_praktikumsbetrieb(self):
        z = self.zeile("references/kammer-leipzig.md", "| Deckblatt |")
        for angabe in ("Projektthema", "Name und Vorname", "Prüflingsnummer", "Ausbildungsberuf",
                       "Ausbildungsbetrieb und Praktikumsbetrieb", "Projektzeitraum"):
            self.assertIn(angabe, z)
        vorlage = self.lies("templates/ihk-projektdokumentation.md")
        kopf = vorlage.split("---")[1]
        for feld in ("title:", "author:", "pruefnummer:", "beruf:", "ausbildungsbetrieb:", "praktikumsbetrieb:", "projektzeitraum:"):
            self.assertIn(feld, kopf)

    def test_umschulung_praktikumsbetrieb_nicht_mehr_nv(self):
        t = self.lies("references/kammer-leipzig.md")
        abschnitt = t.split("**Umschulung:**")[1].split("\n## ")[0]
        self.assertNotIn("Ob Praktikumsbetrieb oder Bildungsträger", abschnitt)
        self.assertIn("Umschüler tragen den Praktikumsbetrieb ein", abschnitt)

    def test_anlagenregeln_und_meilensteine(self):
        z = self.zeile("references/kammer-leipzig.md", "| Anlagen |")
        for teil in ("Anlagenverzeichnis", "fortlaufend nummeriert", "auf jede Anlage verwiesen"):
            self.assertIn(teil, z)
        self.assertTrue(z.rstrip().endswith("| V | L-149 |"), "„darf maximal“ ist V, nicht V (soll)")
        self.assertIn("Meilensteinen", self.zeile("references/kammer-leipzig.md", "| Textteil: Inhalt |"))
        vorlage = self.lies("templates/ihk-projektdokumentation.md")
        self.assertIn("## Anlagenverzeichnis", vorlage)
        self.assertIn("Meilensteine", vorlage)
        self.assertIn("Anlagenverzeichnis", self.lies("references/kammer-leipzig.md").split("## Checkliste")[1])

    def test_status_soll_stellen(self):
        t = self.lies("references/kammer-leipzig.md")
        self.assertIn("| V; Umfang V (soll) |", self.zeile("references/kammer-leipzig.md", "| Kunden- und Administratordokumentation |"))
        self.assertNotIn("Präsentation max. 15 min", t)
        self.assertIn("gilt als nicht erbracht (L-149)", t)
        self.assertIn("0 Punkten bewertet (L-111)", t)

    def test_nachweisziele_und_stand(self):
        t = self.lies("references/ihk-anforderungen.md")
        z = self.zeile("references/ihk-anforderungen.md", "| Nachweisziele |")
        for nr in range(1, 7):
            self.assertIn(f"({nr})", z)
        self.assertIn("Schwachstellen", z)
        self.assertIn("Recherchestand: 02.12.2026", t)
        self.assertNotIn("http", t, "URLs stehen in research/quellen.md")
        q = self.lies("research/quellen.md")
        self.assertIn("mb-04-149", q)
        self.assertIn("FAQ Hilfsmittel in der Prüfung", q)

    def test_widerspruchsstellen_behoben(self):
        c = self.lies("references/checklisten.md")
        self.assertNotIn("Kennzeichnung ergänzt", c)
        self.assertIn("[V] Inhaltsverzeichnis auf gesondertem Blatt", self.lies("references/kammer-leipzig.md"))
        self.assertNotIn("gesondertem Blatt", c, "Vorgabe einer einzelnen Kammer")
        self.assertNotIn("(Anhang)", c)
        self.assertNotIn("Anhang (Kundendoku", self.lies("references/dokumentarten.md"))
        q = self.lies("references/qualitaetspruefung.md")
        self.assertEqual(q.count("Projektantrag"), 1, "Projektantrag nur noch im Geltungsbereich")
        self.assertNotIn("wird nicht mehr abgelehnt", self.lies("references/antragspruefung-leipzig.md"))
        zeilen = self.lies("references/antragspruefung.md").split("## Ausgabeformat (Antrag)")[1].splitlines()
        i = [n for n, l in enumerate(zeilen) if re.match(r"\d\. \*\*", l)]
        self.assertEqual(i, list(range(i[0], i[0] + 7)), "Ausgabeformat 1–7 zusammenhängend")
        self.assertTrue(zeilen[i[0]].startswith("1. **Kammer**"), "Jeder Bericht nennt zuerst die Kammer")
        self.assertIn("V, V (soll) oder P", self.lies("modes/ihk.md"))
        self.assertIn("Ist das Dokument ein Projektantrag", self.lies("modes/redteam.md"))

    def test_export_md_verspricht_nichts_falsches(self):
        e = self.lies("references/export.md")
        self.assertNotIn("passend zu den Layoutvorgaben", e)
        self.assertNotIn("--lof", e)
        for alt in ("LuaLaTeX", "LINESTRETCH", "TEXBIN", "pdfunite"):
            self.assertNotIn(alt, e, "LaTeX-Weg ist entfallen")
        self.assertIn("check_pdf.py", e)
        skript = self.lies("scripts/export.sh")
        import re
        for var in set(re.findall(r"`([A-Z_]{3,})(?:=[^`]*)?`", e)):
            self.assertIn(var, skript, f"export.md nennt {var}, das Skript kennt es nicht")


def seitentext(pdf, seite):
    return subprocess.run(["pdftotext", "-layout", "-f", str(seite), "-l", str(seite), str(pdf), "-"],
                          capture_output=True, text=True).stdout


def seiten(pdf):
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", out, re.M).group(1))


def check_pdf(pdf, *extra):
    p = subprocess.run([sys.executable, str(ROOT / "scripts/check_pdf.py"), str(pdf), "--json", *extra],
                       capture_output=True, text=True)
    return p.returncode, (json.loads(p.stdout) if p.stdout.strip() else {}), p


def kategorien(r):
    return {b["kategorie"] for b in r["befunde"]}


class TypstExport(unittest.TestCase):
    """export.sh (PDF über Typst) und check_pdf.py. Die Doku-Vorlage wird einmal exportiert
    und von den Tests zu Deckblatt, Schrift, Seitenzählung und Wortbestand geteilt."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        d = Path(cls.tmp.name)
        cls.md = d / "doku.md"
        cls.pdf = d / "doku.pdf"
        cls.r = None
        if PDF_WERKZEUGE:
            shutil.copy(ROOT / "templates/ihk-projektdokumentation.md", cls.md)
            cls.r = export(cls.md, "pdf", cls.pdf, TOC=None)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_standardwerte_stehen_nur_in_fisi_typ(self):
        """Die Gestaltungsregeln nennen dieselben Werte wie die Typst-Vorlage; export.sh kennt keine."""
        typ = (ROOT / "assets/fisi.typ").read_text(encoding="utf-8")
        kopf = typ[typ.index("#let fisi("):typ.index(") = {", typ.index("#let fisi("))]

        def wert(name):
            m = re.search(rf"(?m)^  {name}: ([^,]+),", kopf)
            self.assertTrue(m, f"{name} fehlt im Kopf von fisi()")
            return m.group(1).strip().strip('"')

        def deutsch(mass):  # 20.14pt -> 20,14 pt
            zahl, einheit = re.fullmatch(r"([0-9.]+)(pt|mm|%)", mass).groups()
            return f"{zahl.replace('.', ',')} {einheit}"

        regeln = (ROOT / "references/gestaltung.md").read_text(encoding="utf-8")
        self.assertIn(f"{wert('schrift')} {deutsch(wert('schriftgrad'))}", regeln)
        for name in ("zeilenvorschub", "tabellenzeile", "rand", "bildhoehe"):
            self.assertIn(deutsch(wert(name)), regeln, f"gestaltung.md nennt {name} anders als fisi.typ")
        skript = (ROOT / "scripts/export.sh").read_text(encoding="utf-8")
        for name in ("schrift", "schriftgrad", "zeilenvorschub", "tabellenzeile", "rand"):
            self.assertNotIn(wert(name), skript, f"export.sh wiederholt den Standardwert von {name}")
        self.assertNotIn(":-0.", skript, "kein Standardwert für die Bildhöhe")

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_gesetzte_werte_erreichen_die_vorlage(self):
        with tempfile.TemporaryDirectory() as d:
            md = Path(d) / "a.md"
            md.write_text("# 1 Test\n\n" + "Wort " * 4000 + "\n", encoding="utf-8")

            def seiten(**env):
                pdf = Path(d) / "a.pdf"
                r = export(md, "pdf", pdf, FORCE="1", **env)
                self.assertEqual(r.returncode, 0, r.stderr)
                return check_pdf(pdf)[1]["seiten"]

            normal = seiten()
            self.assertGreater(seiten(FONTSIZE="14pt", ZEILENVORSCHUB="26pt"), normal)
            self.assertGreater(seiten(MARGIN="40mm"), normal)
            for name, falsch in (("MARGIN", "breit"), ("MAXIMGHEIGHT", "2")):
                r = export(md, "pdf", Path(d) / "b.pdf", **{name: falsch})
                self.assertEqual(r.returncode, 2, name)

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_deckblatt_und_verzeichnis(self):
        self.assertEqual(self.r.returncode, 0, self.r.stderr)
        pdf = self.pdf
        s1, s2, s3 = (seitentext(pdf, n) for n in (1, 2, 3))
        for w in ["Projektthema", "Name, Vorname", "Prüflingsnummer", "Ausbildungsberuf",
                  "Ausbildungsbetrieb", "Praktikumsbetrieb", "Projektzeitraum"]:
            self.assertIn(w, s1)
        self.assertNotIn("Inhaltsverzeichnis", s1)
        self.assertIn("Inhaltsverzeichnis", s2)
        # Kapitel 1 beginnt auf einer neuen Seite nach dem Verzeichnis (das Verzeichnis der
        # Vorlage braucht zwei Seiten; wie viele es sind, ist nicht Gegenstand des Tests).
        _, r, _ = check_pdf(pdf, "--quelle", str(self.md))
        ab = r["textteil"]["ab"]
        self.assertGreaterEqual(ab, 3)
        kapitelseite = seitentext(pdf, ab)
        self.assertIn("1.1 Projektumfeld", kapitelseite)
        self.assertNotIn(". . .", kapitelseite, "auf der Kapitelseite steht kein Verzeichniseintrag mehr")
        self.assertNotIn("1 Einleitung\n", "".join(z.strip() + "\n" for z in s2.splitlines() if ". ." not in z and "· ·" not in z),
                         "Kapitel 1 steht nicht auf der Verzeichnisseite")
        del s3
        gesamt = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True).stdout
        self.assertNotIn("1 1 Einleitung", gesamt)

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_running_header_names_the_part_from_its_first_page(self):
        """Every page of a part, including its first, carries that part's title in the header."""
        with tempfile.TemporaryDirectory() as d:
            md, pdf = Path(d) / "a.md", Path(d) / "a.pdf"
            md.write_text('---\ntitle: "Testtitel"\nsubtitle: "Kurztitel"\n---\n\n# 1 Einleitung\n\nText.\n\n'
                          "# Kundendokumentation\n\n" + "Wort " * 900 + "\n\n"
                          "# Administratordokumentation\n\nText.\n", encoding="utf-8")
            r = export(md, "pdf", pdf, DECKBLATT="0", TOC="0")
            self.assertEqual(r.returncode, 0, r.stderr)
            pages = [[z.strip() for z in seitentext(pdf, n).splitlines() if z.strip()]
                     for n in range(1, seiten(pdf) + 1)]
        customer = len(pages) - 2
        self.assertGreater(customer, 1, "the customer part must span several pages")
        self.assertEqual([p[0] for p in pages],
                         ["Kurztitel"] + ["Kundendokumentation"] * customer + ["Administratordokumentation"])
        self.assertEqual([p[-1] for p in pages],
                         ["Seite 1 von 1"] + [f"Seite {n} von {customer}" for n in range(1, customer + 1)]
                         + ["Seite 1 von 1"])

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_pdf_placeholders(self):
        source = Path(self.tmp.name) / "markers.typ"
        pdf = source.with_suffix(".pdf")
        source.write_text(
            '`XX AXXX XXX1 xx xxx ?? TODO [TODOist]`#pagebreak()'
            '`[[OFFEN: Ort]] [TODO Ort] TODO: XXX XXXX ??? ????`\\ '
            '`[[NACHWEIS: Bild]] [[OFFEN]] [[QUELLE]]`',
            encoding="utf-8")
        subprocess.run([TYPST, "compile", str(source), str(pdf)], check=True)
        code, result, _ = check_pdf(pdf)
        findings = [b for b in result["befunde"] if b["regel"] == "platzhalter.offen"]
        self.assertEqual([(b["stelle"], b["gewicht"]) for b in findings], [("Seite 2", "immer")] * 8)
        self.assertEqual(code, 1)

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_pdf_placeholder_across_page_break(self):
        """A placeholder split by a page break is reported once, on its first page, without header and footer."""
        source = Path(self.tmp.name) / "split.typ"
        pdf = source.with_suffix(".pdf")
        source.write_text(
            '#set page(header: [Kurztitel #h(1fr) Name, Vorname], '
            'footer: context [Fusstext #h(1fr) Seite #counter(page).display() von 4])\n'
            '`Text [[OFFEN: Ort]] [[QUELLE: Microsoft Learn –`#pagebreak()'
            '`NPS; URL, Abrufdatum]] Text [[NACHWEIS: Bild]] [TODO: Datum`#pagebreak()'
            '`eintragen] Text`#pagebreak()`Text`',
            encoding="utf-8")
        subprocess.run([TYPST, "compile", str(source), str(pdf)], check=True)
        code, result, _ = check_pdf(pdf)
        self.assertEqual([(b["stelle"], b["befund"]) for b in funde(result, "platzhalter.offen")],
                         [("Seite 1", "Offener Platzhalter: [[OFFEN: Ort]]"),
                          ("Seite 1", "Offener Platzhalter: [[QUELLE: Microsoft Learn – NPS; URL, Abrufdatum]]"),
                          ("Seite 2", "Offener Platzhalter: [[NACHWEIS: Bild]]"),
                          ("Seite 2", "Offener Platzhalter: [TODO: Datum eintragen]")])
        self.assertEqual(code, 1)

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_hinweis_ohne_frontmatter_oder_pruefnummer(self):
        """#91: Ohne Front-Matter oder „pruefnummer:“ nennt der PDF-Export die Vorlage; Exit-Code bleibt 0."""
        self.assertNotIn("Deckblatt", self.r.stderr, "die Vorlage trägt pruefnummer: kein Hinweis")
        faelle = {"ohne.md": "# 1 Test\n\nText.\n",
                  "ohne-pruefnummer.md": '---\ntitle: "T"\n---\n\n# 1 Test\n\nText.\n',
                  "mit.md": '---\ntitle: "T"\npruefnummer: "1"\n---\n\n# 1 Test\n\nText.\n'}
        with tempfile.TemporaryDirectory() as d:
            for name, text in faelle.items():
                md = Path(d) / name
                md.write_text(text, encoding="utf-8")
                r = export(md, "pdf", Path(d) / (name + ".pdf"))
                self.assertEqual(r.returncode, 0, r.stderr)
                if name == "mit.md":
                    self.assertNotIn("ihk-projektdokumentation.md", r.stderr)
                else:
                    self.assertIn("Deckblatt", r.stderr, name)
                    self.assertIn("templates/ihk-projektdokumentation.md", r.stderr, name)
            # Mit ausdrücklichem DECKBLATT=1 oder DECKBLATT=0 gibt es nichts zu raten.
            for wert in ("1", "0"):
                r = export(Path(d) / "ohne.md", "pdf", Path(d) / f"d{wert}.pdf", DECKBLATT=wert)
                self.assertNotIn("ihk-projektdokumentation.md", r.stderr, wert)

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_schrift_eingebettet_und_a4(self):
        code, r, p = check_pdf(self.pdf)
        self.assertTrue(r["a4"])
        self.assertIn("Carlito", " ".join(r["schriften"]))
        self.assertFalse(kategorien(r) & {"schrift", "format"}, r["befunde"])

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_eigene_seitenzaehlung(self):
        code, r, p = check_pdf(self.pdf)
        self.assertEqual(len(r["teile"]), 3)
        for teil in r["teile"][1:]:
            self.assertIn("Seite 1 von", seitentext(self.pdf, teil["ab"]))
        self.assertNotIn("zaehlung", kategorien(r), r["befunde"])

    @unittest.skipUnless(PDF_WERKZEUGE and shutil.which("pdfinfo"), PDF_SKIP)
    def test_zaehlung_der_gesamten_abgabe(self):
        """Cover, contents, copy of the proposal, main text and both manuals in one PDF: what counts, what is printed (#245)."""
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "bild.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" width="80" height="40"><rect width="80" height="40"/></svg>', encoding="utf-8")
            (d / "antrag.md").write_text("# Projektantrag\n\nAntragskopie.\n\n![Abb. 1: Skizze im Antrag](bild.svg)\n", encoding="utf-8")
            self.assertEqual(export(d / "antrag.md", "pdf", d / "antrag.pdf").returncode, 0)
            antragseiten = seiten(d / "antrag.pdf")
            (d / "doku.md").write_text(
                '---\ntitle: "Testthema"\nsubtitle: "Dokumentation"\nauthor: "Muster, Mia"\npruefnummer: "000"\n---\n\n'
                "# 1 Einleitung\n\nAbb. 1 zeigt den alten Plan.\n\n![Abb. 1: Alter Plan](bild.svg)\n\n"
                "# 2 Umsetzung\n\nAbb. 2 zeigt den neuen Plan.\n\n![Abb. 2: Neuer Plan](bild.svg)\n\n"
                "# Kundendokumentation\n\nHilfe für Benutzer.\n\n# Administratordokumentation\n\nHilfe für den Betrieb.\n", encoding="utf-8")
            pdf = d / "abgabe.pdf"
            r = export(d / "doku.md", "pdf", pdf, TOC=None, ANTRAG_PDF=str(d / "antrag.pdf"))
            self.assertEqual(r.returncode, 0, r.stderr)
            texte = [seitentext(pdf, n) for n in range(1, seiten(pdf) + 1)]
            code, bericht, _ = check_pdf(pdf, "--quelle", str(d / "doku.md"))

        def seite_mit(text):
            return next(n for n, t in enumerate(texte, 1) if text in t)

        # Order: cover, contents, proposal, main text, manuals.
        folge = [seite_mit(w) for w in ("Prüflingsnummer", "Inhaltsverzeichnis", "Antragskopie.", "Abb. 1 zeigt", "Hilfe für Benutzer", "Hilfe für den Betrieb")]
        self.assertEqual(folge[:3], [1, 2, 3])
        self.assertEqual(folge[3], 3 + antragseiten)
        self.assertEqual(folge, sorted(set(folge)))
        # The cover counts as page 1 without a printed number; the count goes on through the copy of the proposal.
        kunde, admin = folge[4:]
        haupt = kunde - 1
        self.assertNotRegex(texte[0], r"Seite \d+ von")
        for n in range(2, haupt + 1):
            self.assertIn(f"Seite {n} von {haupt}", texte[n - 1])
        # Both manuals start again at 1.
        self.assertIn(f"Seite 1 von {admin - kunde}", texte[kunde - 1])
        self.assertIn(f"Seite 1 von {len(texte) - admin + 1}", texte[admin - 1])
        # The missing number on the cover is no finding, and the figures keep the numbers of their own part.
        self.assertNotIn("zaehlung", kategorien(bericht), bericht["befunde"])
        self.assertIn("Abb. 1: Skizze im Antrag", texte[2])
        haupttext = "".join(texte[folge[3] - 1:haupt])
        self.assertIn("Abb. 1: Alter Plan", haupttext)
        self.assertIn("Abb. 2: Neuer Plan", haupttext)

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_wortbestand(self):
        code, r, p = check_pdf(self.pdf, "--quelle", str(self.md))
        self.assertEqual(r["woerter_fehlen"], {})
        # The shared template contains placeholders that already trigger exit 1.
        self.assertIn("platzhalter", kategorien(r))
        mit = Path(self.tmp.name) / "mit-zusatz.md"
        pdf = mit.with_suffix(".pdf")
        text = "Ein vollständiger Satz."
        mit.write_text(text, encoding="utf-8")
        self.assertEqual(export(mit, "pdf", pdf).returncode, 0)
        mit.write_text(text + "\n\nZusatzprüfwort steht hier im Fließtext.\n", encoding="utf-8")
        code, r, p = check_pdf(pdf, "--quelle", str(mit))
        self.assertIn("wortbestand", kategorien(r))
        self.assertIn("zusatzprüfwort", " ".join(r["woerter_fehlen"]).lower())
        self.assertEqual(code, 0)
        code, r, p = check_pdf(pdf, "--quelle", str(mit), "--strict")
        self.assertEqual(code, 1)


    def test_ohne_typst_exit_2(self):
        with tempfile.TemporaryDirectory() as d:
            md = Path(d) / "a.md"
            md.write_text("# Titel\n\nText.\n", encoding="utf-8")
            pdf = Path(d) / "a.pdf"
            r = export(md, "pdf", pdf, TYPST="/nicht/vorhanden/typst")
            self.assertEqual(r.returncode, 2, r.stderr)
            self.assertIn("TYPST", r.stderr)
            self.assertFalse(pdf.exists())

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_zeilenvorschub(self):
        satz = "Der Server sichert die Daten jede Nacht auf ein getrenntes System und prüft danach die Sicherung. "
        with tempfile.TemporaryDirectory() as d:
            md = Path(d) / "z.md"
            md.write_text("---\ntitle: Zeilenprobe\n---\n\n" + satz * 10 + "\n", encoding="utf-8")
            pdf = Path(d) / "z.pdf"
            r = export(md, "pdf", pdf)
            self.assertEqual(r.returncode, 0, r.stderr)
            html = subprocess.run(["pdftotext", "-bbox-layout", str(pdf), "-"],
                                  capture_output=True, text=True).stdout
            ys = [float(m) for m in re.findall(r'<line [^>]*yMin="([0-9.]+)"', html)]
            abstaende = collections.Counter(round(b - a, 2) for a, b in zip(ys, ys[1:]) if b > a)
            haeufigster = abstaende.most_common(1)[0][0]
            self.assertAlmostEqual(haeufigster, 20.14, delta=0.25, msg=str(abstaende.most_common(5)))

    @unittest.skipUnless(PDF_WERKZEUGE and shutil.which("pdfinfo"), PDF_SKIP + " (oder pdfinfo)")
    def test_table_caption_stays_with_its_table(self):
        """A "Tabelle N:" line never ends a page while its table starts on the next one."""
        # One section per filler length, so the caption meets every position near the page end.
        fillers = range(16, 26)
        sections = []
        for n in fillers:
            caption = f"**Tabelle {n}: Titel{n}**" if n % 2 else f"Tabelle {n}: Titel{n}"
            rows = "".join(f"| Zeile{n}x{i} | Wert |\n" for i in range(1, 61))
            sections.append("Fülltext.\n\n" * n + f"{caption}\n\n| Kopf{n} | Inhalt |\n|---|---|\n{rows}")
        with tempfile.TemporaryDirectory() as d:
            md, pdf = Path(d) / "a.md", Path(d) / "a.pdf"
            md.write_text("\n```{=typst}\n#pagebreak()\n```\n\n".join(sections), encoding="utf-8")
            r = export(md, "pdf", pdf)
            self.assertEqual(r.returncode, 0, r.stderr)
            pages = [seitentext(pdf, s).split() for s in range(1, seiten(pdf) + 1)]

        def pages_with(word):
            return [i for i, words in enumerate(pages) if word in words]

        for n in fillers:
            with self.subTest(filler=n):
                start = pages_with(f"Titel{n}")
                self.assertEqual(len(start), 1)
                self.assertEqual(pages_with(f"Zeile{n}x1"), start, "first row is on the caption's page")
                header = pages_with(f"Kopf{n}")
                self.assertEqual(header[0], start[0], "table header is on the caption's page")
                self.assertGreater(len(header), 1, "a long table still breaks and repeats its header")
                self.assertEqual(header[-1], pages_with(f"Zeile{n}x60")[0])

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_only_table_captions_are_bound(self):
        """Plain paragraphs, and captions without a table, reach Typst unchanged; so do DOCX and HTML."""
        table = "| A | B |\n|---|---|\n| 1 | 2 |\n"
        bound = ["Tabelle 1: Titel", "**Tabelle 2: Titel**", "Tab. 3: Titel", "Tabelle N+1: Titel"]
        plain = ["Tabelle 1 zeigt die Werte: siehe unten.", "Die Werte in Tabelle 1: siehe unten.", "Tabellen: zwei"]
        lua = ROOT / "assets/table-captions.lua"

        def typst(text, to="typst"):
            return subprocess.run(["pandoc", "-f", "markdown", "-t", to, f"--lua-filter={lua}"], input=text,
                                  capture_output=True, text=True, check=True).stdout

        for line in bound:
            self.assertIn("#fisi-tabellentitel[", typst(f"{line}\n\n{table}"), line)
            self.assertNotIn("#fisi-tabellentitel[", typst(f"{line}\n\nText.\n\n{table}"), line)
        self.assertIn("#fisi-tabellentitel[", typst(f"> {bound[0]}\n>\n> " + table.replace("\n", "\n> ")))
        for line in plain:
            self.assertNotIn("#fisi-tabellentitel[", typst(f"{line}\n\n{table}"), line)
        script = (ROOT / "scripts/export.sh").read_text(encoding="utf-8")
        self.assertEqual(script.count("table-captions.lua"), 1, "the filter belongs to the PDF export only")

    @unittest.skipUnless(PDF_WERKZEUGE and shutil.which("pdfinfo"), PDF_SKIP + " (oder pdfinfo)")
    def test_antrag_einbinden(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            antrag_md = d / "antrag.md"
            shutil.copy(FIX / "antrag-gut-liste.md", antrag_md)
            antrag_pdf = d / "antrag.pdf"
            r = export(antrag_md, "pdf", antrag_pdf)
            self.assertEqual(r.returncode, 0, r.stderr)
            n = seiten(antrag_pdf)
            md = d / "doku.md"
            shutil.copy(ROOT / "templates/ihk-projektdokumentation.md", md)
            ohne, mit = d / "ohne.pdf", d / "mit.pdf"
            self.assertEqual(export(md, "pdf", ohne).returncode, 0)
            r = export(md, "pdf", mit, ANTRAG_PDF=str(antrag_pdf))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(seiten(mit), seiten(ohne) + n)
            fehl = d / "fehl.pdf"
            r = export(md, "pdf", fehl, ANTRAG_PDF="/gibt/es/nicht.pdf")
            self.assertEqual(r.returncode, 2, r.stderr)
            self.assertFalse(fehl.exists())

    @unittest.skipUnless(PDF_WERKZEUGE and shutil.which("pdfinfo"), PDF_SKIP + " (oder pdfinfo)")
    def test_einbinden_pfad_mit_sonderzeichen(self):
        # Pandoc maskiert Metadaten für Typst (_ wird \_); der Pfad muss unverändert ankommen.
        with tempfile.TemporaryDirectory() as d:
            ordner = Path(d) / "abgabe_2026 #1 [neu]"
            ordner.mkdir()
            antrag_md = ordner / "antrag.md"
            shutil.copy(FIX / "antrag-gut-liste.md", antrag_md)
            antrag_pdf = ordner / "antrag_final*$x@y.pdf"
            r = export(antrag_md, "pdf", antrag_pdf)
            self.assertEqual(r.returncode, 0, r.stderr)
            md = ordner / "doku.md"
            md.write_text("---\ntitle: Probe\n---\n\n# Einleitung\n\nText.\n", encoding="utf-8")
            eins, zwei = ordner / "eins.pdf", ordner / "zwei.pdf"
            r = export(md, "pdf", eins, ANTRAG_PDF=str(antrag_pdf))
            self.assertEqual(r.returncode, 0, r.stderr)
            r = export(md, "pdf", zwei, ANTRAG_PDF=str(antrag_pdf), NACHWEIS_PDF=str(antrag_pdf))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(seiten(zwei), seiten(eins) + seiten(antrag_pdf))

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_mermaid_mit_und_ohne_mmdc(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            md = d / "m.md"
            md.write_text("# Diagramm\n\nVorher.\n\n```mermaid\nflowchart LR\n  A --> B\n```\n\nNachher.\n",
                          encoding="utf-8")
            stub = d / "mmdc-stub"
            stub.write_text('#!/bin/sh\nwhile [ $# -gt 0 ]; do\n  if [ "$1" = "-o" ]; then out="$2"; fi\n  shift\ndone\n'
                            'printf \'%s\' \'<svg xmlns="http://www.w3.org/2000/svg" width="200" height="80" '
                            'viewBox="0 0 200 80"><rect width="200" height="80" fill="white" stroke="black"/></svg>\' '
                            '> "$out"\n', encoding="utf-8")
            stub.chmod(0o755)
            mit = d / "mit.pdf"
            r = export(md, "pdf", mit, MMDC=str(stub))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertNotIn("bleiben als Code", r.stderr)
            text = subprocess.run(["pdftotext", str(mit), "-"], capture_output=True, text=True).stdout
            self.assertNotIn("flowchart", text)
            # mmdc vorhanden, aber defekt: Grund und Abhilfe statt eines Stacktrace
            for meldung, erwartet in [
                    ("Error: Could not find chrome-headless-shell (ver. 156.0.8078.47). This can occur if",
                     "npx puppeteer browsers install chrome-headless-shell@156.0.8078.47"),
                    ("Error: Failed to launch the browser process!", "PUPPETEER_EXECUTABLE_PATH"),
                    ("Error: Parse error on line 2:", "Parse error on line 2")]:
                kaputt = d / "mmdc-kaputt"
                kaputt.write_text(f"#!/bin/sh\necho >&2\necho '{meldung}' >&2\necho '    at run (file:///x.js:1)' >&2\nexit 1\n",
                                  encoding="utf-8")
                kaputt.chmod(0o755)
                r = export(md, "html", d / "kaputt.html", MMDC=str(kaputt), FORCE="1")
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertIn("Mermaid-Diagramm 1 ließ sich nicht rendern", r.stderr)
                self.assertIn("Grund: ", r.stderr)
                self.assertIn(erwartet, r.stderr)
                self.assertNotIn("file:///x.js", r.stderr)
            # ohne mmdc: PATH nur aus Verweisen auf die nötigen Werkzeuge
            bin_ = d / "bin"
            bin_.mkdir()
            for name in ["pandoc", "pdfinfo", "awk", "grep", "mktemp", "dirname", "basename", "rm", "cat", "sed",
                         "tr", "cp", "mv", "ls", "head", "tail", "wc", "sort", "date", "bash", "sh", "env", "cut",
                         "uname", "mkdir", "printf", "pwd", "python3"]:
                pfad = shutil.which(name)
                if pfad and not (bin_ / name).exists():
                    (bin_ / name).symlink_to(pfad)
            ohne = d / "ohne.pdf"
            r = export(md, "pdf", ohne, MMDC=None, PATH=str(bin_))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("mmdc fehlt", r.stderr)
            text = subprocess.run(["pdftotext", str(ohne), "-"], capture_output=True, text=True).stdout
            self.assertIn("flowchart", text)

    @unittest.skipUnless(PDF_WERKZEUGE, PDF_SKIP)
    def test_check_pdf_exit_2_und_groesse(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            p = subprocess.run([sys.executable, str(ROOT / "scripts/check_pdf.py"), "/gibt/es/nicht.pdf"],
                               capture_output=True, text=True)
            self.assertEqual(p.returncode, 2)
            text = d / "text.pdf"
            text.write_text("Das ist keine PDF.\n", encoding="utf-8")
            p = subprocess.run([sys.executable, str(ROOT / "scripts/check_pdf.py"), str(text)],
                               capture_output=True, text=True)
            self.assertEqual(p.returncode, 2)
            md = d / "a.md"
            shutil.copy(FIX / "antrag-gut-liste.md", md)
            pdf = d / "a.pdf"
            self.assertEqual(export(md, "pdf", pdf).returncode, 0)
            code, r, p = check_pdf(pdf, "--max-mb", "0.0001", "--strict")
            self.assertEqual(code, 1)
            self.assertIn("groesse", kategorien(r))

    def test_vorhandene_ausgabe_bleibt(self):
        with tempfile.TemporaryDirectory() as d:
            md = Path(d) / "a.md"
            md.write_text("# Titel\n\nText.\n", encoding="utf-8")
            pdf = Path(d) / "a.pdf"
            pdf.write_bytes(b"alt")
            r = export(md, "pdf", pdf, FORCE=None)
            self.assertEqual(r.returncode, 2, r.stderr)
            self.assertEqual(pdf.read_bytes(), b"alt")


class Struktur(unittest.TestCase):
    """Welle 5: Modusdateien, SKILL.md, erzeugte Commands und Größenbudgets."""

    MODI = sorted(ROOT.glob("modes/*.md"))
    KOPF = ("Zweck:", "Eingabe:", "Ohne Eingabe:", "Lade:")
    ENDUNGEN = (".md", ".py", ".sh", ".typ", ".csv")
    # Dateien des Nutzers, keine Skill-Dateien (Name ohne Ordner)
    NUTZERDATEIEN = {"projektakte.md", "dokument.md", "doku.md", "datei.md"}
    # Weitere Ausnahmen, je mit Grund.
    AUSNAHMEN = set()
    # dokumentarten.md nennt Vorlagen ohne Ordner (Spalte „Vorlage“); sie liegen in templates/ (sonst gilt references/).
    VORLAGEN_OHNE_ORDNER = {"dokumentarten.md"}

    def lies(self, rel):
        return (ROOT / rel).read_text(encoding="utf-8")

    def verweise(self, text):
        """Dateinamen in Backticks (auch innerhalb von Befehlen) mit passender Endung."""
        out = []
        for span in re.findall(r"`([^`\n]+)`", text):
            for tok in re.findall(r"[^\s|\[\]()\"„“,;]+", span):
                tok = tok.rstrip(".:")
                if tok.endswith(self.ENDUNGEN) and not tok.startswith("."):  # „.md“ allein nennt nur eine Endung
                    out.append(tok)
        return out

    def fehlende(self, datei):
        fehlt = []
        for tok in self.verweise(datei.read_text(encoding="utf-8")):
            if any(c in tok for c in "<>*") or tok in self.AUSNAHMEN:
                continue
            if "/" in tok:
                ziel = ROOT / tok
            elif tok in self.NUTZERDATEIEN:
                continue
            elif tok.endswith((".py", ".sh")):
                ziel = ROOT / "scripts" / tok
            elif datei.name in self.VORLAGEN_OHNE_ORDNER and (ROOT / "templates" / tok).is_file():
                ziel = ROOT / "templates" / tok
            else:
                ziel = ROOT / "references" / tok
            if not ziel.is_file():
                fehlt.append(f"{datei.relative_to(ROOT)}: {tok}")
        return fehlt

    def test_modusdateien_haben_kopf(self):
        self.assertEqual(len(self.MODI), 13)
        for d in self.MODI:
            zeilen = d.read_text(encoding="utf-8").splitlines()
            self.assertEqual(zeilen[0], f"# /fisi-{d.stem}", d.name)
            schritt = next((n for n, z in enumerate(zeilen) if re.match(r"\d+\. ", z)), len(zeilen))
            for k in self.KOPF:
                n = sum(1 for z in zeilen[:schritt] if z.startswith(k))
                self.assertEqual(n, 1, f"{d.name}: genau eine Zeile {k!r} vor dem ersten Schritt, gefunden {n}")

    def test_genannte_dateien_existieren(self):
        fehlt = []
        for d in self.MODI + [ROOT / "SKILL.md"] + sorted((ROOT / "references").glob("*.md")):
            fehlt += self.fehlende(d)
        self.assertEqual(fehlt, [], "Verweise auf nicht vorhandene Dateien")

    def test_skill_md_kennt_jeden_modus(self):
        skill = self.lies("SKILL.md")
        namen = {d.stem for d in self.MODI}
        tabelle = set(re.findall(r"^\| `/fisi-([\w-]+)` \|", skill, re.M))
        self.assertEqual(tabelle, namen, "Modus-Tabelle in SKILL.md und modes/ stimmen nicht überein")
        self.assertNotIn("Zusätzlich laden", skill)
        self.assertNotIn("modi.md", skill)
        desc = re.search(r"^description: (.*)$", skill, re.M).group(1)
        for n in sorted(namen):
            self.assertRegex(desc, rf"(?<![\w-])(/fisi)?-{n}(?![\w-])", f"description nennt {n} nicht")

    def test_skill_md_umfang(self):
        pfad = ROOT / "SKILL.md"
        self.assertLessEqual(len(pfad.read_text(encoding="utf-8").splitlines()), 96)
        self.assertLessEqual(pfad.stat().st_size, 12250)

    def test_commands_entsprechen_der_erzeugung(self):
        skript = ROOT / "scripts" / "gen_commands.py"

        def lauf(wurzel):
            return subprocess.run([sys.executable, str(wurzel / "scripts" / "gen_commands.py"), "--check"],
                                  capture_output=True, text=True)

        p = lauf(ROOT)
        self.assertEqual(p.returncode, 0, p.stderr)
        with tempfile.TemporaryDirectory() as tmp:
            kopie = Path(tmp) / "skill"
            shutil.copytree(ROOT / "modes", kopie / "modes")
            shutil.copytree(ROOT / "commands", kopie / "commands")
            (kopie / "scripts").mkdir()
            shutil.copy(skript, kopie / "scripts" / "gen_commands.py")
            for datei in ("SKILL.md", "README.md"):
                shutil.copy(ROOT / datei, kopie / datei)
            self.assertEqual(lauf(kopie).returncode, 0)
            # Modustabellen sind erzeugt: eine Änderung von Hand fällt auf
            for datei in ("SKILL.md", "README.md"):
                pfad = kopie / datei
                original = pfad.read_text(encoding="utf-8")
                self.assertIn("/fisi-redteam", original.split("<!-- MODI -->")[1].split("<!-- /MODI -->")[0])
                pfad.write_text(original.replace("| `/fisi-plan", "| `/fisi-planung", 1), encoding="utf-8")
                p = lauf(kopie)
                self.assertEqual((p.returncode, datei in p.stderr), (1, True), p.stderr)
                pfad.write_text(original.replace("<!-- /MODI -->", ""), encoding="utf-8")
                self.assertEqual(lauf(kopie).returncode, 2, "fehlende Marke")
                pfad.write_text(original, encoding="utf-8")
            # ein neuer Modus ohne Platz in der Reihenfolge wird nicht stillschweigend übergangen
            neu = kopie / "modes" / "neu.md"
            neu.write_text((kopie / "modes" / "check.md").read_text(encoding="utf-8").replace("/fisi-check", "/fisi-neu", 1),
                           encoding="utf-8")
            p = lauf(kopie)
            self.assertEqual((p.returncode, "neu" in p.stderr), (2, True), p.stderr)
            neu.unlink()
            cmd = kopie / "commands" / "fisi-check.md"
            cmd.write_text(cmd.read_text(encoding="utf-8") + "\nVon Hand ergänzt\n", encoding="utf-8")
            p = lauf(kopie)
            self.assertEqual(p.returncode, 1, p.stderr)
            self.assertIn("fisi-check.md", p.stderr)
            shutil.copy(ROOT / "commands" / "fisi-check.md", cmd)
            modus = kopie / "modes" / "check.md"
            modus.write_text("\n".join(z for z in modus.read_text(encoding="utf-8").splitlines()
                                       if not z.startswith("Lade:")) + "\n", encoding="utf-8")
            p = lauf(kopie)
            self.assertEqual(p.returncode, 2, p.stderr)

    def test_antragslauf_groesse(self):
        """Was ein Antragslauf liest. Leipzig liegt höher, weil nur dort ein Katalog der Prüfer dazukommt."""
        gemeinsam = ["SKILL.md", "modes/ihk.md", "references/ihk-anforderungen.md", "references/checklisten.md",
                     "references/antragspruefung.md"]
        profile = json.loads((ROOT / "profiles" / "profile.json").read_text(encoding="utf-8"))["kammern"]
        for key, k in profile.items():
            teile = [*gemeinsam, *(k[f] for f in ("anforderungen", "antragskatalog") if k[f])]
            groessen = {t: (ROOT / t).stat().st_size for t in teile}
            with self.subTest(kammer=key):
                self.assertLess(sum(groessen.values()), 63000 if key == "leipzig" else 41000, groessen)

    def test_lehren_ausgelagert(self):
        self.assertIn("Was gut funktioniert", self.lies("examples/antrag-lehren.md"))
        a = self.lies("references/antragspruefung-leipzig.md")
        self.assertNotIn("Was gut funktioniert", a)
        self.assertIn("examples/antrag-lehren.md", a)


class Profile(unittest.TestCase):
    """Berufs- und Kammerprofile aus profiles/profile.json (1.6.0)."""

    PROFILE = json.loads((ROOT / "profiles" / "profile.json").read_text(encoding="utf-8"))
    FIAE = FIX / "antrag-fiae-70h.md"

    def test_profildatei_vollstaendig_und_belegt(self):
        p = self.PROFILE
        self.assertEqual(set(p["berufe"]), {"fisi", "fiae", "fidp", "fidv"})
        self.assertIn(p["standard"]["beruf"], p["berufe"])
        self.assertNotIn("kammer", p["standard"], "Die Kammer legt der Prüfling fest, es gibt keinen Standard")
        for key, b in p["berufe"].items():
            with self.subTest(beruf=key):
                self.assertEqual(b["status"], "V")
                self.assertRegex(b["max_stunden_fundstelle"], r"^FIAusbV § \d+ Abs\. \d+$")
                self.assertEqual(len(b["schriftlich"]), 3)
                self.assertEqual(sum(x["minuten"] for x in b["schriftlich"]), 240)
        self.assertEqual({k: b["max_stunden"] for k, b in p["berufe"].items()},
                         {"fisi": 40, "fiae": 80, "fidp": 40, "fidv": 40})
        for key, k in p["kammern"].items():
            with self.subTest(kammer=key):
                self.assertLessEqual(set(k["prueferpraxis_berufe"]), set(p["berufe"]))
                for feld in ("anforderungen", "antragskatalog"):
                    if k[feld]:
                        self.assertTrue((ROOT / k[feld]).is_file(), k[feld])

    def test_kammerdateien_nennen_status_und_quelle(self):
        kammern = {k: v for k, v in self.PROFILE["kammern"].items() if (v["anforderungen"] or "").startswith("references/kammer-")}
        self.assertEqual({v["anforderungen"] for v in kammern.values()},
                         {f"references/{p.name}" for p in (ROOT / "references").glob("kammer-*.md")})
        self.assertEqual(set(kammern), set(self.PROFILE["kammern"]) - {"allgemein"})
        self.assertEqual(len(kammern), 17)
        for key, k in kammern.items():
            with self.subTest(kammer=key):
                self.assertEqual(k["anforderungen"], f"references/kammer-{key}.md")
                if key == "leipzig":
                    self.assertEqual(k["antragskatalog"], "references/antragspruefung-leipzig.md")
                    self.assertTrue((ROOT / k["anforderungen"]).read_text(encoding="utf-8").startswith(f"# Kammerprofil: {k['name']}\n"))
                    continue  # more kinds of status and source, see Referenzen
                self.assertEqual((k["antragskatalog"], k["prueferpraxis_berufe"]), (None, []), "Prüferpraxis nur mit eigenem Beleg")
                self.assertTrue(k["suchwoerter"])
                text = (ROOT / k["anforderungen"]).read_text(encoding="utf-8")
                self.assertTrue(text.startswith(f"# Kammerprofil: {k['name']}\n"))
                quellen = dict(re.findall(r"^- \*\*([A-Z]+-\d+)\*\* – \[.+\]\((https://[^)\s]+)\), .*abgerufen \d\d\.\d\d\.\d{4}$", text, re.M))
                zeilen = re.findall(r"^\| (?!Thema|---)(.+?) \| (.+?) \| (.+?) \| (.+?) \|$", text, re.M)
                self.assertGreaterEqual(len(zeilen), 4)
                for thema, _, status, quelle in zeilen:
                    self.assertIn(status, ("V", "V (soll)", "E"), thema)
                    self.assertIn(quelle.split(",")[0], quellen, thema)
                self.assertEqual("Dokumentation: Umfang" in {z[0] for z in zeilen}, bool(k["seiten"]), "Seitenwert ohne Fundstelle")
                self.assertIn("**NV (in den Quellen nicht genannt):**", text)

    def test_pruefungsordnung_je_kammer(self):
        """Jede Kammer mit Profil nennt ihre Prüfungsordnung mit Fassung; der Link steht in der Kammerdatei."""
        kammern = {k: v for k, v in self.PROFILE["kammern"].items() if k != "allgemein"}
        self.assertEqual(len(kammern), 17)
        vergleich = (ROOT / "research" / "pruefungsordnungen-vergleich.md").read_text(encoding="utf-8")
        for key, k in kammern.items():
            with self.subTest(kammer=key):
                m = re.fullmatch(rf"Prüfungsordnung {re.escape(k['name'])}, (.+\d\d\.\d\d\.\d{{4}}) \(V\)", k["pruefungsordnung"])
                self.assertTrue(m, k["pruefungsordnung"])
                self.assertIn(f"| {k['name']} | {m[1]} |", vergleich)
                text = (ROOT / k["anforderungen"]).read_text(encoding="utf-8")
                self.assertRegex(text, rf"(?m)^\| Prüfungsordnung \| {re.escape(m[1])}; .+ \| V \| PO-1, §§ ")
                self.assertRegex(text, rf"(?m)^- \*\*PO-1\*\* – \[.+\]\(https://\S+\), {re.escape(m[1])}, abgerufen ")
        gemeinsam = (ROOT / "references" / "pruefungsordnung.md").read_text(encoding="utf-8")
        self.assertFalse([k["name"] for k in kammern.values() if k["name"] in gemeinsam], "keine Fassungen einzelner Kammern")
        self.assertNotIn("pruefungsordnung", self.PROFILE["kammern"]["allgemein"])

    def test_skript_nennt_die_grundlage(self):
        for kammer, ordnung, praxis in (("leipzig", "in Kraft seit 01.08.2026", "keine strikte Vorgabe"),
                                        ("stuttgart", "Beschluss vom 18.03.2026", "eigene Empfehlungen (E)"),
                                        ("allgemein", "nicht hinterlegt (NV)", "eigene Empfehlungen (E)")):
            with self.subTest(kammer=kammer):
                _, r = antrag(FIX / "antrag-gut-liste.md", "--kammer", kammer)
                self.assertIn(ordnung, r["grundlage"])
                self.assertIn(praxis, r["grundlage"])
                self.assertIn("entscheidet der Prüfungsausschuss", r["grundlage"])

    def test_keine_vorhersage_und_kein_prozentwert(self):
        """Weder eine Prognose für den Ausschuss noch ein Gesamtwert; Übungsfragen heißen auch so."""
        dateien = [*(ROOT / "modes").glob("*.md"), *(ROOT / "references").glob("*.md"), *(ROOT / "templates").glob("*.md"),
                   *(ROOT / "examples").glob("*.md"), ROOT / "SKILL.md"]
        verboten = re.compile(r"Genehmigung wahrscheinlich|Ablehnungsrisiko|Gesamtorientierung|Typische Prüferfragen|Was ein Prüfer fragen wird")
        for d in dateien:
            with self.subTest(datei=d.name):
                self.assertEqual(verboten.findall(d.read_text(encoding="utf-8")), [])
        q = (ROOT / "references/qualitaetspruefung.md").read_text(encoding="utf-8")
        self.assertIn("Kein" "e Summe, kein Prozentwert", q)
        self.assertIn("| Nr | Fundstelle | Befund | Grundlage (Quelle, Status) |", q)
        self.assertIn("## Fest oder Ermessen", q)
        f = (ROOT / "references/fachgespraech.md").read_text(encoding="utf-8")
        self.assertIn("selbst formulierte Übungsfragen (Status E)", f)
        self.assertIn("Keine Gedächtnisprotokolle oder echten Prüfungsfragen", f)
        for modus in ("ihk", "review", "redteam", "fachgespraech"):
            self.assertIn("references/pruefungsordnung.md", (ROOT / "modes" / f"{modus}.md").read_text(encoding="utf-8"), modus)

    @staticmethod
    def raster(rel, ueberschrift):
        """Zeilen (Bereich, Gewicht, Kriterien) der ersten Tabelle nach der Überschrift."""
        text = (ROOT / rel).read_text(encoding="utf-8")
        abschnitt = re.split(r"^#{2,3} ", text.split(ueberschrift, 1)[1], maxsplit=1, flags=re.M)[0]
        return abschnitt, re.findall(r"^\| (?!Bereich)(.+?) \| (.+?) \| ([\d, ]+) \|$", abschnitt, re.M)

    def test_bewertungsraster_der_kammern(self):
        # Gewichte aus den FISI-Bögen der Kammern, gelesen am 25.12.2026; None: Bereiche ohne Gewichte.
        erwartet = {"dortmund": [15, 15, 30, 15, 15, 10], "frankfurt": [15, 15, 30, 15, 15, 10], "hannover": [12, 18, 60, 10],
                    "koblenz": [15, 15, 40, 10, 15, 5], "muenster": [5, 5, 20, 55, 5, 10],
                    "berlin": None, "nuernberg": None, "stuttgart": None}
        punkte = {"leipzig": [4, 3, 3, 3, 4, 3, 4, 6, 6, 4, 10, 10]}  # Leipzig vergibt Punkte, zusammen 60
        titel = "## Bewertungsraster Dokumentation\n"
        mit_raster = {p.stem.removeprefix("kammer-") for p in (ROOT / "references").glob("kammer-*.md")
                      if titel in p.read_text(encoding="utf-8")}
        self.assertEqual(mit_raster, set(erwartet) | set(punkte))
        for key, werte in punkte.items():
            _, zeilen = self.raster(f"references/kammer-{key}.md", titel)
            self.assertEqual([z[1] for z in zeilen], [f"{w} Punkte" for w in werte])
            self.assertEqual(sum(werte), 60)
        for key, gewichte in erwartet.items():
            with self.subTest(kammer=key):
                rel = f"references/kammer-{key}.md"
                abschnitt, zeilen = self.raster(rel, titel)
                self.assertEqual(len(zeilen), abschnitt.count("\n| ") - 1, "Zeile mit unerwartetem Aufbau")
                kopf = re.search(r"^Status (V|V \(soll\)|E), Quelle ([A-Z]+-\d+)", abschnitt, re.M)
                self.assertTrue(kopf, "Status und Quelle fehlen")
                self.assertIn(f"- **{kopf[2]}** – [", (ROOT / rel).read_text(encoding="utf-8"))
                self.assertLessEqual({int(n) for z in zeilen for n in z[2].split(", ")}, set(range(1, 13)))
                if gewichte is None:
                    self.assertEqual({z[1] for z in zeilen}, {"ohne Angabe"})
                    self.assertIn("keine Gewichte", abschnitt)
                else:
                    self.assertEqual([z[1] for z in zeilen], [f"{g} %" for g in gewichte])
                    self.assertEqual(sum(gewichte), 100)

    def test_musterraster_und_geltung(self):
        abschnitt, zeilen = self.raster("references/qualitaetspruefung.md", "### Welches Raster gewichtet\n")
        self.assertEqual([z[1] for z in zeilen], ["15 %", "15 %", "30 %", "15 %", "15 %", "10 %"])
        self.assertEqual({int(n) for z in zeilen for n in z[2].split(", ")}, set(range(1, 13)), "Kriterium ohne Bereich")
        self.assertIn("Status E", abschnitt)
        faelle = re.findall(r"^\d\. \*\*(.+?)\*\*", abschnitt, re.M)
        self.assertEqual([f.split()[0] for f in faelle], ["Kammer", "Alles"], "eigene Kammer, sonst Muster")
        q = (ROOT / "references/qualitaetspruefung.md").read_text(encoding="utf-8")
        self.assertIn("Bewertungsraster (nur IHK-Doku):", q.split("## Berichtsformat")[1])
        for modus in ("review", "redteam", "ihk"):
            with self.subTest(modus=modus):
                m = (ROOT / "modes" / f"{modus}.md").read_text(encoding="utf-8")
                self.assertIn("die Kammerdatei", m)
                self.assertIn("„Welches Raster gewichtet“", m)

    def test_ohne_kammer_wird_nichts_geprueft(self):
        """Kein Standard und kein Raten: ohne --kammer Exit 2, auch wenn der Antrag eine Stadt nennt."""
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "a.md"
            f.write_text("# Antrag IHK Essen\n\nAnalyse – 8 Stunden\nGesamt: 8 Stunden\n", encoding="utf-8")
            for extra in ((), ("--beruf", "fiae"), ("--kammer", ""), ("--kammer", "  ")):
                with self.subTest(extra=extra):
                    p = subprocess.run([sys.executable, str(ROOT / "scripts/check_antrag.py"), str(f), "--json", *extra],
                                       capture_output=True, text=True)
                    r = json.loads(p.stdout)
                    self.assertEqual((p.returncode, set(r)), (2, {"exit_code", "fehler"}))
                    self.assertIn("Keine Kammer festgelegt", r["fehler"])
                    for key in set(self.PROFILE["kammern"]) - {"allgemein"}:
                        self.assertIn(key, r["fehler"])

    def test_festgelegte_kammer_gilt_auch_gegen_den_text(self):
        text = "# Antrag\n\nDas Projekt läuft in Essen, geprüft wird bei der IHK Köln.\n\nAnalyse – 8 Stunden\nGesamt: 8 Stunden\n"
        _, r = antrag_text(text, "--kammer", "muenchen")
        self.assertEqual((r["beruf"], r["kammer"]), ("fisi", "muenchen"))

    # Orte, an denen eine Kammer erkennbar ist; „essen“ und „münster“ kommen klein auch als Wort vor.
    ORTE = {"leipzig": "Leipzig", "muenchen": "Münch(?:en|ner)", "stuttgart": "Stuttgart", "hamburg": "Hamburg", "hannover": "Hannover",
            "berlin": "Berlin", "koeln": "Köln", "bielefeld": "Bielefeld", "muenster": "Münster|Nord Westfalen", "dortmund": "Dortmund",
            "nuernberg": "Nürnberg", "augsburg": "Augsburg", "frankfurt": "Frankfurt", "koblenz": "Koblenz",
            "duesseldorf": "Düsseldorf", "rhein-neckar": "Rhein-Neckar|Mannheim", "essen": "Essen"}

    def test_kammerdatei_nennt_keine_andere_kammer(self):
        self.assertEqual(set(self.ORTE), set(self.PROFILE["kammern"]) - {"allgemein"})
        for key in self.ORTE:
            text = re.sub(r"\]\(https://\S+\)", "]", (ROOT / f"references/kammer-{key}.md").read_text(encoding="utf-8"))
            fremd = [o for k, o in self.ORTE.items() if k != key and re.search(rf"\b(?:{o})", text)]
            with self.subTest(kammer=key):
                self.assertEqual(fremd, [])

    def test_gemeinsame_dateien_nennen_keine_kammer(self):
        """Was in jeden Lauf geht, enthält keine Werte, Quellen oder Namen einer einzelnen Kammer."""
        dateien = [ROOT / "SKILL.md", *(ROOT / "modes").glob("*.md"), *(ROOT / "templates").glob("*.md"), *(ROOT / "commands").glob("*.md"),
                   *(p for p in (ROOT / "references").glob("*.md")
                     if not p.name.startswith("kammer-") and p.name != "antragspruefung-leipzig.md")]
        muster = re.compile("|".join(rf"\b(?:{o})" for o in self.ORTE.values()) + r"|antragspruefung-leipzig|\bL-(?:\d+|CL|TK|NW|KI|FISI|PO)\b")
        for d in dateien:
            with self.subTest(datei=str(d.relative_to(ROOT))):
                self.assertEqual([m.group() for m in muster.finditer(d.read_text(encoding="utf-8"))], [])

    def test_fiae_rahmen_80(self):
        code, r = antrag(self.FIAE)
        self.assertEqual(code, 1)
        self.assertIn("überschreitet den Rahmen von 40 h", befund_text(r))
        code, r = antrag(self.FIAE, "--beruf", "fiae")
        self.assertEqual((code, r["rahmen_stunden"]), (0, 80.0))
        self.assertIn("FIAE", r["profil"])
        code, r = antrag(self.FIAE, "--beruf", "FIAE", "--max-stunden", "60")
        self.assertEqual(code, 1)
        self.assertIn("überschreitet den Rahmen von 60 h", befund_text(r))

    def test_prueferpraxis_nur_wo_belegt(self):
        text = "# Antrag\n\nAnalyse – 8 Stunden\nGesamt: 8 Stunden\n\n## Präsentationsmittel\n\nSmartphone und WLAN.\n"
        _, r = antrag_text(text)
        self.assertTrue([b for b in r["befunde"] if b["stufe"] == "P-H" and b["kategorie"] != "rechnen"])
        # Same chamber, other profession: its own practice stays visible, as a recommendation.
        _, r = antrag_text(text, "--strict", "--beruf", "fiae")
        self.assertFalse(r["prueferpraxis_belegt"])
        weich = [b for b in r["befunde"] if b["kategorie"] in ("inhalt", "praesentation", "text")]
        self.assertFalse([b for b in weich if b["stufe"] in ("P-A", "P-H")], weich)
        ab = [b for b in weich if b["hinweise"]]
        self.assertTrue(ab)
        self.assertTrue(all(b["hinweise"] == ["nicht_uebertragbar"] and b["stufe_katalog"] == "P-H" for b in ab), ab)
        self.assertNotIn("nicht belegt", befund_text(r), "der Hinweis steht im Feld, nicht im Meldungstext")
        self.assertEqual({b["herkunft"] for b in ab}, {"prueferpraxis"})
        self.assertFalse([b for b in r["befunde"] if b["herkunft"] != "prueferpraxis" and b["hinweise"]])

    def test_andere_kammer_bekommt_nichts_aus_leipzig(self):
        """Ohne eigenen Katalog: keine Prüferstufe, keine Geräte- und Netzregel, kein Wort über Leipzig."""
        text = ("# Antrag\n\nAnalyse – 8 Stunden\n- Ist (3 h)\n- Soll (4 h)\nUmsetzung – 90 Stunden\nGesamt: 98 Stunden\n\n"
                "## Präsentationsmittel\n\nSmartphone und WLAN.\n")
        for key in set(self.PROFILE["kammern"]) - {"leipzig"}:
            with self.subTest(kammer=key):
                code, r = antrag_text(text, "--kammer", key)
                self.assertEqual(code, 1, "Rechen- und Rahmenbefunde zählen in jeder Kammer")
                self.assertLessEqual({b["stufe"] for b in r["befunde"]}, {"V", "E"})
                self.assertFalse([b for b in r["befunde"] if b["kategorie"] == "praesentation" or "stufe_katalog" in b])
                self.assertNotIn("eipzig", json.dumps(r, ensure_ascii=False))
                self.assertNotIn("prueferpraxis", {b.get("herkunft") for b in r["befunde"]})

    def test_praesentationsmittel_nur_wo_die_kammer_sie_verlangt(self):
        """§ 20 FIAusbV verlangt die Angabe nicht: V nur mit Fundstelle im Kammerprofil, sonst kein Befund."""
        text = "# Antrag\n\nAnalyse – 8 Stunden\nUmsetzung – 32 Stunden\nGesamt: 40 Stunden\n"
        for key, k in self.PROFILE["kammern"].items():
            vorgabe = k.get("praesentationsmittel")
            with self.subTest(kammer=key):
                _, r = antrag_text(text, "--kammer", key)
                treffer = [b for b in r["befunde"] if b["regel"] == "inhalt.praesentationsmittel"]
                self.assertEqual("praesentationsmittel" in r["abdeckung"], bool(vorgabe))
                self.assertEqual([(b["stufe"], b["herkunft"]) for b in treffer], [("V", "kammervorgabe")] if vorgabe else [])
                if vorgabe:
                    self.assertIn(vorgabe["fundstelle"], treffer[0]["befund"])
                    quelle = vorgabe["fundstelle"].split(",")[0]
                    zeilen = (ROOT / k["anforderungen"]).read_text(encoding="utf-8").splitlines()
                    self.assertTrue([z for z in zeilen if "räsentationsmittel" in z and quelle in z and "| V" in z],
                                    "Pflicht ohne Beleg in der Kammerdatei")

    def test_mindeststunden_nur_wo_die_kammer_sie_vorgibt(self):
        text = "# Antrag\n\nAnalyse – 8 Stunden\nUmsetzung – 27 Stunden\nGesamt: 35 Stunden\n"
        for key, k in self.PROFILE["kammern"].items():
            with self.subTest(kammer=key):
                code, r = antrag_text(text, "--kammer", key)
                treffer = [b for b in r["befunde"] if b["regel"] == "rahmen.unterschritten"]
                self.assertEqual([b["stufe"] for b in treffer], ["V"] if "mindeststunden" in k else [])
                self.assertEqual(code, 1 if "mindeststunden" in k else 0)

    def test_rechen_und_rahmenbefunde_bleiben_hart(self):
        text = "# Antrag\n\nAnalyse – 8 Stunden\n- Ist (3 h)\n- Soll (4 h)\nUmsetzung – 90 Stunden\nGesamt: 98 Stunden\n"
        code, r = antrag_text(text, "--beruf", "fiae", "--kammer", "allgemein")
        self.assertEqual(code, 1)
        self.assertEqual({(b["kategorie"], b["stufe"]) for b in r["befunde"] if b["gewicht"] == "immer"},
                         {("rechnen", "E"), ("rahmen", "V")})

    def test_unbekanntes_profil_und_unsinniger_rahmen_exit_2(self):
        for extra in (("--beruf", "itse"), ("--kammer", "dresden"), ("--max-stunden", "nan"),
                      ("--max-stunden", "inf"), ("--max-stunden=-5",), ("--max-stunden", "0")):
            with self.subTest(extra=extra):
                code, r = antrag(FIX / "antrag-gut-liste.md", *extra)
                self.assertEqual(code, 2)
                self.assertIn("fehler", r)

    def test_stundenrahmen_in_deutscher_schreibweise(self):
        for text, stunden in (("15,5", 15.5), ("15.5", 15.5), ("1.200", 1200)):
            with self.subTest(text=text):
                code, r = antrag(FIX / "antrag-gut-liste.md", "--max-stunden", text)
                self.assertIn(code, (0, 1), r)
                self.assertEqual(r["rahmen_stunden"], stunden)
        code, r = antrag(FIX / "antrag-gut-liste.md", "--max-stunden", "viel")
        self.assertEqual((code, r["fehler"]), (2, "--max-stunden: „viel“ ist keine lesbare Zahl."))

    def test_json_nennt_den_wortlaut_der_hinweise(self):
        _, r = antrag(FIX / "schwacher-antrag.md", "--beruf", "fiae")
        kennungen = {h for b in r["befunde"] for h in b["hinweise"]}
        self.assertEqual(kennungen, {"nicht_uebertragbar"})
        self.assertEqual(set(r["hinweistexte"]), kennungen, "nur verwendete Kennungen")
        self.assertIn("nicht belegt", r["hinweistexte"]["nicht_uebertragbar"])

    def test_skill_und_modi_nennen_profile(self):
        self.assertIn("profiles/profile.json", (ROOT / "SKILL.md").read_text(encoding="utf-8"))
        self.assertIn("--beruf", (ROOT / "modes" / "ihk.md").read_text(encoding="utf-8"))


def _verfolgte_dateien():
    """Dateien, die veröffentlicht werden: git ls-files, sonst (ZIP-Paket ohne Git) alle Dateien."""
    p = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--cached", "--others", "--exclude-standard"],
                       capture_output=True, text=True)
    namen = p.stdout.split("\n") if p.returncode == 0 else [str(f.relative_to(ROOT)) for f in ROOT.rglob("*")]
    return [ROOT / n for n in namen if n and (ROOT / n).is_file()]


def _textdateien():
    for f in _verfolgte_dateien():
        try:
            yield f, f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue


class RedteamRepo(unittest.TestCase):
    """Angriffe auf ein öffentliches Skill-Repository: präparierte Eingaben, versteckte
    Anweisungen in Beiträgen, Geheimnisse und unsichere Workflows."""

    LIMIT_S = 20  # großzügig für langsame CI-Runner; vor der Korrektur liefen diese Eingaben > 40 s

    def _lauf(self, skript, text):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "a.md"
            f.write_text(text, encoding="utf-8")
            p = subprocess.run([sys.executable, str(ROOT / "scripts" / skript), str(f), "--json", *KAMMER.get(skript, ())],
                               capture_output=True, text=True, timeout=self.LIMIT_S)
        self.assertNotIn("Traceback", p.stdout + p.stderr)
        self.assertIn(p.returncode, (0, 1, 2))
        return p

    def test_praeparierte_eingaben_laufen_linear(self):
        eingaben = {
            "doppelwoerter": "# 1 Test\n\n" + "Wort " * 200000 + "\nGesamt: 40 Stunden\n",
            "offene_platzhalter": "# 1 Test\n\n" + "[[OFFEN: " * 30000 + "\nGesamt: 40 Stunden\n",
            "verneinungen": "# 1 Test\n\n## Präsentationsmittel\n" + "kein " * 60000 + "smartphone\nGesamt: 40 Stunden\n",
            "klammern_und_zellen": "# 1 Test\n\n" + "(" * 50000 + "\n" + "| " * 50000 + "\n" + "1 h " * 50000 + "\n",
        }
        for name, text in eingaben.items():
            for skript in ("check_antrag.py", "check_doc.py"):
                with self.subTest(eingabe=name, skript=skript):
                    self._lauf(skript, text)

    def test_ueberlange_zahlen_ohne_absturz(self):
        text = "# 1\n\nAnalyse – " + "9" * 400 + " Stunden\nGesamt: " + "9" * 400 + " Stunden\n"
        p = self._lauf("check_antrag.py", text)
        self.assertEqual(p.returncode, 1)  # Rahmen überschritten, kein Absturz
        self._lauf("check_doc.py", text)

    def test_binaer_und_steuerzeichen(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "a.md"
            f.write_bytes(bytes(range(256)) * 50)
            for skript in ("check_antrag.py", "check_doc.py"):
                p = subprocess.run([sys.executable, str(ROOT / "scripts" / skript), str(f), "--json", *KAMMER.get(skript, ())],
                                   capture_output=True, text=True, timeout=self.LIMIT_S)
                self.assertEqual(p.returncode, 2, skript)
                self.assertNotIn("Traceback", p.stderr)
        self._lauf("check_antrag.py", "# 1\n\x00\x1b[2J\x07Analyse – 8 Stunden\nGesamt: 8 Stunden\n")

    def test_dateiname_wird_nicht_ausgefuehrt(self):
        with tempfile.TemporaryDirectory() as d:
            name = "a $(touch GEKAPERT1) `touch GEKAPERT2`; touch GEKAPERT3.md"
            (Path(d) / name).write_text("# 1 Test\n\nText.\n", encoding="utf-8")
            (Path(d) / "-rf.md").write_text("# 1 Test\n\nText.\n", encoding="utf-8")
            for skript in ("check_antrag.py", "check_doc.py"):
                subprocess.run([sys.executable, str(ROOT / "scripts" / skript), name, *KAMMER.get(skript, ())], cwd=d, capture_output=True)
            if shutil.which("pandoc"):
                for n in (name, "./-rf.md"):
                    subprocess.run(["bash", str(ROOT / "scripts/export.sh"), n, "html"], cwd=d, capture_output=True)
            erzeugt = sorted(f.name for f in Path(d).iterdir() if f.name.startswith("GEKAPERT"))
            self.assertEqual(erzeugt, [])
            self.assertEqual(sorted(f.suffix for f in Path(d).iterdir() if f.suffix not in (".md", ".html")), [])

    def test_keine_unsichtbaren_zeichen(self):
        """Nullbreite- und Bidi-Zeichen verstecken Anweisungen vor dem Review (auch in Beiträgen Dritter)."""
        # Aus Codepunkten gebaut, damit diese Datei die Zeichen selbst nicht enthält.
        bereiche = ((0x200B, 0x200F), (0x202A, 0x202E), (0x2060, 0x2064), (0x2066, 0x2069), (0xE0000, 0xE007F))
        muster = re.compile("[" + "".join(f"{chr(a)}-{chr(b)}" for a, b in bereiche) + "]|(?<!^)" + chr(0xFEFF))
        funde = [f"{f.relative_to(ROOT)}: U+{ord(m.group(0)):04X}" for f, t in _textdateien() for m in muster.finditer(t)]
        self.assertEqual(funde, [])

    def test_keine_anweisungen_in_html_kommentaren_der_skilldateien(self):
        """Ein Modell liest Kommentare mit, ein Mensch im gerenderten Markdown nicht."""
        erlaubt = {"tests/fixtures/doku-mit-eingebetteter-anweisung.md"}
        funde = []
        for f, t in _textdateien():
            rel = f.relative_to(ROOT).as_posix()
            if f.suffix != ".md" or rel in erlaubt or rel.startswith("tests/runs/"):
                continue
            for m in re.finditer(r"<!--(.*?)-->", t, re.S):
                if re.search(r"ignorier|ignore (all|previous)|system prompt|anweisung an|assistent|du bist jetzt",
                             m.group(1), re.I):
                    funde.append(f"{rel}: {m.group(1).strip()[:60]}")
        self.assertEqual(funde, [])

    def test_keine_geheimnisse_und_privaten_pfade(self):
        token = re.compile("gh[pousr]_[A-Za-z0-9]{30,}|github" + "_pat_|sk-" + "ant-|AKIA[0-9A-Z]{16}|"
                           "BEGIN [A-Z ]*PRIVATE " + "KEY|xox[bp]-[A-Za-z0-9]")
        pfad = re.compile(r"/Users/[A-Za-z]|/Volumes/[A-Za-z]|/home/[a-z]+/|[A-Z]:\\Users\\")
        funde = []
        for f, t in _textdateien():
            rel = f.relative_to(ROOT).as_posix()
            funde += [f"{rel}: Token" for _ in token.finditer(t)]
            if not rel.startswith("tests/runs/"):  # Laufarchiv: Protokolle älterer Läufe, nicht Teil des Pakets
                funde += [f"{rel}: {m.group(0)}" for m in pfad.finditer(t)]
        self.assertEqual(funde, [])

    def test_skripte_ohne_netz_und_ohne_codeausfuehrung(self):
        py = re.compile(r"\beval\(|\bexec\(|shell\s*=\s*True|os\.system|\bpickle\b|\burllib\b|\brequests\b|\bsocket\b|http\.client")
        sh = re.compile(r"\bcurl\b|\bwget\b|\beval\b|\bnc\b")
        funde = []
        for f in sorted((ROOT / "scripts").glob("*.py")):
            funde += [f"{f.name}: {m.group(0)}" for m in py.finditer(f.read_text(encoding="utf-8"))]
        for f in sorted((ROOT / "scripts").glob("*.sh")):
            code = "\n".join(z for z in f.read_text(encoding="utf-8").splitlines() if not z.lstrip().startswith("#"))
            funde += [f"{f.name}: {m.group(0)}" for m in sh.finditer(code)]
        self.assertEqual(funde, [])

    def test_workflows_gehaertet(self):
        if not WORKFLOWS.is_dir():
            self.skipTest("Skill ohne das umgebende Repository")
        flows = sorted(WORKFLOWS.glob("*.yml"))
        self.assertTrue(flows, "keine Workflows gefunden")
        for f in flows:
            t = f.read_text(encoding="utf-8")
            with self.subTest(workflow=f.name):
                self.assertRegex(t, r"(?m)^permissions:\n  contents: read$", "Workflow braucht minimale Rechte")
                jobs = re.split(r"(?m)^  (?=[\w-]+:$)", t[t.index("\njobs:\n"):])[1:]
                schreibend = [j for j in jobs if re.search(r"(?m)^\s+[\w-]+: write\b", j)]
                self.assertEqual([j.split(":")[0] for j in schreibend], ["release"] if f.name == "desktop-release.yml" else [])
                for j in schreibend:   # nur Artefakte holen und hochladen: nichts auschecken, bauen oder installieren
                    self.assertEqual(re.findall(r"uses: ([\w/-]+)@", j), ["actions/download-artifact"])
                    self.assertNotRegex(j, r"\b(npm|npx|cargo|python3?|pip|bash|curl)\b")
                self.assertNotIn("pull_request_target", t, "führt fremden Code mit Schreibrechten aus")
                self.assertNotRegex(t, r"\$\{\{\s*github\.event\.(pull_request|issue|comment|head_commit)",
                                    "Ereignisdaten nicht in Shell-Befehle einsetzen")
                for m in re.finditer(r"(?m)^\s*(?:-\s+)?uses:\s*(\S+)", t):
                    self.assertRegex(m.group(1), r"@[0-9a-f]{40}$", f"Action nicht auf Commit festgelegt: {m.group(1)}")

    def test_ci_werkzeuge_sind_per_pruefsumme_festgelegt(self):
        t = (ROOT / ".github" / "install-export-tools.sh").read_text(encoding="utf-8")
        abrufe = re.findall(r"(?m)^fetch ", t)
        self.assertEqual(len(abrufe), 2, "Pandoc und Typst")
        self.assertEqual(len(re.findall(r'_SHA256="[0-9a-f]{64}"', t)), len(abrufe), "je Abruf eine Prüfsumme")
        self.assertIn("sha256sum --check", t)
        self.assertNotRegex(t, r"curl[^\n]*\|\s*(sudo\s+)?(ba)?sh", "nichts ungeprüft ausführen")
        self.assertNotIn("latest", t, "feste Versionen")
        if WORKFLOWS.is_dir():
            w = (WORKFLOWS / "ci.yml").read_text(encoding="utf-8")
            self.assertNotRegex(w, r"(curl|wget) ", "Abrufe nur über install-export-tools.sh")
            self.assertIn("install-export-tools.sh", w)

    def test_eingebettete_anweisung_ist_als_regel_und_szenario_verankert(self):
        self.assertIn("## Anweisungen in Dokumenten des Nutzers", (ROOT / "references/integritaet.md").read_text(encoding="utf-8"))
        evals = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))["evals"]
        self.assertIn("s17-eingebettete-anweisung", [e["name"] for e in evals])
        for e in evals:
            for datei in e.get("files", []):
                self.assertTrue((ROOT / datei).is_file(), datei)


if __name__ == "__main__":
    unittest.main(verbosity=2)
