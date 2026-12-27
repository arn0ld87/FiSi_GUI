"""Tests of the DOCX converter of the web version. Run: python3 facharbeit/gui/tests/test_docx.py"""
from __future__ import annotations

import collections
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from fisi_gui import docx_md  # noqa: E402

ROOT = HERE.parent.parent
SCRIPTS = ROOT / "abschlussarbeit" / "scripts"
PROBE = ROOT / "probelauf-8021x"
NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'


def p(text: str, style: str = "", num: tuple[str, str] | None = None) -> str:
    ppr = ""
    if style or num:
        ppr = "<w:pPr>" + (f'<w:pStyle w:val="{style}"/>' if style else "")
        ppr += (f'<w:numPr><w:ilvl w:val="{num[1]}"/><w:numId w:val="{num[0]}"/></w:numPr>' if num else "") + "</w:pPr>"
    return f"<w:p>{ppr}<w:r><w:t xml:space=\"preserve\">{text}</w:t></w:r></w:p>"


def table(*rows: list) -> str:
    """Cells are texts or (text, properties), e.g. ("Analyse", '<w:gridSpan w:val="2"/>')."""
    cell = lambda c: f"<w:tc><w:tcPr>{c[1]}</w:tcPr>{p(c[0])}</w:tc>" if isinstance(c, tuple) else f"<w:tc>{p(c)}</w:tc>"  # noqa: E731
    return "<w:tbl>" + "".join("<w:tr>" + "".join(cell(c) for c in row) + "</w:tr>" for row in rows) + "</w:tbl>"


def docx(body: str, extra: dict[str, str] | None = None) -> bytes:
    styles = (f'<w:styles {NS}><w:style w:styleId="berschrift1"><w:name w:val="heading 1"/></w:style>'
              f'<w:style w:styleId="berschrift2"><w:name w:val="heading 2"/></w:style></w:styles>')
    numbering = (f'<w:numbering {NS}><w:abstractNum w:abstractNumId="0"><w:lvl w:ilvl="0"><w:numFmt w:val="decimal"/></w:lvl><w:lvl w:ilvl="1"><w:numFmt w:val="decimal"/></w:lvl><w:lvl w:ilvl="2"><w:numFmt w:val="decimal"/></w:lvl></w:abstractNum>'
                 f'<w:abstractNum w:abstractNumId="1"><w:lvl w:ilvl="0"><w:numFmt w:val="bullet"/></w:lvl><w:lvl w:ilvl="1"><w:numFmt w:val="bullet"/></w:lvl><w:lvl w:ilvl="2"><w:numFmt w:val="bullet"/></w:lvl></w:abstractNum>'
                 f'<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num><w:num w:numId="2"><w:abstractNumId w:val="1"/></w:num></w:numbering>')
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("word/document.xml", f"<w:document {NS}><w:body>{body}</w:body></w:document>")
        z.writestr("word/styles.xml", styles)
        z.writestr("word/numbering.xml", numbering)
        for name, xml in (extra or {}).items():
            z.writestr(name, xml)
    return buf.getvalue()


