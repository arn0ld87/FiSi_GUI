"""Markdown-Dokument für die Prüfskripte (nur Standardbibliothek).

Eine Stelle für alles, was die Skripte über den Text wissen müssen: Datei laden (auch DOCX,
ODT, PDF), Zeilen mit Kennzeichnung von Codeblöcken und Front Matter, Tabellen, Platzhalter,
deutsche Zahlen und Summenzeilen.

  dok = lade(pfad)            # oder aus_text("...") in Tests
  dok.zeilen                  # Zeile(nr, text, code, kopf)
  dok.tabellen                # Tabelle(kopf, zeilen, trennzeile), außerhalb von Codeblöcken
  dok.platzhalter             # Platzhalter(zeile, typ, text)
  zahl("1.200,50 €")          # 1200.5; None, wenn keine Zahl
  summenart("**Summe**")      # "gesamt", "teil" oder None

Formate:
  .md .markdown .txt         UTF-8-Text, direkt gelesen
  .docx .odt .rtf .html .htm Konvertierung mit Pandoc (nach GitHub-Markdown)
  .pdf                       Textextraktion mit pdftotext (poppler), nur mit Textebene

Fehler werden als LoadError gemeldet (Aufrufer beendet mit Exit-Code 2). Nichts wird
stillschweigend übersprungen. Bei konvertierten Formaten kommt eine Warnung mit zurück:
extrahierter Text kann Tabellen, Spalten, Layout, Seitenzahlen und Bildbeschriftungen
verlieren oder verändern. Die Seitenzahl eines PDFs bleibt am PDF selbst zu prüfen.
"""
from __future__ import annotations

import bisect
import math
import json
import os
import re
import shutil
import subprocess
from dataclasses import dataclass, field, replace
from functools import cached_property
from pathlib import Path

TEXT_SUFFIXES = {".md", ".markdown", ".txt", ""}
PANDOC_SUFFIXES = {".docx", ".odt", ".rtf", ".html", ".htm"}
PDF_SUFFIXES = {".pdf"}

CONVERT_WARNING = (
    "Text wurde aus {fmt} extrahiert. Tabellen, Spalten, Layout, Seitenzahlen und "
    "Bildbeschriftungen können verloren gehen oder verändert sein; Summen- und "
    "Layoutbefunde am Original gegenprüfen."
)


PDF_TEXT_SCOPE = "Nur die vorhandene Textebene wird geprüft; Text in Bildern oder Scans wird ohne OCR nicht erfasst."
PDF_WARNING = ("Tabellen aus PDFs erscheinen als Fließtext; Stundenangaben ohne Einheit (h, Std., Stunden) werden nicht erkannt. "
               + PDF_TEXT_SCOPE)


def pdf_seiten(text: str) -> list[str]:
    """Poppler separates pages with a form feed, including the final page."""
    pages = text.split("\f")
    if len(pages) > 1 and not pages[-1].strip():
        pages.pop()
    return pages


def pdf_textwarnungen(seiten: list[str]) -> list[str]:
    """Warn about visibly absent body text; the presence of text is not proof of full OCR."""
    leer = [str(n) for n, seite in enumerate(seiten, 1)
            if not re.sub(r"(?i)\bSeite\s+\d+\s+von\s+\d+\b", "", seite).strip()]
    if not leer:
        return []
    beispiele = ", ".join(leer[:20]) + (" …" if len(leer) > 20 else "")
    return [f"Seite {beispiele}: Kein lesbarer Text außer ggf. Seitenzählung; "
            f"{len(leer)} Seite(n) ohne prüfbaren Text. Am Original prüfen."]

# Text, den ein anderes Programm (z. B. die Web-Version im Browser) schon aus DOCX oder PDF umgewandelt
# hat, beginnt mit dieser Zeile. Er wird dann wie nach pandoc bzw. pdftotext behandelt. Die Zeile
# bleibt als Leerzeile stehen, damit Zeilennummern zur gespeicherten Datei passen.
UMGEWANDELT_RE = re.compile(r"\A<!-- fisi:umgewandelt (DOCX|PDF) -->[ \t]*(?=\r?\n|\Z)")
KONVERTIERUNG_RE = re.compile(r"\A(\r?\n)<!-- fisi:konvertierung ([^\r\n]{0,50000}) -->[ \t]*(?=\r?\n|\Z)")


class LoadError(Exception):
    """Eingabe nicht lesbar oder Konverter fehlt (Exit-Code 2)."""


