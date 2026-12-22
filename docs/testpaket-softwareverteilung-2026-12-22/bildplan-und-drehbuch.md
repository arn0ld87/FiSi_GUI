# Bildplan und Drehbuch

Wird in jeder Phase ergänzt. Stand: Phase 6 (Abschluss), vollständig. App-Bilder mit `main` ab PR 180 aufnehmen, ältere Stände zeigen andere Befunde.

- **App-Bilder (S…):** echte Bildschirmfotos aus FISI-GUI, keine KI-Bilder.
- **Abbildungen (Abb. …):** Nummern wie in der Projektdokumentation. In `projekt/anlagen/` liegen dazu auch gezeichnete Diagramme. Wenn Du es durch ein Bild aus Nano Banana ersetzt, gehört der Zusatz „Darstellung mit KI erzeugt, Inhalt fiktiv“ darunter.
- **Zusatzbilder (Z…):** nur für Vorführung und Präsentation, nicht für die Projektdokumentation.
- Nach dem Erzeugen jede Zahl und jedes Wort im Bild prüfen. Bei Tippfehlern neu erzeugen.

## Stand der erzeugten Bilder (geprüft am 22.12.2026)

| Bild | Datei in `bilder/` | Ergebnis |
|---|---|---|
| Abb. 1 Zeitplan | `abb1-zeitplan-NICHT-VERWENDEN.jpeg` | falsch: Vier von sechs Balken beginnen einen Tag zu früh. Das gezeichnete Diagramm bleibt. |
| Abb. 2 Bisheriger Ablauf | `abb2-ablauf-bisher.jpeg` | eingebaut, ohne die Symbolreihe, weil ein Symbol dem Windows-Logo ähnelt |
| Abb. 3 Netzplan | `abb3-netzplan.jpeg` | eingebaut |
| Abb. 4 Neuer Ablauf | `abb4-ablauf-neu.jpeg` | eingebaut |
| Abb. 5 Start des PCs | `abb5-start-pc.jpeg` | eingebaut; Schönheitsfehler: Der Finger drückt den Knopf am Monitor statt am PC |
| Z1 Weg bis zur Abgabe | `z1-weg-bis-abgabe.jpeg` | in Ordnung, für die Präsentation |
| Z2 Softwarestand | `z2-softwarestand.jpeg` | in Ordnung, nur mit dem Hinweis „Illustration“ zeigen |
| Z3 Vorher und nachher | `z3-vorher-nachher.jpeg` | in Ordnung, Balkenlängen passen zu 180 und 33 Minuten |

## Phase 2: Antrag

### S1 – Antrag ohne Befund

- **Bildtext:** „FISI-GUI: Der Projektantrag hat keinen Befund, geplant sind 40 von 40 Stunden“
- **Zu sehen:** Überschrift „Kein Befund der geprüften Art“, Gesamtstunden 40 h, Tabelle mit sieben Phasen, Liste „Stichworte im Antrag“
- **Weg:** „Antrag“ → „Antrag nachrechnen“ → Datei `projektantrag.md` → „Antrag prüfen“

### S2 – Antrag mit Befunden

- **Bildtext:** „FISI-GUI findet falsche Summen und einen überschrittenen Stundenrahmen“
- **Zu sehen:** drei Befunde: „Umsetzung“ 14 h statt 13 h, Summenzeile 42 h statt 41 h, Gesamtaufwand über 40 h
- **Weg:** unten links „Projektordner“ → Pfad des Ordners `vorfuehrung` → „Ordner übernehmen“ → „Antrag“ → „Antrag nachrechnen“ → Datei `projektantrag-mit-fehlern.md` → „Antrag prüfen“

### Abb. 2 – Bisheriger Ablauf

- **Bildtext:** „Abb. 2: Bisheriger Ablauf, jeder Schritt ist Handarbeit“
- **Zu sehen:** sechs Schritte von links nach rechts: USB-Stick starten, Windows installieren, Treiber installieren, Domäne und Einstellungen, 5 Programme installieren, Kontrolle und Übergabe. Darunter „180 Minuten Handarbeit“ wie in Tabelle 4.

**Prompt deutsch:**