class Convert(unittest.TestCase):
    def test_structure(self):
        body = (p("Projektdokumentation", "berschrift1") + p("Ist-Analyse", "berschrift2") + p("Text mit [[OFFEN: Zahl]] darin.")
                + p("erster", num=("1", "0")) + p("zweiter", num=("1", "0")) + p("Punkt", num=("2", "0"))
                + '<w:tbl><w:tr><w:tc>' + p("Phase") + '</w:tc><w:tc>' + p("Stunden") + '</w:tc></w:tr>'
                + '<w:tr><w:tc>' + p("Analyse | Ist") + '</w:tc><w:tc>' + p("4 h") + '</w:tc></w:tr></w:tbl>')
        text, notes = docx_md.convert(docx(body))
        lines = text.splitlines()
        self.assertEqual(lines[0], docx_md.MARKER)
        for expected in ("# Projektdokumentation", "## Ist-Analyse", "Text mit [[OFFEN: Zahl]] darin.", "1. erster", "2. zweiter",
                         "- Punkt", "| Phase | Stunden |", "| Analyse \\| Ist | 4 h |"):
            self.assertIn(expected, lines)
        self.assertEqual(notes, [])

    def schedule(self, *rows: list) -> tuple[list[str], dict]:
        """Table lines of a converted schedule and the report check_antrag gives for it."""
        text, _ = docx_md.convert(docx(p("Antrag", "berschrift1") + table(["Phase", "Tätigkeit", "Stunden"], *rows)))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "antrag.md"
            path.write_text(text, encoding="utf-8")
            out = subprocess.run([sys.executable, str(SCRIPTS / "check_antrag.py"), str(path), "--kammer", "koeln", "--json"], capture_output=True, text=True).stdout
        return [line for line in text.splitlines() if line.startswith("|")], json.loads(out)

    def test_cells_merged_across_columns_keep_the_columns(self):
        two = '<w:gridSpan w:val="2"/>'
        lines, report = self.schedule([("Analyse", two), "10"], ["Umsetzung", "Aufbau", "30"], [("Summe", two), "40"])
        self.assertEqual(lines[2:], ["| Analyse |  | 10 |", "| Umsetzung | Aufbau | 30 |", "| Summe |  | 40 |"])
        self.assertEqual([(x["text"], x["stunden"]) for x in report["phasen"]], [("Analyse", 10), ("Umsetzung", 30)])
        self.assertEqual((report["gesamt_stunden"], report["exit_code"]), (40, 0))
        _, report = self.schedule([("Analyse", two), "10"], ["Umsetzung", "Aufbau", "30"], [("Summe", two), "38"])
        self.assertEqual(report["exit_code"], 1, "a wrong sum is found")

    def test_cells_merged_across_rows_become_sub_rows(self):
        first, rest = '<w:vMerge w:val="restart"/>', "<w:vMerge/>"
        lines, report = self.schedule([("Analyse", first), "Ist", "4"], [("Rest", rest), "Soll", "6"], ["Umsetzung", "Aufbau", "30"],
                                      ["Summe", "", "40"])
        self.assertEqual(lines[2:4], ["| Analyse | Ist | 4 |", "|  | Soll | 6 |"], "Word hides text in a continued cell")
        self.assertEqual([(x["text"], x["stunden"]) for x in report["phasen"]], [("Analyse", 10), ("Umsetzung", 30)])
        self.assertEqual(report["exit_code"], 0)

    def test_absurd_span_does_not_blow_up(self):
        for span in ("999999999", "0", "-3", "x", ""):
            text, _ = docx_md.convert(docx(table([("a", f'<w:gridSpan w:val="{span}"/>'), "b"])))
            self.assertLess(len(text), 500, span)
            self.assertIn("| a |", text)

    def test_sub_lists_start_again(self):
        one, sub = ("1", "0"), ("1", "1")
        text, _ = docx_md.convert(docx(p("A", num=one) + p("a1", num=sub) + p("a2", num=sub) + p("B", num=one) + p("b1", num=sub)))
        self.assertEqual(text.splitlines()[1:], ["1. A", "  1. a1", "  2. a2", "2. B", "  1. b1"])

    def test_sub_lists_follow_the_restart_setting(self):
        def numbering(restart: str) -> dict[str, str]:
            level = lambda i, extra="": f'<w:lvl w:ilvl="{i}"><w:numFmt w:val="decimal"/>{extra}</w:lvl>'  # noqa: E731
            return {"word/numbering.xml": f'<w:numbering {NS}><w:abstractNum w:abstractNumId="0">{level(0)}{level(1)}'
                    + level(2, f'<w:lvlRestart w:val="{restart}"/>' if restart else "")
                    + '</w:abstractNum><w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>'}
        body = "".join(p(t, num=("1", str(level))) for t, level in (("A", 0), ("a", 1), ("x", 2), ("b", 1), ("y", 2), ("B", 0), ("z", 2)))
        # Third level: 0 never restarts, 1 only after a first-level entry, 2 or no setting after any higher entry.
        for restart, want in (("0", "1 2 3"), ("1", "1 2 1"), ("2", "1 1 1"), ("", "1 1 1"), ("x", "1 1 1")):
            text, _ = docx_md.convert(docx(body, numbering(restart)))
            got = " ".join(line.strip().split(".")[0] for line in text.splitlines() if line.startswith("    "))
            self.assertEqual(got, want, f"lvlRestart {restart!r}")
    def test_list_levels_are_indented_by_two_spaces(self):
        body = "".join(p(f"e{n}", num=(nid, str(n))) for nid in ("1", "2") for n in (0, 1, 2))
        lines = docx_md.convert(docx(body))[0].splitlines()
        for expected in ("1. e0", "  1. e1", "    1. e2", "- e0", "  - e1", "    - e2"):
            self.assertIn(expected, lines)

    def test_left_out_parts_are_named(self):
        body = (p("Text") + '<w:p><w:r><w:drawing/></w:r></w:p>'
                + '<w:p><w:del><w:r><w:delText>weg</w:delText></w:r></w:del><w:r><w:t>bleibt</w:t></w:r></w:p>')
        foot = (f'<w:footnotes {NS}><w:footnote w:type="separator" w:id="-1"/><w:footnote w:type="continuationSeparator" w:id="0"/>'
                f'<w:footnote w:id="1"><w:p><w:r><w:t>Quelle</w:t></w:r></w:p></w:footnote></w:footnotes>')
        header = f'<w:hdr {NS}><w:p><w:r><w:t>Kopf</w:t></w:r></w:p></w:hdr>'
        text, notes = docx_md.convert(docx(body, {"word/footnotes.xml": foot, "word/header1.xml": header,
                                                   "word/comments.xml": f'<w:comments {NS}><w:comment w:id="0"/></w:comments>'}))
        self.assertIn("bleibt", text)
        self.assertNotIn("weg", text)
        joined = " ".join(notes)
        for part in ("1 Bild", "Kopf- und Fußzeilen", "1 Fuß- oder Endnote", "1 Kommentar", "Gelöschter Text"):
            self.assertIn(part, joined)

    def test_own_heading_styles(self):
        def style(sid, name, based="", outline=""):
            return (f'<w:style w:styleId="{sid}"><w:name w:val="{name}"/>' + (f'<w:basedOn w:val="{based}"/>' if based else "")
                    + (f'<w:pPr><w:outlineLvl w:val="{outline}"/></w:pPr>' if outline else "") + "</w:style>")
        styles = f'<w:styles {NS}>' + "".join((
            style("H1", "heading 1"), style("Own", "Kapitel", "H1"), style("Own2", "Kapitel rot", "Own"), style("Out", "Abschnitt", outline="1"),
            style("Toc", "TOC Heading", "H1", "9"), style("A", "Kreis A", "B"), style("B", "Kreis B", "A"), style("Self", "Selbst", "Self"),
            style("Lost", "Verwaist", "gibt-es-nicht"), style("Bad", "Kaputt", outline="x"), style("Deep", "Tief", outline="8"),
            style("T", "Title"), style("Sub", "Subtitle", "T"))) + "</w:styles>"
        names = ("Own", "Own2", "Out", "Toc", "A", "B", "Self", "Lost", "Bad", "Deep", "T", "Sub")
        direct = '<w:p><w:pPr><w:outlineLvl w:val="2"/></w:pPr><w:r><w:t>Direkt</w:t></w:r></w:p>'
        text, _ = docx_md.convert(docx("".join(p(n, n) for n in names) + direct, {"word/styles.xml": styles}))
        self.assertEqual([line for line in text.splitlines()[1:] if line],
                         ["# Own", "# Own2", "## Out", "Toc", "A", "B", "Self", "Lost", "Bad", "###### Deep", "# T", "Sub", "### Direkt"])

    def test_lost_formulas_and_text_boxes_are_counted(self):
        ns = ('xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:v="urn:schemas-microsoft-com:vml" '
              'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" xmlns:o="urn:schemas-microsoft-com:office:office"')
        formula = f'<m:oMathPara {ns}><m:oMath><m:r><m:t>a=b</m:t></m:r></m:oMath></m:oMathPara>'
        old = f'<w:r><w:object {ns}><o:OLEObject ProgID="Equation.3"/></w:object></w:r>'
        box = f'<w:txbxContent>{p("im Kasten")}</w:txbxContent>'
        # Word stores a text box twice: the drawing and a fallback for old versions.
        both = (f'<w:r><mc:AlternateContent {ns}><mc:Choice Requires="wps"><w:drawing>{box}</w:drawing></mc:Choice>'
                f'<mc:Fallback><w:pict>{box}</w:pict></mc:Fallback></mc:AlternateContent></w:r>')
        cell = f"<w:tbl><w:tr><w:tc><w:p>{both}<w:r><w:t>Zelle</w:t></w:r></w:p></w:tc></w:tr></w:tbl>"
        text, notes = docx_md.convert(docx(p("Text") + f"<w:p>{formula}</w:p><w:p>{old}</w:p><w:p>{both}</w:p>" + cell))
        self.assertIn("| Zelle |", text)
        self.assertNotIn("Kasten", text)
        joined = " ".join(notes)
        self.assertIn("2 Formel(n) nicht übernommen", joined)
        self.assertIn("2 Textfeld(er) nicht übernommen", joined)
        self.assertNotIn("Bild", joined)
        _, notes = docx_md.convert(docx("<w:tbl><w:tr><w:tc><w:p><w:r><w:drawing/><w:t>x</w:t></w:r></w:p></w:tc></w:tr></w:tbl>"))
        self.assertIn("1 Bild(er)", notes[0], "a picture in a table counts once")

    def test_empty_word_parts_give_no_notes(self):
        foot = f'<w:footnotes {NS}><w:footnote w:type="separator" w:id="-1"/></w:footnotes>'
        _, notes = docx_md.convert(docx(p("Text"), {"word/footnotes.xml": foot, "word/footer1.xml": f'<w:ftr {NS}><w:p/></w:ftr>'}))
        self.assertEqual(notes, [])

    def test_unreadable_input(self):
        for data in (b"kein zip", docx(""), b"PK\x05\x06" + b"\0" * 18):
            with self.assertRaises(docx_md.DocxError):
                docx_md.convert(data)
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr("word/document.xml", "<kaputt")
        with self.assertRaises(docx_md.DocxError):
            docx_md.convert(buf.getvalue())

    def test_unpacked_size_is_limited(self):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("word/document.xml", " " * (docx_md.MAX_UNPACKED + 1))
        with self.assertRaises(docx_md.DocxError):
            docx_md.convert(buf.getvalue())


