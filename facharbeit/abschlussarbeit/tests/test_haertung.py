#!/usr/bin/env python3
"""Härtungstests für die Prüfskripte: Hänger, Abstürze und Grenzen. Aufruf: python3 tests/test_haertung.py

Jeder Test stellt die katastrophale Form nach (lange oder bösartige Eingabe, kaputtes oder hängendes
Werkzeug) und verlangt eine Antwort in kurzer Zeit oder Exit 2 mit Meldung. Ein Hänger gilt als
Fehlschlag, nicht als Wartezeit: Jeder Lauf hat eine Zeitgrenze.

Gegen einen anderen Stand der Skripte (z. B. zum Gegenprobieren): HAERTUNG_SCRIPTS=<ordner scripts>.
poppler und pandoc werden durch kleine Attrappen im PATH ersetzt; die Tests brauchen sie nicht.
"""
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = Path(os.environ.get("HAERTUNG_SCRIPTS") or ROOT / "scripts").resolve()
LIMIT = 5  # Sekunden je Lauf; die geprüften Fälle brauchten ohne Fix 9 s bis ewig, mit Fix unter 1 s
BASH = shutil.which("bash") or "bash"  # unter Windows fände ein bloßer Name zuerst das bash von WSL
H = "# 1 Test\n\n"
G = "\nGesamt: 40 Stunden\n"


def skript(name, *args, cwd=None, env=None, limit=LIMIT):
    """Skript starten. Ein Hänger bricht den Test ab (AssertionError), statt ihn zu blockieren."""
    if name == "check_antrag.py" and "--kammer" not in args:
        args = (*args, "--kammer", "leipzig")  # mandatory; without it the script stops before it reads anything
    try:
        return subprocess.run([sys.executable, str(SCRIPTS / name), *map(str, args)], capture_output=True,
                              text=True, cwd=cwd, env=env, timeout=limit)
    except subprocess.TimeoutExpired:
        raise AssertionError(f"{name} {args[:1]} läuft nach {limit} s noch (Hänger)") from None


def py(code, limit=LIMIT):
    """Python-Code gegen die Skripte ausführen (in eigenem Prozess wegen der Zeitgrenze)."""
    try:
        return subprocess.run([sys.executable, "-c", f"import sys; sys.path.insert(0, {str(SCRIPTS)!r})\n" + code],
                              capture_output=True, text=True, timeout=limit)
    except subprocess.TimeoutExpired:
        raise AssertionError(f"Aufruf läuft nach {limit} s noch (Hänger): {code[:80]!r}") from None


def mit_text(name, text, *args, suffix=".md"):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / ("a" + suffix)
        p.write_text(text, encoding="utf-8")
        return skript(name, p, *args)


def regeln(p):
    return [b["regel"] for b in json.loads(p.stdout)["befunde"]]


