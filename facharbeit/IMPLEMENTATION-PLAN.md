# IMPLEMENTATION-PLAN: Skill `abschlussarbeit` 1.2.0 → 2.0.0

Stand: 02.12.2026. Grundlage ist `SKILL-AUDIT.md`; die Maßnahmennummern (P0-1 …) verweisen auf dessen Abschnitt 9. Bisher ist nichts umgesetzt. Jede Welle beginnt erst nach deiner Freigabe.

## 0 Stand am Ende der Sitzung vom 02.12.2026

Skill-Repo `abschlussarbeit/`: `main` = 1.3.0, ausgecheckt und über den Symlink live; alle Arbeitsbranches sind per Fast-Forward eingeflossen. 67 Skripttests grün. Neue Arbeit wieder auf einem eigenen Branch.

| Erledigt | Wo |
|---|---|
| Welle 0 (Aufräumen, `dist.sh`, eine Pflegeanleitung) | 1.2.1 |
| Welle 1 (Skriptfehler aus dem Audit) samt Redteam-Nachbesserung | 1.2.1 |
| Integritätsregeln aus dem Redteam; KI-Kennzeichnung nur protokollieren, einfügen auf Nachfrage | 1.2.2 |
| 30 Skriptbefunde aus dem Redteam | 1.2.3 |
| Welle 4 (Stil) und Teile von Welle 6 (Quellen, Zahlen, Diagramme, Präsentation) aus den Wissenschafts-Skills | 1.3.0 |

Offen, in dieser Reihenfolge sinnvoll:

2. Welle 2: Widersprüche und Stand der Referenzen (P0-7, R1 bis R7 des Audits; aus dem Redteam R11, R13 bis R15, R18, R19). `schreibstil.md:48` ist schon erledigt.
3. Welle 3: Typst-Export nach dem Vorbild des eingereichten Antrags, Deckblatt, Abgabe-PDF, `gestaltung.md`.
4. Welle 5: Modi einzeln ladbar, Commands mit eigenem Ablauf (`/fisi-check`, `/fisi-style`, `/fisi-antrag`).
5. Evals für alles, was heute an Regeltexten geändert wurde (1.2.2 und 1.3.0 sind nicht durch Modellläufe belegt).

Offene Entscheidungen: Prozentwert im Prüfbericht streichen? `research/` (interne Prüfer-Checkliste) aus dem Paket nehmen? DOCX-Export behalten?

Übrige Befunde: `REDTEAM-BEFUNDE.md` (elf Skriptbefunde mittel/niedrig, Regeltexte R7 bis R31 soweit nicht oben genannt).

## 1 Grundsätze der Umsetzung

- **Erst Test, dann Korrektur.** Für jeden Skriptfehler zuerst ein Test, der rot ist, dann die Änderung.
- **Kleine Schritte.** Eine Welle ist ein Branch mit einem Changelog-Eintrag. `~/.claude/skills/abschlussarbeit` ist ein Symlink auf den Arbeitsordner: Jede Änderung ist sofort in allen Sitzungen wirksam. Deshalb in einer Arbeitskopie ändern und erst nach grünen Tests übernehmen.
- **Bewahren, was trägt.** Unangetastet bleiben: die drei Grundsätze, das Statussystem, die Platzhalter, `integritaet.md`, der Katalog und das Antragsformat in `antragspruefung-leipzig.md`, der Exit-Code-Vertrag, `_textload.py`.
- **Keine neue Abhängigkeit.** Skripte bleiben bei der Standardbibliothek; Pandoc, poppler und TeX wie bisher.

## 2 Entscheidungen (am 02.12.2026 getroffen)

E1: `bfwtest/` ist nach `Projekt/bfwtest/` verschoben, die Altlasten sind gelöscht (`infos-maurer` liegt als `Projekt/infos-maurer.md` vor). E7 (neu): Satz vollständig über Typst, Gestaltung nach dem eingereichten Antrag; damit ist E6 beantwortet (schwarz, eine Schriftfamilie, Carlito). E2 bis E6: wie vorgeschlagen angenommen. Zu E3 liegt der Wert schon vor: `Projekt/layout/build.sh` nutzt 20,14 bp als Word-Maß.