def check_doc(path: Path) -> dict:
    out = subprocess.run([sys.executable, str(SCRIPTS / "check_doc.py"), str(path), "--json"], capture_output=True, text=True).stdout
    return json.loads(out)


@unittest.skipUnless(shutil.which("pandoc"), "pandoc fehlt")
class Probelauf(unittest.TestCase):
    """The fictive documentation as Word file: the web path finds what the Markdown source has."""

    def test_same_findings_as_the_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            word = Path(tmp) / "doku.docx"
            subprocess.run(["pandoc", str(PROBE / "projektdokumentation.md"), "-o", str(word)], check=True, capture_output=True,
                           cwd=PROBE)
            text, _ = docx_md.convert(word.read_bytes())
            converted = Path(tmp) / "doku.docx.md"
            converted.write_text(text, encoding="utf-8")
            source, web, local = check_doc(PROBE / "projektdokumentation.md"), check_doc(converted), check_doc(word)
        count = lambda r: collections.Counter(b["regel"] for b in r["befunde"])  # noqa: E731
        self.assertEqual(web["quelle"]["format"], "DOCX")
        self.assertTrue(web["quelle"]["konvertiert"])
        self.assertEqual(count(web)["platzhalter.offen"], count(source)["platzhalter.offen"])
        self.assertEqual(count(local)["platzhalter.offen"], count(source)["platzhalter.offen"], "pandoc-Weg verliert Platzhalter")
        # Known difference: Word adds one table, so the caption count can differ by that one.
        self.assertLessEqual(sum((count(source) - count(web)).values()), 0)
        self.assertLessEqual(set(count(web)) - set(count(source)), {"tabelle.ohne_beschriftung"})