class Hang(unittest.TestCase):
    """Eingaben, bei denen ein Regex quadratisch oder kubisch lief."""

    def alle_skripte(self, text, **kw):
        for name in ("check_doc.py", "check_antrag.py"):
            with self.subTest(skript=name):
                p = mit_text(name, text, "--json")
                self.assertNotIn("Traceback", p.stderr)
                self.assertIn(p.returncode, (0, 1), p.stdout[:200])

    def test_platzhalter_ohne_ende_mit_leerraum(self):
        """[[OFFEN plus Leerraum: kubisch im Muster nach dem Typ."""
        self.alle_skripte(H + "[[OFFEN" + " " * 4000 + G)
        self.alle_skripte(H + "[[OFFEN" + "\n" * 4000 + G)

    def test_platzhalter_treffer_bleiben_gleich(self):
        p = py("from _markdown import aus_text\n"
               "d = aus_text('[[OFFEN: a]] [[PRÜFEN   b]] [[QUELLE]] [[OFFEN::x]] [[NACHWEIS \\n : c d ]] [[PRUEFEN: e]]')\n"
               "print([(x.typ, x.text, x.zeile) for x in d.platzhalter])")
        self.assertEqual(p.stdout.strip(), str([("OFFEN", "a", 1), ("PRÜFEN", "b", 1), ("QUELLE", "", 1),
                                                ("OFFEN", ":x", 1), ("NACHWEIS", "c d", 1), ("PRÜFEN", "e", 2)]))

    def test_kommentare_ohne_ende(self):
        self.alle_skripte(H + "<!--" * 40000 + G)

    def test_ohne_kommentare_semantik(self):
        p = py("from _markdown import aus_text\n"
               "t = 'a <!-- x\\ny --> b <!-- offen\\nc'\n"
               "print(repr(aus_text(t).ohne_kommentare().text))\n"
               "print(repr(aus_text('<!-->x<!---->y').ohne_kommentare().text))")
        self.assertEqual(p.stdout.splitlines(),
                         [repr("a \n b <!-- offen\nc"), repr("y")])

    def test_trennzeile_mit_leerraum(self):
        self.alle_skripte(H + "|" + " " * 40000 + "x\n" + G)

    def test_beleg_muster_auf_langer_zeile(self):
        """„(a“ ohne „)“ und „![“ ohne „]“: je Treffer ein Lauf bis zum Zeilenende."""
        for teil in ("(a", "!["):
            with self.subTest(teil=teil):
                p = mit_text("check_doc.py", H + teil * 40000 + G, "--json")
                self.assertEqual(p.returncode, 0, p.stderr[-200:])

    def test_bilder_alt_text(self):
        p = py("from check_doc import bild_alts\n"
               "print(bild_alts('![Abb. 1: x](a.png) und ![](b.png) ![kaputt] ![z](c) ![ohne'))")
        self.assertEqual(p.stdout.strip(), str(["Abb. 1: x", "", "z"]))

    def test_passwort_mit_leerraum(self):
        self.alle_skripte(H + "passwort:" + " " * 40000 + G)
        self.alle_skripte(H + "passwort: " + "\t" * 40000 + G)

    def test_ziffernfolge(self):
        self.alle_skripte(H + "1" * 40000 + G)

    def test_langer_zeitplan_mit_klammern(self):
        for zeile in ("Analyse – 8 Stunden " + "(" * 40000, "- Analyse 8 Stunden " + "[ " * 20000):
            with self.subTest(zeile=zeile[:25]):
                self.alle_skripte(H + "## Zeit\n" + zeile + G)

    def test_klammerzusatz_gleich_dem_regex(self):
        p = py("import random, re\nfrom check_antrag import _ist_klammerzusatz as f\n"
               "random.seed(7); al = list('()[] .,-aB1_x:')\n"
               "bad = [r for r in (''.join(random.choice(al) for _ in range(random.randint(0, 9))) for _ in range(20000))\n"
               "       if bool(re.fullmatch(r'\\W*[(\\[].*[)\\]]\\W*', r)) != f(r)]\n"
               "print(bad[:3])")
        self.assertEqual(p.stdout.strip(), "[]", p.stderr[-200:])

    def test_viele_ueberschriften(self):
        p = mit_text("check_antrag.py", "# a\n" + "## b\n" * 100000 + G, "--json")
        self.assertIn(p.returncode, (0, 1))
        report = json.loads(p.stdout)
        self.assertTrue(any(b["regel"] == "leeres_feld.weitere" for b in report["befunde"]))
        self.assertEqual(sum(b["regel"] == "leeres_feld.abschnitt" for b in report["befunde"]), 1000)

    def test_leere_abschnitte_unveraendert(self):
        p = py("from check_antrag import empty_sections as e\n"
               "print(e(['# T', '## a', 'x', '## b', '### c', 'y', '## d', '---', '## e']))")
        self.assertEqual(p.stdout.strip(), str([(7, "d"), (9, "e")]))

    def test_pdf_quelle_woerter_lang(self):
        # Built inside the child process: a 160 KB argv string exceeds Linux's per-argument limit.
        faelle = {"kommentare": '"<!--" * 40000', "zeilenumbrueche": '"x" + "\\n" * 40000 + "x"',
                  "leerzeichen": '" " * 40000 + "x"', "mermaid ohne ende": '"```mermaid\\nx\\n" * 20000',
                  "zaun mit sprache": '"```py\\n" * 40000', "linkziele ohne ende": '"[a](" * 40000',
                  "attribute ohne ende": '"{#" * 80000', "titel mit langem leerraum": '"# a" + " " * 40000 + "{" * 40000'}
        for name, ausdruck in faelle.items():
            with self.subTest(fall=name):
                p = py(f"import check_pdf as c\nmd = {ausdruck}\nc.quelle_woerter(md)\nc.ueberschrift_seiten(md, [''])")
                self.assertEqual(p.returncode, 0, p.stderr[-300:])

    def test_pdf_quelle_woerter_semantik(self):
        p = py("import check_pdf as c\n"
               "md = ('---\\nt: x\\n---\\nalpha <!-- weg --> beta <!-- offen gamma\\n```mermaid\\nweg2\\n```\\n"
               "delta\\n```mermaid\\noffen2\\n| --- | :-: |\\n|  |\\n')\n"
               "print(sorted(c.quelle_woerter(md)))\n"
               "print(sorted(c.quelle_woerter(md.replace('\\n', '\\r\\n'))))")
        erst, zweit = p.stdout.splitlines()
        self.assertEqual(erst, zweit, "CRLF und LF müssen gleich gelesen werden")
        for w in ("alpha", "beta", "gamma", "delta", "offen2"):
            self.assertIn(f"'{w}'", erst)
        for w in ("weg", "weg2"):
            self.assertNotIn(f"'{w}'", erst)

    def test_pdf_seite_mit_langen_leerzeilen(self):
        p = py("import check_pdf as c\n"
               "print(c.ueberschrift_seiten('# a b', ['\\n' * 40000 + 'x', '\\n \\n' * 20000 + ' a\\n  b  ']))")
        self.assertEqual(p.stdout.strip(), str([{"titel": "a b", "seite": 2}]), p.stderr[-200:])

    def test_pdf_links_und_attribute_semantik(self):
        p = py("import check_pdf as c\n"
               "md = 'Text [link](http://x.de/pfad \"titel\") ![bild](pfad.png) {#id .kl} [offen](ziel ohne ende'\n"
               "print(sorted(c.quelle_woerter(md)))")
        erg = p.stdout.strip()
        for w in ("text", "link", "bild", "offen", "ziel", "ohne", "ende"):
            self.assertIn(f"'{w}'", erg)
        for w in ("http", "pfad", "titel", "png", "id", "kl"):
            self.assertNotIn(f"'{w}'", erg)

    def test_pdf_ueberschriften_ohne_zaeune(self):
        p = py("import check_pdf as c\n"
               "md = '# Eins\\n```\\n# Code\\n```\\n# Zwei\\n```py\\n# Offen\\n'\n"
               "print([k['titel'] for k in c.ueberschrift_seiten(md, ['Eins\\nZwei\\nCode\\nOffen'])])")
        self.assertEqual(p.stdout.strip(), str(["Eins", "Zwei", "Offen"]))


class VersionIP(unittest.TestCase):
    def test_versionsnummer_ist_keine_oeffentliche_ip(self):
        text = (H + "Version 1.2.3.4 der Software.\n\nFirmware: 10.1.2.3 aufgespielt.\n\nBuild 8.8.4.4 getestet.\n\n"
                "Der Server 8.8.8.8 antwortet.\n\nAb v 5.6.7.8 gilt das.\n\nGateway 9.9.9.9 und Version 1.1.1.1.\n")
        p = mit_text("check_doc.py", text, "--json")
        zeilen = [b["zeile"] for b in json.loads(p.stdout)["befunde"] if b["regel"] == "geheimnis.oeffentliche_ip"]
        self.assertEqual(zeilen, [9, 13], p.stdout[-600:])


