# AGENTS.md

Pflegeanleitung für Agenten, die an diesem Skill arbeiten.

## Was das ist

Quelle des Skills `abschlussarbeit` (FISI-Facharbeit und IHK-Projekt, IHK zu Leipzig). Zeigt `~/.claude/skills/abschlussarbeit` auf dieses Verzeichnis, ist jede Änderung sofort live in allen Sitzungen, die den Skill laden. Zeigt es auf eine andere Kopie, wirkt sie dort erst nach dem Übertragen. Sprache aller Inhalte: Deutsch.

## Befehle

```bash
python3 tests/test_scripts.py                          # alle Skript-Regressionstests (unittest); die Typst-Tests brauchen TYPST=<pfad> oder typst im PATH, sonst werden sie übersprungen
python3 tests/test_scripts.py CheckDoc.test_formmaengel # einzelner Test (Klasse.Methode)
python3 tests/test_haertung.py                        # Härtungstests: lange/bösartige Eingaben, hängende oder fehlschlagende Werkzeuge (Attrappen im PATH, braucht weder pandoc noch poppler)
python3 tests/test_fehlerkatalog.py                   # jede Regel muss einen eingebauten Fehler finden; neue Regeln brauchen dort einen Eintrag
python3 scripts/check_antrag.py <antrag> [--beruf fisi|fiae|fidp|fidv] [--kammer leipzig|berlin|…|allgemein] [--max-stunden N] [--strict] [--json]
python3 scripts/check_doc.py <doku> [--min-pages N] [--max-pages N] [--strict] [--json]
python3 scripts/wirtschaftlichkeit.py amort --investition 3710 --einsparung 385 --laufend 14.02
python3 scripts/wirtschaftlichkeit.py nwa examples/beispiel1-nwa.csv
scripts/export.sh <datei.md> pdf|docx|html              # braucht pandoc; PDF über Typst (TYPST=<pfad>, ANTRAG_PDF/NACHWEIS_PDF binden PDFs ein), FORCE=1 ersetzt Ausgabe
python3 scripts/gen_commands.py [--check]   # commands/ und die Modustabellen in SKILL.md/README.md aus modes/ erzeugen bzw. prüfen
python3 scripts/check_pdf.py <datei.pdf> [--quelle datei.md] [--max-mb N] [--strict] [--json]
scripts/dist.sh                                         # Upload-Paket ../abschlussarbeit.zip (ohne Laufarchiv, Caches, Git)
```

Externe Werkzeuge nur für Nicht-Markdown-Eingaben: `pandoc` (DOCX/ODT/RTF/HTML), `pdftotext` aus poppler (PDF mit Textebene).

## Architektur