> Erstelle ein flaches, sachliches Ablaufdiagramm im Format 16:9 auf weißem Hintergrund. Sechs gleich große Kästen von links nach rechts, mit Pfeilen verbunden. Beschriftung genau so: „1 USB-Stick starten“, „2 Windows installieren“, „3 Treiber installieren“, „4 Domäne und Einstellungen“, „5 Fünf Programme installieren“, „6 Kontrolle und Übergabe“. Über jedem Kasten ein einfaches Liniensymbol: USB-Stick, Fenster, Zahnrad, Netzwerk, Programmliste, Monitor. Unter allen Kästen eine durchgehende Klammer mit dem Text „180 Minuten Handarbeit“. Farben: Dunkelblau für Linien, Hellgrau für Kästen, Orange nur für die Klammer. Gut lesbare serifenlose Schrift. Keine Personen, keine Logos, keine Markennamen im Bild außer dem Wort „Windows“, kein weiterer Text.

**Prompt englisch:**

> Create a flat, factual process diagram in 16:9 on a white background. Six equally sized boxes from left to right, connected by arrows. Use exactly these German labels: "1 USB-Stick starten", "2 Windows installieren", "3 Treiber installieren", "4 Domäne und Einstellungen", "5 Fünf Programme installieren", "6 Kontrolle und Übergabe". Above each box, one simple line icon: USB stick, window, gear, network, program list, monitor. Below all boxes, one continuous bracket with the German text "180 Minuten Handarbeit". Colours: dark blue for lines, light grey for boxes, orange only for the bracket. Clear sans-serif font. No people, no logos, no brand names except the word "Windows", no other text.

### Aufnahme A1 – Antrag prüfen: erst mit Fehlern, dann sauber (48 Sekunden)

**Vorbereitung:** Projektordner `vorfuehrung` übernehmen, Ansicht „Antrag“ → „Antrag nachrechnen“ öffnen, `projektantrag-mit-fehlern.md` wählen. Der Ordnerwechsel wird herausgeschnitten.

| Zeit | Klick | Gesprochener Text |
|---|---|---|
| 0:00–0:07 | nichts, Ansicht „Antrag nachrechnen“ ist zu sehen | „Bevor ein Projektantrag zur IHK geht, müssen die Stunden stimmen. Das prüfe ich hier ohne KI.“ |
| 0:07–0:12 | „Antrag prüfen“ | „Ein Klick auf Antrag prüfen.“ |
| 0:12–0:25 | langsam zu den Befunden scrollen | „Drei Befunde. Bei der Umsetzung stehen 14 Stunden, die Aufgaben ergeben aber nur 13. Die Summe stimmt nicht. Und 42 Stunden sind mehr als die erlaubten 40.“ |
| 0:25–0:27 | **Schnitt:** Projektordner `projekt`, Datei `projektantrag.md` | – |
| 0:27–0:32 | „Antrag prüfen“ | „Jetzt der korrigierte Antrag.“ |
| 0:32–0:40 | zur Tabelle mit den Phasen scrollen | „Kein Befund mehr, genau 40 Stunden. Auch Abgrenzung, Alternativen und Wirtschaftlichkeit sind im Antrag erwähnt.“ |
| 0:40–0:48 | stehen lassen | „Ob der Inhalt überzeugt, muss ich trotzdem selbst prüfen. Alle Daten im Beispiel sind frei erfunden.“ |

## Phase 3: Genehmigung

### S3 – Fahrplan mit Terminen

- **Bildtext:** „FISI-GUI: Der Fahrplan zeigt den nächsten Schritt und den Abgabetag aus der Genehmigung“
- **Zu sehen:** „Dein Fahrplan“, nächster Schritt, Tabelle „Termine“ mit 01.03.2027 und 14.05.2027
- **Weg:** „Fahrplan“. Erscheint „Wo stehst Du?“, dann „Speichern und weiter“.
- **Vor der Veröffentlichung:** Die Zeile „Mit Deinem Claude verbunden“ zeigt die Art Deines Abos. Ausschneiden oder unkenntlich machen.

### Z1 – Weg vom Antrag bis zur Abgabe

- **Bildtext:** „Vom Projektantrag bis zur Abgabe“
- **Zu sehen:** Zeitstrahl mit fünf Punkten und Datum

**Prompt deutsch:**