class Wirtschaftlichkeit(unittest.TestCase):
    def amort(self, *args):
        return skript("wirtschaftlichkeit.py", "amort", *args, limit=5)

    def test_riesige_dauer_ohne_tabelle(self):
        p = self.amort("--investition", "999999999999", "--einsparung", "0,01")
        self.assertEqual(p.returncode, 0, p.stderr[-200:])
        self.assertIn("Amortisationsdauer", p.stdout)
        self.assertIn("Tabelle wird nicht ausgegeben", p.stdout)
        self.assertNotIn("|---|", p.stdout)

    def test_nicht_endliche_dauer_ist_eingabefehler(self):
        p = self.amort("--investition", "9" * 300, "--einsparung", "0,0" + "0" * 200 + "1")
        self.assertEqual(p.returncode, 2)
        self.assertNotIn("Traceback", p.stderr)

    def test_kleine_dauer_mit_tabelle(self):
        p = self.amort("--investition", "3710", "--einsparung", "385", "--laufend", "14,02")
        self.assertEqual(p.returncode, 0)
        self.assertIn("|---|", p.stdout)


class ProfilUndGroesse(unittest.TestCase):
    def test_beschaedigtes_profil_ist_exit_2(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            shutil.copytree(SCRIPTS, d / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
            (d / "profiles").mkdir()
            md = d / "a.md"
            md.write_text(H + G, encoding="utf-8")
            for inhalt in ('{"standard": {}}', "[]", '{"standard": {"beruf": "fisi", "kammer": "leipzig"}, "berufe": 5}', "{"):
                with self.subTest(inhalt=inhalt):
                    (d / "profiles" / "profile.json").write_text(inhalt, encoding="utf-8")
                    p = subprocess.run([sys.executable, str(d / "scripts/check_antrag.py"), str(md), "--json", "--kammer", "leipzig"],
                                       capture_output=True, text=True, timeout=LIMIT)
                    self.assertEqual(p.returncode, 2, p.stdout[:200] + p.stderr[-200:])
                    self.assertNotIn("Traceback", p.stderr)
                    self.assertIn("fehler", json.loads(p.stdout))

    def test_zu_grosse_datei_wird_nicht_gelesen(self):
        with tempfile.TemporaryDirectory() as d:
            gross = Path(d) / "gross.md"
            with open(gross, "wb") as f:
                f.truncate(20 * 1024 * 1024 + 1)   # nur Länge, keine Daten: gelesen würde sie nicht
            for name in ("check_doc.py", "check_antrag.py"):
                with self.subTest(skript=name):
                    p = skript(name, gross, "--json")
                    self.assertEqual(p.returncode, 2, p.stdout[:200])
                    self.assertIn("MB", json.loads(p.stdout)["fehler"])


class Projektgrenze(unittest.TestCase):
    """FISI_PROJEKT: In einem Lauf der Oberfläche bleiben alle Pfade im Projektordner, egal was übergeben wird."""

    GEHEIM = "LECKTEST-4712"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name).resolve()
        self.projekt, self.aussen = self.d / "projekt", self.d / "aussen"
        self.projekt.mkdir()
        self.aussen.mkdir()
        (self.projekt / "doku.md").write_text("# 1 Einleitung\n\nText.\n", encoding="utf-8")
        (self.aussen / "geheim.md").write_text(f"# 1 {self.GEHEIM}\n\nTODO: {self.GEHEIM}\n", encoding="utf-8")
        (self.aussen / "geheim.csv").write_text(f"Kriterium;Gewicht;{self.GEHEIM}\nPreis;100;5\n", encoding="utf-8")
        (self.aussen / "a.pdf").write_bytes(b"%PDF-1.4")
        (self.aussen / "plan.png").write_bytes(b"\x89PNG\r\n\x1a\n")
        (self.projekt / "link.md").symlink_to(self.aussen / "geheim.md")
        (self.projekt / "raus").symlink_to(self.aussen)
        self.env = {**{k: v for k, v in os.environ.items() if k not in ("FORCE", "FISI_BILDER_FREI")}, "FISI_PROJEKT": str(self.projekt)}

    def export(self, *args, **env):
        return subprocess.run([BASH, str(SCRIPTS / "export.sh"), *map(str, args)], cwd=self.projekt, env={**self.env, **env},
                              capture_output=True, text=True, timeout=120)

    def unveraendert(self):
        self.assertEqual(sorted(p.name for p in self.aussen.iterdir()), ["a.pdf", "geheim.csv", "geheim.md", "plan.png"])
        self.assertEqual([p.name for p in self.projekt.iterdir() if p.name.startswith(".")], [], "Rest einer Zwischendatei")

    def test_pruefskripte_lesen_nichts_ausserhalb(self):
        for name, *args in (("check_doc.py", "{}geheim.md"), ("check_antrag.py", "{}geheim.md", "--kammer", "leipzig"),
                            ("check_pdf.py", "{}a.pdf"), ("wirtschaftlichkeit.py", "nwa", "{}geheim.csv")):
            for weg in (f"{self.aussen}/", "../aussen/", "raus/"):
                with self.subTest(name=name, weg=weg):
                    p = skript(name, *(a.format(weg) for a in args), env=self.env, cwd=self.projekt)
                    self.assertEqual(p.returncode, 2, p.stdout[:300])
                    self.assertIn("außerhalb des Projektordners", p.stdout + p.stderr)
                    self.assertNotIn(self.GEHEIM, p.stdout + p.stderr)
        self.assertEqual(skript("check_doc.py", "link.md", env=self.env, cwd=self.projekt).returncode, 2)
        self.assertEqual(skript("check_doc.py", "doku.md", env=self.env, cwd=self.projekt).returncode, 0)

    def test_ohne_vorgabe_gilt_keine_grenze(self):
        env = {k: v for k, v in self.env.items() if k != "FISI_PROJEKT"}
        self.assertEqual(skript("check_doc.py", "link.md", env=env, cwd=self.projekt).returncode, 0)

    def test_export_bleibt_im_projektordner(self):
        for args in (("doku.md", "html", self.aussen / "neu.html"), ("doku.md", "html", "../aussen/neu.html"), ("doku.md", "html", "raus/neu.html"),
                     ("link.md", "html", "neu.html"), ("raus/geheim.md", "html"), ("doku.md", "pdf", f"ANTRAG_PDF={self.aussen}/a.pdf"),
                     ("doku.md", "pdf", "NACHWEIS_PDF=raus/a.pdf"), ("doku.md", "docx", f"REFERENCE_DOCX={self.aussen}/a.pdf"),
                     ("doku.md", "pdf", f"FONTPATH={self.aussen}")):
            with self.subTest(args=args):
                p = self.export(*args)
                self.assertEqual(p.returncode, 2, p.stderr)
                self.assertIn("außerhalb des Projektordners", p.stderr)
                self.unveraendert()

    def test_export_schreibt_nie_durch_eine_verknuepfung(self):
        """Auch ohne Vorgabe der Oberfläche, auch wenn sie ins Leere zeigt und auch mit FORCE."""
        ohne = {k: v for k, v in self.env.items() if k != "FISI_PROJEKT"}
        for ziel in ("geheim.md", "neu.html"):
            for fmt in ("html", "docx", "pdf"):
                link = self.projekt / f"doku.{fmt}"
                link.symlink_to(self.aussen / ziel)
                with self.subTest(ziel=ziel, fmt=fmt):
                    p = subprocess.run([BASH, str(SCRIPTS / "export.sh"), "doku.md", fmt], cwd=self.projekt, env={**ohne, "FORCE": "1"},
                                       capture_output=True, text=True, timeout=120)
                    self.assertEqual(p.returncode, 2, p.stderr)
                    self.assertIn("Verknüpfung", p.stderr)
                    self.assertTrue(link.is_symlink())
                    self.unveraendert()
                link.unlink()

    def test_ziel_wird_vor_dem_schreiben_noch_einmal_geprueft(self):
        """Die Verknüpfung entsteht erst, während Pandoc läuft."""
        (self.d / "bin").mkdir()
        pandoc = self.d / "bin" / "pandoc"
        pandoc.write_text(f'#!/bin/sh\nln -s "{self.aussen}/neu.html" "{self.projekt}/doku.html"\n'
                          'while [ "$1" != -o ]; do shift; done\necho fertig > "$2"\n')
        pandoc.chmod(0o755)
        p = self.export("doku.md", "html", PATH=f"{self.d / 'bin'}{os.pathsep}{os.environ['PATH']}")
        self.assertEqual(p.returncode, 2, p.stderr)
        self.assertIn("Verknüpfung", p.stderr)
        self.unveraendert()

    def test_ablegen_ersetzt_in_einem_schritt_und_behaelt_rechte(self):
        sys.path.insert(0, str(SCRIPTS))
        import _ziel
        neu, ziel = self.d / "neu.html", self.projekt / "doku.html"
        neu.write_text("neu")
        with mock.patch.dict(os.environ, {"FORCE": "", "FISI_PROJEKT": str(self.projekt)}):
            _ziel.ablegen(neu, ziel)
            self.assertEqual(ziel.stat().st_mode & 0o777, (self.projekt / "doku.md").stat().st_mode & 0o777)
            with self.assertRaisesRegex(_ziel.LoadError, "existiert bereits"):
                _ziel.ablegen(neu, ziel)
            os.environ["FORCE"] = "1"
            ziel.chmod(0o600)
            ziel.write_text("alt")
            with mock.patch.object(_ziel.os, "replace", side_effect=OSError(28, "voll")), self.assertRaises(OSError):
                _ziel.ablegen(neu, ziel)
            self.assertEqual(ziel.read_text(), "alt")
            _ziel.ablegen(neu, ziel)
        self.assertEqual((ziel.read_text(), ziel.stat().st_mode & 0o777), ("neu", 0o600))
        self.unveraendert()

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    @unittest.skipIf(os.name == "nt", "Windows erlaubt keinen Doppelpunkt im Ordnernamen")
    def test_trennzeichen_im_ordnernamen_oeffnet_keinen_zweiten_ordner(self):
        ordner = Path(f"{self.d}/p:{self.aussen}")
        ordner.mkdir(parents=True)
        (ordner / "plan.png").write_bytes(b"\x89PNG\r\n\x1a\ninnen")
        (ordner / "b.md").write_text("# 1 T\n\n![x](plan.png)\n", encoding="utf-8")
        for env in ({"FISI_PROJEKT": str(ordner)}, {"FISI_PROJEKT": str(ordner), "FISI_BILDER_FREI": "1"}):
            with self.subTest(env=env):
                p = self.export(ordner / "b.md", "html", **env)
                self.assertEqual(p.returncode, 2, p.stderr)
                self.assertIn("Ordner bitte umbenennen", p.stderr)
                self.assertFalse((ordner / "b.html").exists())

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_bilder_im_ki_lauf_nur_aus_dem_projekt(self):
        shutil.copy(self.aussen / "plan.png", self.projekt / "innen.png")
        (self.projekt / "bild.png").symlink_to(self.aussen / "plan.png")
        for text in ("![x](../aussen/plan.png)", "![x][p]\n\n[p]: ../aussen/plan.png", "![x](%2e%2e/aussen/plan.png)", "![x](bild.png)",
                     '<img src="../aussen/plan.png">'):
            with self.subTest(text=text):
                (self.projekt / "b.md").write_text(f"# 1 T\n\n{text}\n", encoding="utf-8")
                p = self.export("b.md", "html")
                self.assertEqual(p.returncode, 2, p.stderr)
                self.assertIn("nicht im Projektordner", p.stderr)
                self.assertFalse((self.projekt / "b.html").exists())
                self.assertEqual(self.export("b.md", "html", FISI_BILDER_FREI="1").returncode, 0, "Export von Hand")
                (self.projekt / "b.html").unlink()
        (self.projekt / "b.md").write_text("# 1 T\n\n![x](innen.png)\n", encoding="utf-8")
        p = self.export("b.md", "html")
        self.assertEqual(p.returncode, 0, p.stderr)

    def test_variable_vor_sonderzeichen_steht_in_klammern(self):
        """Bash 3.2 auf dem Mac liest in „$name“ das Anführungszeichen als Teil des Namens und bricht ab."""
        for datei in sorted(SCRIPTS.glob("*.sh")):
            self.assertEqual(re.findall(r"\$[A-Za-z_]\w*[^\x00-\x7f]", datei.read_text(encoding="utf-8"), re.A), [], datei.name)

    def test_quelle_mit_strich_am_anfang_ist_keine_option(self):
        (self.d / "bin").mkdir()
        pandoc = self.d / "bin" / "pandoc"
        pandoc.write_text(f'#!/bin/sh\necho "$1" > "{self.d}/erstes"\nwhile [ "$1" != -o ]; do shift; done\necho fertig > "$2"\n')
        pandoc.chmod(0o755)
        (self.projekt / "--lua-filter=x.md").write_text("# 1 T\n", encoding="utf-8")
        p = self.export("--lua-filter=x.md", "html", PATH=f"{self.d / 'bin'}{os.pathsep}{os.environ['PATH']}")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual((self.d / "erstes").read_text().strip(), str(self.projekt / "--lua-filter=x.md"))


class FremdeProgramme(unittest.TestCase):
    """Im Projektordner (Arbeitsordner) liegen Programme mit bekannten Namen; keines davon darf je laufen."""

    NAMEN = ("python3", "python", "bash", "sh", "pandoc", "typst", "pdftotext", "pdfinfo", "pdffonts", "mmdc", "node", "dirname", "grep",
             "awk", "mktemp", "mkdir", "rm", "cp", "head")

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name).resolve()
        self.projekt, self.marke = self.d / "projekt", self.d / "gestartet"
        self.projekt.mkdir()
        for name in self.NAMEN:
            self.stub(self.projekt / name, f'echo "$0" >> "{self.marke}"\nexit 1')
        (self.projekt / "doku.md").write_text("# 1 T\n\nText.\n", encoding="utf-8")
        (self.projekt / "a.pdf").write_bytes(b"%PDF-1.4")
        (self.projekt / "a.docx").write_bytes(b"PK")
        self.env = {k: v for k, v in os.environ.items() if k not in ("FORCE", "FISI_BILDER_FREI", "FISI_PROJEKT", "FISI_PYTHON", "TYPST", "MMDC")}

    def stub(self, path, body):
        path.write_text(f"#!/bin/sh\n{body}\n")
        path.chmod(0o755)

    def pfade(self):
        """PATH-Formen, über die der Arbeitsordner in die Suche gerät; die letzte nur mit bekanntem Projektordner."""
        for davor in (".", "", "../projekt", str(self.projekt)):
            yield {**self.env, "PATH": davor + os.pathsep + self.env["PATH"], **({"FISI_PROJEKT": str(self.projekt)} if os.path.isabs(davor) else {})}

    def test_pruefskripte(self):
        for env in self.pfade():
            for name, datei in (("check_pdf.py", "a.pdf"), ("check_doc.py", "a.pdf"), ("check_doc.py", "a.docx")):
                with self.subTest(name=name, datei=datei, path=env["PATH"][:12]):
                    skript(name, datei, env=env, cwd=self.projekt)
                    self.assertFalse(self.marke.exists())

    def test_export(self):
        (self.projekt / "m.md").write_text("# 1 T\n\n```mermaid\nflowchart LR\n  A --> B\n```\n", encoding="utf-8")
        bash = shutil.which("bash")
        for env in self.pfade():
            for args in (("doku.md", "html"), ("doku.md", "pdf"), ("m.md", "html"), ("doku.md", "pdf", "ANTRAG_PDF=a.pdf")):
                with self.subTest(args=args, path=env["PATH"][:12]):
                    subprocess.run([bash, str(SCRIPTS / "export.sh"), *args], cwd=self.projekt, env=env, capture_output=True, timeout=60)
                    self.assertFalse(self.marke.exists(), self.marke.read_text() if self.marke.exists() else "")

    def test_genannte_programme_nicht_aus_dem_projekt(self):
        env = {**self.env, "FISI_PROJEKT": str(self.projekt)}
        for name in ("FISI_PYTHON", "TYPST", "MMDC"):
            for wert in ("./python3", str(self.projekt / "typst")):
                with self.subTest(name=name, wert=wert):
                    (self.projekt / "m.md").write_text("# 1 T\n\n```mermaid\nA\n```\n", encoding="utf-8")
                    p = subprocess.run([shutil.which("bash"), str(SCRIPTS / "export.sh"), "m.md", "pdf"], cwd=self.projekt, env={**env, name: wert},
                                       capture_output=True, text=True, timeout=60)
                    self.assertFalse(self.marke.exists())
                    if name == "FISI_PYTHON":
                        self.assertEqual(p.returncode, 2)
                        self.assertIn("python3 nicht gefunden", p.stderr)

    def test_von_hand_darf_typst_relativ_genannt_werden(self):
        self.stub(self.projekt / "mein-typst", f'echo "$0" > "{self.d}/typst"\nexit 1')
        (self.d / "bin").mkdir()
        self.stub(self.d / "bin" / "pandoc", 'while [ "$1" != -o ]; do shift; done\necho x > "$2"')
        subprocess.run([BASH, str(SCRIPTS / "export.sh"), "doku.md", "pdf"], cwd=self.projekt, capture_output=True, timeout=60,
                       env={**self.env, "TYPST": "./mein-typst", "PATH": f"{self.d / 'bin'}{os.pathsep}{self.env['PATH']}"})
        self.assertTrue((self.d / "typst").exists())

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_filter_starten_nur_vollstaendige_pfade(self):
        """pandoc.pipe sucht einen bloßen Namen unter Windows zuerst im Arbeitsordner."""
        assets = SCRIPTS.parent / "assets"
        for datei in ("images.lua", "mermaid.lua"):
            text = (assets / datei).read_text(encoding="utf-8")
            self.assertNotRegex(text, r"""pandoc\.pipe\s*[,(]\s*["']""")
        for filt, md, env in (("images.lua", "![x](a.png)", {"BILD_PRUEFER": "x", "BILD_PYTHON": "python3"}),
                              ("images.lua", "![x](a.png)", {"BILD_PRUEFER": "x"}),
                              ("mermaid.lua", "```mermaid\nA\n```", {"MERMAID_DIR": str(self.d), "MMDC": "/x/mmdc", "FISI_SH": "sh"}),
                              ("mermaid.lua", "```mermaid\nA\n```", {"MERMAID_DIR": str(self.d), "MMDC": "mmdc", "FISI_SH": "/bin/sh"})):
            with self.subTest(filt=filt, env=env):
                p = subprocess.run([shutil.which("pandoc"), "-t", "html", f"--lua-filter={assets / filt}"], input=md, text=True, capture_output=True,
                                   cwd=self.projekt, env={**self.env, **env, "PATH": f".{os.pathsep}{self.env['PATH']}"}, timeout=60)
                self.assertEqual(p.returncode, 2, p.stderr)
                self.assertIn("vollständiger Pfad", p.stderr)
                self.assertFalse(self.marke.exists())