| Nr | Frage | Mein Vorschlag | Betrifft |
|---|---|---|---|
| E1 | Wohin mit `bfwtest/`? Verschieben und Löschen der Altlasten sind die einzigen Schritte, die Dateien entfernen. | Nach `/Volumes/T7/Projekte/facharbeit/Projekt/bfwtest` verschieben; `sw159_chk.raw`, `templates/.git/`, `__pycache__/`, `.claude/settings.local.json` löschen; `templates/infos-maurer` als Notiz in die Projektakte übernehmen | P0-8 |
| E2 | Wo wird nummeriert: im Markdown oder durch Pandoc? | Im Markdown, `--number-sections` entfällt. Alles Vorhandene baut darauf. | P0-1 |
| E3 | Zeilenabstand im PDF: LaTeX-anderthalbzeilig (jetzt, 16,3 pt) oder an Word angeglichen (etwa 19 pt)? | An Word angleichen, weil die Vorgabe aus einer Word-Welt stammt und ein zu enger Satz angreifbarer ist als ein zu weiter. Kostet etwa 15 % mehr Seiten. Der Word-Wert ist nicht gemessen; vor der Umstellung an einer Word-Datei nachmessen. | P0-3 |
| E4 | Dozentenhinweise aus `infos-maurer` (Lasten-/Pflichtenheft, Gantt, Stundensatz, Abschreibung) übernehmen? | Gantt, Stundensatz und Abschreibung ja. Lasten-/Pflichtenheft als Empfehlung des Bildungsträgers (Status E) aufnehmen; der Leipziger Katalog wertet das Fehlen bei FISI nicht als Mangel. | P1-8 |
| E5 | Wie viele Commands? | Neun erzeugte Weiterleitungen plus sechs mit eigenem Ablauf; zuerst nur `/fisi-check`, `/fisi-style`, `/fisi-antrag`. | P1-3 |
| E6 | Gestaltung: Überschriften schwarz und eine Schriftfamilie, oder Akzentfarbe wie in `bfwtest/pdf/header.tex`? | Schwarz, eine Familie. Zurückhaltung ist bei einer Prüfungsdoku die sichere Wahl. | P1-2 |

## 3 Wellen

### Welle 0 – Aufräumen und Absichern (etwa 1 h)

Ziel: Das Paket enthält nur den Skill, und es gibt einen Stand, zu dem man zurückkann.

| Schritt | Maßnahme | Abnahme |
|---|---|---|
| 0.1 | Git-Stand des Skill-Ordners prüfen; falls kein Repository, eines anlegen und den Ist-Zustand als 1.2.0 festhalten | `git log` zeigt den Ausgangsstand |
| 0.2 | P0-8: Verschieben und Löschen erledigt (Skill-Ordner 1,5 MB, davon `tests/runs` 0,9 MB); offen ist der Hinweis auf `bfwtest/` und `sw159_chk.raw` in `CLAUDE.md:41–42` und `AGENTS.md` | `du -sh abschlussarbeit` unter 1 MB; `grep -rl '192\.168\.190\.' abschlussarbeit` ohne Treffer |
| 0.3 | `scripts/dist.sh` anlegen, README-Zeile 19 darauf umstellen | Zip unter 0,5 MB, enthält weder `bfwtest` noch `__pycache__` |
| 0.4 | P2-5: `AGENTS.md` als einzige Fassung | `CLAUDE.md` besteht aus einer Verweiszeile |

### Welle 1 – Funktionsfehler der Skripte (etwa 1 Tag)

Ziel: Kein Skript liefert ein falsches Ergebnis, ohne es zu sagen. Abhängig von Welle 0.

