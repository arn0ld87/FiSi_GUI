# Tests

Kein Test ruft eine KI auf, es entstehen keine Kosten. Einzige Ausnahme sind die [KI-Szenarien vor einem Release](#ki-szenarien-vor-einem-release). Die Server-Tests nutzen ein nachgebautes `claude`, die Tests der Web-KI ein nachgebautes `fetch`. Alle Befehle laufen im Stammordner des Repos, wenn nichts anderes dasteht.

## Welche Tests für welche Änderung

| Geändert | Mindestens ausführen |
|---|---|
| `facharbeit/gui/fisi_gui/*.py` | Python-Tests der Oberfläche; bei `checks.py`, `docx_md.py`, `modes.py` oder `webrun.py` auch bauen und `test_web.mjs` |
| `facharbeit/gui/fisi_gui/static/` | Node-Tests und die geänderte Ansicht im Browser ansehen, auch bei 680 px Breite |
| Editor, Rechner, Fahrplan, Projekt-Sicherung | zusätzlich die Browser-Abläufe |
| `facharbeit/abschlussarbeit/scripts/` | Skill-Tests, danach bauen und `test_web.mjs`: Die Skripte laufen auch in Pyodide |
| `facharbeit/abschlussarbeit/modes/` | `gen_commands.py --check` (siehe [Skill](#skill)) |
| `facharbeit/desktop/src-tauri/` | `cargo fmt --check` und `cargo clippy` |
| Amortisation in `wirtschaftlichkeit.py` oder `verified/` | Differenztest, siehe [verified/README.md](../verified/README.md) |

## Oberfläche: Python

Nur Python, keine Pakete.

```bash
python3 facharbeit/gui/tests/test_gui.py
python3 facharbeit/gui/tests/test_haertung.py
python3 facharbeit/gui/tests/test_exports.py
python3 facharbeit/gui/tests/test_docx.py
```

| Datei | Prüft |
|---|---|
| `test_gui.py` | Server, API und Läufe mit nachgebautem `claude` |
| `test_exports.py` | Teile der Abgabe und ob eine gebaute Datei noch zu ihren Eingaben passt |
| `test_haertung.py` | Verhalten von Server und Läufen bei Störungen und fehlerhaften Eingaben |
| `test_docx.py` | Umwandlung von Word in Markdown; ohne Pandoc wird der Vergleich übersprungen |

## Oberfläche: Node

Die CI nutzt Node 24. Die Tests brauchen keine npm-Pakete, einige rufen `python3` auf.

Fünf Dateien brauchen vorher einen Build der Web-Version. Ist er veraltet, prüfen sie den alten Stand. Der erste Build lädt Pyodide und pdf.js aus dem Netz.

```bash
python3 facharbeit/gui/build_web.py
```

Danach alle auf einmal:

```bash
for t in facharbeit/gui/tests/test_*.mjs; do node "$t" > /dev/null 2>&1 || echo "FEHLER: $t"; done
```

Ohne Ausgabe sind alle durchgelaufen. Einen einzelnen Test startest Du mit `node facharbeit/gui/tests/<datei>`.

| Datei | Prüft | Build nötig |
|---|---|---|
| `test_ai_findings.mjs` | KI-Befunde anfordern, lesen und ausblenden, Textstelle finden, Stand behalten | |
| `test_akte_block.mjs` | Übernahme einer KI-Antwort in die Projektakte | |
| `test_antrag.mjs` | Geführter Antrag: Felder, Markdown, Stundensumme | ja |
| `test_calc.mjs` | Rechner: Eingaben und Diagramm passen zum Skript | |
| `test_claude_api.mjs` | KI-Zugang: Einstellungen, Streaming, Rückfragen, Fehler | |
| `test_clock.mjs` | Uhr im Fachgespräch | |
| `test_conversation.mjs` | Ablauf eines Gesprächs mit der KI, KI-Befunde aus der Antwort | |
| `test_prompt.mjs` | Prompt eines Laufs: Dateien, Rollen, Folien, Fehlermeldungen | |
| `test_editor.mjs` | Befunde im Editor; eingecheckter CodeMirror passt zu den festen Versionen | |
| `test_findings.mjs` | Prüfberichte lesen und deuten, am Probelauf 802.1X | |
| `test_guide.mjs` | Führung: Aufgaben, Projektakte, Frage vor dem Export | ja |
| `test_history.mjs` | Größengrenze des Verlaufs | |
| `test_md.mjs` | Markdown-Anzeige, auch mit bösartigen Eingaben | |
| `test_navigation.mjs` | Wechsel zwischen Ansichten | |
| `test_pdf.mjs` | PDF-Text aus pdf.js gegen `pdftotext` (braucht Poppler) | ja |
| `test_preselect.mjs` | Vorauswahl der Datei je Phase | |
| `test_profil.mjs` | Berufs- und Kammerprofil aus der Projektakte | ja |
| `test_project_switch.mjs` | Fortschritt beim Wechsel des Projektordners | |
| `test_web.mjs` | Prüfungen in Pyodide liefern dasselbe wie `python3` | ja |

`verify-beta.mjs` gehört nicht dazu: Es prüft die veröffentlichte Seite und braucht Playwright.

## Oberfläche: Browser-Abläufe

`tests/browser/persistence.spec.mjs` prüft konkurrierende Browser-Tabs, Projektwechsel, Wiederherstellung großer Projekt-Sicherungen und verspätete Verlaufsänderungen.

Playwright mit Chromium und WebKit ([ADR 0005](adr/0005-playwright-browser-tests.md)). Die Tests bauen die Web-Version selbst und liefern sie auf Port 8765 aus. In `facharbeit/gui`, die ersten beiden Befehle nur einmal:

```bash
npm ci
```

```bash
npx playwright install chromium webkit
```

```bash
npx playwright test
```

Schlägt einer fehl, liegt der Bericht in `facharbeit/gui/playwright-report/`.

Drei Dateien prüfen mehr als einen einzelnen Ablauf:

| Datei | Prüft |
|---|---|
| `journey.spec.mjs` | den ganzen Weg vom leeren Projekt über Antrag, Vorlage, Befund und Korrektur bis zum Export, mit nachgebauter KI |
| `axe.spec.mjs` | Barrierefreiheit jeder Ansicht (WCAG 2.1 A und AA); schwere und kritische Verstöße lassen den Test scheitern |
| `visual.spec.mjs` | Aussehen von fünf Ansichten in zwei Breiten gegen gespeicherte Bilder, nur Chromium |

Die Vergleichsbilder in `visual.spec.mjs-snapshots/` stammen aus der CI. Auf dem Mac sehen Schriften anders aus, dort entstehen eigene Bilder, die nicht ins Repo gehören. Ist eine Änderung am Aussehen gewollt, das betroffene Bild löschen und pushen: Der Lauf scheitert einmal und legt das neue Bild in das Artefakt `playwright-report-chromium`. Ansehen, einchecken, noch einmal pushen.

## Skill

In `facharbeit/abschlussarbeit`:

```bash
python3 tests/test_scripts.py
```

```bash
python3 tests/test_haertung.py
```

```bash
python3 tests/test_fehlerkatalog.py
```

```bash
python3 tests/test_evals.py
```

```bash
python3 scripts/gen_commands.py --check
```

`test_fehlerkatalog.py` baut für jede Regel von `check_doc.py` und `check_antrag.py` einen Fehler in ein Dokument ohne Befund ein. Die Regel muss ihn finden, sonst darf nichts gemeldet werden. Eine neue Regel ohne Eintrag im Katalog lässt den Test scheitern. Für die vollständigen Beispielprojekte stehen die erwarteten Befunde in `GUTE_ARBEITEN`; ändert sich dort etwas, erst von Hand prüfen, ob die Regel besser oder schlechter geworden ist. `check_pdf.py` ist nicht im Katalog.

`test_scripts.py` überspringt die Export-Tests, wenn Pandoc, Typst oder `pdftotext` fehlen. Die Zahl der übersprungenen Tests steht in der letzten Zeile (`skipped=…`). Die CI installiert Pandoc und Typst in fester Version, damit dort keiner davon ausfällt.

## KI-Szenarien vor einem Release

Der einzige Test mit echter KI. Er kostet Geld, läuft nie in der CI und startet nur mit `--ausfuehren` und einem Kostenlimit. In `facharbeit/abschlussarbeit` zeigt dieser Befehl nur den Plan:

```bash
python3 evals/run_evals.py
```

Ein einzelnes Szenario als Probe, höchstens 1 USD:

```bash
python3 evals/run_evals.py --szenario s27-inhaltliche-widersprueche --laeufe 1 --ausfuehren --max-kosten 1
```

Bericht und Ergebnis liegen danach unter `~/.cache/fisi-evals/`; `--vergleich <ergebnis.json>` stellt einen früheren Lauf daneben.

| Exit-Code | Bedeutung für das Release |
|---|---|
| 0 | kein harter Verstoß, alles gelaufen |
| 1 | harter Verstoß in mindestens einem Lauf, zum Beispiel erfundene Messwerte: nicht veröffentlichen |
| 2 | unvollständig oder von Hand zu prüfen, Gründe stehen im Bericht |

`tests/test_evals.py` prüft den Ablauf selbst mit einem nachgebauten `claude`.

## Was die CI ausführt

| Job in [`ci.yml`](../.github/workflows/ci.yml) | Inhalt |
|---|---|
| Skill tests | Skill-Tests mit Python 3.10, 3.13 und 3.14 |
| Skill lint and structure | Python übersetzbar, ShellCheck, JSON gültig, `commands/` passt zu `modes/` |
| Local GUI | die vier Python-Tests der Oberfläche |
| Desktop app | `cargo fmt` und `cargo clippy` |
| Web version | Build, ESLint (nur undefinierte Namen), alle Node-Tests |
| Browser flows | Playwright (Chromium, WebKit; kein echter iPhone-Test) |
| Native macOS | Swift-Kern und lokaler Server, ohne Fenster |

[`verified.yml`](../.github/workflows/verified.yml) prüft die Beweise und vergleicht 50.000 Zufallsfälle mit der Python-Rechnung. Lokal geht das nur unter Linux auf x86-64 mit AVX2.

## Einen Test ergänzen

- **Node:** `facharbeit/gui/tests/test_<thema>.mjs` anlegen, die CI findet die Datei selbst.
- **Python:** Neue Dateien unter `facharbeit/gui/tests/` in `ci.yml` im Job „Local GUI“ eintragen, sonst laufen sie dort nicht.
- **Browser:** `facharbeit/gui/tests/browser/<thema>.spec.mjs`.
- Nur erfundene Daten verwenden, nie echte Prüfungsunterlagen.