MAX_BYTES = 20 * 1024 * 1024   # größere Eingaben werden nicht gelesen (Exit 2), statt den Speicher zu füllen
TIMEOUT_S = 120                # Obergrenze je externem Aufruf (pandoc, poppler)


def pruefe_groesse(path: Path) -> None:
    """LoadError, wenn die Datei größer als MAX_BYTES ist; gelesen wird erst danach."""
    try:
        groesse = path.stat().st_size
    except OSError as e:
        raise LoadError(f"{path.name} nicht lesbar: {e.strerror or e}") from e
    if groesse > MAX_BYTES:
        raise LoadError(f"{path.name} ist {groesse / 1024 / 1024:.1f} MB groß; es werden höchstens "
                        f"{MAX_BYTES // 1024 // 1024} MB gelesen. Datei verkleinern oder aufteilen.")


def lauf_extern(cmd: list[str], was: str) -> subprocess.CompletedProcess:
    """Externes Programm mit Zeitgrenze, nicht im Arbeitsordner gestartet: Dort könnten Einstellungen fremder Hand
    liegen, die es lädt. Pfade in cmd sind deshalb vollständig; UTF-8 mit Ersatzzeichen. LoadError bei Zeitüberschreitung
    oder wenn es sich nicht starten lässt (Exit-Code 2)."""
    programm = finde_programm(cmd[0])
    if not programm:
        raise LoadError(f"{was} nicht gefunden; nichts geprüft.")
    try:
        return subprocess.run([programm, *cmd[1:]], cwd=os.environ.get("SystemRoot") or "/", capture_output=True, text=True, encoding="utf-8", errors="replace",
                              timeout=TIMEOUT_S)
    except subprocess.TimeoutExpired as e:
        raise LoadError(f"{was} brauchte länger als {TIMEOUT_S} s und wurde abgebrochen; nichts geprüft.") from e
    except OSError as e:
        raise LoadError(f"{was} ließ sich nicht starten: {e.strerror or e}") from e


def ersetze_kommentare(text: str, ersatz) -> str:
    """Ersetzt jeden geschlossenen HTML-Kommentar durch ersatz(kommentar). Ein nicht geschlossener
    bleibt stehen. Mit str.find in einem Durchlauf: Ein Regex mit „.*?“ suchte für jedes „<!--“
    bis zum Dateiende (quadratisch)."""
    teile, pos = [], 0
    while (a := text.find("<!--", pos)) >= 0:
        e = text.find("-->", a + 4)
        if e < 0:
            break                      # kein Ende mehr: auch spätere „<!--“ bleiben offen
        teile += [text[pos:a], ersatz(text[a:e + 3])]
        pos = e + 3
    teile.append(text[pos:])
    return "".join(teile)


# Länge begrenzt: Ohne Grenze sucht jedes unvollständige „[[OFFEN: “ bis zum Dateiende (quadratisch).
# Der Trenner nach dem Typ („\s*:?\s*“) steht nicht im Muster: Neben dem Textteil wäre er mehrdeutig
# und backtrackt bei „[[OFFEN“ plus vielen Leerzeichen kubisch; er wird in Python abgetrennt.
PLACEHOLDER_RE = re.compile(
    r"\[\[(OFFEN|NACHWEIS|QUELLE|PRÜFEN|PRUEFEN|TODO(?=[\s:\]]))([^\]]{0,1000})\]\]"
    r"|(?<!\[)\[TODO(?=[\s:\]])([^\]\n]{0,1000})\](?!\()"
)
TRENNER_RE = re.compile(r"\s*:?\s*")
# Runs of X are common redactions, not open questions.
EINFACH_RE = re.compile(r"(?<![\w\[])TODO\s*:([^\n]{0,200})|\?{3,}")
# A code span closes with a backtick run of the same length as the one that opened it (``a `b` c``).
INLINE_CODE_RE = re.compile(r"(?<!`)(`+)(?!`)[^\n]*?(?<!`)\1(?!`)")
ZELLE_RE = re.compile(r"(?<!\\)\|")
# Nur Leerraum, „:“, „-“ und „|“, mindestens ein Zeichen (ohne verschachtelte Wiederholungen: linear).
TRENNZEILE_RE = re.compile(r"[\s:\-|]+")
EINHEIT = r"(?:€|eur|%|h|std\.?|stunden?|min\.?|minuten|tage?|pt|stk\.?|stück|gb|tb|mb)"
ZAHL_RE = re.compile(r"(?i)(?:ca\.?|etwa|rund|~|≈)?\s*(-?[\d.,\s]*\d)\s*" + EINHEIT + r"?")
# Beschriftung einer Summenzeile. „Gesamttest“ ist keine: nur bekannte Zusammensetzungen.
SUMME_RE = re.compile(r"(?i)^\W*(?:(?P<teil>zwischensumme|teilsumme)"
                      r"|(?P<gesamt>summe|gesamt(?:summe|kosten|aufwand|betrag|stunden|preis|zeit|dauer)?"
                      r"|total|insgesamt|[Σ∑]))(?=\W|$)")


