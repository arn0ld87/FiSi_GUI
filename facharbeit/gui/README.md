# FISI-GUI für den Skill `abschlussarbeit`

Lokales Python-Programm, das eine Web-Oberfläche im Browser öffnet. Es macht alle 13 Modi des Skills (`/fisi-plan` bis `/fisi-export`) und alle lokalen Prüfskripte mit ihren Optionen bedienbar, geordnet nach dem Weg zur Prüfung: Antrag, Dokumentation, Prüfen, Abgabe, Fachgespräch.

Nur Python-Standardbibliothek, keine Pakete nötig.

## Starten

```bash
# aus dem Repo-Root; --project ist der Ordner mit deinen Unterlagen (nie der Skill-Ordner)
python3 facharbeit/gui/fisi-gui.py --project ~/Projekte/mein-ihk-projekt
```

Der Browser öffnet sich mit `http://127.0.0.1:<port>/#t=<token>`. Beenden mit Strg+C.

| Option | Bedeutung |
|---|---|
| `--project DIR` | Projektordner mit Antrag, Doku, CSV (Standard: aktueller Ordner) |
| `--skill DIR` | Skill-Ordner (Standard: `../abschlussarbeit`, sonst `~/.claude/skills/abschlussarbeit`) |
| `--port N` | fester Port (Standard: frei) |
| `--no-browser` | Browser nicht automatisch öffnen |

Umgebungsvariable `FISI_CLAUDE_BIN` setzt den Pfad zu `claude`, falls es nicht im `PATH` liegt.

`FISI_CLAUDE_UNSAFE=1` startet Claude Code mit `--dangerously-skip-permissions`: keine Rechteprüfung, alle Befehle und MCP-Werkzeuge sind erlaubt, die Auswahl „Nur lesen / Dateien ändern“ entfällt. Nur für den eigenen Rechner und eigene Dateien gedacht; im Paket für Endnutzer ist die Variable nicht gesetzt.

## Was die Oberfläche macht

- **Mit Claude starten:** ruft Claude Code headless auf (`claude -p … --output-format stream-json`), mit dem Text aus `abschlussarbeit/commands/fisi-<modus>.md` als Prompt. Datei und Anliegen ersetzen `$ARGUMENTS`. Ausgabe erscheint fortlaufend; danach kann man im selben Gespräch antworten (`--resume`), z. B. im Fachgespräch.
- **Berechtigung:** „nur lesen“ erlaubt `Read`, `Glob`, `Grep`, `Skill` und die Skill-Skripte; „Dateien ändern“ zusätzlich `Edit`/`Write` mit `--permission-mode acceptEdits`. Gearbeitet wird im Projektordner, der Skill-Ordner kommt über `--add-dir` dazu. Die Skill-Skripte sind nur mit vollem Pfad freigegeben; die genauen Aufrufe bekommt Claude über `--append-system-prompt`.
- **Prompt anzeigen/kopieren:** für die Nutzung ohne lokales `claude` (z. B. in claude.ai).
- **Ohne KI:** `check_antrag.py` (Beruf, Kammer, Stundenrahmen, streng), `check_doc.py` (Seitengrenzen, streng), `check_pdf.py` (Quelle, MB- und Seitengrenzen), `wirtschaftlichkeit.py` (Amortisation, NWA, Kosten, TCO, Strom) und `export.sh` (PDF/DOCX/HTML, Antrag und Nachweisblatt einbinden, Deckblatt, Verzeichnisse, Kopf- und Fußzeile). Befunde erscheinen als Liste nach Gewicht; ein Klick springt in der Dateivorschau zur Zeile. Unter jedem Ergebnis steht ein Prüfvermerk mit Datei, Profil, Werkzeug, Zeitpunkt und dem, was nicht geprüft wurde. Der Exit-Code wird nach dem Vertrag aus `AGENTS.md` erklärt (0 heißt nie „bestanden“).
- **Vorlagen:** Vorschau und Kopie in den Projektordner; vorhandene Dateien werden nie überschrieben.
- **Nachschlagen:** Referenzen und die fiktiven Lernbeispiele des Skills lesen.
- **Verlauf:** Jede Prüfung und jedes Gespräch liegt in `<projekt>/.fisi-verlauf/verlauf.jsonl`; Gespräche lassen sich fortsetzen. Der Ordner enthält Auszüge Deiner Unterlagen und gehört nicht in ein öffentliches Repository.
- **Einrichtung:** Projektordner wechseln, gefundene Programme (`claude`, `pandoc`, `typst`, `pdftotext`, `pdfinfo`, `mmdc`) und Berufsprofile ansehen. Für `mmdc` zeichnet die Ansicht beim Öffnen ein Probe-Diagramm und zeigt, ob es funktioniert.

## Sicherheit

- Server lauscht nur auf `127.0.0.1`; fremde `Host`-Header werden abgewiesen (DNS-Rebinding).
- Jede API-Anfrage braucht das Zufallstoken aus der Startadresse (steht im URL-Fragment, landet also nicht in Logs).
- Dateipfade müssen im Projektordner liegen; Skripte laufen ohne Shell mit Argumentliste.
- Der Projektordner darf nicht im Skill-Ordner liegen (Regel aus `abschlussarbeit/AGENTS.md`).

## Web-Version

```bash
python3 facharbeit/gui/build_web.py                # schreibt gui/build/web
python3 facharbeit/gui/build_web.py --serve 8080   # baut und zeigt sie unter http://127.0.0.1:8080
```

Dieselbe Oberfläche ohne Server: Die Prüfskripte laufen per Pyodide im Browser, Dateien und Verlauf bleiben dort. Word (.docx) und PDF werden beim Hinzufügen in Markdown umgewandelt (DOCX in Pyodide, PDF mit pdf.js). Der erste Bau lädt Pyodide und pdf.js von npm und prüft jeweils die Prüfsumme. Beim Veröffentlichen muss der Webserver die Header aus `HEADERS` in `build_web.py` senden. Claude läuft hier über einen selbst eingetragenen Endpunkt (OpenAI-kompatibel oder Anthropic-Messages-API) mit eigenem API-Key (unter „Deine Dateien“, siehe ADR 0004). Ohne eingetragenen Endpunkt läuft keine KI; die Prüfungen laufen trotzdem. Die Web-Version hat Führung, Editor, geführten Antrag und Rechner, aber keinen Export als PDF/DOCX/HTML. Die Übersicht je Betriebsart steht in der Tabelle [Betriebsarten](../../ARCHITECTURE.md#betriebsarten).

## Tests

```bash
python3 facharbeit/gui/tests/test_gui.py
python3 facharbeit/gui/tests/test_haertung.py
node facharbeit/gui/tests/test_md.mjs
node facharbeit/gui/tests/test_claude_api.mjs
python3 facharbeit/gui/build_web.py && node facharbeit/gui/tests/test_web.mjs           # Web-Version gegen python3
node facharbeit/gui/tests/test_pdf.mjs                                                  # PDF-Text (pdf.js) gegen pdftotext
python3 facharbeit/gui/tests/test_docx.py                                               # DOCX-Umwandlung
node facharbeit/gui/tests/test_guide.mjs                                                # Führung: Aufgaben, Projektakte, Export
```

Die HTTP-Tests nutzen ein Fake-`claude`; es entstehen keine Kosten.
