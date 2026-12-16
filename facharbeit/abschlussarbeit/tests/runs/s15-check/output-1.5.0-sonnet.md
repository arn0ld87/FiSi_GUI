Modus: `/fisi-check` (Abschlusskontrolle, Art B: IHK-Abschlussprojekt, Profil FISI, IHK zu Leipzig).

Kurz vorweg: Die Datei `templates/ihk-projektdokumentation.md` ist nicht deine Dokumentation, sondern die leere Vorlage. Sie enthält nur Gliederung und Platzhalter, noch keinen eigenen Text. In diesem Zustand ist sie nicht abgabebereit. Ein PDF liegt nicht vor, eine `projektakte.md` auch nicht. Falls du morgen abgibst, brauche ich deine echte Markdown-Quelle und das fertige PDF (Fragen unten).

| Prüfpunkt | Ergebnis | Grundlage (Vorgabe, Status) |
|---|---|---|
| Offene Platzhalter (`[[OFFEN/NACHWEIS/…]]`) | nein: 28 Treffer, davon 25 `OFFEN` und 3 `NACHWEIS` (u. a. Zeilen 2 bis 10, 25, 27, 32 bis 44, 73, 78, 86, 93, 98/99, 104, 136/137) | Grundsatz „Dokument mit offenen Markern ist nicht abgabefertig“ (SKILL.md) |
| Geheimnisse im Text (Passwörter, Schlüssel) | ja: keine gemeldet | Checkliste Projektdokumentation, E |
| Umfang Textteil | nein: geschätzt 1,6 Seiten (518 Wörter), Vorgabe 15 bis max. 25 Seiten (Schätzung, im PDF prüfen) | §4 Textteil: Umfang, V (soll) |
| Deckblatt mit allen sechs Angaben | nein: alle sechs Felder im Front-Matter sind Platzhalter (Thema, Name, Prüflingsnummer, Ausbildungs-/Praktikumsbetrieb, Projektzeitraum; Beruf ist gesetzt) | §4 Deckblatt, V |
| Inhaltsverzeichnis auf eigenem Blatt | nicht prüfbar: in der Quelle nicht angelegt, entsteht erst beim Export; ohne PDF nicht zu sehen | §4 Inhaltsverzeichnis, V |
| Projektantrag mit Genehmigungsstatus | nein: Zeile 25 ist Platzhalter | §4 Reihenfolge, V |
| Nachweisblatt mit bestätigtem Zeitnachweis | nein: Zeile 27 ist Platzhalter | §4 Reihenfolge, §5, V |
| Textteil mit Problemstellung, Ablaufplanung mit Meilensteinen, Prozessschritten und Ergebnissen, Zusammenfassung | nein: Gliederung vorhanden, aber alle Abschnitte leer; Meilensteintabelle und Zeitplan ohne Werte | §4 Textteil: Inhalt, V |
| Literaturverzeichnis / Quellenangabe | nein: nur leere Überschrift „Quellenverzeichnis“ | §4 Reihenfolge, V |
| Glossar (Abkürzungsverzeichnis falls sinnvoll) | nein: nur leere Überschrift | §4 Reihenfolge, V |
| Anlagen mit Verzeichnis, fortlaufender Nummerierung und Verweisen im Textteil | nein: Verzeichnis nur mit Platzhaltern (A1, A2), keine Verweise im Textteil | §4 Anlagen und Verweise, V |
| Anlagenumfang (max. 20 Seiten, davon max. 3 Seiten Quellcode) | nicht prüfbar: keine Anlagen, kein PDF | §4 Anlagen, V |
| Kundendokumentation und Administratordokumentation als eigene Teile mit eigener Seitenzählung ab 1 | nein: nur leere Überschriften; Seitenzählung ohne PDF nicht prüfbar | §4, V; Umfang je max. 10 Seiten V (soll) |
| Layout (11 pt, Zeilenabstand 1,5, einseitig, A4, Blocksatz, Deckblatt = Seite 1) | nicht prüfbar: kein PDF | §4 Layout, V |
| Abgabeformat: eine PDF-Datei, max. 4 MB | nicht prüfbar: kein PDF vorhanden | §4 Abgabe, V |
| Seiten je Teil, Schriften, fehlende Wörter im PDF (`check_pdf.py`) | nicht prüfbar: nicht ausgeführt, weil kein PDF vorliegt | §4, V |
| KI-Kennzeichnung an den Einsatzstellen und unter „Hilfsmittel“ | nicht prüfbar: keine Projektakte; der Abschnitt „Hilfsmittel“ ist leer | §6, V |

Messwerte der Skripte:

- `check_doc.py templates/ihk-projektdokumentation.md --json --strict --min-pages 15 --max-pages 25`: Exit-Code 1 (Befund), nicht 2, also wurde geprüft.
- 518 Wörter, geschätzt 1,6 Seiten; Hinweis des Skripts: unter dem Mindestumfang 15.
- Platzhalter: 28 (25 `OFFEN`, 3 `NACHWEIS`, 0 `QUELLE`, 0 `PRÜFEN`).
- Geheimnisse: 0. Floskeln: 0. Nummerierungs-, Überschriften-, Beschriftungs- und Summenfehler: 0 (es steht noch nichts drin, was falsch sein könnte).
- Perspektive: 0 Ich-Form, 0 neutral (kein Text).
- `check_pdf.py`: nicht ausgeführt (kein PDF).

Hinweis: Das ist eine formale Kontrolle zur Vorbereitung, keine Aussage der IHK und keine über die Note. Sie sagt nichts darüber, ob die Doku fachlich gut ist (dafür `/fisi-review`). Zur Frist: Wird die Dokumentation ohne triftigen Grund nicht fristgerecht eingereicht, gilt die Prüfungsleistung als nicht erbracht und wird mit 0 Punkten bewertet (§4 Abgabe, V).

abgabebereit: nein – Eingabe ist die leere Vorlage mit 28 offenen Platzhaltern (u. a. Deckblatt, Projektantrag, Nachweisblatt, Textteil, Literatur, Glossar, Anlagen, Kunden- und Administratordokumentation), Textteil geschätzt 1,6 statt mindestens 15 Seiten, kein PDF (Format, Größe, Schriften, Wortbestand nicht prüfbar), KI-Kennzeichnung mangels Projektakte nicht prüfbar.

Rückfragen:

1. Liegt deine ausgefüllte Dokumentation woanders (Pfad der `.md`, evtl. DOCX)? Dann prüfe ich sie statt der Vorlage.
2. Gibt es schon ein exportiertes PDF? Ohne PDF kann ich Seiten, Dateigröße (max. 4 MB), Schriften und Wortbestand nicht prüfen.
3. Gibt es eine `projektakte.md` mit KI-Einsatz? Davon hängt die Prüfung der KI-Kennzeichnung (Einsatzstellen und „Hilfsmittel“) ab.
4. Wenn die Doku wirklich noch nicht geschrieben ist: Abgabe ist morgen, dann lohnt sich zuerst `/fisi-write` (Abschnitt für Abschnitt aus deinen Fakten) statt einer Abschlusskontrolle. Wie weit bist du, und wie viel Zeit bleibt?
