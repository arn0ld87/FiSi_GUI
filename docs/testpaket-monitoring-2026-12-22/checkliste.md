# So reviewst Du das Paket in der App

Die App schreibt in den Projektordner. Arbeite deshalb mit einer Kopie von `projekt/`, nicht mit dem Original.

- **Lokale Version:** App aus einem aktuellen Stand von `main` starten und die Kopie als Projektordner angeben (`python3 facharbeit/gui/fisi-gui.py --project <kopie>`).
- **Web-Version:** „Deine Dateien“ → „Projekt laden …“ → `projekt-laden.json`.

## Ohne KI

| Nr | Wo | Was tun | Erwartung |
|---|---|---|---|
| 1 | Fahrplan | lokal: „Angaben ändern“ ansehen | Beruf, Kammer und drei Termine sind gefüllt |
| 2 | Antrag → Schritte | `projektantrag.md` als Antrag festlegen | nächster Schritt „Antrag prüfen lassen“ |
| 3 | Antrag → Antrag nachrechnen | prüfen | 0 Befunde, 40 von 40 h |
| 4 | dasselbe | in der Kopie Umsetzung von 12 auf 14 setzen, neu prüfen | 2 Befunde (P-H): Umsetzung 14 h gegen 12 h Teilaufgaben, Summe 40 h gegen 42 h; danach zurücksetzen |
| 5 | Antrag geführt (nur Web) | öffnen, „In einer neuen Datei weitermachen“ | Original bleibt unverändert, Texte sind übernommen |
| 6 | Prüfen → Dokument prüfen | `projektdokumentation.md`, Seiten 15 bis 25 | 16 Befunde |
| 7 | dasselbe | auf „Zeile 332“ klicken | Vorschau springt zur Zeile |
| 8 | Prüfen → Schritte → Abgleich | „Anforderungen aus dem Antrag holen“ | 5 Anforderungen, SMS auf „fehlt“ setzen |
| 9 | Rechner bzw. Wirtschaftlichkeit rechnen | 2558 / 319 / 66,18 | 10,12 Monate, ab Monat 11 positiv |
| 10 | dasselbe, Laufende Kosten 0 | rechnen | 8,02 Monate: so ist Jonas auf „rund 8“ gekommen |
| 11 | Rechner → Nutzwertanalyse | `nutzwertanalyse.csv` | 8,15 / 7,20 / 7,35 |
| 12 | Abgabe → Exportieren | PDF, DOCX und HTML | Warnung „noch 16 Befunde“, danach Export |
| 13 | Abgabe → PDF prüfen | exportierte PDF | 21 Seiten, 2 offene Platzhalter |

## Mit KI (verbraucht Kontingent)

| Nr | Wo | Datei | Soll finden |
|---|---|---|---|
| 14 | Antrag → IHK-Vorgaben prüfen | `projektantrag.md` | höchstens Hinweise, keinen Ablehnungsgrund |
| 15 | Prüfen → Technik prüfen | `projektdokumentation.md` | M2 |
| 16 | Prüfen → Review | `projektdokumentation.md` | M1, M2, M3, M4 |
| 17 | Prüfen → Kritischer Prüfer | `projektdokumentation.md` | M1, M3 |
| 18 | Fachgespräch üben, „Kritisch nachhakend“ | `projektdokumentation.md` | hakt bei schwachen Antworten nach (`fachgespraech-uebung.md`) |

Nr. 16 bis 18 liefen am 22.12.2026 einmal, Ergebnis in der `README.md`, Antworten in `ki-laeufe/`. Offen sind 14 und 15.