def zahl(text: str) -> float | None:
    """Zahl in deutscher Schreibweise, auch mit Einheit oder „ca.“ („2 Std.“, „1.200,50 €“).

    Komma ist Dezimaltrenner; ein Punkt vor genau drei Ziffern ist Tausendertrenner („1.200“
    ist 1200, „1.5“ und „0.325“ sind Dezimalzahlen). None, wenn der Text keine einzelne Zahl ist.
    """
    m = ZAHL_RE.fullmatch(text.strip().replace("*", "").strip())
    if not m:
        return None
    s = m.group(1).strip()
    # Commas are decimal separators, so any dots before them must be complete thousands groups.
    # Space grouping is also accepted, but not a mixture of separators or arbitrary gaps.
    if re.fullmatch(r"-?\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?:,\d+)?", s):
        s = re.sub(r"[ \u00a0\u202f]", "", s)
    if "," in s:
        if not re.fullmatch(r"-?(?:\d+|[1-9]\d{0,2}(?:\.\d{3})+),\d+", s):
            return None
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?[1-9]\d{0,2}(\.\d{3})+", s):
        s = s.replace(".", "")
    elif not re.fullmatch(r"-?\d+(?:\.\d+)?", s):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def zahl_option(text: str | None, name: str, ganz: bool = False) -> float | int | None:
    """Wert einer Kommandozeilenoption in deutscher Schreibweise, größer als 0; None bleibt None.

    Bewusst nach parse_args(): So folgt auch eine falsche Zahl dem Exit-Code-Vertrag samt --json.
    """
    if text is None:
        return None
    x = zahl(text)
    if x is None or not math.isfinite(x):
        raise LoadError(f"{name}: „{text}“ ist keine lesbare Zahl.")
    if x <= 0:
        raise LoadError(f"{name}: „{text}“ muss größer als 0 sein.")
    if ganz and not x.is_integer():
        raise LoadError(f"{name}: „{text}“ ist keine ganze Zahl.")
    return int(x) if ganz else x


def summenart(zelle: str) -> str | None:
    """„gesamt“ für eine End-, „teil“ für eine Zwischensumme, None für jede andere Zelle."""
    m = SUMME_RE.match(re.sub(r"[*_`]", "", zelle))
    return m.lastgroup if m else None


def zellen(zeile: str) -> list[str]:
    """Zellen einer Tabellenzeile. „\\|“ gehört zum Text und trennt nicht."""
    innen = re.sub(r"(?<!\\)\|$", "", zeile.strip().removeprefix("|"))
    return [c.replace("\\|", "|").strip() for c in ZELLE_RE.split(innen)]


@dataclass(frozen=True)
class Zeile:
    nr: int
    text: str
    code: bool  # im Codeblock oder Zaunzeile
    kopf: bool  # im YAML-Front-Matter


@dataclass(frozen=True)
class Tabelle:
    kopf: tuple[int, list[str]]
    zeilen: list[tuple[int, list[str]]]  # (Zeilennummer, Zellen), ohne Trennzeilen
    trennzeile: bool  # zweite Zeile ist eine Trennzeile („|---|---|“)


@dataclass(frozen=True)
class Platzhalter:
    zeile: int
    typ: str
    text: str