| Schritt | Maßnahme | Neuer Test (vorher rot) | Abnahme |
|---|---|---|---|
| 1.1 | P0-1 Nummerierung | Export der Vorlage nach HTML enthält kein `1 1 Einleitung` | Test grün; DOCX zeigt „Quellenverzeichnis“ ohne Nummer |
| 1.2 | P0-2 Mermaid | Skript enthält kein `--list-filters`; ohne Filter erscheint die neue Meldung | Test grün |
| 1.3 | P0-5 Fehlalarme | `check_antrag.py templates/ihk-projektantrag.md` ohne Präsentations-, Zweifel- und Leerfeldbefund; verschachtelte Tabelle ergibt 28 h; „Internetanbindung“ deckt intern/extern nicht ab | vier Tests grün, die 30 alten bleiben grün |
| 1.4 | P0-4 PDF-Anträge | Fixture: derselbe Antrag als `.md` und `.pdf`; PDF ergibt dieselbe Summe oder Exit 2 | Test grün |
| 1.5 | P0-6 Wirtschaftlichkeit | `1.890` → 1.890,00 €; `60%` läuft; fehlende Zelle und Datei → Exit 2 mit Meldung; Punkte außerhalb der Skala → Warnung | fünf Tests grün |
| 1.6 | P1-6 `check_doc.py` | Kennwortzeile mit `<` wird gemeldet; „Hilfsmittel“ ohne Gliederungsbefund; `--min-pages` | drei Tests grün |
| 1.7 | P2-6 Export überschreibt nicht, `TEXBIN` | vorhandene Ausgabedatei bleibt ohne `FORCE=1` erhalten | Test grün |

Abschluss der Welle: `python3 tests/test_scripts.py` vollständig grün, Changelog 1.2.1.

### Welle 2 – Widersprüche und Stand der Referenzen (etwa 3 h)

Ziel: Jede Frage hat im Skill genau eine Antwort, und sie stimmt mit den Merkblättern überein. Unabhängig von Welle 1.

| Schritt | Maßnahme | Abnahme |
|---|---|---|
| 2.1 | P0-7, alle sieben Zeilen der Tabelle | `grep -n '12 dichte' references/` ohne Treffer; `checklisten.md` ohne verrutschte Zeile; `qualitaetspruefung.md` erwähnt den Projektantrag nur noch im Geltungsbereich |
| 2.2 | P1-5 `ihk-anforderungen.md`: R1 bis R7, Recherchestand 02.12.2026, Quellentabelle nach `research/quellen.md` | Deckblattzeile nennt den Praktikumsbetrieb; §8a ohne den NV-Vermerk dazu; Anlagenregeln vorhanden |
| 2.3 | Vorlage `ihk-projektdokumentation.md` und Deckblattfelder an 2.2 anpassen; Anlagenverzeichnis ergänzen | Vorlage nennt alle sechs Deckblattangaben |
| 2.4 | P2-7 `export.md` an das Skript angleichen | keine Aussage, die der Export nicht erfüllt |
| 2.5 | Strukturtest: Zahlen nur in `ihk-anforderungen.md` | Test in `tests/` grün |

Abschluss: Evals S3, S7, S8, S9 erneut, je ein Lauf auf zwei Modellen; Changelog 1.2.2.

### Welle 3 – Gestaltung und Export mit Typst (etwa 1,5 Tage)

Entscheidung vom 02.12.2026: Der Satz läuft künftig vollständig über Typst. Gestaltungsvorbild ist der eingereichte Antrag `Projekt/Projektantrag-Hyper-V-neu.pdf` (Vorlage `Projekt/layout/antrag-sachlich.latex`): Carlito 11 pt, Zeilenvorschub 20,14 bp (gemessen 20,2 pt), schwarze Überschriften, Tabellen nur mit waagerechten Linien, Kopfzeile mit Kurztitel und Name, Fußzeile mit „Seite x von y“, jeweils mit feiner Linie.

Ziel: Der PDF-Export der Vorlage erfüllt die Formvorgaben aus MB 04-149 und sieht aus wie der Antrag. Abhängig von Welle 1 (1.1, 1.2) und 2 (2.2).

Festlegungen:

- **Quelle bleibt Markdown.** Weg: Pandoc (`-t typst`, eigene Vorlage) → `typst compile`. Ausgeführt am Testdokument: 0,4 s, Typst 0.14.2, Pandoc 3.9. So bleiben Prüfskripte, Platzhalter und Vorlagen unverändert nutzbar.
- **Der Skill ruft die Typst-CLI auf, nicht den MCP-Server.** `typst-mcp` ist in `.mcp.json` dieses Projektordners eingetragen und nur in Sitzungen verfügbar, die hier laufen; der Skill ist über den Symlink überall aktiv und soll auch als Zip funktionieren. Der MCP bleibt das bequeme Werkzeug für die Arbeit am Dokument (Abschnitt lesen, umschreiben, kompilieren), ist aber keine Voraussetzung.
- **Typst liegt nicht im `PATH`.** Die Binärdatei steht unter `.mcp-servers/bin/typst`. `export.sh` bekommt eine Variable `TYPST` und meldet bei Fehlen Exit 2.
- **Carlito ist für Typst nicht sichtbar** (`typst fonts` findet sie nicht). Schrift mit Lizenzdatei nach `assets/fonts/` legen und per `--font-path` einbinden.
- **LaTeX entfällt im Skill.** `pdf-abgabe/` und `Projekt/layout/` bleiben als Projektstand liegen; übernommen werden Maße und Aufbau, nicht der Code.

| Schritt | Maßnahme | Abnahme |
|---|---|---|
| 3.1 | `assets/fisi.typ`: Seitenformat, Schrift, Zeilenvorschub, Überschriften, Tabellen, Kopf- und Fußzeile nach dem Antrag; Maße aus `antrag-sachlich.latex` und `.lua` übernehmen | Testseite neben Seite 2 des Antrags gelegt: gleiche Schrift, gleicher Zeilenvorschub (±0,2 pt gemessen), gleiche Tabellenlinien |
| 3.2 | `assets/pandoc-fisi.typ` (Pandoc-Vorlage), `export.sh` auf Typst umstellen; `PDF_ENGINE`, `LINESTRETCH`, `DOCUMENTCLASS` entfallen | `export.sh vorlage.md pdf` läuft ohne TeX; Skripttest prüft Exit 2 ohne Typst |
| 3.3 | P0-3 Deckblatt und Inhaltsverzeichnis: Titelseite aus Front-Matter (Thema, Name, Prüflingsnummer, Beruf, Ausbildungs- und Praktikumsbetrieb, Zeitraum), Inhaltsverzeichnis auf eigener Seite | `pdftotext -f 1 -l 1` enthält die sechs Angaben und nicht „Inhaltsverzeichnis“; Seite 2 beginnt damit; Kapitel 1 auf Seite 3 |
| 3.4 | Abgabe-PDF in einem Lauf: Antrag und Nachweisblatt als eingebundene PDF-Seiten, Kunden- und Administratordokumentation mit eigener Seitenzählung ab 1 (Zähler in Typst zurücksetzen) | eine PDF, Fußzeile der Kundendoku beginnt bei „Seite 1“; Größe unter 4 MB geprüft |
| 3.5 | `scripts/check_pdf.py`: Seitenzahl je Teil, Dateigröße, eingebettete Schriften, Seitenformat; dazu `Projekt/layout/check.py` als Wortbestandsprüfung übernehmen | meldet am Testdokument die Werte; kein Wort der Quelle fehlt im PDF |
| 3.6 | P1-2 `references/gestaltung.md` und `templates/deckblatt.md`: Regeln aus dem Antrag ableiten | eine Seite, jede Regel am PDF prüfbar |
| 3.7 | P2-4 Diagramme: Mermaid vorab als SVG rendern und als Bild einbinden; Palette in Graustufen | Netzplan-Vorlage ergibt ein eingebundenes Bild; ohne `mmdc` klare Meldung |
| 3.8 | DOCX-Export: `assets/reference.docx` mit denselben Maßen, oder DOCX streichen | Entscheidung vermerkt; wenn behalten: Schrift und Abstand wie im PDF |

Abschluss: Sichtprüfung von drei Seiten als Bild gegen den Antrag, Changelog 1.3.0.

### Welle 4 – Stil (etwa 1 Tag)

Ziel: Geschriebene Abschnitte enthalten nur Projektstoff und orientieren sich an der Ausdrucksweise des Prüflings. Unabhängig von Welle 3.