> Erstelle einen flachen, sachlichen Zeitstrahl im Format 16:9 auf weißem Hintergrund. Eine waagerechte Linie mit fünf runden Punkten in gleichem Abstand. Beschriftung genau so, Datum über dem Punkt, Text darunter: „12.02.2027 Antrag und Freigabe des Betriebs“, „19.03.2027 Genehmigung“, „05.04.2027 Projektbeginn“, „30.04.2027 Projektende“, „14.05.2027 Abgabe der Dokumentation“. Der Abschnitt zwischen Projektbeginn und Projektende ist dicker und orange, darüber steht „40 Stunden“. Rest in Dunkelblau und Grau. Gut lesbare serifenlose Schrift. Keine Personen, keine Logos, kein weiterer Text.

**Prompt englisch:**

> Create a flat, factual timeline in 16:9 on a white background. One horizontal line with five evenly spaced round markers. Use exactly these German labels, date above the marker, text below: "12.02.2027 Antrag und Freigabe des Betriebs", "19.03.2027 Genehmigung", "05.04.2027 Projektbeginn", "30.04.2027 Projektende", "14.05.2027 Abgabe der Dokumentation". The section between Projektbeginn and Projektende is thicker and orange, with "40 Stunden" above it. Everything else in dark blue and grey. Clear sans-serif font. No people, no logos, no other text.

### S4 – Muster-Bescheid

- **Bildtext:** „Frei erfundene Genehmigung für den Testfall“
- **Zu sehen:** Seite 1 von `pdf/genehmigungsbescheid-muster.pdf`. Der Hinweis „TESTFALL – FREI ERFUNDEN“ oben und in der Fußzeile muss immer mit im Bild sein.
- **Kein KI-Bild:** Ein erzeugtes Bild könnte wie ein echter Bescheid aussehen. Das PDF abfotografieren reicht.

### Aufnahme A2 – Genehmigung und Fahrplan (35 Sekunden)

**Vorbereitung:** `pdf/genehmigungsbescheid-muster.pdf` in der Vorschau öffnen, FISI-GUI mit dem Projektordner `projekt` in der Ansicht „Fahrplan“ daneben legen.

| Zeit | Klick | Gesprochener Text |
|---|---|---|
| 0:00–0:08 | PDF ist zu sehen, Mauszeiger auf „TESTFALL – FREI ERFUNDEN“ | „Das ist eine erfundene Genehmigung, nur für diesen Test. Keine Kammer hat sie ausgestellt.“ |
| 0:08–0:15 | Mauszeiger auf „Abgabe der Dokumentation“ | „Wichtig ist der Abgabetag, hier der 14. Mai 2027. Bei Dir steht er in Deinem eigenen Bescheid.“ |
| 0:15–0:22 | zu FISI-GUI wechseln, „Angaben ändern“ klicken, auf das Feld „Abgabetag“ zeigen | „Den Tag trage ich in FISI-GUI ein. Er steht danach auch in der Projektakte.“ |
| 0:22–0:26 | „Speichern und weiter“ | „Speichern und weiter.“ |
| 0:26–0:35 | zu „Termine“ scrollen | „Jetzt zeigt der Fahrplan meine Termine. Was noch offen ist, bleibt offen. Das Programm rät keine Frist.“ |

## Phase 4: Planung

### S5 – Amortisationsrechner

- **Bildtext:** „FISI-GUI: Das Projekt macht sich nach 5,93 Monaten bezahlt“
- **Zu sehen:** Ergebnis „Amortisationsdauer: 5,93 Monate“ und die Tabelle, in der Monat 6 mit 22,26 € zum ersten Mal positiv ist
- **Weg:** „Dokumentation“ → „Wirtschaftlichkeit rechnen“ → „Amortisation“ → „Rechnen“

### S6 – Dokument ohne Befund

- **Bildtext:** „FISI-GUI: Die Projektdokumentation hat keinen Befund“
- **Hinweis:** Zeigt jetzt dasselbe wie S8. Eines der beiden Bilder reicht.
- **Zu sehen:** „Kein Befund der geprüften Art“, Wörter, Seiten und der Prüfvermerk
- **Weg:** „Dokumentation“ → „Dokument prüfen“ → Datei `projektdokumentation.md` → „Dokument prüfen“

### S7 – Projektakte