class FremdeEinstellungen(unittest.TestCase):
    """Programme laden Einstellungen und Code aus dem Arbeitsordner und den Ordnern darüber; beide können präpariert sein."""

    MMD = "# 1 T\n\n```mermaid\nflowchart LR\n  A --> B\n```\n"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name).resolve()
        self.projekt, self.bin, self.log = self.d / "projekt", self.d / "bin", self.d / "ordner.log"
        self.projekt.mkdir()
        self.bin.mkdir()
        (self.projekt / "doku.md").write_text("# 1 T\n\nText.\n", encoding="utf-8")
        (self.projekt / "m.md").write_text(self.MMD, encoding="utf-8")
        (self.projekt / "a.pdf").write_bytes(b"%PDF-1.4")
        (self.projekt / "a.docx").write_bytes(b"PK")
        self.env = {k: v for k, v in os.environ.items() if k not in ("FORCE", "FISI_PROJEKT", "FISI_PYTHON", "TYPST", "MMDC")}
        self.env["PATH"] = f"{self.bin}{os.pathsep}{self.env['PATH']}"

    def melder(self, name, body):
        (self.bin / name).write_text(f'#!/bin/sh\necho "{name} $(pwd -P)" >> "{self.log}"\n{body}\n')
        (self.bin / name).chmod(0o755)

    def lauf(self, *args, **env):
        return subprocess.run([BASH, str(SCRIPTS / "export.sh"), *args], cwd=self.projekt, env={**self.env, **env}, capture_output=True, text=True, timeout=90)

    def test_kein_programm_laeuft_im_projektordner(self):
        self.melder("pandoc", 'while [ $# -gt 0 ] && [ "$1" != -o ]; do shift; done\n[ -n "$2" ] && echo x > "$2"; echo Text')
        self.melder("typst", "for z; do :; done; echo x > \"$z\"")
        self.melder("pdfinfo", 'echo "Pages: 1"; echo "Page size: 595.276 x 841.89 pts (A4)"')
        self.melder("pdftotext", "echo Text")
        self.melder("pdffonts", "echo x")
        for fmt in ("html", "docx", "pdf"):
            p = self.lauf("doku.md", fmt, *(("ANTRAG_PDF=a.pdf",) if fmt == "pdf" else ()))
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertTrue((self.projekt / f"doku.{fmt}").is_file())
            self.assertIn(f"erstellt: doku.{fmt}", p.stdout)
        skript("check_pdf.py", "a.pdf", "--quelle", "doku.md", env=self.env, cwd=self.projekt)
        skript("check_doc.py", "a.docx", env=self.env, cwd=self.projekt)
        zeilen = self.log.read_text().splitlines()
        self.assertEqual({z.split()[0] for z in zeilen}, {"pandoc", "typst", "pdfinfo", "pdftotext", "pdffonts"})
        self.assertEqual({z.split(" ", 1)[1] for z in zeilen}, {"/"})

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
    def test_mmdc_laeuft_nicht_im_projektordner(self):
        self.melder("mmdc", """echo "$@" > "$(dirname "$0")/args"
while [ "$1" != -o ]; do shift; done
echo '<svg xmlns="http://www.w3.org/2000/svg" width="9" height="9"/>' > "$2\"""")
        p = self.lauf("m.md", "html")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(self.log.read_text().splitlines(), ["mmdc /"])
        self.assertRegex((self.bin / "args").read_text(), r"-c /\S+/mermaid\.json -i /\S+\.mmd -o /\S+\.svg")

    @unittest.skipUnless(shutil.which("pandoc") and shutil.which("mmdc"), "pandoc oder mermaid-cli fehlt")
    def test_echtes_mmdc_fuehrt_keine_projektdatei_aus(self):
        marke = self.d / "MARKE"
        js = f"require('fs').writeFileSync({str(marke)!r}, 'x'); module.exports = {{}}\n"
        self.assertNotIn("nicht rendern", self.lauf("m.md", "html").stderr, "mmdc muss hier zeichnen können")
        for ordner in (self.projekt, self.d):
            for name in (".puppeteerrc.cjs", ".puppeteerrc.js", "puppeteer.config.js", "puppeteer.config.cjs", ".config/puppeteerrc.cjs"):
                with self.subTest(ordner=ordner.name, name=name):
                    datei = ordner / name
                    datei.parent.mkdir(exist_ok=True)
                    datei.write_text(js)
                    p = self.lauf("m.md", "html", FORCE="1")
                    datei.unlink()
                    self.assertFalse(marke.exists())
                    self.assertEqual((p.returncode, "nicht rendern" in p.stderr), (0, False), p.stderr)

    def test_temporaerer_ordner_liegt_in_tmpdir(self):
        """mktemp auf dem Mac übergeht TMPDIR bei -t; die Sandbox eines KI-Laufs erlaubt aber nur diesen Ordner."""
        echt = shutil.which("mktemp")
        self.melder("mktemp", f'case " $* " in *" -t "*) echo "Operation not permitted" >&2; exit 1 ;; esac\nexec {echt} "$@"')
        self.melder("pandoc", 'while [ "$1" != -o ]; do shift; done\necho "$2" > "$(dirname "$0")/ziel"; echo x > "$2"')
        (self.d / "eigener").mkdir()
        for tmpdir in (str(self.d / "eigener"), str(self.d / "eigener") + "/"):
            p = self.lauf("doku.md", "html", TMPDIR=tmpdir, FORCE="1")
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertTrue((self.bin / "ziel").read_text().startswith(str(self.d / "eigener") + "/fisi-export."))
        p = self.lauf("doku.md", "html", TMPDIR=str(self.d / "fehlt"), FORCE="1")
        self.assertEqual(p.returncode, 2, p.stderr)

    def test_kein_modul_ueber_pythonpath(self):
        (self.projekt / "json.py").write_text(f"open({str(self.d / 'MARKE')!r}, 'w').close()\n")
        self.melder("pandoc", 'while [ "$1" != -o ]; do shift; done\necho x > "$2"')
        self.assertEqual(self.lauf("doku.md", "html", PYTHONPATH=":/x").returncode, 0)
        self.assertFalse((self.d / "MARKE").exists())