class RedTeam202612(unittest.TestCase):
    """Guards added after the red-team review of December 2026."""

    def _docx(self, xml: str, extra: dict[str, bytes] | None = None) -> bytes:
        b = io.BytesIO()
        with zipfile.ZipFile(b, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("word/document.xml", xml)
            for name, data in (extra or {}).items():
                z.writestr(name, data)
        return b.getvalue()

    def test_deep_nesting_is_an_error_message_not_a_crash(self):
        import base64
        from fisi_gui import webrun
        ns = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
        xml = f"<w:document {ns}><w:body>" + "<w:p>" * 60000 + "</w:p>" * 60000 + "</w:body></w:document>"
        out = json.loads(webrun.convert_json(json.dumps({"convert": "docx", "data": base64.b64encode(self._docx(xml)).decode()})))
        self.assertIn("error", out)

    def test_many_large_xml_parts_are_refused_together(self):
        ns = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
        blob = b" " * (docx_md.MAX_UNPACKED - 10)
        extra = {f"word/header{i}.xml": blob for i in range(3)}
        with self.assertRaises(docx_md.DocxError):
            docx_md.convert(self._docx(f"<w:document {ns}><w:body/></w:document>", extra))

    def test_script_output_is_capped(self):
        from fisi_gui import webrun
        c = webrun._Capped()
        c.write("x" * (webrun.OUTPUT_MAX + 100))
        c.write("more")
        self.assertLess(len(c.getvalue()), webrun.OUTPUT_MAX + 40)
        self.assertIn("gekürzt", c.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=1)
