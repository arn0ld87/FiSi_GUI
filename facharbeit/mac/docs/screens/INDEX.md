# Ansichten der heutigen Oberfläche

Aufgenommen aus dem Quelltext (`facharbeit/gui/fisi_gui/static/`), Stand `146fe12`. Es gibt keine Bilder dazu: Das Original liegt im selben Repo und lässt sich jederzeit starten.

| Nr. | Ansicht | Quelle | Inhalt und Aktionen |
|---|---|---|---|
| 1 | Angaben („Wo stehst Du?“) | `guide/view.js` | Beruf, Kammer, Prüfungstermin, Betrieb, Thema, drei Termine; Speichern, Überspringen |
| 2 | Fahrplan | `guide/view.js` | nächster Schritt, Strecke aller Phasen, KI-Befunde, Checkliste, Termine, Hilfe durch Claude |
| 3 | Phase: Schritte | `guide/view.js` | Schritte, Datei festlegen, Aufgaben aus der letzten Prüfung, Vergleich mit der Prüfung davor, Checkliste, Abgleich Antrag/Doku, Phase überspringen |
| 4 | Phase: ohne KI | `app.js` | Antrag prüfen, Dokument prüfen, PDF messen, Wirtschaftlichkeit, Export; Ergebnis mit Befunden, Kennzahlen, Prüfvermerk, technischen Details |
| 5 | Phase: mit Claude | `app.js`, `conversation.js` | Anliegen, Rechte, Folien, Prüferrolle, Modell; Gespräch, Abbrechen, Weiterfragen, Prompt anzeigen und kopieren, Uhr |
| 6 | Antrag geführt | `antrag/view.js` | Feld für Feld mit Erwartung, Beanstandungen, Beispiel, Zeitplan mit Summe; fremde Dateien bleiben unberührt |
| 7 | Schreiben | `editor/view.js` | Dateiliste, Editor mit Befunden an der Zeile, Speichern nach 700 ms, Konfliktfrage |
| 8 | Rechner | `calc/view.js` | Amortisation, Projektkosten, Nutzwertanalyse, Stromkosten; Diagramm, Tabelle kopieren, speichern |
| 9 | Vorlagen | `library/view.js` | lesen, Kopie in den Projektordner |
| 10 | Nachschlagen | `library/view.js` | Referenzen, Lernbeispiele |
| 11 | Verlauf | `history/view.js` | Prüfungen und Gespräche, fortsetzen, leeren |
| 12 | Einrichtung | `setup/view.js` | Projektordner, Programme, Claude-Verbindung, Profile |
| 13 | Dateivorschau | `app.js` | Zeilen mit Nummer und Befundmarke, Sprung zur Zeile |

## Navigation

Fahrplan · Phasen 1 bis 5 (Antrag, Dokumentation, Prüfen, Abgabe, Fachgespräch) · Antrag geführt · Schreiben · Rechner · Vorlagen · Nachschlagen · Verlauf · Einrichtung.

## Daten

Alles liegt im Projektordner: Dokumente, `projektakte.md` (Fakten), `.fisi-verlauf/` (Fortschritt und Verlauf). Die App hält keinen eigenen Datenbestand.