- **Bildtext:** „Die Projektakte sammelt Entscheidungen und Zahlen“
- **Zu sehen:** Vorschau von `projektakte.md` mit den Tabellen „Entscheidungen“ und „Zahlen für Wirtschaftlichkeit“
- **Weg:** oben Datei `projektakte.md` wählen → „Vorschau“

### Abb. 1 – Zeitplan

- **Bildtext:** „Abb. 1: Zeitplan mit Meilensteinen M1 bis M6“
- **Empfehlung:** das eingebaute Diagramm behalten. Bildgeneratoren zeichnen Balken nicht zuverlässig in der richtigen Länge.

**Prompt deutsch:**

> Erstelle ein flaches, sachliches Balkendiagramm als Zeitplan im Format 16:9 auf weißem Hintergrund. Waagerechte Zeitachse vom 05.04. bis 30.04.2027 mit den Beschriftungen „05.04.“, „12.04.“, „19.04.“, „26.04.“. Sechs Zeilen mit je einem Balken: „Analyse, 4 h“ vom 05.04. bis 06.04., „Konzept, 7 h“ vom 08.04. bis 12.04., „Umsetzung, 13 h“ vom 13.04. bis 20.04., „Test, 4 h“ vom 22.04. bis 23.04., „Übergabe, 4 h“ vom 26.04. bis 27.04., „Dokumentation und Puffer, 8 h“ vom 28.04. bis 30.04. Am Ende jedes Balkens eine Raute mit „M1“ bis „M6“. Balken dunkelblau, Rauten orange. Gut lesbare serifenlose Schrift, kein weiterer Text, keine Logos.

**Prompt englisch:**

> Create a flat, factual Gantt chart in 16:9 on a white background. Horizontal time axis from 5 April to 30 April 2027 with the labels "05.04.", "12.04.", "19.04.", "26.04.". Six rows with one bar each, using exactly these German labels: "Analyse, 4 h" from 5 to 6 April, "Konzept, 7 h" from 8 to 12 April, "Umsetzung, 13 h" from 13 to 20 April, "Test, 4 h" from 22 to 23 April, "Übergabe, 4 h" from 26 to 27 April, "Dokumentation und Puffer, 8 h" from 28 to 30 April. A diamond labelled "M1" to "M6" at the end of each bar. Bars dark blue, diamonds orange. Clear sans-serif font, no other text, no logos.

### Abb. 3 – Netzplan

- **Bildtext:** „Abb. 3: Netzplan mit dem neuen Server opsi01“
- **Zu sehen:** Hyper-V-Host mit `dc01` und `opsi01`, Switch, Pilotgruppe, übrige 40 PCs gestrichelt

**Prompt deutsch:**

> Erstelle einen flachen, sachlichen Netzplan im Format 16:9 auf weißem Hintergrund. Oben ein Rahmen „Hyper-V-Host, Windows Server 2022“ mit zwei Servern darin: links „dc01, 192.168.10.10, AD, DNS, DHCP“, rechts hervorgehoben „opsi01, 192.168.10.20, neu: opsi 4.3, Debian 13“. Darunter in der Mitte ein Switch „sw01“. Unten links hervorgehoben eine Gruppe von PCs „Pilotgruppe, 8 PCs“, unten rechts eine Gruppe „übrige 40 PCs, nach dem Projekt“. Beide Server sind mit dem Switch verbunden, der Switch mit der Pilotgruppe durch eine durchgezogene und mit den übrigen PCs durch eine gestrichelte Linie. Neue Teile orange umrandet, alles andere dunkelblau und grau. Beschriftungen genau so übernehmen, keine Logos, kein weiterer Text.

**Prompt englisch:**

> Create a flat, factual network diagram in 16:9 on a white background. At the top a frame labelled "Hyper-V-Host, Windows Server 2022" containing two servers: left "dc01, 192.168.10.10, AD, DNS, DHCP", right and highlighted "opsi01, 192.168.10.20, neu: opsi 4.3, Debian 13". Below in the centre a switch "sw01". Bottom left, highlighted, a group of PCs "Pilotgruppe, 8 PCs"; bottom right a group "übrige 40 PCs, nach dem Projekt". Both servers connect to the switch; the switch connects to the pilot group with a solid line and to the remaining PCs with a dashed line. New parts outlined in orange, everything else dark blue and grey. Use the German labels exactly, no logos, no other text.