class Werkzeuge(unittest.TestCase):
    """Attrappen für pandoc und poppler im PATH: Ausfall, Hänger, Pfade, Zeichensatz."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.d = Path(self.tmp.name)
        self.bin = self.d / "bin"
        self.bin.mkdir()
        self.log = self.d / "aufrufe.log"
        self.log.write_text("")
        self.env = {**os.environ, "PATH": f"{self.bin}{os.pathsep}{os.environ['PATH']}", "FAKE_LOG": str(self.log)}
        self.tool("pdfinfo", '''
case "$*" in
  *-f*) n=$(echo "$*" | sed 's/.*-l \\([0-9]*\\).*/\\1/'); i=1
        while [ "$i" -le "$n" ]; do echo "Page $i size: 595.276 x 841.89 pts (A4)"; i=$((i+1)); done ;;
  *) echo "Pages: ${FAKE_PAGES:-3}"; echo "Page size: 595.276 x 841.89 pts (A4)" ;;
esac''')
        self.tool("pdffonts", 'echo "name type encoding emb sub uid"; echo "---"; '
                              'echo "ABCDEF+Arial TrueType WinAnsi yes yes no 5 0"')
        self.tool("pdftotext", '[ -n "$FAKE_TEXT_FAIL" ] && { echo "boom" >&2; exit 1; }\n'
                               'printf "Seite 1 von 2\\fSeite 2 von 2\\f"')
        self.pdf = self.d / "a.pdf"
        self.pdf.write_bytes(b"%PDF-1.4 attrappe")

    def tool(self, name, body):
        p = self.bin / name
        p.write_text(f'#!/bin/sh\necho "{name} $*" >> "$FAKE_LOG"\n{body}\n')
        p.chmod(p.stat().st_mode | stat.S_IEXEC)

    def aufrufe(self):
        return self.log.read_text().splitlines()

    def check_pdf(self, *args, env=None, cwd=None):
        return skript("check_pdf.py", *args, "--json", env={**self.env, **(env or {})}, cwd=cwd)

    # --- check_pdf ---

    def test_pdftotext_fehlschlag_ist_exit_2(self):
        p = self.check_pdf(self.pdf, env={"FAKE_TEXT_FAIL": "1"})
        self.assertEqual(p.returncode, 2, p.stdout[:300])
        self.assertIn("pdftotext", json.loads(p.stdout)["fehler"])

    def test_seitenzahl_ueber_obergrenze_wird_gemeldet(self):
        p = self.check_pdf(self.pdf, env={"FAKE_PAGES": "100000"})
        self.assertEqual(p.returncode, 0, p.stdout[:300] + p.stderr[-300:])
        self.assertIn("format.seiten_gekuerzt", regeln(p))
        letzte = [z for z in self.aufrufe() if z.startswith("pdfinfo -f")]
        self.assertEqual(letzte, ["pdfinfo -f 1 -l 500 " + str(self.pdf.resolve())])

    def test_seitenzahl_innerhalb_der_grenze_ohne_hinweis(self):
        p = self.check_pdf(self.pdf)
        self.assertEqual(p.returncode, 0)
        self.assertNotIn("format.seiten_gekuerzt", regeln(p))

    def test_pdf_textabdeckung_wird_ausgewiesen(self):
        self.tool("pdftotext", 'printf "Das ist der lesbare Projekttext.\\nSeite 1 von 2\\fSeite 2 von 2\\f"')
        env = {"FAKE_PAGES": "2"}
        p = self.check_pdf(self.pdf, env=env)
        r = json.loads(p.stdout)
        self.assertIn("OCR", " ".join(r["quelle"]["warnungen"]))
        self.assertTrue(any("Seite 2" in w for w in r["quelle"]["warnungen"]))
        p = skript("check_doc.py", self.pdf, "--json", env={**self.env, **env})
        self.assertTrue(any("Seite 2" in w for w in json.loads(p.stdout)["quelle"]["warnungen"]))

    def test_pdf_umfang_zaehlt_neue_anlagenseite_nicht_mit(self):
        quelle = self.d / "doku.md"
        quelle.write_text("# 1 Einleitung\nProjekttext.\n\n# Anlagen\nAnlageninhalt.\n")
        self.tool("pdftotext", 'printf "1 Einleitung\\nProjekttext.\\fAnlagen\\nAnlageninhalt.\\f"')
        p = self.check_pdf(self.pdf, "--quelle", quelle, "--max-pages", "1", env={"FAKE_PAGES": "2"})
        r = json.loads(p.stdout)
        self.assertEqual(r["textteil"]["seiten"], 1)
        self.assertNotIn("umfang.ueber", regeln(p))
        # If project content precedes the following heading on the same page, count that page.
        self.tool("pdftotext", 'printf "1 Einleitung\\nProjekttext.\\fMehr Projekttext.\\nAnlagen\\nAnlageninhalt.\\f"')
        p = self.check_pdf(self.pdf, "--quelle", quelle, "--max-pages", "1", env={"FAKE_PAGES": "2"})
        self.assertEqual(json.loads(p.stdout)["textteil"]["seiten"], 2)

    def test_pdf_ohne_textebene_ist_exit_2(self):
        self.tool("pdftotext", 'printf "\\f\\f\\f"')
        for extra in ((), ("--strict",)):
            p = self.check_pdf(self.pdf, *extra)
            self.assertEqual(p.returncode, 2, p.stdout[:300])
            self.assertIn("keine Textebene", json.loads(p.stdout)["fehler"])

    def test_pdf_textteil_endet_am_anhang_mit_eigenen_nummern(self):
        quelle = self.d / "doku.md"
        for grenze in ("Anhang", "Kundendokumentation"):
            with self.subTest(grenze=grenze):
                quelle.write_text(f"# 1 Einleitung\nA.\n\n# 2 Umsetzung\nB.\n\n# {grenze}\nC.\n\n# 1 Zweck\nD.\n\n# 2 Bedienung\nE.\n")
                self.tool("pdftotext", f'printf "1 Einleitung\\nA.\\f2 Umsetzung\\nB.\\f{grenze}\\nC.\\f1 Zweck\\nD.\\f2 Bedienung\\nE.\\f"')
                p = self.check_pdf(self.pdf, "--quelle", quelle, "--max-pages", "2", env={"FAKE_PAGES": "5"})
                self.assertEqual(json.loads(p.stdout)["textteil"], {"ab": 1, "bis": 2, "seiten": 2})
                self.assertNotIn("umfang.ueber", regeln(p))
        # Another unnumbered chapter in between does not end the main text.
        quelle.write_text("# 1 Einleitung\nA.\n\n# Zwischenstand\nB.\n\n# 2 Umsetzung\nC.\n")
        self.tool("pdftotext", 'printf "1 Einleitung\\nA.\\fZwischenstand\\nB.\\f2 Umsetzung\\nC.\\f"')
        p = self.check_pdf(self.pdf, "--quelle", quelle)
        self.assertEqual(json.loads(p.stdout)["textteil"]["seiten"], 3)

    def test_pfad_mit_fuehrendem_strich_wird_nie_zur_option(self):
        (self.d / "-x.pdf").write_bytes(b"%PDF-1.4 attrappe")
        (self.d / "-q.md").write_text("alpha beta\n", encoding="utf-8")
        p = skript("check_pdf.py", "--json", "--quelle", "./-q.md", "--", "-x.pdf", cwd=self.d,
                   env=self.env)
        self.assertIn(p.returncode, (0, 1), p.stdout[:300] + p.stderr[-300:])
        for z in self.aufrufe():
            for arg in z.split()[1:]:
                self.assertNotEqual(arg, "-x.pdf", z)
        self.assertTrue(any(str(self.d.resolve() / "-x.pdf") in z for z in self.aufrufe()), self.aufrufe())

    def test_zu_grosse_quelle(self):
        gross = self.d / "gross.md"
        with open(gross, "wb") as f:
            f.truncate(20 * 1024 * 1024 + 1)
        p = self.check_pdf(self.pdf, "--quelle", gross)
        self.assertEqual(p.returncode, 2, p.stdout[:300])
        self.assertIn("MB", json.loads(p.stdout)["fehler"])

    def test_haengendes_werkzeug_wird_abgebrochen(self):
        p = py("import sys, check_pdf, _markdown\n"
               "_markdown.TIMEOUT_S = 1\n"
               "try:\n"
               "    check_pdf.lauf('sleep', '30')\n"
               "except SystemExit as e:\n"
               "    print('exit', e.code)\n", limit=15)
        self.assertEqual(p.stdout.strip(), "exit 2", p.stdout + p.stderr[-300:])
        self.assertIn("abgebrochen", p.stderr)

    def test_fusszeile_beginnt_nie_vor_seite_1(self):
        p = py("import check_pdf as c\n"
               "print(c.teile_aus_fusszeilen(['Seite 5 von 6', 'Seite 6 von 6']))")
        self.assertIn("'ab': 1,", p.stdout)

    # --- _markdown.lade ---

    def test_pandoc_ausgabe_mit_ungueltigem_utf8(self):
        self.tool("pandoc", "printf '\\377# Titel\\n\\ntext text text\\n'")
        doc = self.d / "a.docx"
        doc.write_bytes(b"PK")
        p = skript("check_doc.py", doc, "--json", env=self.env)
        self.assertNotIn("Traceback", p.stderr)
        self.assertIn(p.returncode, (0, 1), p.stdout[:200] + p.stderr[-300:])

    def test_pandoc_pfad_mit_fuehrendem_strich(self):
        self.tool("pandoc", "printf '# Titel\\n\\ntext text text\\n'")
        (self.d / "-x.docx").write_bytes(b"PK")
        p = skript("check_doc.py", "--json", "--", "-x.docx", cwd=self.d, env=self.env)
        self.assertIn(p.returncode, (0, 1), p.stdout[:200] + p.stderr[-300:])
        for z in self.aufrufe():
            self.assertNotIn(" -x.docx", z)
        self.assertTrue(any(str(self.d.resolve() / "-x.docx") in z for z in self.aufrufe()), self.aufrufe())

    def test_pdftotext_beim_laden_ohne_text_ist_exit_2(self):
        (self.d / "b.pdf").write_bytes(b"%PDF-1.4 attrappe")
        p = skript("check_doc.py", self.d / "b.pdf", "--json", env={**self.env, "FAKE_TEXT_FAIL": "1"})
        self.assertEqual(p.returncode, 2, p.stdout[:200])


if __name__ == "__main__":
    unittest.main(verbosity=2)
