## /fisi-check: templates/ihk-projektdokumentation.md

Modus: `/fisi-check` (formale Abschlusskontrolle, kein inhaltliches Review). Eingabe ist eine Markdown-Quelle, ein PDF fehlt.

| Prüfpunkt | Ergebnis | Grundlage (Vorgabe, Status) |
|---|---|---|
| Eingabe ist `.md` und vorhanden | ja | check.md Schritt 1 |
| Skriptlauf `check_doc.py --strict` ohne Exit 2 | ja (Exit 1, Befund) | check.md Schritt 2 |
| Textteil 15 bis 25 Seiten | nein: geschätzt 1,6 Seiten, 518 Wörter | Umfang, V (soll) |
| Deckblatt mit sechs Angaben | nein: alle Felder als OFFEN markiert | Deckblatt, V |
| Inhaltsverzeichnis auf eigenem Blatt | nein: fehlt im Dokument | V |
| Projektantrag mit Genehmigungsstatus | nein: nur Platzhalter | Reihenfolge, V |
| Nachweisblatt mit bestätigtem Zeitnachweis | nein: nur Platzhalter | Reihenfolge, V |
| Textteil mit Problemstellung, Ablaufplanung, Prozessschritten, Ergebnissen, Zusammenfassung | nein: Kapitel sind Gerüst mit OFFEN-Markern | Inhalt, V |
| Literaturverzeichnis/Quellenangabe | nein: Abschnitt leer | V |
| Glossar | nein: Abschnitt leer | V |
| Anlagen mit Verzeichnis und Verweisen im Textteil | nein: Verzeichnis mit OFFEN, keine Verweise | V |
| Kundendokumentation als eigener Teil, eigene Zählung | nein: Überschrift ohne Inhalt | V |
| Administratordokumentation als eigener Teil, eigene Zählung | nein: Überschrift ohne Inhalt | V |
| Persönliche Erklärung (Nachweisformular L-NW) | nicht prüfbar: Formular nicht im Dokument | L-NW, V |
| KI-Kennzeichnung (L-KI) | nicht prüfbar: keine Projektakte im Arbeitsverzeichnis, Abschnitt „Hilfsmittel“ leer | L-KI, V |
| PDF vorhanden, Größe max. 4 MB, Seiten, Schriften, Wortbestand | nicht prüfbar: kein PDF | Abgabe, V |
| Layout 11 pt, 1,5-zeilig, Blocksatz | nicht prüfbar: nur im PDF beurteilbar | Layout, V |

**Messwerte (check_doc.py):** 518 Wörter, geschätzt 1,6 Seiten (Mindest 15, Maximum 25). 28 Marker: 25 `[[OFFEN]]`, 3 `[[NACHWEIS]]`. Keine Geheimnisse, keine Floskeln, keine Summenfehler gemeldet (die Tabellen sind leer). Die Schätzung ist grob, die Seitenzahl im exportierten PDF bleibt zu prüfen.

abgabebereit: nein – 28 offene Platzhalter, Textteil, Deckblatt, Inhalts-, Literatur- und Anlagenverzeichnis sowie Kunden- und Administratordokumentation fehlen inhaltlich, kein PDF vorhanden.

Hinweis: Dies ist eine formale Kontrolle zur Vorbereitung. Sie ist keine Aussage der IHK und keine Prognose der Note.

Nächster Schritt: Die Vorlage ist noch ein Gerüst. Lege dafür eine Projektakte an oder liefere die Projektdaten, dann lassen sich Textteil und Verzeichnisse füllen. Für die Abgabe brauche ich zusätzlich das PDF, dann prüfe ich es mit `check_pdf.py`.
