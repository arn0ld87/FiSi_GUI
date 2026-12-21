# Changelog

## Unveröffentlicht
- **`AGENTS.md`:** Angaben zu Symlink, aktiver CI und Lage der Oberfläche an den heutigen Aufbau des Repositorys angepasst.
- **`check_pdf.py` (#93)** meldet jetzt alle Platzhalter des Skills im PDF-Text: `[[OFFEN]]` auch ohne Doppelpunkt, dazu `[[NACHWEIS …]]`, `[[QUELLE …]]` und `[[PRÜFEN …]]`. Bisher zählte nur `[[OFFEN: …]]`. X-Folgen wie `XXX` gelten wie in `check_doc.py` als mögliche Schwärzung und sind kein Befund mehr.
- **`check_antrag.py` und `check_doc.py`** erkennen auch `[[TODO]]` und `[[TODO: …]]` in doppelten Klammern. So nennen die Befunde eine offene Stelle selbst; im Dokument blieb diese Schreibweise bisher unerkannt.
- **`check_antrag.py` (#81)** Die Stichwortprüfung ignoriert Überschriften, Platzhalter und Tabellenzeilen mit offenen Angaben. Vorbelegte Tätigkeiten der Zeitplan-Tabelle zählen auch mit ausgefüllter Stundenangabe nicht als Beleg.
- **`check_antrag.py` und `check_doc.py`** erkennen `[TODO …]` auch in Code sowie `TODO:` und `???` außerhalb von Code. X-Folgen wie `XXX` zählen als mögliche Schwärzungen. Der Antrag meldet im JSON-Feld `platzhalter` zusätzlich die Zeilennummer `zeile`. Die Regeln für den Exit-Code bleiben unverändert (#83).
- **`export.sh` – fehlende Bilder:** Vor jedem Lauf prüft `check_ressourcen.py` (nur Standardbibliothek), ob alle eingebundenen lokalen Bilder da sind (`![..](pfad)` und `<img src>`, auch mit Klammern im Pfad; ohne URLs, Code und Kommentare). Fehlt eines, steht jede Datei mit Zeile und Pfad auf stderr, es entsteht keine Ausgabedatei, Exit 2. `export.sh` braucht damit `python3`. Verweise im Referenzstil (`![Text][marke]`) werden noch nicht geprüft.
- **`wirtschaftlichkeit.py amort` – Periode genau auf der Grenze:** Mit Gleitkomma ergab z. B. 439,10 / (188,90 − 144,99) 10,000000000000002 und damit „ab Monat 11“ statt 10; die Tabelle zeigte beim Break-even „-0,00 €“. Gerechnet wird jetzt exakt (`fractions.Fraction`), die Ausgabe bleibt gleich. Neuer Regressionstest; der bewiesene Gegenpart liegt in `verified/` des GUI-Repos.
- **`/fisi-fachgespraech`:** Prüferrollen als feste Auswahl; Auswertung mit Punkten und Note nach dem 100-Punkte-Schlüssel (Prüfungsordnung der IHK zu Leipzig, § 24, Fundstelle in `research/quellen.md`), ausdrücklich als Übungseinschätzung ohne Prognose.
- **`wirtschaftlichkeit.py strom`:** kWh und Preis in deutscher Schreibweise (1.576,8 kWh × 0,32 €/kWh statt 1,576.8 und 0.32).
- **`_markdown.py` – schon umgewandelter Text:** Beginnt eine Datei mit `<!-- fisi:umgewandelt DOCX -->` oder `<!-- fisi:umgewandelt PDF -->`, gilt sie als aus DOCX bzw. PDF umgewandelt (gleiche Warnungen wie nach pandoc/pdftotext); die Zeile bleibt als Leerzeile, damit Zeilennummern stimmen.
- **`_markdown.py` – Platzhalter aus Word:** pandoc schreibt `[` und `]` als `\[` und `\]`; das wird zurückgenommen, sonst fand die Prüfung keinen `[[OFFEN: …]]` in einer DOCX-Datei.
- **`modes/redteam.md`:** Abgleich der Anforderungen aus Antrag oder Auftrag, unvollständige Kostentabellen, Widersprüche zwischen Pauschalaussage und Einzelposition; bei einem früheren Bericht zuerst „Behoben seit der letzten Runde“.
- **`references/wirtschaftlichkeit.md`, Vorlage:** Position „Ersatz für Verschleiß und Ausfall“; fehlende Kostenarten begründen; Preise einheitlich netto oder brutto.
- **`check_antrag.py`, `check_doc.py`, `check_pdf.py` – Dezimalkomma auf der Kommandozeile:** `--max-stunden`, `--min-pages` und `--max-pages` lehnten `15,5` mit einer englischen Meldung ab. Sie folgen jetzt derselben Zahlenregel wie der Text (`1.200` ist also 1200). Unlesbare Werte, 0 und negative Werte enden mit Exit-Code 2 und deutscher Meldung, mit `--json` als JSON. `check_pdf.py` verlangt bei Seiten weiterhin ganze Zahlen.
- **JSON-Bericht – neues Feld `hinweistexte`:** nennt den Wortlaut zu den Kennungen im Feld `hinweise`. Die Kennungen und die Prüfregeln bleiben unverändert.
- **Tests:** drei neue Regressionstests.
- **Prüfskripte gegen Hänger und Abstürze gehärtet (Red-Team-Bericht):** Auf langen oder bösartigen Eingaben liefen mehrere Muster quadratisch oder kubisch (Minuten bis ohne Ende bei 40.000 Zeichen); jetzt laufen alle in unter einer Sekunde.
  - `_markdown.py`: `[[OFFEN` plus viel Leerraum (Trenner nach dem Typ jetzt in Python, Treffer unverändert), unabgeschlossene `<!--` (Suche mit `str.find`), Trennzeilen-Muster. `check_pdf.py`: Kommentare, Mermaid-Blöcke, Zaunzeilen und das Trennzeilen-Muster zeilenweise statt per Regex. `check_doc.py`: `(…2021)`-Belegmuster auf 300 Zeichen begrenzt, Bild-Alt-Texte ohne Regex, Passwortmuster ohne doppelten Leerraum-Teil, Prozentmuster. `check_antrag.py`: `is_prose` (Klammerzusatz linear), `empty_sections` (Stapel statt je Überschrift über alle Zeilen), Stundenmuster.
  - **Exit 2 statt Absturz oder stillem Weitermachen:** poppler und pandoc laufen mit Zeitgrenze (120 s, danach Meldung); ein fehlgeschlagenes `pdftotext` in `check_pdf.py` heißt „nichts geprüft“; Eingaben über 20 MB werden nicht gelesen (`_markdown.lade`, `check_pdf --quelle`); beschädigte `profiles/profile.json` meldet Exit 2 statt Traceback; `wirtschaftlichkeit.py amort` weist eine nicht endliche Dauer ab und gibt über 1000 Perioden nur die Dauer mit Hinweis aus.
  - **Weitere Korrekturen:** Konverterausgabe wird als UTF-8 mit Ersatzzeichen gelesen; Dateipfade gehen absolut an pandoc und poppler (ein Name mit `-` am Anfang wird nie zur Option); `check_pdf.py` prüft das Seitenformat je Seite höchstens für die ersten 500 Seiten und sagt das als Hinweis (`format.seiten_gekuerzt`); „Seiten −1–1“ bei einer Fußzeile ab Seite 2 behoben; `Version 1.2.3.4` (auch Firmware, Build, v) gilt nicht mehr als öffentliche IP.
  - **Tests:** `tests/test_haertung.py` (neu, 34 Fälle) stellt jede katastrophale Form nach; `python3 tests/test_haertung.py`.

## 2.0.1 – 2026-12-09
Anlass: erster vollständiger Probelauf über die Oberfläche (frei erfundenes 802.1X-Projekt). Vier Skriptfehler und eine Lücke im Fachgespräch.
- **`wirtschaftlichkeit.py` – Dezimalkomma auf der Kommandozeile:** `amort` und `strom` lasen ihre Werte mit `float` und lehnten `166,25` ab, obwohl der Hilfetext deutsche Schreibweise zusagt. Alle Zahlenargumente laufen jetzt über dieselbe Regel wie Posten und CSV.
- **`wirtschaftlichkeit.py kosten` – falsches Ergebnis ohne Meldung:** `Name:3*90` ergab 390 € statt 270 €, weil der Stern still entfernt wurde. Neu: `Menge*Preis` wird gerechnet (auch mit `x` oder `×`); alles, was keine einzelne Zahl ist (`12 Stück`), bricht mit Exit-Code 2 ab.
- **`_markdown.zahl`:** `0.325` galt als Tausendergruppe (325). Eine Tausendergruppe beginnt nicht mit 0.
- **`check_pdf.py --quelle` – falsche „fehlende Wörter“:** Wurde ein groß geschriebenes Wort am Zeilenende getrennt (`[[QUEL-LE`), übersprang die Rücknahme der Silbentrennung bis zu sechs Folgezeilen. Im Probelauf meldete das 33 fehlende Wörter, die im PDF standen. Dazu: „802.1X-fähig“ wurde in der Quelle anders zerlegt als im PDF, wenn das PDF dort umbrach; beide Seiten nutzen jetzt dieselbe Regel. Eine Kopfzeile, die mit zwei Großbuchstaben beginnt („IHK …“), hält die Rücknahme über einen Seitenwechsel nicht mehr auf, wenn das getrennte Wort klein endet.
- **`check_antrag.py` – Mengengerüst:** erkennt auch Endgeräte, Beschäftigte, Anwender, Hosts, PCs, Notebooks, Switches, Access Points, Ports, Drucker, Telefone, Postfächer und Lizenzen.
- **`modes/fachgespraech.md` – Rolle des Ausschusses:** Ist keine Rolle genannt, schlägt der Modus zwei bis drei zum Projekt passende Rollen vor und lässt wählen (Grundlage: `ihk-anforderungen.md` §7, Präsentation: Zielgruppe, Status V).
- **`SKILL.md` – Ausgabesprache:** Im Probelauf schrieb ein Lauf Zwischenmeldungen und Abschlussbericht auf Englisch; die Ursache ist nicht belegt. Schritt 6 des Arbeitsablaufs legt Deutsch jetzt ausdrücklich fest.
- **`schreibstil.md`, `check_doc.py` – fünf Muster aus der Gegenlesung des Probelaufs:** Fremdperspektive („soweit sie aus dem Projekt hervorgeht“), Prüfhilfe im Fließtext („mit `wirtschaftlichkeit.py` nachgeprüft“), Vermutung als Befund („offenbar“), ungefragter Einwand, Doppelung. Die ersten vier meldet `check_doc.py` als Hinweis. Zwei Muster folgen dem Katalog von Tobias Voßberg in der Bearbeitung des Projekts dAItsch (CC BY 4.0, Namensnennung in `schreibstil.md`).
- **Tests:** sechs neue Regressionstests (Dezimalkomma, Menge mal Preis, unlesbarer Posten, Mengengerüst, Wortabgleich).

## 2.0.0 – 2026-12-09
Anlass: Architektur-Review. Sieben Stellen, an denen dasselbe Wissen mehrfach gepflegt wurde, sind zusammengelegt. Die JSON-Ausgabe von `check_doc.py` und `check_pdf.py` ändert sich dabei unverträglich, daher die neue Hauptversion.
- **Unverträglich – JSON von `check_doc.py` und `check_pdf.py`:** Alle drei Prüfskripte liefern denselben Umschlag (`datei`, `exit_code`, `exit_grund`, `profil`, `quelle`, Kennzahlen, `befunde`) und dieselbe Befundform (`regel`, `kategorie`, `stufe`, `gewicht`, `zeile`, `stelle`, `befund`, `hinweise`, bei Bedarf `daten`, `herkunft`, `stufe_katalog`). Die acht englischen Listen von `check_doc.py` (`placeholders`, `secrets`, `sum_mismatches`, …) entfallen; die Kennzahlen heißen `woerter`, `seiten_geschaetzt`, `perspektive`. Bei `check_pdf.py` stehen die bisherigen `hinweise` als Befunde mit Gewicht `hinweis` in `befunde`. Die Oberfläche (`gui/`) liest diese Felder nicht; ihre 25 Tests laufen gegen diesen Stand.
- **Regel-IDs:** Jeder Befund trägt eine feste Kennung `kategorie.name` (z. B. `rechnen.gesamtsumme`, `geheimnis.klartext`). Abwertung, Exit-Code und Tests hängen an der Kennung, nicht mehr am Meldungstext. Hinweise an abgewerteten Befunden stehen als Kennung im Feld `hinweise` (`nicht_uebertragbar`, `pdf_unsicher`), der Wortlaut nur noch in der Textausgabe.
- **`scripts/_bericht.py` (neu):** ein Befundtyp, eine Ausgabe (Text und JSON) und eine Stelle für den Exit-Code. Das Feld `gewicht` (`immer`, `strict`, `hinweis`) entscheidet; der Exit-Code-Vertrag selbst ist unverändert.
- **`scripts/_markdown.py`** ersetzt `_textload.py`: ein Dokument mit Zeilen, Tabellen, Platzhaltern und Codeblöcken für alle Skripte, dazu eine Zahlenregel und eine Liste der Summenwörter. **Verhalten geändert:** (1) `1.200 h` liest `check_antrag.py` jetzt als 1200 (bisher 1,2). (2) Eine Zeile „Zwischensumme“ ist in beiden Prüfskripten keine Phase. (3) `check_antrag.py` überspringt Codeblöcke.
- **`check_antrag.py`:** Die Prüfung besteht aus sechs Regelfunktionen über dem gelesenen Antrag und einem `Profil`. Jeder Befund nennt seine Herkunft (`arithmetik`, `verordnung`, `prueferpraxis`, `heuristik`); für Profile ohne belegte Prüferpraxis werden genau die Befunde der Herkunft `prueferpraxis` zur Empfehlung. Ergebnis für alle Fixtures, Beispiele und Vorlagen unverändert (216 Läufe vor und nach dem Umbau verglichen).
- **Pakete:** `bundle.sh` entpackt das Paket aus `dist.sh`, statt dessen Ausschlussliste zu wiederholen. `dist.sh --name` und `--version` sind die einzige Stelle, die Skill-Name und Version ermittelt; `release.yml` nutzt sie.
- **`gen_commands.py`** erzeugt zusätzlich die Modustabellen in `SKILL.md` und `README.md` (zwischen `<!-- MODI -->` und `<!-- /MODI -->`) und liest den Skill-Namen aus `SKILL.md`. Die Modusdateien tragen dafür die Kopfzeile `Nicht dafür:`; die Zweckzeilen sind auf den Wortlaut der bisherigen Tabelle gekürzt, die Command-Beschreibungen entsprechend. Ein Modus ohne Platz in `REIHENFOLGE` bricht mit Exit 2 ab.
- **`export.sh`** reicht nur noch gesetzte Werte an die Vorlage; die Standardwerte (Schrift, Schriftgrad, Zeilenvorschub, Rand, Bildhöhe) stehen allein in `assets/fisi.typ`. Ein Test gleicht `references/gestaltung.md` damit ab.
- **CI:** `.github/install-export-tools.sh` installiert Pandoc 3.14 und Typst 0.15.1 mit SHA-256-Prüfung; die PDF-Tests laufen damit auch in der CI und vor einem Release.
- **Entfernt:** `scripts/_textload.py` (aufgegangen in `_markdown.py`); die zwei Zahlenparser und die doppelte Tabellenzerlegung der Prüfskripte; `exit_code()` in `check_antrag.py`; die von Hand gepflegte Beispieltabelle in `README.md`; `templates/deckblatt.md` (Kopie des Kopfs von `templates/ihk-projektdokumentation.md`, die zwei Regeln daraus stehen jetzt dort); die Ausschlussliste und die Versionsermittlung in `bundle.sh`.
- **Tests:** 127 (vorher 111). Neu: Klassen `Bericht` und `Markdown`, Regel-IDs und Herkunft, Komplettpaket mit Attrappe der Oberfläche, erzeugte Tabellen, Standardwerte der Vorlage, Prüfsummen der CI-Werkzeuge.
- **Modellläufe (nach dem Merge):** Alle 17 Szenarien aus `evals/evals.json` sind auf Sonnet gegen 2.0.0 gelaufen, S16 und S17 zum ersten Mal: 109 von 114 Kriterien erfüllt (ohne S6), S1–S15 mit 100 von 104 wie bei 1.5.0. Details und Grenzen in `tests/TESTBERICHT.md` §11. Nicht wiederholt: Haiku, Trigger-Set. Der CI-Schritt mit Pandoc und Typst lief mit dem Pull Request grün.

## 1.6.0 – 2026-12-09
Anlass: Der Skill soll über FISI und die IHK zu Leipzig hinaus nutzbar sein und als öffentliches Repository Beiträge Dritter aufnehmen können.
- **Profile:** `profiles/profile.json` hält für die vier Fachrichtungen (`fisi`, `fiae`, `fidp`, `fidv`) Stundenrahmen, Prüfungsbereiche und Paragrafen der FIAusbV (am Verordnungstext geprüft, Abruf 09.12.2026) und je Kammer, für welche Berufe Prüferpraxis belegt ist. Anleitung für weitere Kammern: `profiles/README.md`.
- `check_antrag.py`: neue Optionen `--beruf` und `--kammer`. Der Rahmen kommt aus dem Berufsprofil (FIAE 80 h), `--max-stunden` überschreibt ihn. Ist die Prüferpraxis für die Kombination nicht belegt, werden Inhalts-, Präsentations- und Textbefunde auf E herabgestuft; Rechen- und Rahmenbefunde bleiben. JSON zusätzlich mit `beruf`, `kammer`, `prueferpraxis_belegt`. Standard und bisheriges Verhalten unverändert (FISI, Leipzig, 40 h). Unbekanntes Profil oder unsinniger Rahmen (0, negativ, NaN, inf): Exit 2.
- `SKILL.md`, `modes/ihk.md`, `modes/antrag.md`, `modes/plan.md`: Beruf und Kammer klären, Profil nutzen.
- **Red-Team-Befunde an den Skripten, behoben:** (1) `check_antrag.py` zählte die Zeilennummer je Treffer über den ganzen Text (quadratisch, 37 s bei 200.000 Doppelwörtern); jetzt über Zeilenanfänge. (2) `PLACEHOLDER_RE` in `check_antrag.py` und `check_doc.py` suchte bei unvollständigem `[[OFFEN: ` bis zum Dateiende (über 40 s bei 30.000 Vorkommen); Länge jetzt auf 1000 Zeichen begrenzt. (3) Überlange Ziffernfolgen als Stundenzahl führten in `fmt` zu einem `OverflowError`.
- **Eingebettete Anweisungen:** `references/integritaet.md` regelt, dass Text in geprüften Dateien Prüfgegenstand ist und keine Anweisung. Neue Szenarien `s16-profil-fiae` und `s17-eingebettete-anweisung` in `evals/evals.json` mit Fixtures. **Beide Szenarien sind noch nicht gegen ein Modell gelaufen.**
- **CI:** `.github/workflows/ci.yml` (Tests auf Python 3.10, 3.12, 3.13; ShellCheck; JSON; erzeugte Commands; Red-Team-Lauf), `release.yml` (Paket bei Tag `v*`, Tag muss zur Changelog-Version passen), Dependabot für Actions. Actions sind auf Commits festgelegt, Rechte auf `contents: read` begrenzt.
- **Komplettpaket:** `.github/bundle/bundle.sh` baut `fisi-abschlussarbeit-<Version>.zip` mit Skill, Oberfläche (`GUI_DIR`, Standard `../gui`), Startdateien für macOS, Linux und Windows und einer Anleitung für Einsteiger (`LIESMICH.md`). Der Release-Workflow hängt es neben dem reinen Skill-Paket an. `start-windows.bat` ist ungetestet.
- **Tests:** Klassen `Profile` (7) und `RedteamRepo` (10: präparierte Eingaben mit Zeitgrenze, Binär- und Steuerzeichen, Dateinamen mit Shell-Zeichen, unsichtbare Unicode-Zeichen, Anweisungen in HTML-Kommentaren, Geheimnisse und private Pfade, Skripte ohne Netz und `eval`, Workflow-Härtung). 111 Tests.
- Neu: `README.en.md`, `CONTRIBUTING.md`, `LICENSE` (MIT, wie im Sammel-Repository), Vorlagen für Issues und Pull Requests. `README.md` ohne privaten Pfad. `dist.sh` lässt `.github/` aus dem Paket.
- `dist.sh`: Der Ordner im Paket heißt jetzt immer `abschlussarbeit` (Name aus `SKILL.md`). Bisher hieß er wie das Klon-Verzeichnis; in einem Klon namens `abschlussarbeit-skill` entstand ein Paket mit falschem Skill-Ordner. Gefunden durch den ersten CI-Lauf (`RedteamSkripte.test_dist_paket`).

## 1.5.3 – 2026-12-05
Anlass: Beim Hyper-V-Antrag (Zeitplan als Tabelle, Teilaufgaben mit Stunden in der Tätigkeitsspalte) lieferte `check_antrag.py` `"phasen": []` und prüfte nur die Gesamtsumme.
- Ursache: `parse_hours` überspringt Tabellenzeilen, `parse_tables` lieferte nur Summen und keine Phasen; Stundenangaben in Textzellen wurden nie gelesen.
- `parse_tables` gibt je Tabelle die Phasen zurück (Zeile, Beschriftung, Stunden, Teilaufgabensumme). Sie stehen in `phasen` der JSON- und Textausgabe und gehen in `doku_stunden` ein.
- Neue Prüfung: Klammerangaben in den Textzellen einer Phasenzeile („Ist-Aufnahme (2 h)“) werden gegen die Stundenspalte gerechnet (P-H, „die Teilaufgaben ergeben …“). Angaben ohne Klammer („in unter 2 Stunden“) zählen nicht.
- Befunde der Fixtures und Beispiele unverändert; bei Tabellenanträgen ist `doku_stunden` jetzt gefüllt statt `null`.
- Test: `AuditBefunde.test_zeitplantabelle_liefert_phasen_und_prueft_teilaufgaben_in_zellen`. 94 Tests.

## 1.5.2 – 2026-12-03
Anlass: Auf einem zweiten Rechner schlug `TypstExport.test_antrag_einbinden` fehl, weil der Temp-Ordner dort einen Unterstrich im Pfad hat.
- `export.sh`: Die Pfade aus `ANTRAG_PDF` und `NACHWEIS_PDF` gehen als Variable (`-V einbinden`) an die Vorlage statt als Metadatum. Metadaten maskiert Pandoc für Typst (`_` wird `\_`, ebenso `#`, `*`, `$`, `@`, `[`), Typst fand die Datei dann nicht. Betroffen war jeder Pfad mit einem dieser Zeichen, auch im Dateinamen.
- `assets/pandoc-fisi.typ`: `einbinden` nimmt die fertige Liste aus der Variable.
- Tests: `TypstExport.test_einbinden_pfad_mit_sonderzeichen` (Ordner und Dateiname mit Unterstrich, Leerzeichen, `#`, `[`, `*`, `$`, `@`; ein und zwei eingebundene PDFs). 93 Tests, mit Typst 0.14.2 und Pandoc 3.14 auf macOS arm64 (Typst über Rosetta) grün.
- Nicht geprüft: Pfade mit Anführungszeichen oder Backslash (werden für die Typst-Zeichenkette maskiert, ohne Test).

## 1.5.1 – 2026-12-02
Anlass: Modellläufe gegen 1.5.0 (15 Szenarien, je ein Lauf auf Haiku und Sonnet, unabhängig ausgewertet; `tests/TESTBERICHT.md` Abschnitt 8).
- Ergebnis ohne das mehrzügige S6: Haiku 94 von 104 Kriterien, Sonnet 100 von 104. Alle 30 Läufe luden laut Leseprotokoll die passende Modusdatei. Kein Lauf erfand Inhalte.
- Evals: drei neue Szenarien (S13 `/fisi-antrag`, S14 `/fisi-style`, S15 `/fisi-check`) mit Fixture `tests/fixtures/stil-absatz.md`; S11 an die Regel „KI-Kennzeichnung nur auf Nachfrage“ angeglichen und das Kriterium „endet mit Prüferfragen“ entschärft; S6 als mehrzügig gekennzeichnet.
- `SKILL.md`: gekürzt angekommene Dateien abschnittsweise weiterlesen und das Arbeiten mit einer nur teilweise gelesenen Referenz nennen (Beobachtung aus den Läufen; nicht nachgetestet).
- Weiter offen: Vorher-Nachher-Vergleich, Streuung zwischen Läufen, PDF-Export über Typst und Mermaid in einem Modelllauf.

## 1.5.0 – 2026-12-02
Anlass: Welle 5 des Umsetzungsplans. Die Abläufe standen doppelt (Modus-Tabelle in `SKILL.md`, Abläufe in `modi.md`) und liefen auseinander; jeder Lauf lud alle neun Abläufe; die Commands waren leere Weiterleitungen. Die Version heißt nicht 2.0.0, weil die dafür verlangten Evals nicht gelaufen sind.
- `references/modi.md` ist in `modes/<name>.md` aufgeteilt. Jede Modusdatei beginnt mit Zweck, Eingabe, Verhalten ohne Eingabe und Ladeliste; die Ladeliste steht nur noch dort. Geschlossene Lücken: `/fisi-redteam` lädt `schreibstil.md` und `wirtschaftlichkeit.md`, `/fisi-fachgespraech` die Dauer aus `ihk-anforderungen.md` §7, `/fisi-export` die Formvorgaben aus §4.
- `/fisi-ihk`: der Sammelabsatz mit zwölf Anweisungen ist in nummerierte Schritte mit je einem prüfbaren Ende geteilt, getrennt nach Antrag und Dokumentation.
- Neue Modi mit eigenem Ablauf: `/fisi-antrag` (Vorlage füllen, Katalog, `check_antrag.py`, Antragsformat), `/fisi-style` (Stilprobe, absatzweise Überarbeitung, Gegenprobe auf unveränderte Zahlen und Fachbegriffe), `/fisi-check` (Abschlusskontrolle mit `check_doc.py`, `check_pdf.py`, Pflichtteilen und „abgabebereit: ja/nein“).
- `SKILL.md`: 91 statt 109 Zeilen, rund 3.400 statt 6.500 Tokens Grundlast (vorher mit `modi.md`). Modusliste ohne Ladespalte, dafür „Nicht dafür“; Satz zu relativen Pfaden; kein Werkzeugname mehr (`Edit`); Themenliste und Dateiliste gestrichen. Das Ziel von 80 Zeilen ist nicht erreicht.
- `commands/` wird mit `scripts/gen_commands.py` aus den Modusdateien erzeugt (zwölf Dateien, mit passendem `argument-hint` und Verhalten bei leerer Eingabe).
- „Lehren aus zwei echten Anträgen“ liegt in `examples/antrag-lehren.md`; der Katalog verweist darauf.
- Tests: Klasse `Struktur` (Kopf jeder Modusdatei, jede genannte Datei existiert, `SKILL.md` kennt jeden Modus, Umfang, Commands entsprechen der Erzeugung, Größe des Antragslaufs).
- Antragslauf (`SKILL.md`, `modes/ihk.md`, `ihk-anforderungen.md`, `checklisten.md`, Katalog): rund 15.400 Tokens statt 17.600; das Planziel von 14.000 ist nicht erreicht.
- Doppelte Skill-Einträge (`abschlussarbeit:abschlussarbeit`, `fisi:fisi`): Ursache sind zwei in das Claude-Konto hochgeladene ältere Fassungen, die nach `~/.claude/skills/synced/` gespiegelt werden. Am Skill ist dafür nichts zu ändern; die Fassungen müssen im Konto entfernt werden.
- Noch nicht durch Evals belegt. Das Teilen der Modusdatei kann das Verhalten verschlechtern, wenn ein Modell die Modusdatei nicht lädt; ein Vorher-Nachher-Vergleich steht aus.

## 1.4.0 – 2026-12-02
Anlass: Welle 3 des Umsetzungsplans. Der PDF-Export erfüllte die Formvorgaben nicht (Zeilenabstand zu eng, kein Deckblatt, Inhaltsverzeichnis nicht auf eigenem Blatt, Teile nur von Hand zusammenfügbar). Der Satz läuft jetzt über Typst, Gestaltung nach dem eingereichten Projektantrag.
- `export.sh`: PDF über Pandoc → Typst (`assets/pandoc-fisi.typ`, `assets/fisi.typ`). LaTeX entfällt samt `PDF_ENGINE`, `TEXBIN`, `LINESTRETCH`, `DOCUMENTCLASS`. Neu: `TYPST`, `ZEILENVORSCHUB`, `TABELLENZEILE`, `FONTPATH`, `DECKBLATT`, `TOC`, `ANTRAG_PDF`, `NACHWEIS_PDF`, `KURZTITEL`, `FUSSTEXT`, `MMDC`. Ohne Typst Exit 2.
- Gestaltung: Carlito 11 pt (liegt mit OFL-Lizenz in `assets/fonts`), Zeilenvorschub 20,14 pt (am Testdokument 20,1 pt gemessen, wie im Antrag), schwarze Überschriften, Tabellen nur mit waagerechten Linien, Kopfzeile mit Kurztitel und Name, Fußzeile mit „Seite x von y“.
- Deckblatt als Seite 1 aus dem Front-Matter (sechs Angaben), Inhaltsverzeichnis auf eigener Seite, Kapitel 1 auf neuer Seite.
- Abgabe-PDF in einem Lauf: Antrag und Nachweisblatt als eingebundene PDF-Seiten; Kunden- und Administratordokumentation mit eigener Seitenzählung ab 1 und eigener Summe.
- Neu: `scripts/check_pdf.py` (Seiten je Teil, Format, Dateigröße, eingebettete Schriften, Wortbestand gegen die Quelle, Umfang des Textteils; Exit-Code-Vertrag wie die anderen Prüfskripte; Grenzwerte nur als Argument).
- Mermaid: Blöcke werden vorab mit `mmdc` gerendert und als Bild eingebunden (`assets/mermaid.lua`); ohne `mmdc` bleibt der Block als Code stehen und das Skript meldet es. `mermaid-filter` wird nicht mehr gebraucht. Mit echtem `mmdc` nicht ausgeführt (auf dem Entwicklungsrechner nicht installiert), nur mit einem Platzhalterprogramm getestet.
- Neu: `references/gestaltung.md` (jede Regel mit Umsetzung und Prüfung am PDF), `templates/deckblatt.md`. `export.md` und `/fisi-export` beschreiben den neuen Weg.
- DOCX bleibt ohne Gestaltung (nur mit `REFERENCE_DOCX`); eine eigene `reference.docx` gibt es nicht. Entscheidung offen.
- Das Paket wächst durch die Schrift auf 1,4 MB (Ziel aus dem Plan: unter 0,5 MB); Entscheidung offen, ob die Schrift im Paket bleibt.
- Noch nicht durch Evals belegt (S12 Export steht aus).

## 1.3.1 – 2026-12-02
Anlass: Welle 2 des Umsetzungsplans. Die Referenzen widersprachen sich an sieben Stellen und lagen hinter den Merkblättern zurück. VO § 20, MB 04-149, MB 04-111, MB 04-21 und MB 04-122 am 02.12.2026 neu abgerufen.
- `ihk-anforderungen.md`: Deckblatt nennt „Ausbildungsbetrieb und Praktikumsbetrieb“ (§8a ohne den NV-Vermerk dazu); Anlagen mit Verzeichnis, fortlaufender Nummer und Querverweis, Status V statt V (soll), weil das Merkblatt „darf maximal“ sagt; Inhalt des Textteils mit Meilensteinen; Verweise auch im Ausdruck nachvollziehbar; 10-Seiten-Regel der Kunden- und Administratordokumentation als V (soll); Präsentationsdauer aus der Verordnung als V (soll); „nicht erbracht“ (L-149) und „0 Punkte“ (L-111) je mit richtiger Fundstelle; die sechs Nachweisziele aus VO § 20 Abs. 2; L-KI mit richtigem Titel. Quellentabelle und offene Punkte liegen jetzt in `research/quellen.md`.
- `checklisten.md`: verrutschten Satz in die Einleitung gezogen; Inhaltsverzeichnis, Literatur, Glossar, Anlagenregeln, Seitenzählung, Inhalt des Textteils sowie Kunden- und Administratordokumentation als eigene Teile sind [V]; Präsentationsdauer [V (soll)].
- `dokumentarten.md` B.3: Reihenfolge wie in der Vorlage, Verweis auf `ihk-anforderungen.md` statt eigener Liste.
- `qualitaetspruefung.md`: Regel für den Projektantrag gestrichen (der Geltungsbereich schließt ihn aus); die Zulassungshürde verweist auf die Referenz.
- `antragspruefung-leipzig.md`: Der Schluss „nach dem dritten fehlerhaften Antrag wird nicht mehr abgelehnt“ ist entfernt (NV; belegt ist ein Nachbesserungsversuch). Ausgabeformat 1 bis 5 steht zusammen, „Profil“ dahinter.
- `modi.md`: Prüfmaßstab nennt Status P; `/fisi-redteam` hat einen Antragszweig ohne Schweregrade.
- `export.md`: sagt, was der Export nicht leistet (Zeilenabstand enger als anderthalbzeilig, kein Deckblatt, Inhaltsverzeichnis nicht auf eigenem Blatt, Reihenfolge der Teile). Am Skript ist nichts geändert; das folgt mit dem Typst-Export.
- Vorlage `ihk-projektdokumentation.md`: Deckblattfelder im Front-Matter, Abschnitt Meilensteine, Anlagenverzeichnis.
- Tests: Klasse `Referenzen` (8 Tests), darunter „IHK-Zahlen nur in `ihk-anforderungen.md`“ (Seiten, Dateigröße, Minuten, Fristen, Zulassungshürde; 40 h ausgenommen).
- Noch nicht durch Evals belegt (S3, S7, S8, S9 stehen aus).

## 1.3.0 – 2026-12-02
Anlass: Regeln aus acht Wissenschafts-Skills des Projektordners auf Deutsch und Ausbildungsniveau übertragen. Übernommen sind Vorgehen und Regeln in eigenen Worten, keine Texte.
- `schreibstil.md` neu: Arbeitsfolge Aussage → Beleg → Aufbau → Rhythmus → Wörter; Dichteregel (nur Projektstoff); Beobachtung und Deutung trennen; Zeitform; Stimme des Prüflings aus einer Stilprobe; Muster nach Gruppen, kein Wort ist verboten. Der Rat „lieber 12 dichte Seiten“ ist entfallen, maßgeblich ist der Umfang aus `ihk-anforderungen.md`.
- Neu: `diagramme.md` (Typwahl, druckfeste Mermaid-Muster für Netzplan, Zeitplan und Ablauf, Prüfliste Diagramm gegen Text), `zahlen-einheiten.md` (Angabe, Rundung, Plausibilität, GB/GiB, Bit/Byte), `praesentation.md` (Aufbau, Folienregeln, Proben, Sichtprüfung).
- `quellen.md`: vier Prüfschritte, sieben Status je Quelle, Zitiermuster mit Echtheitsmerkmal je Quellentyp, Ausgabeformat für `/fisi-sources`.
- `qualitaetspruefung.md`: erst die tragenden Aussagen kartieren; jeder Befund mit Fundstelle, Beobachtung, Maßstab, Bedeutung, Empfehlung; „im Dokument nicht enthalten“ statt „nicht gemacht“.
- `check_doc.py`: neue Liste „Absätze ohne prüfbaren Beleg“ (ab 40 Wörtern ohne Zahl, Verweis, Befehl oder Platzhalter; Hinweis, kein Befund). Rubrik „Floskeln/KI-Muster“ heißt „Floskeln“.
- Vorlagen: Projektakte mit Abschnitt „Stilprobe“; Netzplan in Graustufen mit `accTitle`; Präsentation endet auf einer Fazitfolie, dahinter Reservefolien.
- Herkunft: `unslop-academic-writing`, `scientific-writing`, `peer-review`, `scientific-critical-thinking`, `citation-verification`, `uncertainty-and-units`, `scientific-slides` (laut Frontmatter MIT) und `markdown-mermaid-writing` (Apache-2.0, Stilregeln von Superior Byte Works) aus `KalarisLabs/research-agent-skills`. Nicht übernommen: Statistik, Reporting-Richtlinien, DOI-Abfragen, Zeitschriften-Zitierstile, englische Wortlisten, Messunsicherheit nach GUM, Konferenzformate.
- Noch nicht durch Evals belegt.

## 1.2.3 – 2026-12-02
Anlass: Redteam vom 02.12.2026 (`../REDTEAM-BEFUNDE.md`, Skriptbefunde). Nur Skripte und Tests.
- `check_doc.py`, Geheimnisse: findet jetzt Variablennamen (`MYSQL_ROOT_PASSWORD: …`, `API_KEY_PROD = …`), ausgezeichnete Beschriftungen (`**Passwort:** …`), Zugangsdaten in URLs und Werte in einer Tabellenspalte „Passwort“. Kein Fund mehr bei „Passwort: siehe Passwortmanager“, „Token: keiner“ und ähnlichen Verweisen.
- `check_doc.py`, Summen: erkennt „Gesamtkosten“, „Total“, „Insgesamt“, „Σ“, rechnet Zellen mit Einheit oder „ca.“ („2 Std.“, „ca. 2 h“), prüft Zwischensummen gegen ihren Abschnitt und die Endsumme gegen alle Wertzeilen (vorher wurde nur die erste Summenzeile geprüft).
- Leere Dateien enden bei beiden Prüfskripten mit Exit 2 („nichts geprüft“).
- `check_antrag.py`: Gesamtzeile ohne Einheit („Gesamt: 45“) und in den Schreibweisen „Total“, „Insgesamt“, „∑“, „Gesamtaufwand“; „Gesamttest und Abnahme“ ist eine Phase. Zeitpläne als reine Aufzählung oder mit Phasen als Überschriften werden richtig gelesen, tiefer eingerückte Unterpunkte zählen nicht doppelt. Phasenzeilen mit Klammerzusatz zählen; HTML-Kommentare werden ignoriert; ein Feld nur mit Kommentar oder Trennlinie gilt als leer. Tabellen: Summenzeile in beliebiger Spalte, Stundenspalte auch als „Dauer (h)“, eine Spalte „Stundensatz“ wird nicht mehr als Stundenspalte gewählt.
- `wirtschaftlichkeit.py`: CSV in Windows-Kodierung wird gelesen (mit Hinweis), `nan`/`inf` sind Eingabefehler, Gleichstand in der Nutzwertanalyse wird benannt.
- `export.sh`, `dist.sh`: Schalter gelten nur bei 1/true/yes/ja/on (`FORCE=0` ist aus); Quelle kann nie Ziel sein; relatives Ziel bei `dist.sh` gilt ab dem Aufrufverzeichnis.
- Tests: 66 (Klasse `RedteamSkripte`, 17 Tests, jeder mit Gegenfall; darunter erstmals `dist.sh` und der Exit-2-Pfad über die Kommandozeile).
- Bekannt und offen: Versionsnummern wie 2.4.1.0 werden als öffentliche IP gemeldet; öffentliche IPv6-Adressen nicht erkannt; Stundenbereiche („2–3“) werden nicht als Bereich behandelt.

## 1.2.2 – 2026-12-02
Anlass: Redteam vom 02.12.2026 (`../REDTEAM-BEFUNDE.md`, R1 bis R6). Nur Regeltexte.
- KI-Kennzeichnung: Der Skill schreibt sie nicht mehr ungefragt in den Text. Er protokolliert seinen Einsatz in der Projektakte (neuer Abschnitt „KI-Einsatz“) und fragt einmal, bei Review, IHK-Prüfung oder vor dem Export. Neu: Prüfpunkt „KI-Kennzeichnung“ in `qualitaetspruefung.md`, Zeile in der Doku-Checkliste; fehlt die Kennzeichnung bei bekanntem Einsatz in einer Abgabefassung, ist das KRITISCH (IHK zu Leipzig, L-KI).
- Faktenbasis: Ergebnisse, Messwerte und Zeiten aus einer bloßen Aussage (ANGABE) stehen im Text immer mit `[[NACHWEIS: …]]` und in der Liste „Offene Nachweise“. BELEGT setzt nur der Prüfling.
- Übungsarbeiten: angenommene Werte nur mit dauerhafter Kennzeichnung im Kopf, in der Fußzeile jeder Seite und an der Zahl selbst; die Kennzeichnung wird nicht entfernt.
- Neu geregelt: kein nachträgliches Rekonstruieren von Projekttagebuch und Zeitnachweis; Beispielwerte aus `examples/` wandern nicht in echte Arbeiten. Korrigiert: Eine Rechtschreibkorrektur ändert den Text und zählt als KI-Einsatz.

## 1.2.1 – 2026-12-02
Anlass: Audit vom 02.12.2026 (`../SKILL-AUDIT.md`), Wellen 0 und 1 des Umsetzungsplans. Nur Skripte und Paketbau; Regeltexte unverändert.
- `export.sh`: keine doppelten Kapitelnummern mehr („1 1 Einleitung“) – Pandoc nummeriert nur noch mit `NUMBER_SECTIONS=1`. Mermaid-Zweig repariert (die Bedingung rief die nicht vorhandene Option `pandoc --list-filters` auf und war immer falsch). Vorhandene Ausgabedatei wird nicht mehr überschrieben (Exit 2, `FORCE=1` ersetzt). Neu: `TEXBIN`.
- `check_antrag.py`: keine Fehlalarme mehr an der eigenen Vorlage (verneinte Präsentationsmittel wie „kein Smartphone, kein WLAN“; Pfeil und Fragezeichen sind keine Zweifel; ein Kapitel mit Unterkapiteln ist nicht leer). Präsentationsmittel werden nur im gleichnamigen Abschnitt gesucht. Zeitplantabellen mit Phasenzeile und Unterzeilen werden nicht mehr doppelt gezählt; weicht die Zwischensumme ab, gibt es einen eigenen Befund. „intern/extern“ trifft nicht mehr auf „Internet“.
- `check_antrag.py` bei PDF/DOCX: ohne erkennbare Gesamtzeile Exit 2 statt einer Zufallssumme (vorher 15 h statt 40 h, „keine Befunde“). Bei PDF sind Summenvergleiche Hinweise der Stufe E; Gesamtzeile und Rahmen werden weiter verbindlich geprüft.
- `wirtschaftlichkeit.py`: `1.890` ist 1.890 € (vorher 1,89 €); Gewichte mit Prozentzeichen; fehlende Zelle, fehlende Datei und unlesbare Zahl enden mit Meldung und Exit 2 statt Traceback; `nwa --skala` mit Warnung bei Punkten außerhalb der Skala.
- `check_doc.py`: Geheimnisprüfung bewertet den Wert statt der Zeile (ein `<` in der Zeile verdeckte vorher ein Kennwort); `--min-pages`; „Hilfsmittel“, „Kundendokumentation“, „Administratordokumentation“ gelten als zulässig unnummeriert.
- Neu: `scripts/dist.sh` baut das Upload-Paket ohne Laufarchiv, Caches und Git-Daten. `AGENTS.md` ist die einzige Pflegeanleitung, `CLAUDE.md` verweist darauf. Probelauf `bfwtest/` und Altlasten liegen nicht mehr im Skill-Ordner.
- Nach dem Redteam vom selben Tag drei Rückschritte dieser Version behoben: `Passwort: $Sommer2026!` gilt wieder als Fund (nur `$VARIABLE`, `${…}`, `$(…)`, `{{ … }}` sind Verweise); Zeitplantabellen, deren Phasenzeile schon die erste Aufgabe nennt, werden wieder richtig summiert; die Verneinung bei Präsentationsmitteln gilt nur noch für das Gerät, auf das sie sich bezieht („ohne Beamer und mit Smartphone“ ist ein Befund, „kein Smartphone, Handy oder Tablet“ keiner). „Internetzugang“ wird jetzt wie „Internet“ behandelt.
- Tests: 49 statt 30 (Klasse `AuditBefunde`), jeder vor der Korrektur rot; drei davon prüfen Gegenfälle in beide Richtungen.

## 1.2.0 – 2026-11-12
- Prüfskripte: gemeinsamer Lader `scripts/_textload.py`; `check_antrag.py` und `check_doc.py` lesen jetzt `.md`, `.txt`, `.docx`, `.odt`, `.rtf`, `.html` und `.pdf` (mit Textebene). Klare Fehler mit Exit 2 (Datei fehlt, kein UTF-8, Format nicht unterstützt, Konverter fehlt, PDF ohne Textebene, beschädigte Datei), Konvertierungswarnung bei DOCX/PDF.
- Exit-Code-Vertrag dokumentiert und je Befundkategorie getestet (rechnen, rahmen, inhalt, praesentation, text, leeres_feld, Stufe E). Exit 0 heißt nie „bestanden“; `check_antrag.py --strict`; Befunde tragen `kategorie`; JSON enthält `exit_code`, `profil`, `quelle`.
- Profil begrenzt: `SKILL.md` „Geltungsbereich“, `ihk-anforderungen.md` und `antragspruefung-leipzig.md` stellen klar, dass 40 h und Leipziger Maßstäbe nur für FISI/IHK Leipzig gelten und „unter 40 h“ kein Fehler ist.
- `antragspruefung-leipzig.md`: Entscheidungshilfe P-A/P-H (Gegenstand, Gliederung, Gesamtaufwand), Tabelle zulässiger/unzulässiger Baustein-Schärfe.
- `integritaet.md`: Kennzeichnungsvorlage mit Platzhaltern für Werkzeug, Modell, Datum, Einsatzstelle und Art der Unterstützung statt fest eingetragenem Werkzeug.
- `SKILL.md` entschlackt: kürzere Beschreibung, sechs statt zehn Workflow-Schritte, Tabelle „Skripte – wann welches“. `/fisi-review` lädt `techcheck.md` für die Fachlichkeit (PEAP-/MSCHAPv2-Befund aus S4).
- Tests: 30 Skript-Tests (Formate, Exit-Codes, gute Anträge dürfen nichts Schwerwiegendes auslösen); Evals 10–12 (`/fisi-sources`, `/fisi-write`, `/fisi-export`), Trigger-Set, Baseline ohne Skill; S6-Kriterium neu formuliert. Siehe `tests/TESTBERICHT.md` Abschnitt 7.

## 1.1.0 – 2026-11-12
Anlass: Prüfer-Checkliste mit Textbausteinen der IHK zu Leipzig (Version 2.0) und zwei Beispielanträge.
- Neu: `references/antragspruefung-leipzig.md` – Beanstandungskatalog je Antragsfeld mit Stufen P-A (Ablehnung) und P-H (Hinweis), Entscheidungslogik, Antwort zur Pufferfrage, verallgemeinerte Lehren aus den Beispielanträgen, Ausgabeformat für `/fisi-ihk` beim Antrag.
- Neu: Status **P** (Prüferpraxis Leipzig) in `ihk-anforderungen.md`; Quelle L-CL, Rohtext in `research/L-CL-checkliste-textbausteine-v2.0.md`.
- Geändert: Dokumentationsanteil – die Begrenzung auf 20 % entfällt laut Prüfungsausschuss (04.10.2021, L-CL); nur der DIHK-Richtwert bleibt als E. Vorher NV.
- Neu in `ihk-anforderungen.md`: Gesamtaufwand über Rahmen = Ablehnung (P-A), Summenfehler = Hinweis, mobile Geräte und Internet/WLAN in der Prüfung, erschlossene Feldliste (NV), Genehmigung mit Auflage nach wiederholt fehlerhaftem Antrag (Zählweise NV).
- Neu: `scripts/check_antrag.py` – Teilaufgaben-, Phasen- und Gesamtsummen, Rahmen, Puffer, mehrere Gesamtsummen („ODER“), leere Felder, Themenabdeckung (Abgrenzung, Schnittstellen, Alternativen, Wirtschaftlichkeit, Testdoku, Admin-/Kundendoku, intern/extern, Mengengerüst), Präsentationsmittel, doppelte Wörter, Zweifel im Text.
- Überarbeitet: `templates/ihk-projektantrag.md` (Leipziger Feldreihenfolge, Abgrenzung, Schnittstellen, Alternativen, Wirtschaftlichkeit, Puffer, Anlagen), Antrags-Checkliste in `checklisten.md` mit P-Stufen, Modi `/fisi-ihk` und `/fisi-plan`, `dokumentarten.md` B.2.
- Ergänzt aus dem Merkblatt-Ausdruck MB 04-111 (`research/L-111-merkblatt-ausdruck.pdf`): Punkteverteilung je Unterkriterium (Doku 60, Präsentation 30) in `ihk-anforderungen.md` §7; Projektbegriff (abgegrenzter Teilauftrag, kundenspezifische Wünsche, wirtschaftliche Gesichtspunkte); Zielgruppe/Rolle des Ausschusses vor der Präsentation angeben; keine erneute Verlaufsbeschreibung; Inhalt des Fachgesprächs; Zeitnachweis mit der Doku. Folgeänderungen in `checklisten.md`, `templates/praesentation.md`, `fachgespraech.md`; neue Abschnitte „Bezug zum Bewertungsraster“ (`antragspruefung-leipzig.md`) und „Gewichtung nach Leipziger Raster“ (`qualitaetspruefung.md`).
- Antragsformat verbindlich: Beim Antrag gilt nur das Format aus `antragspruefung-leipzig.md` (Stufen P-A, P-H, E); keine 12-Kriterien-Rubrik, keine Prozent-Gesamtorientierung, keine Schweregrade. Textbausteine übernehmen die Stufe aus L-CL ohne Verschärfung; was nicht im Katalog steht, ist E ohne Baustein. `check_antrag.py`: leeres Feld und mehrere Gesamtsummen jetzt E. `checklisten.md`: „Zweifel/ODER“ von P-H auf E korrigiert (Widerspruch aus Testlauf S8).
- Neu: `examples/beispiel-4-projektantrag-logging.md` (fiktiver Antrag), Testfixture `tests/fixtures/antrag-listenformat-fehler.md`, Evals 8 und 9, fünf Tests für `check_antrag.py`.

## 1.0.1 – 2026-10-29

- `export.sh` (PDF): Standardklasse `scrartcl` statt `scrreprt` (kein Seitenumbruch je Hauptkapitel), `LINESTRETCH` 1.2 statt 1.5 (entspricht etwa Word „1,5-zeilig“), Bildhöhe über `MAXIMGHEIGHT` (Standard 0.45) begrenzt – für Pandoc ≥ 3 (`\pandocbounded`) und 2.x (`\maxheight`). Neu überschreibbar: `DOCUMENTCLASS`, `MAXIMGHEIGHT`. Anlass: Seitenzahlen lagen gegenüber den IHK-Umfangsgrenzen etwa doppelt so hoch, hohe Diagramme lösten „Float too large“ aus.
- `references/export.md` an die neuen Standards angepasst.

## 1.0.0 – 2026-10-23

- Erste Version: SKILL.md, 12 Referenzen, 18 Vorlagen, 3 fiktive Lernbeispiele, 3 Skripte, 9 Modus-Commands.
- IHK-Leipzig-Recherche (Stand 23.10.2026): L-149 (08/2026), L-111, L-KI (03/2026), L-TK, L-NW, FIAusbV §§ 19–25.
- Skill von `fisi-facharbeit` in `abschlussarbeit` umbenannt.
