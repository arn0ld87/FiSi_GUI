# /fisi-ihk

Zweck: Antrag oder Doku gegen die IHK-Vorgaben prüfen
Nicht dafür: fachliche Tiefe → `/fisi-review`, `/fisi-techcheck`
Eingabe: <antrag oder doku: .md, .docx, .odt, .pdf>
Ohne Eingabe: nach der Datei fragen und ob es Antrag oder Dokumentation ist
Lade: `references/ihk-anforderungen.md`, `references/checklisten.md`; **Antrag:** `references/antragspruefung-leipzig.md`; **Dokumentation:** `references/qualitaetspruefung.md`, `references/integritaet.md`

## Gemeinsam

1. `ihk-anforderungen.md` lesen. Prüfmaßstab sind nur Kriterien mit Status V, V (soll) oder P (P-A/P-H, Prüferpraxis beim Antrag); E ist Empfehlung, NV und A nur Hinweis. Kammer mit eigenem Profil: `references/kammer-<key>.md` dazulesen; ihre Werte ersetzen die Leipziger. Ende: Du kannst zu jedem späteren Befund den Status nennen.
2. Fragen, ob es neuere Unterlagen gibt (Genehmigungsbescheid, aktuelles Merkblatt, Feldliste aus dem Portal, Hinweise der IHK). Wenn ja, gelten sie vorrangig. Ende: Antwort liegt vor oder die Frage steht unter „Offene Punkte“.
3. Feststellen, ob ein Antrag oder eine Dokumentation vorliegt, und nur den passenden Zweig ausführen.

## Zweig Antrag

4. `python3 scripts/check_antrag.py <datei>` ausführen. Bei anderer Fachrichtung oder Kammer `--beruf` und `--kammer` setzen (`profiles/profile.json`; Kammer ohne Profil: `--kammer allgemein`, Beruf ohne Profil: `--max-stunden`) und die Leipziger Maßstäbe als nicht übertragbar kennzeichnen; das Skript stuft sie dann selbst auf E herab. Ende: Ausgabe liegt vor; bei Exit 2 ist der Fehler gemeldet und der Lauf endet hier, bis eine lesbare Datei da ist.
5. Bei `.docx`, `.odt`, `.pdf` die Warnung des Skripts weitergeben (Tabellen und Layout können fehlen). Ende: Warnung steht im Bericht oder die Eingabe war Markdown.
6. `antragspruefung-leipzig.md` lesen und den Antrag Feld für Feld gegen den Katalog prüfen. Ende: Jedes Antragsfeld hat einen Befund oder „kein Befund“.
7. Die Checkliste „Projektantrag“ aus `checklisten.md` durchgehen; typische Schwächen stehen in `dokumentarten.md` B.2. Ende: Jede Checklistenzeile ist ja, nein oder nicht prüfbar.
8. Fragt der Nutzer nach dem Puffer: Antwort aus dem Abschnitt „Zeitplan und Puffer“ des Katalogs.
9. Bericht ausschließlich im Antragsformat am Ende von `antragspruefung-leipzig.md` (Vorab-Einschätzung, Tabelle mit Stufe und Textbaustein, Rechenprüfung, Überarbeitungsvorschläge mit Platzhaltern, offene Punkte). `qualitaetspruefung.md` wird für den Antrag **nicht** geladen: keine 12-Kriterien-Rubrik, keine 0–3-Stufen, keine Prozentangabe, keine Schweregrade KRITISCH/HOCH/MITTEL/NIEDRIG. Die Stufe ist P-A, P-H oder E; Textbausteine tragen die Stufe aus dem Katalog und werden nicht verschärft; was nicht im Katalog steht, ist E ohne Baustein.

## Zweig Dokumentation

4. `python3 scripts/check_doc.py <datei>` ausführen (Umfang, Struktur, Platzhalter, Geheimnisse); liegt ein PDF vor, zusätzlich `python3 scripts/check_pdf.py <pdf>`. Ende: Ausgaben liegen vor oder Exit 2 ist gemeldet.
5. Checkliste „Projektdokumentation“ aus `checklisten.md` durchgehen. Ende: Jede Zeile ist ja, nein oder nicht prüfbar.
6. Prüfpunkt „KI-Kennzeichnung“ aus `qualitaetspruefung.md` anwenden. Ende: vorhanden, fehlt oder nicht prüfbar.
7. Geltendes Raster nach `qualitaetspruefung.md` („Welches Raster gewichtet“) bestimmen. Bericht nach dem Format dort, mit Spalte „Grundlage“ (welche Vorgabe, welcher Status).

In jedem Fall am Ende: Simulation zur Vorbereitung, keine Entscheidung der IHK. Exit 0 eines Skripts ist kein „bestanden“.
