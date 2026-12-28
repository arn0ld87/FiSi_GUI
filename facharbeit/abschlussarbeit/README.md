# Skill `abschlussarbeit`

[![CI](https://github.com/arn0ld87/FiSi_GUI/actions/workflows/ci.yml/badge.svg)](https://github.com/arn0ld87/FiSi_GUI/actions/workflows/ci.yml) · [English overview](README.en.md) · [Mitmachen](CONTRIBUTING.md)

Begleiter für Fachinformatiker/-innen Systemintegration (Ausbildung und Umschulung, AO 2020) bei schulischen Facharbeiten, dem IHK-Abschlussprojekt und technischen Dokumentationen. Vorgaben sind für 17 IHKs hinterlegt; welche gilt, legst Du fest.

Der Skill ist ein Arbeits-, Lern- und Review-Assistent. Projekte erfindet er nicht.

## Installation

**Claude Code (persönlich, alle Projekte):**

```bash
git clone https://github.com/arn0ld87/FiSi_GUI.git
cd FiSi_GUI/facharbeit/abschlussarbeit
ln -s "$(pwd)" ~/.claude/skills/abschlussarbeit
# optional: die Modi als echte Slash-Commands
mkdir -p ~/.claude/commands && cp commands/*.md ~/.claude/commands/
```

**Nur für ein Projekt:** den Ordner nach `<projekt>/.claude/skills/abschlussarbeit` kopieren, die Commands nach `<projekt>/.claude/commands/`.

**Claude.ai (Skills hochladen):** das Paket mit `scripts/dist.sh` bauen (schreibt `../abschlussarbeit-<Version>.zip` ohne Laufarchiv, Caches und Git-Daten) und unter Einstellungen → Skills hochladen. Die Skripte brauchen dort die Code-Ausführung; Slash-Commands gibt es auf Claude.ai nicht, die Modi werden per Text aufgerufen („/fisi-review …“ oder „prüf meine Doku“).

**Voraussetzungen:**

| Für | Benötigt |
|---|---|
| Skripte | Python 3.10 oder neuer, nur Standardbibliothek |
| DOCX/ODT als Prüfeingabe | Pandoc |
| PDF als Prüfeingabe (nur mit Textebene) | `pdftotext` aus poppler (`brew install poppler`) |
| DOCX- und HTML-Export | Pandoc |
| PDF-Export | zusätzlich Typst ab 0.14 (liegt es nicht im `PATH`: `TYPST=/pfad/zu/typst`); die Schrift Carlito liegt in `assets/fonts` bei; für das Einbinden von Antrag und Nachweisblatt sowie für `check_pdf.py` poppler (`pdfinfo`, `pdftotext`, `pdffonts`); für Mermaid-Diagramme `mmdc` |
| Gerenderte Diagramme (optional) | mermaid-cli |

## Nutzung

Der Skill springt bei Anliegen wie „Projektantrag prüfen“, „Facharbeit über VLANs planen“ oder „Fachgespräch üben“ an.

<!-- MODI -->
| Aufruf | Zweck |
|---|---|
| `/fisi-plan [Thema, Idee oder Notizen]` | Thema, Projektidee, Machbarkeit, Gliederung, Zeitplan |
| `/fisi-antrag [Notizen, Projektakte oder vorhandener Antrag]` | Projektantrag aufsetzen oder überarbeiten und gegen die Vorgaben prüfen |
| `/fisi-write [Abschnitt und Datei oder Notizen]` | Einen Abschnitt aus den Fakten des Prüflings erarbeiten |
| `/fisi-style <datei oder eingefügter Absatz>` | Vorhandenen Text sprachlich überarbeiten, Fakten unverändert |
| `/fisi-ihk <antrag oder doku: .md, .docx, .odt, .pdf>` | Antrag oder Doku gegen die IHK-Vorgaben prüfen |
| `/fisi-techcheck <datei oder eingefügter Abschnitt>` | Technische Aussagen, Konfigurationen, Rechnungen, Architektur |
| `/fisi-review <doku: .md, .docx, .odt, .pdf>` | Fachliches und formales Review einer Dokumentation |
| `/fisi-redteam <antrag oder doku>` | Besonders kritisch: Widersprüche und Nachfragen |
| `/fisi-check <doku.md> [doku.pdf]` | Abschlusskontrolle vor der Abgabe, „abgabebereit: ja/nein“ |
| `/fisi-praesentation <doku oder projektakte> [Folien als .pdf oder .md] [Rolle des Ausschusses]` | Präsentation planen und Folien gegen das Raster prüfen |
| `/fisi-fachgespraech <doku, projektakte oder kurze Beschreibung ohne Namen> [Rolle des Ausschusses]` | Begründen im Fachgespräch üben, Antworten bewerten |
| `/fisi-sources <datei oder Quellenliste>` | Quellen, Zitate, Aktualität |
| `/fisi-export <datei.md> [pdf\|docx\|html]` | PDF, DOCX, HTML erzeugen; Abgabe-PDF bauen und prüfen |
<!-- /MODI -->

**Typischer Ablauf beim IHK-Projekt:**

1. `/fisi-plan`: Projektfähigkeit prüfen und eine Projektakte anlegen.
2. Antrag schreiben, dann mit `/fisi-ihk` prüfen.
3. Während der Durchführung `templates/projekttagebuch.md` führen und Nachweise sofort sichern.
4. Doku abschnittsweise mit `/fisi-write` erarbeiten.
5. Prüfen mit `/fisi-techcheck`, dann `/fisi-review`, dann `/fisi-redteam`.
6. `/fisi-export` ausführen und die Teile in der Reihenfolge Deiner Kammer zusammensetzen.
7. Mit `/fisi-fachgespraech` mehrmals üben.

Die Skripte lassen sich auch direkt aufrufen:

```bash
python3 scripts/check_antrag.py antrag.md --kammer leipzig   # Kammer ist Pflicht; Stundensummen, Rahmen, Puffer, Themenabdeckung (auch .docx/.pdf)
python3 scripts/check_doc.py doku.md --min-pages 15 --max-pages 25
python3 scripts/wirtschaftlichkeit.py amort --investition 3710 --einsparung 385 --laufend 14.02
python3 scripts/wirtschaftlichkeit.py nwa nwa.csv
scripts/export.sh doku.md pdf
python3 scripts/gen_commands.py --check   # commands/ und Modustabellen gegen modes/ prüfen
```

## Prüfskripte: Formate und Exit-Codes

`check_antrag.py` und `check_doc.py` lesen `.md`/`.txt` direkt, `.docx`/`.odt`/`.rtf`/`.html` über Pandoc und `.pdf` über `pdftotext` (nur mit Textebene; Scans werden abgelehnt). Bei konvertierten Formaten warnt die Ausgabe: Tabellen, Spalten, Layout und Seitenzahlen können verloren gehen; Summenbefunde am Original gegenprüfen. Stundenangaben in PDFs brauchen eine Einheit (h, Std., Stunden). Bei PDF-Eingabe meldet `check_antrag.py` Summenvergleiche nur als Hinweis (Stufe E) und prüft verbindlich allein Gesamtzeile und Rahmen; die Rechenprüfung gehört an die Markdown- oder DOCX-Quelle. `wirtschaftlichkeit.py` endet bei nicht lesbarer Eingabe mit Exit 2 und rechnet dann nichts.

| Exit | `check_antrag.py` | `check_doc.py` |
|---|---|---|
| 0 | kein Rechen-/Rahmenbefund. **Nicht** „Antrag bestanden“ | Lauf erfolgreich. **Nicht** „abgabefertig“ |
| 1 | Rechen- oder Rahmenbefund (Summenfehler, Rahmen überschritten, keine Stunden erkannt); mit `--strict` auch jeder Befund der Stufen P-A, P-H, V (Inhalt, Präsentationsmittel, Textfehler). Stufe E nie | nur mit `--strict`: offene Platzhalter oder mögliche Geheimnisse |
| 2 | keine Kammer angegeben oder Eingabe-/Umgebungsfehler: nichts geprüft. Auch: PDF/DOCX ohne erkennbare Gesamtzeile | wie links |

Der Vertrag ist für jede Befundkategorie in `tests/test_scripts.py` getestet. Profil von `check_antrag.py`: `--kammer <key>` aus `profiles/profile.json` ist Pflicht, für eine Kammer ohne Profil `allgemein`; ohne Angabe endet das Skript mit Exit 2. Beruf ist ohne Angabe FISI mit Rahmen 40 h, andere über `--beruf fisi|fiae|fidp|fidv`; `--max-stunden` überschreibt den Rahmen. Weniger als der Rahmen ist nur dort ein Befund, wo die Kammer eine Untergrenze vorgibt.

## Profile: Fachrichtung und Kammer

Der Skill trennt, was bundesweit gilt, von dem, was eine Kammer festlegt (`profiles/profile.json`, Anleitung in `profiles/README.md`).

| Ebene | Inhalt | Stand |
|---|---|---|
| Beruf | Stundenrahmen, Prüfungsbereiche, Gewichtung, Paragrafen aus der FIAusbV 2020 | alle vier Fachrichtungen am Verordnungstext geprüft: Systemintegration (40 h), Anwendungsentwicklung (80 h), Daten- und Prozessanalyse (40 h), Digitale Vernetzung (40 h) |
| Kammer | Seitenvorgaben, Fristen, Formvorgaben, Bewertungsraster, Beanstandungspraxis der Prüfer | 17 Kammern (`references/kammer-<key>.md`), nur für Systemintegration; Prüferpraxis nur für Leipzig belegt |

Für alle 17 Kammern ist die Prüfungsordnung mit Fassung und Link hinterlegt (Stand 26.12.2026). `references/pruefungsordnung.md` trennt, was darin fest geregelt ist und was der Prüfungsausschuss entscheidet. Der Skill sagt weder Genehmigung noch Note noch Prüfungsfragen voraus.

Die Kammer wird immer von Hand festgelegt und als Schlüssel gespeichert, nie aus dem Text erraten. Jede Prüfung nutzt nur die Datei dieser Kammer; Werte anderer Kammern kommen nicht vor. Ohne passendes Profil (`allgemein`) gilt nur die Verordnung, Kammerwerte sind nicht verifiziert. Weitere Kammern sind willkommen: [CONTRIBUTING.md](CONTRIBUTING.md).

**Bewertungsraster:** `/fisi-review`, `/fisi-redteam` und `/fisi-ihk` (Dokumentation) ordnen Befunde nach dem Raster der Kammer und nennen es unter „Grundlage“. Es ergibt keine Note.

| Kammer (FISI) | Raster |
|---|---|
| Leipzig, Dortmund, Frankfurt am Main, Hannover, Koblenz, Nord Westfalen | eigene Gewichte |
| Berlin, Hamburg, Nürnberg, Stuttgart | nur Kriterien ohne Gewichte, Befunde nur nach Schweregrad |
| alle anderen und andere Fachrichtungen | Muster von BIBB und DIHK, nur Empfehlung (E) |

```bash
python3 scripts/check_antrag.py antrag.md --beruf fiae --kammer allgemein
```

## Aufbau

```
SKILL.md                 Einstieg: Grundsätze, Ablauf, Modus-Tabelle
modes/                   ein Ablauf je Modus, beginnt mit Zweck, Eingabe, Ladeliste
references/              nur bei Bedarf geladen
  ihk-anforderungen.md   was für alle Kammern gilt: Verordnung, Status-Legende, Bewertung
  pruefungsordnung.md   Was alle 17 Prüfungsordnungen fest regeln, was der Ausschuss entscheidet
  kammer-<key>.md        Vorgaben, Bewertungsraster und Prüfungsordnung je Kammer mit Status und Quellen
  antragspruefung.md     Prüffragen, Puffer-Regel und Berichtsformat für den Antrag, alle Kammern
  antragspruefung-leipzig.md  Beanstandungskatalog der Leipziger Prüfer, nur für die IHK zu Leipzig
  dokumentarten.md       Struktur und Qualitätsregeln für die Arten A–D
  qualitaetspruefung.md  12-Kriterien-Rubrik, Wahl des Bewertungsrasters, Schweregrade, Berichtsformat
  techcheck.md           Prüfregeln und typische Fachfehler
  wirtschaftlichkeit.md  Rechenwege (Kosten, Amortisation, TCO, NWA)
  fachgespraech.md       Simulation, Fragenkatalog, Bewertungsskala, Themenabdeckung
  podcast.md             Folgen des IT-Berufe-Podcasts zum Nachhören, nur Links (E)
  schreibstil.md         Zielbild, Aussage und Beleg je Absatz, Stimme des Prüflings, Muster ohne Inhalt
  integritaet.md         Eigenleistung, KI-Kennzeichnung, Erfindungsverbot
  quellen.md             Quellenrangfolge, Prüfschritte, Status je Quelle, Zitiermuster
  diagramme.md           Mermaid-Regeln, druckfeste Muster, Prüfliste Diagramm gegen Text
  zahlen-einheiten.md    Schreibweise, Rundung und Plausibilität von Messwerten und Beträgen
  praesentation.md       Aufbau, Folienregeln, Proben, Sichtprüfung
  checklisten.md         Antrag, Doku, Präsentation, Facharbeit, technische Doku
  export.md              Pandoc-Export
templates/               18 ausfüllbare Vorlagen (Übersicht: templates/README.md)
examples/                vier fiktive Lernbeispiele (Backup, Netzsegmentierung, Ansible, Projektantrag); antrag-lehren.md: verallgemeinerte Lehren aus zwei echten Anträgen
scripts/                 check_doc.py, check_antrag.py, check_pdf.py (gemeinsam: Dokument _markdown.py, Befund und Ausgabe _bericht.py), wirtschaftlichkeit.py, export.sh (prüft vorab mit check_ressourcen.py, ob alle Bilder da sind), gen_commands.py
commands/                Slash-Commands für die 13 Modi, erzeugt von `scripts/gen_commands.py`, nicht von Hand ändern
research/                Rohrecherche IHK/VO mit URLs und Zitaten (23.10.2026); Prüferaussagen zum Fachgespräch und Vergleich der 17 Prüfungsordnungen (26.12.2026)
evals/evals.json         Testszenarien mit Prüfkriterien (27), evals/run_evals.py führt sie mit Kostenlimit aus, evals/trigger.json Trigger-Set
tests/                   Testdokumente, Skript-Regressionstests, Testbericht
```

## Bekannte Einschränkungen

- **Antragsfelder:** Die Pflichtfelder des Leipziger Online-Antrags sind nicht verifiziert, weil das Portal eine Anmeldung verlangt. Die Feldreihenfolge ist aus der Prüfer-Checkliste (L-CL) und zwei Beispielanträgen erschlossen. Der Skill prüft den Mindestinhalt nach VO § 20 und den Beanstandungskatalog der Prüfer (Status P). Kopiere die Feldliste aus dem Portal in den Chat.
- **Prüfer-Checkliste (L-CL):** Sie ist eine interne Arbeitshilfe ohne Datum und ausdrücklich keine strikte Vorgabe. Der Skill behandelt sie als Prüferpraxis (P), nicht als Verordnung. Die Beispielanträge (Sommer 2026) liegen bewusst nicht im Skill, weil sie persönliche Daten enthalten; nur die verallgemeinerten Lehren stehen in `examples/antrag-lehren.md`.
- **`check_antrag.py`:** Die Stichwortprüfung zeigt nur, ob ein Thema vorkommt, nicht, ob es gut behandelt ist. Erwartet Stunden als „(2 h)“, „– 12 Stunden“ oder als Tabellenspalte.
- **Offene Leipziger Punkte:**
  - die Rechtsgrundlage der 30-Punkte-Hürde
  - Ränder
  - die Zählweise bei „Genehmigung mit Auflage“ nach wiederholt fehlerhaftem Antrag
  - was „Bezugsquelle“ bei der KI-Kennzeichnung genau umfasst

  Der Skill markiert diese Punkte als NV.
- **Schulische Facharbeiten:** Es gibt keine landesweite sächsische Vorgabe. Die Vorgaben kommen immer von der Lehrkraft.
- **Andere IHKs:** Sie werden nur über die Grundsätze und die Verordnung abgedeckt, regionale Details fehlen.
- **Seitenschätzung:** `check_doc.py` schätzt die Seitenzahl über die Wortzahl. Verbindlich zählt nur das exportierte PDF.
- **Grenzen von `check_doc.py`:** Die Floskel- und Belegprüfung ist eine Heuristik mit falsch-positiven und falsch-negativen Treffern. Fachliche Richtigkeit prüft sie nicht.
- **Export:** Eine PDF-Reihenfolge mit Antrag, Nachweisblatt und getrennt gezählter Kunden-/Admindoku entsteht nicht in einem Pandoc-Lauf. Die Teile müssen zusammengefügt werden. Mermaid wird nur mit installiertem Filter gerendert.
- **Ohne Internetzugang:** Der Skill bleibt beim Stand der Referenz. Herstellerdetails wie Lizenzpreise oder Defaults muss er dann als `[[PRÜFEN]]` markieren.
- **Bewertungen:** Sie sind immer Simulationen, keine Notenprognose.

## Wartung

- **Regelmäßig prüfen:** Rufe mindestens einmal im Jahr und vor jeder Prüfungssaison (Februar und August) die Quellen L-149, L-111, L-KI, L-TK und L-NW neu ab. Passe danach `references/kammer-leipzig.md` an, mit neuem Recherchestand und neuer Datei in `research/`.
- **Neue Ausbildungsordnung:** Ersetze VO-Abschnitt 1 und 2 komplett und prüfe alle Stellen mit „40 Stunden“ bzw. „30 min“ (`grep -rn "40 h\|40 Stunden\|30 min" .`).
- **Techcheck aktuell halten:** Ergänze in `references/techcheck.md` neue typische Fehler aus echten Reviews. Bei Versionssprüngen (Proxmox, Windows Server, BSI-Kompendium) die Hinweise prüfen.
- **Nach Skriptänderungen:** `python3 tests/test_scripts.py` ausführen.
- **Nach größeren Änderungen an `SKILL.md` oder den Referenzen:** die Szenarien aus `evals/evals.json` erneut laufen lassen und `tests/TESTBERICHT.md` fortschreiben.
- **Änderungen festhalten:** in `CHANGELOG.md`.
