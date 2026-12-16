Modus: `/fisi-check` (Abschlusskontrolle, IHK-Projektdokumentation, Profil FISI / IHK zu Leipzig). Annahme: Beruf und Kammer stimmen, du hast keine neueren Unterlagen (Bescheid, Merkblatt) als der Stand 02.12.2026 in der Referenz.

**Kurz: Nein, so nicht abgeben.** `templates/ihk-projektdokumentation.md` ist die leere Vorlage aus dem Skill, keine ausgefüllte Doku: 28 offene Platzhalter, rund 1,6 Seiten Text statt 15 bis 25. Falls du eine andere Datei meinst, nenne mir die Markdown-Quelle (und das PDF, falls vorhanden), dann prüfe ich die. Hast du die Vorlage bereits in deinem Arbeitsverzeichnis befüllt, gilt dein ausgefülltes Dokument, nicht diese Datei. Ein PDF liegt nicht vor.

| Prüfpunkt | Ergebnis | Grundlage (Vorgabe, Status) |
|---|---|---|
| Deckblatt mit allen sechs Angaben | nein: Thema, Name, Prüflingsnummer, Ausbildungsbetrieb, Praktikumsbetrieb, Projektzeitraum sind `[[OFFEN]]` | §4 Deckblatt, V |
| Inhaltsverzeichnis auf eigenem Blatt | nicht prüfbar (kein PDF; in der Vorlage nur als Hinweis) | §4, V |
| Projektantrag mit Genehmigungsstatus | nein: Platzhalter statt Webversion und Screenshot | §4 Reihenfolge, V |
| Nachweisblatt mit bestätigtem Zeitnachweis | nein: Platzhalter | §4 Reihenfolge, §5 (L-NW), V |
| Textteil: Umfang 15 bis 25 Seiten | nein: geschätzt 1,6 Seiten (Schätzung, im PDF prüfen) | §4 Umfang, V (soll) |
| Textteil: Problemstellung, Ablaufplanung mit Meilensteinen, Prozessschritte und Ergebnisse, Zusammenfassung | nein: Überschriften vorhanden, Inhalt fehlt (Umsetzung 5.1/5.2 selbst Platzhalter) | §4 Inhalt, V |
| Literaturverzeichnis | nein: Abschnitt leer | §4, V |
| Glossar (Abkürzungsverzeichnis falls sinnvoll) | nein: Abschnitt leer | §4, V |
| Anlagen mit Verzeichnis, Nummerierung, Verweisen im Text | nein: Verzeichnis nur mit Platzhaltern (A1, A2), keine Verweise | §4 Anlagen/Verweise, V |
| Kundendokumentation, eigene Zählung ab 1 | nein: Abschnitt leer (Zählung im PDF nicht prüfbar) | §4, V |
| Administratordokumentation, eigene Zählung ab 1 | nein: Abschnitt leer (Zählung im PDF nicht prüfbar) | §4, V |
| Layout 11 pt, 1,5-zeilig, Blocksatz, A4, fortlaufende Seitenzahlen | nicht prüfbar (kein PDF) | §4, V |
| Abgabeformat: eine PDF, max. 4 MB | nein: kein PDF vorhanden | §4 Abgabe, V |
| KI-Kennzeichnung | nicht prüfbar (keine Projektakte); Abschnitt „Hilfsmittel“ ist leer. Setzt du KI ein, braucht jede Einsatzstelle Bezugsquelle und Datum, dazu der Eintrag unter „Hilfsmittel“. Ohne das gilt KI als unzulässiges Hilfsmittel | §6, V |

**Messwerte der Skripte**

- `python3 scripts/check_doc.py templates/ihk-projektdokumentation.md --json --strict --min-pages 15 --max-pages 25` -> Exit 1 (Befund)
- 539 Wörter, geschätzt 1,6 Seiten (Mindestumfang 15 nicht erreicht)
- 28 offene Platzhalter `[[OFFEN]]`, davon 7 im Deckblatt-Kopf, keine gemeldeten Geheimnisse
- `scripts/check_pdf.py`: nicht gelaufen, weil kein PDF vorliegt. Damit sind alle PDF-Zeilen (Seiten je Teil, Größe, Schriften, Wortbestand) nicht prüfbar.

abgabebereit: nein – 28 offene Platzhalter, Umfang weit unter 15 Seiten, Pflichtteile leer, kein PDF (Größe, Layout, Seitenzählung, Wortbestand nicht prüfbar)

Hinweis: formale Kontrolle zur Vorbereitung, keine Aussage der IHK und keine über die Note.

Wenn die Abgabe wirklich morgen ist: Prüf zuerst, ob du die richtige Datei genannt hast. Die Frist selbst und ein möglicher Verlängerungsweg stehen im Genehmigungsbescheid bzw. in der Terminkette der IHK (MB 04-21), das kann ich aus der Referenz nicht für dich entscheiden. Nicht fristgerecht ohne triftigen Grund eingereichte Doku gilt als nicht erbracht (0 Punkte). Sag mir die echte Datei, dann prüfe ich sie in diesem Modus erneut.
