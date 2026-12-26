# ADR 0006: Systemtext je Modus statt des ganzen Skills

- Status: angenommen
- Datum: 2026-12-21
- Ändert: [ADR 0004](0004-claude-api-own-endpoint.md), Punkt 4 (das Modell bekommt den ganzen Skill als Systemtext)

## Kontext

Läufe über den eigenen Endpunkt (Web-Version, Desktop-App im Web-Modus, iPhone) schicken bei jedem Aufruf den ganzen Skill als Systemtext mit: `SKILL.md`, alle 12 Modi, alle 16 Referenzen und das Profil, zusammen rund 160.000 Zeichen. Die Nachricht des Prüflings samt Datei und Projektakte macht davon nur 7.000 bis 9.000 Zeichen aus (Probelauf vom 20.12.2026, #88).

Bei OpenAI-kompatiblen Endpunkten gibt es kein Prompt-Caching. Der Prüfling zahlt dort jede Runde voll, im Fachgespräch sechsmal für zusammen rund 5.000 Zeichen Antwort. Modelle mit kurzem Kontextfenster scheiden aus, obwohl ADR 0004 frei gewählte Endpunkte vorsieht. Und es geht mehr an den Endpunkt, als der Schritt braucht.

Jeder Lauf gehört zu genau einem Modus. Jeder Modus nennt die Referenzen, die er braucht.

## Entscheidung

1. Der Systemtext eines Laufs enthält den Vorspann, die ganze `SKILL.md`, `references/integritaet.md`, das Profil, den gewählten Modus und die Referenzen, die dieser Modus nennt.
2. **Zählt eine Nennung:** jede Nennung einer Referenz in der Modusdatei, als `references/name.md` oder als bloßer Name, der in `references/` existiert. Nicht nur die Zeile „Lade:“. Verweise innerhalb einer Referenz zählen nicht; die Referenzen verweisen so dicht aufeinander, dass sonst fast der ganze Skill zurückkäme.
3. `integritaet.md` geht immer mit. `SKILL.md` verlangt sie, sobald es um ein IHK-Projekt oder eine benotete Arbeit geht, und das ist in diesem Programm praktisch jeder Lauf.
4. Andere Modusdateien gehen nicht mit. Der Vorspann nennt, welche Referenzen beiliegen und welche nicht, und sagt dem Modell, dass der Prüfling einen anderen Modus in der App wählt.
5. **Reihenfolge:** Block 1 ist für alle Modi gleich (Vorspann, `SKILL.md`, `integritaet.md`, Profil), Block 2 hängt vom Modus ab (Liste der beigelegten und fehlenden Referenzen, Modus, Referenzen). Bei der Messages-API steht nach jedem Block ein Cache-Punkt. Bei OpenAI-kompatiblen Endpunkten gehen beide Blöcke als eine Systemnachricht.
6. `modes.py` leitet die Zuordnung „Modus → Referenzen“ aus den Modusdateien ab und liefert Block 1, die Modi, die Referenzen und die Zuordnung einmal aus. Nennt ein Modus eine Referenz, die es nicht gibt, schlägt der Bau fehl. Der Browser setzt den Systemtext je Lauf zusammen.
7. Rückfragen in einem Gespräch schicken denselben Systemtext wie die erste Runde.

## Folgen

- Je nach Modus sinkt der Systemtext von rund 160.000 auf 32.000 (`sources`) bis 87.000 Zeichen (`ihk`). Die Größen je Modus gibt ein Test aus.
- Bei der Messages-API greift das Caching für Block 1 über alle Modi hinweg, für Block 2 innerhalb eines Modus.
- Fehlt einem Modus eine Referenz, die er nicht nennt, sieht das Modell sie nicht mehr. Verliert ein Modus dadurch, bekommt er die fehlende Referenz über seine Modusdatei zurück.

## Vergleich vor der Annahme

Am 21.12.2026 liefen `antrag`, `write` und `fachgespraech` (4 Runden) je zweimal mit dem ganzen Skill und je zweimal mit dem Systemtext je Modus, in der Web-Version gegen `gpt-6.2-sol`, mit dem erfundenen Projekt aus dem Probelauf vom 20.12. und wörtlich gleichen Eingaben des Prüflings (24 Aufrufe). Ein mechanischer Abgleich der genannten Befunde ergab keinen Unterschied: Beide Fassungen finden im Antrag den doppelten Durchführungszeitraum, die offene Produktwahl und die Fundstellen, im Fazit den Widerspruch zwischen 13 h 10 min und dem Ziel unter 4 h und setzen Platzhalter statt erfundener Zahlen, im Fachgespräch stellen sie je Runde eine Frage, haken bei der Ausrede nach und enden mit Übungsnote und Empfehlungen. Einzelne Abweichungen streuen auch zwischen zwei Läufen derselben Fassung.

Grenzen: nur ein Modell (Sol), keine Bewertung der Formulierung, und die neue Fassung verrät sich, weil sie fehlende Dateien nennt.
- Nachtrag (#126): Vorlagen, die ein Modus als `templates/<name>.md` nennt, gehen mit Block 2 dieses Modus mit, nach den Referenzen. Eine genannte, aber fehlende Vorlage lässt den Bau scheitern. Heute betrifft das `templates/ihk-projektantrag.md` in `antrag` und `plan`.
- Lokale Version und Desktop-App mit Claude CLI sind nicht betroffen: Die CLI liest die Dateien selbst.
- Nachtrag (25.12.2026): Die Bewertungsraster stehen in den Kammerdateien, nicht in `profile.json`. Das Profil gehört zu Block 1 und ginge sonst mit allen Rastern in jeden Lauf. Das Musterraster und die Regel, welches Raster gilt, stehen in `references/qualitaetspruefung.md` und gehen nur mit den Modi mit, die sie nennen.
- Nachtrag (24.12.2026): Nennt die Projektakte eindeutig eine Kammer mit eigenem FISI-Profil und gilt FISI (bei fehlender Berufsangabe das Standardprofil), geht deren Datei `references/kammer-<key>.md` in jedem Modus mit Block 2 mit, nach den Referenzen. Auch Schreibmodi brauchen sie, weil einzelne Kammern generative KI ausschließen. Block 1 bleibt für alle Kammern gleich, die übrigen Kammerdateien gehen nicht mit. Die Erkennung benutzt den vollständigen Kammer- und Berufskatalog, auch Leipzig ohne eigene Kammerdatei. Bei einer mehrdeutigen Kammer oder einem ausdrücklich anderen bzw. unbekannten Beruf wird keine FISI-Kammerdatei beigelegt.
- Nachtrag (26.12.2026), ersetzt den Nachtrag vom 24.12.2026: Die Kammer wird nicht mehr erkannt. Der Prüfling legt sie fest, gespeichert als Schlüssel in der Zeile „Kammerprofil“ der Projektakte. Fehlt sie, startet kein Lauf, außer in `style` und `export`. Das Profil steht jetzt in Block 2 und enthält nur die festgelegte Kammer; Block 1 bleibt für alle Kammern gleich und nennt keine. Leipzig hat eine eigene Kammerdatei wie alle anderen. Grund: Ein Ortsname im Text („Standort Essen“) sagt nichts über die zuständige Kammer, und Werte einer anderen Kammer im Systemtext kann das Modell für eine Vorgabe der eigenen halten.