- `SKILL.md` ist der Einstieg (Frontmatter mit `name`/`description` steuert das Triggern) und enthält nur Modus und Zweck. Ablauf und Ladeliste jedes Modus stehen ausschließlich in `modes/<name>.md` (eine Pflegestelle).
- `commands/fisi-*.md` und die Modustabellen in `SKILL.md` und `README.md` (zwischen `<!-- MODI -->` und `<!-- /MODI -->`) erzeugt `python3 scripts/gen_commands.py` aus den Köpfen der Modusdateien; nichts davon von Hand ändern. Nach jeder Änderung an einer Kopfzeile in `modes/` neu erzeugen (ein Test prüft die Gleichheit). Ein neuer Modus braucht einen Platz in `REIHENFOLGE` dort.
- `references/kammer-<key>.md` enthält die Vorgaben der 17 Kammern mit Status und Fundstelle, jede Datei nur die der eigenen Kammer. Gemeinsame Dateien (Referenzen, Modi, Vorlagen) nennen keine Werte einer einzelnen Kammer, ein Test prüft das. Das Bewertungsraster der Dokumentation steht dort im Abschnitt „Bewertungsraster Dokumentation“ (Gewichte zusammen 100 % oder durchgehend „ohne Angabe“, ein Test prüft das). Welches Raster gilt und das Musterraster von BIBB und DIHK stehen nur in `references/qualitaetspruefung.md`.
- `references/ihk-anforderungen.md` enthält, was für alle Kammern gilt (Verordnung, Status-Legende V / V (soll) / P / E / A / NV), `references/pruefungsordnung.md`, was alle 17 Prüfungsordnungen gleich regeln. `references/antragspruefung-leipzig.md` enthält den Leipziger Beanstandungskatalog (P-A/P-H). Rohquellen dazu liegen in `research/`; neue Vorgaben kommen nur mit Fundstelle und Status hinein.
- `profiles/profile.json` ist die einzige Quelle für Berufs- und Kammerprofile (Stundenrahmen und Paragrafen je Fachrichtung aus der FIAusbV; je Kammer, für welche Berufe Prüferpraxis belegt ist). Eine Standardkammer gibt es nicht, `--kammer` ist Pflicht. `check_antrag.py` liest sie; neue Kammern nach `profiles/README.md`.
- `.github/`: Die aktive CI liegt im Root des Repositorys (`../../.github/workflows/`). Actions nur mit Commit-Hash, Rechte `contents: read`; `RedteamRepo.test_workflows_gehaertet` prüft das. `.github/install-export-tools.sh` installiert Pandoc und Typst in festen Versionen mit SHA-256-Prüfung, damit die PDF-Tests auch in der CI laufen; Version und Prüfsumme immer zusammen ändern. `.github/` gehört nicht ins Skill-Paket.
- `scripts/`: `_markdown.py` ist die gemeinsame Sicht der Skripte auf ein Dokument (Laden und Formatkonvertierung, Zeilen, Tabellen, Platzhalter, deutsche Zahlen); `check_antrag.py`, `check_doc.py` und `wirtschaftlichkeit.py` nutzen sie. `_bericht.py` hält den gemeinsamen Befund, die Ausgabe und den **Exit-Code-Vertrag** (in den Tests festgeschrieben): 0 = kein Befund, der zählt, nie „bestanden“; 1 = Befund mit Gewicht `immer`, mit `--strict` auch `strict`; 2 = nichts geprüft (Datei fehlt, Format oder Konverter fehlt, PDF ohne Textebene). `--json` liefert bei allen drei Prüfskripten `datei`, `exit_code`, `exit_grund`, `profil`, `quelle`, die Kennzahlen des Skripts und `befunde` (je Befund `regel`, `kategorie`, `stufe`, `gewicht`, `zeile`, `stelle`, `befund`, `hinweise`); `hinweistexte` nennt den Wortlaut zu den Kennungen in `hinweise`, wenn welche vorkommen. Tests erkennen Befunde an der Regel-ID, nicht am Wortlaut. `export.sh` setzt PDF über `assets/pandoc-fisi.typ` und `assets/fisi.typ` (Gestaltung, Regeln in `references/gestaltung.md`); `check_pdf.py` folgt demselben Exit-Code-Vertrag. Jeder Pfad, den ein Skript als Angabe bekommt, geht durch `pruefe_grenze()` in `_markdown.py` (Projektordner aus `FISI_PROJEKT`); `_ziel.py` prüft Ziel und Bilder für `export.sh` und legt die fertige Datei ab. Fremde Programme startet ein Skript nur über `finde_programm()` (`_markdown.py`) bzw. `programm` (`export.sh`), ein Lua-Filter nur mit vollständigem Pfad aus der Umgebung, und immer im Wurzelordner, nie im Projektordner.
- `templates/` (ausfüllbare Vorlagen) und `examples/` (vier ausdrücklich **fiktive** Lernbeispiele) dienen als Muster; `tests/test_scripts.py` prüft, dass die Beispiele keine Summenfehler oder Geheimnisse enthalten.
- `evals/evals.json` (Szenarien mit Prüfkriterien) und `evals/trigger.json` (Trigger-Set). Die Ergebnisse der Läufe liegen in `tests/runs/<szenario>/`, die Auswertung in `tests/TESTBERICHT.md`.

## Pflegeregeln (aus README)

- Nach Skriptänderungen `python3 tests/test_scripts.py` ausführen.
- Nach größeren Änderungen an `SKILL.md` oder den Referenzen die Szenarien aus `evals/evals.json` mit `python3 evals/run_evals.py` erneut laufen lassen (ohne `--ausfuehren` nur der Plan; echte Läufe kosten Geld) und `tests/TESTBERICHT.md` fortschreiben; Versionseintrag in `CHANGELOG.md`.
- Die Grundsätze des Skills (nichts erfinden, Platzhalter `[[OFFEN|NACHWEIS|QUELLE|PRÜFEN: …]]`, Vorgaben nur mit Beleg) gelten auch für Änderungen an Referenzen und Beispielen.

## Nicht Teil des Skills

- Der Skill-Ordner enthält keine Projekte. Probeläufe und Arbeitsmaterial des Nutzers liegen außerhalb, in einem eigenen Projektordner neben dem Skill.
- Das Paket entsteht nur über `scripts/dist.sh`, nie über ein von Hand getipptes `zip`.
- Arbeitsbranch statt `main`: Ist der Skill aus diesem Verzeichnis eingebunden, wirkt der ausgecheckte Stand sofort in allen Sitzungen.