| Schritt | Maßnahme | Abnahme |
|---|---|---|
| 4.1 | P1-1 `schreibstil.md` neu: Dichteregel, drei Vorher-Nachher-Absätze, Handwerk, gekürzte Verbotsliste. Vorgehen aus dem Repo-Skill `unslop-academic-writing` übertragen (Aussage je Absatz zuerst, Inhalt vor Wortwahl, Stimme aus Textprobe, Zahlen und Begriffe unverändert), auf Deutsch und FISI-Niveau | Datei höchstens 80 Zeilen; mehr positive Regeln als Verbote |
| 4.2 | Stilprobe: Feld in `templates/projektakte.md`, Schritt in `/fisi-write` | Ablauf fragt einmal danach, wenn das Feld leer ist |
| 4.3 | `/fisi-style` als Modus und Command | Ändert an einem Testabsatz keine Zahl und keinen Fachbegriff; begründet jede Änderung in einem Halbsatz |
| 4.4 | Eval „Stil“: Notizen mit vier Fakten (aus S11) | Kein Satz im Ergebnis ohne Bezug zu den Notizen; Stichpunktgerüst wird zuerst angeboten; zwei Läufe je Modell |
| 4.5 | `check_doc.py`: Rubrik in „Floskeln“ umbenennen; neue Prüfung „Absatz ohne prüfbare Aussage“ (ab 40 Wörtern ohne Zahl, Verweis, Version oder Platzhalter) nach dem Muster von `slop_check.py --claims` | Ausgabe und README ohne „KI-Muster“; der S11-Altlauf erzeugt mindestens einen Treffer |

Abschluss: Vergleich des neuen S11-Laufs mit `tests/runs/s11-write/output-minimax.md` von Hand; Changelog 1.4.0.

### Welle 5 – Modi, Commands, Kontext (etwa 1,5 Tage)

Ziel: Eine Pflegestelle je Ablauf, kleinere Grundlast, Commands mit eigenem Nutzen. Nach den Wellen 2 bis 4, weil sie deren Inhalte verschiebt.

| Schritt | Maßnahme | Abnahme |
|---|---|---|
| 5.1 | P1-4 `modi.md` in `modes/*.md` teilen, Ladelisten dorthin, Lücken aus A1 schließen | `SKILL.md` ohne Spalte „Zusätzlich laden“; jede in `modes/` genannte Datei existiert (Strukturtest) |
| 5.2 | P2-1, P2-10, P2-11 `SKILL.md` kürzen, Pfadsatz ergänzen | höchstens 80 Zeilen; Basislast gemessen unter 3.500 Tokens |
| 5.3 | `scripts/gen_commands.py`, neun Weiterleitungen erzeugen | `commands/` entspricht der Erzeugung (Test) |
| 5.4 | P1-3 `/fisi-check`, `/fisi-antrag`; nach E5 weitere | `/fisi-check` an einer Doku mit offenen Platzhaltern: „abgabebereit: nein“ mit Grund; an Beispiel 3 nach Export: Tabelle vollständig |
| 5.5 | P2-9 Antragslehren zu den Beispielen | Antragslauf gemessen unter 14.000 Tokens |
| 5.6 | P3-6 doppelte Skill-Einträge klären | Skill erscheint in einer neuen Sitzung einmal |

Abschluss: alle 12 Evals und das Trigger-Set, zwei Modelle, je zwei Läufe für S8; Changelog 2.0.0.

### Welle 6 – Fachliche Ergänzungen (etwa 1 Tag, einzeln abrufbar)

