# /fisi-check

Zweck: Abschlusskontrolle vor der Abgabe, „abgabebereit: ja/nein“
Nicht dafür: inhaltliche Bewertung
Eingabe: <doku.md> [doku.pdf]
Ohne Eingabe: nach der Markdown-Quelle und, falls vorhanden, dem PDF fragen
Lade: `references/ihk-anforderungen.md` §4 bis §6, `references/checklisten.md` (Abschnitt „Projektdokumentation“); für das PDF `references/gestaltung.md`

Mechanische Kontrolle, kein Review: Sie sagt, ob die Abgabefassung formal vollständig ist, nicht ob sie fachlich gut ist (dafür `/fisi-review`). Gilt für die IHK-Projektdokumentation im Profil des Skills; bei Kammer oder Beruf ohne Profil nur die Messwerte nennen, keine Ampel.

**Kammer mit eigenem Profil (nur FISI):** Statt §4 bis §6 gilt `references/kammer-<key>.md`, auch für Pflichtteile, Dateigröße und KI-Regel. Die Skripte zählen gegen `--min-pages` und `--max-pages` nur den Textteil. Rechnet die Kammer anders, zum Beispiel inklusive Anlagen, die Seitengrenzen weglassen und die Seiten je Teil aus `check_pdf.py` selbst zusammenzählen. Nennt die Kammer einen Wert nicht, ist die Zeile „nicht prüfbar (NV)“; sie allein verhindert die Abgabe nicht.

1. Eingabe prüfen. Fehlt die Datei oder ist sie weder `.md` noch `.pdf`: melden und enden.
2. `python3 scripts/check_doc.py <md> --json --strict` mit `--min-pages` und `--max-pages` aus §4. Ende: JSON liegt vor oder Exit 2 ist gemeldet.
3. Liegt ein PDF vor: `python3 scripts/check_pdf.py <pdf> --quelle <md> --json --strict` mit `--max-mb`, `--min-pages`, `--max-pages` aus §4. Ende: Seiten je Teil, Dateigröße, Schriften und fehlende Wörter sind genannt. Liegt keines vor: alle PDF-Zeilen sind „nicht prüfbar“, und die Abgabe ist nicht bereit.
4. Pflichtteile nach §4 abhaken, in der dort genannten Reihenfolge: Deckblatt mit allen Angaben, Inhaltsverzeichnis auf eigenem Blatt, Projektantrag mit Genehmigungsstatus, Nachweisblatt, Textteil, Literaturverzeichnis, Glossar, Anlagen mit Verzeichnis und Verweisen, Kunden- und Administratordokumentation mit eigener Zählung. Ende: Jede Zeile hat ja, nein oder nicht prüfbar. „Ja“ nur, wenn du die Stelle gesehen hast.
5. KI-Kennzeichnung nach §6: Verzeichnet die Projektakte KI-Einsatz, muss das Dokument ihn an den Einsatzstellen und unter „Hilfsmittel“ ausweisen. Ende: vorhanden, fehlt oder nicht prüfbar (keine Projektakte).
6. Ausgabe: Tabelle `Prüfpunkt | Ergebnis | Grundlage (Vorgabe, Status)`; darunter die Messwerte der Skripte; darunter genau eine Zeile „abgabebereit: ja“ oder „abgabebereit: nein – <Gründe>“.

„Abgabebereit: ja“ nur, wenn kein offener Platzhalter und kein Geheimnis gemeldet ist, kein Wort der Quelle im PDF fehlt, jede Zeile mit Status V „ja“ ist und kein Skript mit Exit 2 endete. Jedes „nicht prüfbar“ bei einer V-Zeile heißt „nein“. Der Hinweis gehört dazu: formale Kontrolle zur Vorbereitung, keine Aussage der IHK und keine über die Note.
