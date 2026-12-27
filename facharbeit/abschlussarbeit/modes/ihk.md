# /fisi-ihk

Zweck: Antrag oder Doku gegen die IHK-Vorgaben prüfen
Nicht dafür: fachliche Tiefe → `/fisi-review`, `/fisi-techcheck`
Eingabe: <antrag oder doku: .md, .docx, .odt, .pdf>
Ohne Eingabe: nach der Datei fragen und ob es Antrag oder Dokumentation ist
Lade: `references/ihk-anforderungen.md`, die Kammerdatei, `references/checklisten.md`; **Antrag:** `references/antragspruefung.md` und, falls das Profil einen nennt, den Katalog der Kammer; **Dokumentation:** `references/qualitaetspruefung.md`, `references/pruefungsordnung.md`, `references/integritaet.md`

## Gemeinsam

1. Festgelegte Kammer nennen, `ihk-anforderungen.md` und die Kammerdatei lesen. Prüfmaßstab sind nur Kriterien mit Status V, V (soll) oder P (P-A/P-H, nur aus dem Katalog der eigenen Kammer); E ist Empfehlung, NV und A nur Hinweis. Ende: Du kannst zu jedem späteren Befund den Status nennen.
2. Fragen, ob es neuere Unterlagen gibt (Genehmigungsbescheid, aktuelles Merkblatt, Feldliste aus dem Portal, Hinweise der IHK). Wenn ja, gelten sie vorrangig. Ende: Antwort liegt vor oder die Frage steht unter „Offene Punkte“.
3. Feststellen, ob ein Antrag oder eine Dokumentation vorliegt, und nur den passenden Zweig ausführen.

## Zweig Antrag

4. `python3 scripts/check_antrag.py <datei> --kammer <key>` ausführen (Kammer ohne Profil: `allgemein`; andere Fachrichtung: `--beruf`, Beruf ohne Profil: `--max-stunden`). Ohne `--kammer` bricht das Skript ab. Ende: Ausgabe liegt vor; bei Exit 2 ist der Fehler gemeldet und der Lauf endet hier, bis eine lesbare Datei da ist.
5. Bei `.docx`, `.odt`, `.pdf` die Warnung des Skripts weitergeben (Tabellen und Layout können fehlen). Ende: Warnung steht im Bericht oder die Eingabe war Markdown.
6. Den Antrag Feld für Feld gegen die Prüffragen in `antragspruefung.md`, die Kammerdatei und, falls vorhanden, den Katalog der Kammer prüfen. Ende: Jedes Antragsfeld hat einen Befund oder „kein Befund“.
7. Die Checkliste „Projektantrag“ aus `checklisten.md` durchgehen; typische Schwächen stehen in `dokumentarten.md` B.2. Ende: Jede Checklistenzeile ist ja, nein oder nicht prüfbar.
8. Fragt der Nutzer nach dem Puffer: Antwort aus `antragspruefung.md`, „Zeitplan und Puffer“.
9. Bericht ausschließlich im Antragsformat am Ende von `antragspruefung.md` (Kammer, Ergebnis gegen die Quellen, Tabelle mit Stufe, Grundlage und Textbaustein, Rechenprüfung, Überarbeitungsvorschläge mit Platzhaltern, offene Punkte). `qualitaetspruefung.md` wird für den Antrag **nicht** geladen: keine 12-Kriterien-Rubrik, keine 0–3-Stufen, keine Prozentangabe, keine Schweregrade KRITISCH/HOCH/MITTEL/NIEDRIG. Die Stufe ist V, E oder, nur mit Katalog der eigenen Kammer, P-A oder P-H; Textbausteine tragen die Stufe aus dem Katalog und werden nicht verschärft; was nicht im Katalog steht, ist E ohne Baustein.

## Zweig Dokumentation

4. `python3 scripts/check_doc.py <datei>` ausführen (Umfang, Struktur, Platzhalter, Geheimnisse); liegt ein PDF vor, zusätzlich `python3 scripts/check_pdf.py <pdf>`. Ende: Ausgaben liegen vor oder Exit 2 ist gemeldet.
5. Checkliste „Projektdokumentation“ aus `checklisten.md` und, falls vorhanden, die Checkliste der Kammerdatei durchgehen. Ende: Jede Zeile ist ja, nein oder nicht prüfbar.
6. Prüfpunkt „KI-Kennzeichnung“ aus `qualitaetspruefung.md` anwenden. Ende: vorhanden, fehlt oder nicht prüfbar.
7. Geltendes Raster nach `qualitaetspruefung.md` („Welches Raster gewichtet“) bestimmen. Bericht nach dem Format dort, mit Spalte „Grundlage“ (welche Vorgabe, welcher Status) und dem Abschnitt „Fest oder Ermessen“ nach `pruefungsordnung.md`.

In jedem Fall am Ende: Simulation zur Vorbereitung, keine Entscheidung der IHK. Exit 0 eines Skripts ist kein „bestanden“.
