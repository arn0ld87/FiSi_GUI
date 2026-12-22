"""DOCX to Markdown with the standard library only, so it runs in Pyodide.

A .docx file is a ZIP archive with WordprocessingML. This reads the main text:
headings, paragraphs, lists and tables. Pictures, formulas, text boxes, footnotes,
comments, headers and footers are left out and counted, so the page can say what was not checked.
Text stays as written: nothing is escaped, so placeholders like [[OFFEN: …]]
are found by the check scripts.
"""
from __future__ import annotations

import io
import re
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
MAX_UNPACKED = 50 * 1024 * 1024   # a small file must not unpack into gigabytes
MAX_XML_TOTAL = 120 * 1024 * 1024  # all XML parts that are read, together
MAX_SPAN = 63  # Word allows at most 63 columns
MARKER = "<!-- fisi:umgewandelt DOCX -->"


class DocxError(Exception):
    """The file is no readable DOCX document."""


def _read(z: zipfile.ZipFile, name: str) -> bytes | None:
    try:
        info = z.getinfo(name)
    except KeyError:
        return None
    if info.file_size > MAX_UNPACKED:
        raise DocxError(f"{name} ist entpackt größer als {MAX_UNPACKED // 1024 // 1024} MB.")
    return z.read(info)


def _heading_styles(styles: bytes | None) -> dict[str, int]:
    """styleId -> heading level: built-in name, else own outline level, else the style it is based on."""
    if not styles:
        return {}
    own: dict[str, int | None] = {}  # 0 = body text, -1 = title, None = not said here
    based: dict[str, str] = {}
    for style in ET.fromstring(styles).iter(f"{W}style"):
        sid = style.get(f"{W}styleId") or ""
        name = style.find(f"{W}name")
        label = (name.get(f"{W}val") if name is not None else "").lower()
        m = re.fullmatch(r"heading ([1-9])", label)
        own[sid] = int(m[1]) if m else -1 if label == "title" else _outline_level(style.find(f"{W}pPr"))
        parent = style.find(f"{W}basedOn")
        if parent is not None:
            based[sid] = parent.get(f"{W}val") or ""
    titles = {sid for sid in own if own[sid] == -1}
    own.update(dict.fromkeys(titles, 0))  # a style based on „Title“, such as „Subtitle“, is no heading
    out: dict[str, int] = dict.fromkeys(titles, 1)
    for sid in own:
        current, seen = sid, set()
        while current in own and own[current] is None and current not in seen:  # styles may refer to each other in a circle
            seen.add(current)
            current = based.get(current, "")
        level = own.get(current)
        for name in seen:
            own[name] = level or 0  # keeps long chains linear
        if level:
            out[sid] = level
    return out


def _outline_level(ppr) -> int | None:
    """Heading level of w:outlineLvl: 0 to 8 are levels 1 to 9, 9 is body text (0); None without a usable value."""
    el = ppr.find(f"{W}outlineLvl") if ppr is not None else None
    value = el.get(f"{W}val") if el is not None else None
    return (int(value) + 1) % 10 if value and re.fullmatch(r"[0-9]", value) else None


def _ordered_lists(numbering: bytes | None) -> set[tuple[str, str]]:
    """(numId, ilvl) of numbered lists; everything else becomes a bullet list."""
    if not numbering:
        return set()
    root = ET.fromstring(numbering)
    ordered_abstract = set()
    for abstract in root.iter(f"{W}abstractNum"):
        for lvl in abstract.iter(f"{W}lvl"):
            fmt = lvl.find(f"{W}numFmt")
            if fmt is not None and fmt.get(f"{W}val") not in (None, "bullet", "none"):
                ordered_abstract.add((abstract.get(f"{W}abstractNumId"), lvl.get(f"{W}ilvl")))
    out = set()
    for num in root.iter(f"{W}num"):
        ref = num.find(f"{W}abstractNumId")
        if ref is None:
            continue
        for abstract_id, ilvl in ordered_abstract:
            if abstract_id == ref.get(f"{W}val"):
                out.add((num.get(f"{W}numId"), ilvl))
    return out


def _restarts(numbering: bytes | None) -> dict[tuple[str, str], int]:
    """(numId, ilvl) -> w:lvlRestart: an entry on a level below this value restarts the numbering, 0 never does."""
    if not numbering:
        return {}
    root = ET.fromstring(numbering)
    by_abstract: dict[str | None, dict[str, int]] = {}
    for abstract in root.iter(f"{W}abstractNum"):
        for lvl in abstract.iter(f"{W}lvl"):
            el = lvl.find(f"{W}lvlRestart")
            value = (el.get(f"{W}val") or "") if el is not None else ""
            if re.fullmatch(r"[0-9]", value):
                by_abstract.setdefault(abstract.get(f"{W}abstractNumId"), {})[lvl.get(f"{W}ilvl") or "0"] = int(value)
    out = {}
    for num in root.iter(f"{W}num"):
        ref = num.find(f"{W}abstractNumId")
        for ilvl, value in by_abstract.get(ref.get(f"{W}val") if ref is not None else None, {}).items():
            out[(num.get(f"{W}numId") or "", ilvl)] = value
    return out