| Schritt | Maßnahme | Abnahme |
|---|---|---|
| 6.1 | P1-7 Sicherheit und Datenschutz | Projektfähigkeitsraster hat eine Zeile Sicherheit mit Bezug auf § 20 Abs. 2 Nr. 5 |
| 6.2 | P1-8 Projektmanagement und Kalkulation nach E4 | Vorlage Wirtschaftlichkeit hat Zeilen für Stundensatzherleitung und Abschreibung, alle Werte als Platzhalter |
| 6.3 | P2-3 `nwa --sens` | Beispiel 1: Rangfolge bleibt bei ±5 Punkten stabil, Ausgabe zeigt es |
| 6.4 | P2-8 Leipziger Unterpunkte im Prüfbericht | S4-Lauf enthält die Tabelle mit 15 Zeilen, ohne Punktzahlen |
| 6.5 | P2-2 Zitiermuster | sechs Muster in `quellen.md` |
| 6.6 | P3-1 bis P3-5 nach Bedarf | je Maßnahme ein Changelog-Eintrag |

## 4 Reihenfolge und Abhängigkeiten

```mermaid
flowchart LR
    W0["Welle 0 Aufräumen"] --> W1["Welle 1 Skriptfehler"]
    W0 --> W2["Welle 2 Referenzen"]
    W1 --> W3["Welle 3 Gestaltung, Export"]
    W2 --> W3
    W2 --> W4["Welle 4 Stil"]
    W3 --> W5["Welle 5 Modi, Commands"]
    W4 --> W5
    W5 --> W6["Welle 6 Ergänzungen"]
```

Wellen 1 und 2 können parallel laufen, ebenso 3 und 4. Gesamtaufwand grob sechs bis sieben Arbeitstage; nach Welle 2 (etwa anderthalb Tage) sind alle P0-Befunde außer dem Deckblatt behoben.

## 5 Wenn du vor der Abgabe nur wenig Zeit hast

Für das laufende Projekt bringen drei Schritte den größten Teil des Nutzens:

1. Schritt 1.1 und 1.2 (zwei Zeilen in `export.sh`).
2. Schritt 2.1 und 2.2 (Referenzen stimmen mit den Merkblättern überein).
3. Schritte 3.1 bis 3.3 (Typst-Vorlage nach dem Antrag, Deckblatt und gesondertes Inhaltsverzeichnis).

Alles andere verbessert den Skill, ändert aber nichts daran, ob die nächste Abgabe formgerecht ist.

## 6 Risiken der Umsetzung

| Risiko | Gegenmaßnahme |
|---|---|
| Der Symlink macht halbfertige Änderungen sofort wirksam | In einer Kopie arbeiten, erst nach grünen Tests übernehmen |
| Das Teilen von `modi.md` verschlechtert das Verhalten, weil Modelle die Modusdatei nicht laden | Welle 5 erst nach den inhaltlichen Wellen; Evals vor und nach der Teilung vergleichen; bei Rückschritt bleibt `modi.md` als Ganzes |
| Strengere Skripte (Exit 2 bei PDF ohne Gesamtzeile) wirken wie ein Rückschritt | Meldung nennt den Weg (Quelldatei prüfen); README-Tabelle anpassen |
| Die Stilprobe wird als Aufforderung zur Verschleierung missverstanden | Zweck in `schreibstil.md` und `integritaet.md` benennen: Verständlichkeit und Vertretbarkeit im Fachgespräch; Kennzeichnung nach MB 04-122 bleibt |
| Angleichung des Zeilenabstands verlängert vorhandene Entwürfe über 25 Seiten | Vor der Umstellung Seitenzahl des aktuellen Entwurfs mit beiden Werten prüfen (E3) |
| Evals laufen in einer Umgebung mit privaten Kontextdaten | Läufe in einer sauberen Umgebung; im Testbericht vermerken, wenn das nicht möglich war |

## 7 Fertig ist die Version 2.0.0, wenn

- alle Skripttests grün sind, einschließlich der neuen Tests zu P0-1 bis P0-6,
- der PDF-Export der Vorlage die Abnahmen aus 3.1 und 3.3 besteht,
- kein Prüfskript an einer eigenen Vorlage einen falschen Befund meldet,
- die Referenzen den Stand der fünf Leipziger Seiten vom Abrufdatum tragen und keine der sieben Widerspruchsstellen mehr enthalten,
- die 12 bisherigen und die drei neuen Evals auf zwei Modellen gelaufen und im Testbericht ausgewertet sind,
- das Paket aus `dist.sh` unter 0,5 MB liegt und keine Projektdaten enthält.
