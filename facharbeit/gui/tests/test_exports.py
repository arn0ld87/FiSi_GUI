#!/usr/bin/env python3
"""Parts of an export and whether a built file still fits its inputs (#235). No Pandoc or Typst needed.

    python3 facharbeit/gui/tests/test_exports.py
"""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

GUI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GUI))
from fisi_gui import exports, modes, runner  # noqa: E402

SKILL = GUI.parent / "abschlussarbeit"
SOURCE = """---
title: "Thema"
pruefnummer: "000"
---

# 1 Einleitung

![Abb. 1: Plan](bilder/plan%201.png)

# Kundendokumentation

Hilfe.
"""


class Exports(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name).resolve()
        (self.project / "bilder").mkdir()
        for name, content in (("doku.md", SOURCE), ("bilder/plan 1.png", "bild"), ("antrag.pdf", "%PDF-antrag"), ("nachweis.pdf", "%PDF-nachweis")):
            (self.project / name).write_text(content, encoding="utf-8")
        self.params = {"file": "doku.md", "format": "pdf", "antrag_pdf": "antrag.pdf", "nachweis_pdf": "nachweis.pdf"}
        self.out = self.project / "doku.pdf"

    def test_the_output_is_never_a_link(self):
        """A prepared project folder must not lead the export to a file elsewhere, not even to one that does not exist yet."""
        with tempfile.TemporaryDirectory() as other:
            outside = Path(other) / "fremd.txt"
            for exists in (False, True):
                if exists:
                    outside.write_text("fremd", encoding="utf-8")
                self.out.symlink_to(outside)
                for call in (lambda: exports.plan(SKILL, self.project, self.params, None), lambda: exports.run(SKILL, self.project, {**self.params, "force": True}),
                             lambda: runner.run_script(SKILL, self.project, "export", self.params)):
                    with self.subTest(exists=exists), mock.patch.object(runner, "run_group") as started:
                        with self.assertRaisesRegex(runner.UserError, "Verknüpfung"):
                            call()
                        started.assert_not_called()
                self.out.unlink()
            self.assertEqual(outside.read_text(encoding="utf-8"), "fremd")

    def test_the_script_checks_the_folder_again(self):
        seen = {}
        def group(cmd, timeout, **options):
            seen.update(options["env"])
            return mock.Mock(returncode=0, stdout="", stderr="")
        with mock.patch.object(runner, "run_group", side_effect=group):
            result = runner.run_script(SKILL, self.project, "export", self.params)
        self.assertEqual((seen["FISI_PROJEKT"], seen["FISI_BILDER_FREI"]), (str(self.project), "1"))
        self.assertNotIn("FISI_PROJEKT", result.env)

    def build(self, code=0, during=None):
        def script(_skill, _project, action, _params):
            if during:
                during()
            if code == 0:
                self.out.write_bytes(b"%PDF-" + os.urandom(8))
            return runner.ScriptResult(action, ["bash", "export.sh"], code, "", "")
        with mock.patch.object(runner, "run_script", side_effect=script), mock.patch.object(exports, "page_ranges", return_value=[{"teil": "Hauptteil", "ab": 1, "bis": 9}]):
            return exports.run(SKILL, self.project, self.params)[1]

    def state(self):
        return exports.status(self.project, self.out)["stand"]

    def test_every_kind_of_input_makes_the_file_outdated(self):
        for name in ("doku.md", "bilder/plan 1.png", "antrag.pdf", "nachweis.pdf"):
            with self.subTest(name):
                self.assertEqual(self.build()["stand"], "aktuell")
                path = self.project / name
                before = path.read_bytes()
                path.write_bytes(before + b" ")
                now = exports.status(self.project, self.out)
                self.assertEqual((now["stand"], now["sub"].count(name)), ("veraltet", 1))
                path.write_bytes(before)
                self.assertEqual(self.state(), "aktuell", "the same content again is current again")
                path.unlink()
                self.assertEqual(self.state(), "veraltet")
                path.write_bytes(before)

    def test_without_a_record_the_state_is_unknown_never_current(self):
        self.assertEqual(self.state(), "fehlt")
        self.out.write_bytes(b"%PDF-alt")
        self.assertEqual(self.state(), "unbekannt")
        self.build()
        self.out.write_bytes(b"%PDF-von anderswo")
        self.assertEqual(self.state(), "unbekannt")
        for broken in ("{", "[]", '{"dateien": []}', '{"dateien": {"doku.pdf": {"eingaben": 1}}}'):
            (self.project / runner.HISTORY_DIR / exports.EXPORT_FILE).write_text(broken, encoding="utf-8")
            self.assertEqual(self.state(), "unbekannt", broken)

    def test_a_failed_build_is_no_new_success(self):
        self.assertNotIn("alt", self.build(code=2), "there was no file before")
        self.build()
        old = self.out.read_bytes()
        (self.project / "doku.md").write_text(SOURCE + "Neu.\n", encoding="utf-8")
        for code in (1, 2):
            state = self.build(code=code)
            self.assertEqual((state["stand"], state["alt"]), ("veraltet", True))
            self.assertIn("nicht neu gebaut", state["hinweis"])
        self.assertEqual(self.out.read_bytes(), old)

    def test_a_change_during_the_build_counts_as_later(self):
        state = self.build(during=lambda: (self.project / "antrag.pdf").write_text("%PDF-neu", encoding="utf-8"))
        self.assertEqual(state["stand"], "veraltet")

    def test_a_linked_folder_is_not_written(self):
        with tempfile.TemporaryDirectory() as other:
            (self.project / runner.HISTORY_DIR).symlink_to(other)
            self.assertEqual(self.build()["stand"], "unbekannt")
            self.assertEqual(os.listdir(other), [])

    def test_the_parts_follow_the_chamber(self):
        def parts(chamber, **params):
            plan = exports.plan(SKILL, self.project, {**self.params, **params}, modes.chamber_entry(SKILL, chamber))
            return plan, {t["teil"]: t for t in plan["teile"]}
        plan, found = parts("leipzig", nachweis_pdf="")
        self.assertEqual([t["teil"] for t in plan["teile"]], ["Deckblatt", "Inhaltsverzeichnis", "Genehmigter Antrag", "Nachweisblatt", "Hauptteil",
                                                              "Kundendokumentation", "Administratordokumentation"])
        self.assertEqual((plan["ziel"], plan["stand"]["stand"]), ("doku.pdf", "fehlt"))
        self.assertEqual(found["Genehmigter Antrag"], {"teil": "Genehmigter Antrag", "zustand": "dabei", "text": "antrag.pdf"})
        for name in ("Nachweisblatt", "Administratordokumentation"):
            self.assertEqual(found[name]["zustand"], "offen")
            self.assertIn("IHK zu Leipzig verlangt diesen Teil (MB 04-149)", found[name]["text"])
        self.assertEqual(found["Kundendokumentation"]["zustand"], "dabei")
        for chamber in ("koeln", "", "gibt es nicht"):   # no proven rule: neutral, and nothing from Leipzig
            _, found = parts(chamber, nachweis_pdf="")
            self.assertEqual(found["Nachweisblatt"]["zustand"], "ohne")
            self.assertNotIn("Leipzig", json.dumps(found, ensure_ascii=False))
        _, found = parts("leipzig", toc="0", deckblatt="0")
        self.assertNotIn("Inhaltsverzeichnis", found)
        self.assertEqual(found["Deckblatt"]["zustand"], "ohne")
        _, found = parts("leipzig", format="docx")
        self.assertNotIn("Genehmigter Antrag", found)
        text = json.dumps(parts("leipzig")[0], ensure_ascii=False).lower()
        for word in ("vollständig", "abgabefertig", "bestanden"):
            self.assertNotIn(word, text)

    def test_only_a_pdf_of_the_project_opens(self):
        (self.project / "falsch.pdf").write_text("<html>", encoding="utf-8")
        with mock.patch.object(exports.subprocess, "Popen") as popen:
            for path in ("doku.md", "../fremd.pdf", "falsch.pdf", "fehlt.pdf", ""):
                with self.subTest(path), self.assertRaises(runner.UserError):
                    exports.open_pdf(self.project, path)
            popen.assert_not_called()
            exports.open_pdf(self.project, "antrag.pdf")
            self.assertEqual(popen.call_args.args[0][1:], [str(self.project / "antrag.pdf")])
            popen.side_effect = FileNotFoundError
            with self.assertRaisesRegex(runner.UserError, "Projektordner"):
                exports.open_pdf(self.project, "antrag.pdf")


if __name__ == "__main__":
    unittest.main()