@dataclass
class Dokument:
    text: str
    fmt: str = "md"
    konvertiert: bool = False
    warnungen: list[str] = field(default_factory=list)

    @property
    def quelle(self) -> dict:
        return {"format": self.fmt, "konvertiert": self.konvertiert, "warnungen": self.warnungen}

    @cached_property
    def zeilen(self) -> list[Zeile]:
        roh = self.text.splitlines()
        kopf_bis = 0
        if roh and roh[0].strip() == "---":
            kopf_bis = next((i + 1 for i in range(1, len(roh)) if roh[i].strip() in {"---", "..."}), 0)
        out, in_code = [], False
        for nr, text in enumerate(roh, 1):
            zaun = text.strip().startswith(("```", "~~~"))
            if zaun:
                in_code = not in_code
            out.append(Zeile(nr, text, zaun or in_code, nr <= kopf_bis))
        return out

    @cached_property
    def tabellen(self) -> list[Tabelle]:
        out, block = [], []
        for z in [*self.zeilen, Zeile(0, "", False, False)]:
            if not z.code and z.text.strip().startswith("|"):
                block.append(z)
                continue
            daten = [(b.nr, zellen(b.text)) for b in block if not TRENNZEILE_RE.fullmatch(b.text)]
            if daten:
                trenn = len(block) > 1 and bool(TRENNZEILE_RE.fullmatch(block[1].text))
                out.append(Tabelle(daten[0], daten[1:], trenn))
            block = []
        return out

    @cached_property
    def _zeilenanfaenge(self) -> list[int]:
        # Match zeilen even when a PDF text contains page breaks (form feed).
        starts = [0]
        for line in self.text.splitlines(keepends=True):
            starts.append(starts[-1] + len(line))
        return starts

    def zeile_von(self, pos: int) -> int:
        """Zeilennummer zu einer Textposition (bisect statt Zählen je Treffer: sonst quadratisch)."""
        return bisect.bisect_right(self._zeilenanfaenge, pos)

    @cached_property
    def platzhalter(self) -> list[Platzhalter]:
        markers = []

        def bracketed(m):
            # Explicit markers count even in code. Mask their contents before
            # scanning prose so that e.g. [[OFFEN: ???]] counts only once.
            line = self.zeile_von(m.start())
            column = m.start() - self._zeilenanfaenge[line - 1]
            kind = (m.group(1) or "TODO").replace("PRUEFEN", "PRÜFEN")
            content = m.group(2) if m.group(1) else m.group(3)
            rest = content[TRENNER_RE.match(content).end():].strip()
            markers.append((line, column, Platzhalter(line, kind, rest)))
            return re.sub(r"\S", " ", m.group())

        masked = PLACEHOLDER_RE.sub(bracketed, self.text)
        for z, text in zip(self.zeilen, masked.splitlines()):
            if z.code:
                continue
            text = INLINE_CODE_RE.sub(lambda m: " " * len(m.group()), text)
            for m in EINFACH_RE.finditer(text):
                rest = (m.group(1) or "").strip()
                markers.append((z.nr, m.start(), Platzhalter(z.nr, "TODO", rest)))
        return [marker for _, _, marker in sorted(markers)]

    def _mit_text(self, text: str) -> "Dokument":
        return replace(self, text=text)

    def ohne_kommentare(self) -> "Dokument":
        """HTML-Kommentare sind kein Dokumenttext; Zeilenumbrüche bleiben, damit Zeilennummern stimmen."""
        return self._mit_text(ersetze_kommentare(self.text, lambda k: "\n" * k.count("\n")))

    def ohne_code(self) -> "Dokument":
        """Codeblöcke geleert, Zeilennummern unverändert."""
        return self._mit_text("\n".join("" if z.code else z.text for z in self.zeilen))


def aus_text(text: str, fmt: str = "md") -> Dokument:
    return Dokument(text, fmt)


GRENZE = "FISI_PROJEKT"  # Projektordner; die Oberfläche setzt ihn für ihre Läufe


def pruefe_grenze(path: Path) -> None:
    """LoadError, wenn die Oberfläche einen Projektordner vorgibt und der Pfad (Verknüpfungen aufgelöst) nicht darin liegt.

    In einem KI-Lauf wählt das Modell die Pfade. Diese Grenze gilt unabhängig davon, was es übergibt.
    """
    projekt = os.environ.get(GRENZE)
    if projekt is None:
        return
    try:
        innen = Path(path).resolve().is_relative_to(Path(projekt).resolve())
    except (OSError, RuntimeError, ValueError):  # z. B. Verknüpfungen im Kreis
        innen = False
    if not innen:
        raise LoadError(f"{path} liegt außerhalb des Projektordners – nicht gelesen, nichts geschrieben.")


