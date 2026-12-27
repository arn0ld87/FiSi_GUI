# Export

## Werkzeuge

`scripts/export.sh` nutzt Pandoc. PDF braucht zusätzlich Typst (ab 0.14); die Schrift Carlito liegt dem Skill bei. Fehlt Typst oder liegt es nicht im `PATH`, endet der Export mit Exit 2 und der Meldung, `TYPST=/pfad/zu/typst` zu setzen. Mermaid-Diagramme brauchen `mmdc` (mermaid-cli): Sie werden vorab als Bild gerendert; fehlt `mmdc`, bleiben die Blöcke als Code stehen und das Skript sagt es. Scheitert `mmdc`, etwa weil ihm sein Browser (`chrome-headless-shell`) fehlt, entsteht die Datei trotzdem; auf stderr stehen je Diagramm eine Zeile sowie `Grund:` und `Abhilfe:`. Dann sind die Diagramme im Ergebnis nur Code: beheben und neu exportieren.

```bash
scripts/export.sh dokument.md pdf    # PDF über Typst: Deckblatt, Inhaltsverzeichnis, Kopf- und Fußzeile
scripts/export.sh dokument.md docx   # Word, Inhaltsverzeichnis, ohne die Gestaltung des PDF
scripts/export.sh dokument.md html   # eigenständige HTML-Datei
```

Überschriften nummeriert das Markdown selbst (`# 1 Einleitung`), wie in den Vorlagen; nur bei unnummerierten Überschriften `NUMBER_SECTIONS=1` setzen. Eine vorhandene Ausgabedatei wird nicht ersetzt (Exit 2), außer mit `FORCE=1` als Umgebungsvariable. Während des Laufs liegt neben der Quelle kurz eine Datei `.fisi-export-….typ`; sie wird wieder entfernt.

Wie das PDF aussieht und woran man jede Regel prüft, steht in `gestaltung.md`; was die eigene Kammer an Form verlangt, in ihrer Kammerdatei.

## Abgabe-PDF in einem Lauf

```bash
scripts/export.sh dokumentation.md pdf abgabe.pdf \
  ANTRAG_PDF=antrag-webversion.pdf NACHWEIS_PDF=nachweisblatt.pdf
python3 scripts/check_pdf.py abgabe.pdf --quelle dokumentation.md --max-mb <Grenze der Kammer>
```

- **Deckblatt** entsteht aus dem Front-Matter, sobald dort `pruefnummer:` steht (abschalten mit `DECKBLATT=0`, erzwingen mit `DECKBLATT=1`). Das Inhaltsverzeichnis folgt auf eigener Seite (`TOC=0` lässt es weg, z. B. beim Antrag).
- **Antrag und Nachweisblatt** werden als PDF-Seiten nach dem Inhaltsverzeichnis eingebunden (`ANTRAG_PDF`, `NACHWEIS_PDF`; braucht `pdfinfo` aus poppler). Der Screenshot des Genehmigungsstatus gehört in die Antrags-PDF oder als Bild in die Quelle.
- **Kunden- und Administratordokumentation** stehen als `# Kundendokumentation` und `# Administratordokumentation` am Ende derselben Markdown-Datei; der Export gibt ihnen eine eigene Seitenzählung ab 1.
- **Prüfen:** `check_pdf.py` meldet Seiten je Teil, Format, Dateigröße, eingebettete Schriften und mit `--quelle`, ob jedes Wort der Quelle im PDF steht. Exit 0 heißt nicht „abgabefertig“; bei Exit 2 wurde nichts geprüft.

Den Antrag und das Nachweisblatt liefert der Prüfling; der Skill erzeugt sie nicht und füllt sie nicht aus.

## Vorher

1. `python3 scripts/check_doc.py dokument.md` – offene Platzhalter, fehlende Beschriftungen, Nummerierung. Offene Platzhalter erscheinen sonst wörtlich im PDF, auch auf dem Deckblatt.
2. Formatvorgaben aus der Kammerdatei bzw. von der Schule anwenden – nur verifizierte. Gibt es keine (z. B. Schularbeit ohne Vorgabe), als Empfehlung kennzeichnen: 11–12 pt, anderthalbzeilig, 2,5 cm Ränder.
3. Front-Matter im Markdown (für die IHK-Dokumentation; ohne `pruefnummer:` entsteht ein Titelblock statt eines Deckblatts; die Vorlage `templates/ihk-projektdokumentation.md` enthält den Kopf schon):

```yaml
---
title: "Projektthema wie im genehmigten Antrag"
subtitle: "Dokumentation zur betrieblichen Projektarbeit"
author: "Name, Vorname"
pruefnummer: "…"
beruf: "Fachinformatiker/-in Systemintegration"
ausbildungsbetrieb: "…"
praktikumsbetrieb: "…"      # weglassen, wenn es keinen gibt
projektzeitraum: "TT.MM.JJJJ bis TT.MM.JJJJ"
date: "TT.MM.JJJJ"
lang: de-DE
---
```

## Einstellungen (nur PDF)

Als `NAME=wert` hinter dem Format oder als Umgebungsvariable vor dem Aufruf. Ein KI-Lauf nimmt die erste Form, denn seine Freigabe gilt nur für Aufrufe, die mit dem Skript beginnen. `TYPST`, `MMDC` und `FORCE` gehen nur als Umgebungsvariable.

`FONT`, `FONTSIZE`, `MARGIN`, `ZEILENVORSCHUB`, `TABELLENZEILE`, `MAXIMGHEIGHT`, `FONTPATH`, `KURZTITEL`, `FUSSTEXT`, `LOF`, `LOT`, `TOC`, `DECKBLATT`, `MMDC`. Standard: Carlito in 11 Punkt, 25 mm Rand, Zeilenvorschub 20,14 Punkt. Wer davon abweicht, verlässt die geprüfte Gestaltung: danach Seitenzahl und Zeilenabstand neu prüfen. Für Word: `REFERENCE_DOCX=vorlage.docx` setzt eine Formatvorlage der Schule oder des Betriebs.

## Abbildungen und Tabellen

- Abbildung: `![Abb. 3: Logischer Netzplan nach der Umstellung](bilder/netzplan.png)` – Beschriftung im Alt-Text, Verweis im Text („siehe Abb. 3“).
- Tabelle: Beschriftung direkt darüber als `Tabelle 2: Nutzwertanalyse`.
- Verzeichnisse für Abbildungen und Tabellen erzeugt `export.sh` beim PDF mit `LOF=1` und `LOT=1`. Das Tabellenverzeichnis erfasst nur Tabellen mit Pandoc-Beschriftung (`: Tabelle 2: …` unter der Tabelle).

## Nachher

Ergebnis öffnen und prüfen: Deckblattangaben vollständig und ohne Platzhalter, Inhaltsverzeichnis, keine fast leeren Seiten, Seitenumfang gegen die Vorgaben, Tabellen nicht abgeschnitten, Bilder lesbar, Umlaute korrekt. Bei DOCX: Inhaltsverzeichnis in Word aktualisieren (F9).