def _count(z: zipfile.ZipFile, part: str, tag: str) -> int:
    """Real notes or comments; Word always writes two separator notes."""
    data = _read(z, part)
    if not data:
        return 0
    try:
        root = ET.fromstring(data)
    except ET.ParseError:
        return 0
    return sum(1 for el in root.iter(f"{W}{tag}") if el.get(f"{W}type") in (None, "normal"))


def _has_text(z: zipfile.ZipFile, part: str) -> bool:
    data = _read(z, part)
    try:
        return bool(data) and any((t.text or "").strip() for t in ET.fromstring(data).iter(f"{W}t"))
    except ET.ParseError:
        return False


class _Converter:
    def __init__(self, headings: dict[str, int], ordered: set[tuple[str, str]],
                 restarts: dict[tuple[str, str], int] | None = None):
        self.headings, self.ordered, self.restarts = headings, ordered, restarts or {}
        self.lines: list[str] = []
        self.counter: dict[tuple[str, str], int] = {}
        self.skipped = {"bilder": 0, "formeln": 0, "textfelder": 0, "geloescht": 0}

    def text_of(self, node) -> str:
        """Visible text of a paragraph or cell; deleted revisions and field codes are left out."""
        parts: list[str] = []

        def walk(el):
            tag = el.tag
            if tag == f"{W}del":
                self.skipped["geloescht"] += 1
                return
            if tag in (f"{W}instrText", f"{W}delText"):
                return
            if tag == f"{W}t":
                parts.append(el.text or "")
            elif tag in (f"{W}tab", f"{W}ptab"):
                parts.append(" ")
            elif tag in (f"{W}br", f"{W}cr"):
                parts.append(" ")
            elif tag == f"{W}noBreakHyphen":
                parts.append("-")
            elif tag.endswith("}drawing") or tag.endswith("}pict"):
                boxes = sum(1 for _ in el.iter(f"{W}txbxContent"))
                self.skipped["textfelder"] += boxes
                if not boxes or any(e.tag.endswith(("}blip", "}imagedata")) for e in el.iter()):
                    self.skipped["bilder"] += 1
                return
            elif tag == f"{M}oMath":
                self.skipped["formeln"] += 1
                return
            elif tag == f"{W}object" and any((e.get("ProgID") or "").startswith("Equation") for e in el.iter()):
                self.skipped["formeln"] += 1  # formula editor of old Word versions
                return
            elif tag == f"{MC}AlternateContent":
                # The same content twice, for new and for old Word versions: read it once.
                el = next(iter(el), el)
            for child in el:
                walk(child)

        walk(node)
        return re.sub(r"[ \t]+", " ", "".join(parts)).strip()

    def paragraph(self, p) -> None:
        text = self.text_of(p)
        ppr = p.find(f"{W}pPr")
        style = num = None
        if ppr is not None:
            s = ppr.find(f"{W}pStyle")
            style = s.get(f"{W}val") if s is not None else None
            num = ppr.find(f"{W}numPr")
        if not text:
            self.blank()
            return
        level = _outline_level(ppr)
        if level is None:
            level = self.headings.get(style or "")
        if level:
            self.blank()
            self.lines.append(f"{'#' * min(level, 6)} {text}")
            self.blank()
            return
        if num is not None:
            ilvl_el, nid_el = num.find(f"{W}ilvl"), num.find(f"{W}numId")
            ilvl = ilvl_el.get(f"{W}val") if ilvl_el is not None else "0"
            nid = nid_el.get(f"{W}val") if nid_el is not None else "0"
            if nid != "0":
                # An entry starts the numbering of its sub-lists anew, unless the list says otherwise.
                own = int(ilvl or 0)
                for deeper in range(own + 1, 9):  # Word has nine levels
                    if own < self.restarts.get((nid, str(deeper)), deeper):
                        self.counter.pop((nid, str(deeper)), None)
                indent = "  " * int(ilvl or 0)
                if (nid, ilvl) in self.ordered:
                    n = self.counter.get((nid, ilvl), 0) + 1
                    self.counter[(nid, ilvl)] = n
                    self.lines.append(f"{indent}{n}. {text}")
                else:
                    self.lines.append(f"{indent}- {text}")
                return
        self.blank()
        self.lines.append(text)
        self.blank()

    def cell_text(self, tc) -> str:
        texts: list[str] = []

        def walk(el):
            for child in el:
                if child.tag == f"{W}p":
                    texts.append(self.text_of(child))
                else:
                    walk(child)

        walk(tc)
        return " ".join(t for t in texts if t).replace("|", "\\|")

    def table(self, tbl) -> None:
        rows = []
        for tr in tbl.findall(f"{W}tr"):
            cells = []
            for tc in tr.findall(f"{W}tc"):
                merged = tc.find(f"{W}tcPr/{W}vMerge")
                if merged is not None and merged.get(f"{W}val") != "restart":
                    cells.append("")  # continues the cell above; Word does not show its text
                else:
                    cells.append(self.cell_text(tc))
                span = tc.find(f"{W}tcPr/{W}gridSpan")
                columns = (span.get(f"{W}val") or "") if span is not None else ""
                if re.fullmatch(r"[0-9]{1,9}", columns):
                    cells += [""] * (min(int(columns), MAX_SPAN) - 1)
            if cells:
                rows.append(cells)
        if not rows:
            return
        width = max(len(r) for r in rows)
        rows = [r + [""] * (width - len(r)) for r in rows]
        self.blank()
        self.lines.append("| " + " | ".join(rows[0]) + " |")
        self.lines.append("|" + "---|" * width)
        for r in rows[1:]:
            self.lines.append("| " + " | ".join(r) + " |")
        self.blank()

    def blank(self) -> None:
        if self.lines and self.lines[-1] != "":
            self.lines.append("")

    def body(self, body) -> None:
        for el in body:
            if el.tag == f"{W}p":
                self.paragraph(el)
            elif el.tag == f"{W}tbl":
                self.table(el)
            elif el.tag == f"{W}sdt":
                content = el.find(f"{W}sdtContent")
                if content is not None:
                    self.body(content)