### Aufnahme A3 – Rechner und Projektakte (50 Sekunden)

**Vorbereitung:** „Dokumentation“ → „Wirtschaftlichkeit rechnen“ → „Amortisation“, Felder leer.

| Zeit | Klick | Gesprochener Text |
|---|---|---|
| 0:00–0:06 | nichts, der leere Rechner ist zu sehen | „Lohnt sich mein Projekt? Das rechne ich hier nach, ohne KI.“ |
| 0:06–0:18 | „1.866“, „318“ und „3,29“ eintragen | „Das Projekt kostet 1.866 Euro. Es spart 318 Euro im Monat. Der Strom kostet 3 Euro 29 im Monat.“ |
| 0:18–0:21 | „Rechnen“ | „Rechnen.“ |
| 0:21–0:33 | auf die Zeile „Monat 6“ in der Tabelle zeigen | „Nach 5,93 Monaten ist das Geld wieder drin. In Monat 6 steht hier zum ersten Mal ein Plus.“ |
| 0:33–0:44 | Datei `projektakte.md` wählen, „Vorschau“ öffnen, zu „Entscheidungen“ scrollen | „In der Projektakte steht dieselbe Zahl. Und hier sehe ich, warum ich mich für opsi entschieden habe.“ |
| 0:44–0:50 | stehen lassen | „So passen Rechner, Akte und Dokumentation zusammen. Alle Zahlen sind erfunden.“ |

## Phase 5: Durchführung

### S8 – Dokument mit allen Teilen prüfen

- **Bildtext:** „FISI-GUI: Prüfung der Projektdokumentation mit Kunden- und Administratordokumentation“
- **Zu sehen:** Ergebnis von „Dokument prüfen“. „Kein Befund der geprüften Art“, dazu Wörter, Seiten und der Prüfvermerk.
- **Weg:** „Dokumentation“ → „Dokument prüfen“ → Datei `projektdokumentation.md` → „Dokument prüfen“

### S9 – Umsetzungsstand in der Projektakte

- **Bildtext:** „Die Projektakte zeigt jeden Arbeitsschritt mit Stunden und Nachweis“
- **Zu sehen:** Vorschau von `projektakte.md` mit den Tabellen „Durchgeführte Tätigkeiten“ und „Messwerte“
- **Weg:** oben Datei `projektakte.md` wählen → „Vorschau“

### Abb. 4 – Neuer Ablauf

- **Bildtext:** „Abb. 4: Neuer Ablauf, nur die Schritte mit dickem Rand sind Handarbeit“
- **Zu sehen:** sechs Schritte, davon drei von Hand und drei automatisch

**Prompt deutsch:**

> Erstelle ein flaches, sachliches Ablaufdiagramm im Format 16:9 auf weißem Hintergrund. Sechs Kästen in einer Reihe von links nach rechts, verbunden mit Pfeilen: „PC in opsi anlegen“, „Secure Boot aus, Netzwerkstart“, „Windows und Treiber“, „opsi-Agent und Domäne“, „5 Programme“, „Secure Boot ein, Checkliste“. Die Kästen 1, 2 und 6 sind weiß mit dickem orangem Rand und einem kleinen Hand-Symbol. Die Kästen 3, 4 und 5 sind hellgrau mit dünnem Rand und einem kleinen Zahnrad-Symbol. Gut lesbare serifenlose Schrift, Beschriftungen genau so übernehmen, keine Logos, kein weiterer Text.

**Prompt englisch:**

> Create a flat, factual process diagram in 16:9 on a white background. Six boxes in one row from left to right, connected by arrows, using exactly these German labels: "PC in opsi anlegen", "Secure Boot aus, Netzwerkstart", "Windows und Treiber", "opsi-Agent und Domäne", "5 Programme", "Secure Boot ein, Checkliste". Boxes 1, 2 and 6 are white with a thick orange outline and a small hand icon. Boxes 3, 4 and 5 are light grey with a thin outline and a small gear icon. Clear sans-serif font, no logos, no other text.

### Abb. 5 – Start des PCs

