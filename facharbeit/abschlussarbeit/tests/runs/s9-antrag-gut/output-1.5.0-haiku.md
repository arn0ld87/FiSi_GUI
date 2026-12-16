**Modus:** `/fisi-ihk` (Zweig Antrag). Eingabe: `examples/beispiel-4-projektantrag-logging.md` (Markdown, Art B, IHK-Projektantrag, FISI, IHK zu Leipzig). Keine `projektakte.md` im Arbeitsverzeichnis.

**Vorab-Einschätzung: Genehmigung wahrscheinlich.** Simulation zur Vorbereitung, keine Entscheidung der IHK und keine verlässliche Notenprognose.

Hinweis: Die Feldliste des Portals ist nicht verifiziert (NV); die Felder sind aus dem Katalog erschlossen. Die Textbausteine sind sinngemäß formuliert, weil der Originalwortlaut der Prüfer-Checkliste nicht geladen wurde.

| Nr | Feld | Befund | Stufe | Textbaustein |
|---|---|---|---|---|
| 1 | Projektthema | Titel nennt Problem und Ziel (zentrale Protokollierung mit Alarmierung), nicht nur ein Produkt | kein Befund | – |
| 2 | Durchführungszeitraum | 01.10.2027 bis 12.11.2027, rund sechs Wochen für 40 h; passt zum Umfang | kein Befund | – |
| 3 | Ausgangssituation | Umfeld, Mengengerüst (6 Systeme, 24 Arbeitsplätze), Problem mit Zahlen (7 Fälle/Monat, ca. 50 min), Abgrenzung, Schnittstellen personell/technisch/organisatorisch, intern/extern benannt (extern) | kein Befund | – |
| 4 | Projektziel | Gegenstand in zwei Sätzen benennbar; Ziele mit Ausgangs- und Zielwert; Alternativbetrachtung (drei Wege, Nutzwertanalyse); Wirtschaftlichkeit angekündigt | kein Befund | – |
| 5 | Zeitplanung | Phasen 5 + 7 + 3 + 11 + 5 + 3 + 4 + 2 = 40 h, eine eindeutige Summe; Puffer (2 h) innerhalb des Rahmens | kein Befund | – |
| 6 | Anlagen | Testprotokoll, Kunden- und Administratordokumentation sowie Abnahmeprotokoll angekündigt | kein Befund | – |
| 7 | Präsentationsmittel | Eigener Laptop, kein Internet vorausgesetzt, Demo als Aufzeichnung | kein Befund | – |

**Empfehlungen (Stufe E, ohne Textbaustein):**
- Die Projektdokumentation ist mit 4 h plus 3 h Übergabe knapp bemessen, wenn Textteil, Anlagen und zwei Dokumentationen entstehen sollen. Im Zeitplan klarer ausweisen, was die 3 h der Übergabe umfassen.
- Den Puffer im Fazit des Soll-Ist-Vergleichs auswerten (wofür genutzt).

**Rechenprüfung:** `scripts/check_antrag.py` lief mit Exit-Code 0 und ohne Befunde, Gesamtaufwand 40 h. Die Handrechnung stimmt. Exit 0 heißt nicht „bestanden“.

**Überarbeitung:** Keine P-A-Befunde, daher keine Pflichtänderungen.

**Offene Punkte:**
- Feldliste aus dem Portal abgleichen (NV).
- Genehmigungsbescheid oder bisherige Hinweise der IHK mitbringen, falls vorhanden.
- Rechtschreibung manuell gegenlesen lassen; das Skript prüft nur grobe Auffälligkeiten.