def convert(data: bytes) -> tuple[str, list[str]]:
    """Markdown of the main text, starting with MARKER, and notes on what was left out."""
    try:
        z = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile as exc:
        raise DocxError("Die Datei ist kein DOCX-Dokument (kein gültiges ZIP-Archiv). Alte .doc-Dateien in Word als .docx speichern.") from exc
    with z:
        xml = sum(i.file_size for i in z.infolist() if i.filename.startswith("word/") and i.filename.endswith(".xml"))
        if xml > MAX_XML_TOTAL:
            raise DocxError(f"Der Text des DOCX-Dokuments ist entpackt größer als {MAX_XML_TOTAL // 1024 // 1024} MB.")
        document = _read(z, "word/document.xml")
        if document is None:
            raise DocxError("Die Datei ist kein DOCX-Dokument (word/document.xml fehlt).")
        try:
            root = ET.fromstring(document)
            numbering = _read(z, "word/numbering.xml")
            conv = _Converter(_heading_styles(_read(z, "word/styles.xml")), _ordered_lists(numbering), _restarts(numbering))
        except ET.ParseError as exc:
            raise DocxError(f"Das DOCX-Dokument ist beschädigt: {exc}") from exc
        body = root.find(f"{W}body")
        if body is None:
            raise DocxError("Das DOCX-Dokument hat keinen Textteil.")
        conv.body(body)
        names = set(z.namelist())
        counts = {kind: _count(z, part, tag) for kind, part, tag in (
            ("fussnoten", "word/footnotes.xml", "footnote"), ("endnoten", "word/endnotes.xml", "endnote"),
            ("kommentare", "word/comments.xml", "comment"))}
        rand = any(_has_text(z, n) for n in names if re.fullmatch(r"word/(header|footer)\d*\.xml", n))
    text = "\n".join(conv.lines).strip()
    if not text:
        raise DocxError("Das DOCX-Dokument enthält keinen Text.")
    notes = []
    if conv.skipped["bilder"]:
        notes.append(f"{conv.skipped['bilder']} Bild(er) nicht übernommen; Bildbeschriftungen sind als Text da, wenn sie im Fließtext stehen.")
    if conv.skipped["formeln"]:
        notes.append(f"{conv.skipped['formeln']} Formel(n) nicht übernommen.")
    if conv.skipped["textfelder"]:
        notes.append(f"{conv.skipped['textfelder']} Textfeld(er) nicht übernommen; ihr Text wurde nicht geprüft.")
    if rand:
        notes.append("Kopf- und Fußzeilen nicht übernommen.")
    if counts["fussnoten"] or counts["endnoten"]:
        notes.append(f"{counts['fussnoten'] + counts['endnoten']} Fuß- oder Endnote(n) nicht übernommen.")
    if counts["kommentare"]:
        notes.append(f"{counts['kommentare']} Kommentar(e) nicht übernommen.")
    if conv.skipped["geloescht"]:
        notes.append("Gelöschter Text aus der Änderungsverfolgung nicht übernommen.")
    return f"{MARKER}\n{text}\n", notes