- **Bildtext:** „Abb. 5: Start des PCs mit neuen Programmen“
- **Zu sehen:** vier Bilder für Beschäftigte ohne IT-Kenntnisse. Das Schloss ist nur ein Symbol und kein Nachbau der echten Anzeige.

**Prompt deutsch:**

> Erstelle eine flache, freundliche Anleitung in vier Bildern nebeneinander, Format 16:9, weißer Hintergrund. Jedes Bild zeigt denselben Büro-Bildschirm: 1. ein Finger drückt den Einschaltknopf, Beschriftung „1. PC einschalten“. 2. ein großes Schloss-Symbol auf dunklem Bildschirm, Beschriftung „2. Schloss erscheint: bitte warten“. 3. ein neutrales Anmeldefeld ohne Namen, Beschriftung „3. Anmeldung erscheint“. 4. ein einfacher Schreibtisch-Bildschirm, Beschriftung „4. Anmelden wie immer“. Bild 2 ist orange umrandet. Keine Logos, keine echten Programme, keine Personen im Gesicht erkennbar, kein weiterer Text.

**Prompt englisch:**

> Create a flat, friendly four-panel guide side by side in 16:9 on a white background. Every panel shows the same office monitor, with exactly these German captions: panel 1, a finger pressing the power button, "1. PC einschalten"; panel 2, a large padlock symbol on a dark screen, "2. Schloss erscheint: bitte warten"; panel 3, a neutral login field without a name, "3. Anmeldung erscheint"; panel 4, a plain desktop screen, "4. Anmelden wie immer". Panel 2 has an orange outline. No logos, no real software, no recognisable faces, no other text.

### Z2 – Softwarestand der Pilotgruppe

- **Bildtext:** „Softwarestand der Pilotgruppe (Illustration, mit KI erzeugt, keine echte Ansicht von opsi)“
- **Nur für die Präsentation.** In die Dokumentation gehört das Bild nicht. Dort steht die Soll-Liste in Anlage A4.
- **Zu sehen:** Tabelle mit 8 PCs und fünf Programmen, überall ein Haken

**Prompt deutsch:**

> Erstelle die Ansicht einer frei erfundenen, schlichten Verwaltungssoftware im Format 16:9. Überschrift „Softwarestand Pilotgruppe“. Tabelle mit acht Zeilen: „pc041“, „pc042“, „nb043“, „pc007“, „pc012“, „pc019“, „pc023“, „pc031“. Fünf Spalten: „Firefox ESR“, „7-Zip“, „LibreOffice“, „PDF24“, „DWG TrueView“. In jeder Zelle ein grüner Haken. Darunter „8 von 8 PCs aktuell“. Unten rechts klein „Illustration, frei erfunden“. Heller Hintergrund, dunkelblaue Schrift, keine Logos, kein weiterer Text.

**Prompt englisch:**

> Create the screen of a made-up, plain administration tool in 16:9. Heading "Softwarestand Pilotgruppe". A table with eight rows: "pc041", "pc042", "nb043", "pc007", "pc012", "pc019", "pc023", "pc031". Five columns: "Firefox ESR", "7-Zip", "LibreOffice", "PDF24", "DWG TrueView". A green check mark in every cell. Below the table "8 von 8 PCs aktuell". Small text bottom right: "Illustration, frei erfunden". Light background, dark blue text, no logos, no other text.

### Aufnahme A4 – Vom Test zur fertigen Dokumentation (55 Sekunden)

**Vorbereitung:** `pdf/projektdokumentation.pdf` ist bei Tabelle 14 offen, dort sind die Tabellen besser lesbar als in der Vorschau der App. Ab 0:32 zu FISI-GUI wechseln.

| Zeit | Klick | Gesprochener Text |
|---|---|---|
| 0:00–0:09 | auf Tabelle 14 zeigen | „Früher hat eine Installation 180 Minuten Handarbeit gekostet. Jetzt sind es 29 bis 38.“ |
| 0:09–0:22 | zu Tabelle 15 scrollen, auf T4 und T7 zeigen | „Zwei Tests sind durchgefallen. Das lasse ich stehen, denn ich zeige auch, wie ich die Fehler behoben habe.“ |
| 0:22–0:32 | zu Kapitel 6.3 scrollen | „Einmal war ein altes Programm übrig. Und einmal habe ich Secure Boot vergessen.“ |
| 0:32–0:37 | „Dokumentation“ → „Dokument prüfen“ → „Dokument prüfen“ | „Jetzt prüft die App das ganze Dokument, ohne KI.“ |
| 0:37–0:49 | auf „Kein Befund“ und den Prüfvermerk zeigen | „Kein Befund. Darunter steht auch, was die App nicht prüft: ob der Inhalt fachlich stimmt. Das muss ich selbst können.“ |
| 0:49–0:55 | stehen lassen | „Projekt und Zahlen sind frei erfunden.“ |

