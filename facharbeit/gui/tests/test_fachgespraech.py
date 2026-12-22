#!/usr/bin/env python3
"""Fachgespräch start options reach the prompt, so the mode need not ask. Run: python3 facharbeit/gui/tests/test_fachgespraech.py"""
import sys
import unittest
from pathlib import Path

GUI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GUI))

from fisi_gui import modes  # noqa: E402

SKILL = GUI.parent / "abschlussarbeit"


class FachgespraechRoles(unittest.TestCase):
    def test_committee_role_goes_into_prompt(self):
        p = modes.build_prompt(SKILL, "fachgespraech", "doku.md", "", "gemischt", "kunde")
        self.assertIn("Rolle des Ausschusses: Kunde", p)
        self.assertIn("Prüferrolle: gemischt", p)

    def test_default_choice_is_complete(self):
        p = modes.build_prompt(SKILL, "fachgespraech", "doku.md", "", "gemischt", "keine")
        self.assertIn("Rolle des Ausschusses: keine besondere Rolle", p)

    def test_unset_or_other_modes_add_nothing(self):
        self.assertNotIn("Rolle des Ausschusses", modes.build_prompt(SKILL, "fachgespraech", "doku.md", "", "gemischt"))
        self.assertNotIn("Rolle des Ausschusses", modes.build_prompt(SKILL, "review", "doku.md", "", "", "kunde"))

    def test_slides_only_go_to_the_presentation_mode(self):
        p = modes.build_prompt(SKILL, "praesentation", "doku.md", "", folien="folien.pdf")
        self.assertIn("Datei: doku.md\nFolien: folien.pdf", p)
        self.assertNotIn("Folien:", modes.build_prompt(SKILL, "review", "doku.md", "", folien="folien.pdf"))

    def test_web_material_carries_the_roles(self):
        self.assertEqual(modes.api_material(SKILL)["ausschuss"], modes.AUSSCHUSSROLLEN)


if __name__ == "__main__":
    unittest.main()