def finde_programm(name: str) -> str | None:
    """Absoluter Pfad eines Programms, None wenn es fehlt.

    Gesucht wird nur in absoluten Ordnern des PATH, die nicht im Projektordner liegen: Der Arbeitsordner enthält oft
    fremde Unterlagen, und Windows sieht bei einem bloßen Namen zuerst dort nach.
    """
    for eintrag in os.environ.get("PATH", os.defpath).split(os.pathsep):
        ordner = eintrag.strip('"')
        if not os.path.isabs(ordner):
            continue
        if os.environ.get(GRENZE) is not None:
            try:
                pruefe_grenze(Path(ordner))
                continue                      # liegt im Projektordner
            except LoadError:
                pass
        if treffer := shutil.which(os.path.join(ordner, name)):  # mit Ordner davor sucht which() nur dort
            return treffer
    return None


def lade(path: Path) -> Dokument:
    pruefe_grenze(path)
    if not path.is_file():
        raise LoadError(f"Datei nicht gefunden: {path}")
    suffix = path.suffix.lower()
    pruefe_groesse(path)
    if suffix in TEXT_SUFFIXES:
        try:
            text = path.read_text(encoding="utf-8-sig")
            if not text.strip():
                raise LoadError(f"{path.name} ist leer.")
            m = UMGEWANDELT_RE.match(text)
            if m:
                fmt = m[1]
                warn = [CONVERT_WARNING.format(fmt=fmt)] + ([PDF_WARNING] if fmt == "PDF" else [])
                body = text[m.end():]
                if meta := KONVERTIERUNG_RE.match(body):
                    try:
                        notes = json.loads(meta[2])
                        if isinstance(notes, list):
                            warn.extend(n[:400] for n in notes[:20] if isinstance(n, str))
                    except (ValueError, RecursionError):
                        warn.append("Die gespeicherten Konvertierungshinweise sind nicht lesbar; Originaldatei gegenprüfen.")
                    body = meta[1] + body[meta.end():]
                return Dokument(body, fmt, True, warn)
            return Dokument(text, suffix.lstrip(".") or "text", False)
        except UnicodeDecodeError as e:
            raise LoadError(
                f"{path.name} ist keine UTF-8-Textdatei ({e.reason}). "
                "Als UTF-8 speichern oder als DOCX/PDF übergeben."
            ) from e
    if suffix in PANDOC_SUFFIXES:
        if not finde_programm("pandoc"):
            raise LoadError(f"pandoc fehlt – {suffix} kann nicht gelesen werden (brew install pandoc).")
        # Absoluter Pfad: Ein Name mit „-“ am Anfang wäre sonst eine Option für pandoc.
        proc = lauf_extern(["pandoc", str(path.resolve()), "-t", "gfm", "--wrap=none"], "pandoc")
        if proc.returncode != 0:
            raise LoadError(f"pandoc konnte {path.name} nicht lesen: {proc.stderr.strip()[:300] or 'unbekannter Fehler'}")
        if not proc.stdout.strip():
            raise LoadError(f"{path.name}: Konvertierung ergab keinen Text.")
        fmt = suffix.lstrip(".").upper()
        # pandoc schreibt „[“ und „]“ im Text als „\[“ und „\]“; ohne Rücknahme fände die Prüfung
        # keinen Platzhalter [[OFFEN: …]] aus einem Word-Dokument.
        text = re.sub(r"\\([\[\]])", r"\1", proc.stdout)
        return Dokument(text, fmt, True, [CONVERT_WARNING.format(fmt=fmt)])
    if suffix in PDF_SUFFIXES:
        if not finde_programm("pdftotext"):
            raise LoadError("pdftotext fehlt – PDF kann nicht gelesen werden (brew install poppler).")
        proc = lauf_extern(["pdftotext", "-layout", str(path.resolve()), "-"], "pdftotext")
        if proc.returncode != 0:
            raise LoadError(f"pdftotext konnte {path.name} nicht lesen: {proc.stderr.strip()[:300] or 'unbekannter Fehler'}")
        if len(proc.stdout.strip()) < 20:
            raise LoadError(
                f"{path.name} enthält keine Textebene (Scan oder reines Bild). "
                "Mit OCR in ein durchsuchbares PDF umwandeln oder die Quelldatei (DOCX/Markdown) prüfen."
            )
        return Dokument(proc.stdout, "PDF", True, [
            CONVERT_WARNING.format(fmt="PDF"),
            PDF_WARNING,
            *pdf_textwarnungen(pdf_seiten(proc.stdout)),
        ])
    raise LoadError(f"Dateiformat {suffix or '(ohne Endung)'} wird nicht unterstützt. "
                    "Unterstützt: .md, .txt, .docx, .odt, .rtf, .html, .pdf (mit Textebene).")