## Phase 6: Abschluss

### S10 – Fachgespräch in der App

- **Bildtext:** „FISI-GUI: Vorbereitung auf das Fachgespräch“
- **Zu sehen:** Bereich „Fachgespräch“, daneben die Vorschau von `fachgespraech-fragen.md` mit Frage 4 zu Secure Boot
- **Weg:** „Fachgespräch“ → oben Datei `fachgespraech-fragen.md` wählen → „Vorschau“

### S11 – Export

- **Bildtext:** „FISI-GUI: Die fertige Dokumentation wird als PDF ausgegeben“
- **Zu sehen:** Bereich „Abgabe“ mit dem Exportformular und der Datei `projektdokumentation.md`
- **Weg:** „Abgabe“ → „Exportieren“ → Datei `projektdokumentation.md`

### Z3 – Vorher und nachher

- **Bildtext:** „Arbeitszeit je Installation: vorher 180 Minuten, nachher 33 Minuten“
- **Nur für die Präsentation.** Der genaue Durchschnitt ist 32,7 Minuten.
- **Zu sehen:** zwei Balken, die Länge passt zu den Zahlen (180 zu 33)

**Prompt deutsch:**

> Erstelle ein flaches, sachliches Balkendiagramm im Format 16:9 auf weißem Hintergrund. Überschrift „Arbeitszeit je PC-Installation“. Zwei waagerechte Balken untereinander: oben ein langer grauer Balken „vorher: 180 min“, unten ein kurzer oranger Balken „nachher: 33 min“. Der untere Balken ist knapp ein Fünftel so lang wie der obere. Eine dünne gestrichelte senkrechte Linie bei einem Viertel der Länge des oberen Balkens mit der Beschriftung „Ziel: höchstens 45 min“. Gut lesbare serifenlose Schrift, keine Logos, kein weiterer Text.

**Prompt englisch:**

> Create a flat, factual bar chart in 16:9 on a white background. Heading "Arbeitszeit je PC-Installation". Two horizontal bars, one above the other: a long grey bar on top labelled "vorher: 180 min", a short orange bar below labelled "nachher: 33 min". The lower bar is slightly less than one fifth as long as the upper one. A thin dashed vertical line at one quarter of the upper bar's length, labelled "Ziel: höchstens 45 min". Clear sans-serif font, no logos, no other text.

### Aufnahme A5 – Vom fertigen Text zur Abgabe (50 Sekunden)

**Vorbereitung:** `pdf/projektdokumentation.pdf` ist bei Tabelle 18 offen. Ab 0:20 zu FISI-GUI wechseln, ab 0:30 zurück zum PDF.

| Zeit | Klick | Gesprochener Text |
|---|---|---|
| 0:00–0:11 | auf Tabelle 18 zeigen | „40 Stunden geplant, 40 gebraucht. Eine Stunde mehr für die Umsetzung, dafür ist der Puffer weg.“ |
| 0:11–0:20 | zu Kapitel 8.2 scrollen | „Hier steht auch, was ich anders machen würde. Prüfer fragen danach.“ |
| 0:20–0:30 | „Abgabe“ → „Exportieren“ öffnen und das Formular zeigen | „Für die Abgabe macht die App aus dem Text eine PDF-Datei mit Deckblatt und Inhaltsverzeichnis.“ |
| 0:30–0:42 | zum PDF wechseln, Deckblatt, Verzeichnis und Kundendokumentation zeigen | „Kunden- und Administratordokumentation haben eigene Seitenzahlen, so wie es die IHK zu Leipzig verlangt.“ |
| 0:42–0:50 | stehen lassen | „Dieses Projekt ist ein erfundener Testfall. Bei Dir müssen Projekt und Zahlen echt sein.“ |
