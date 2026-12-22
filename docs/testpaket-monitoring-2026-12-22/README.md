# Testpaket „Monitoring“ für FISI-GUI

> **Frei erfundener Testfall, komplett mit KI erstellt.** Betrieb, Personen, Preise, Termine und Messwerte gibt es nicht. Die betriebliche Freigabe ist keine IHK-Genehmigung.

**Projekt:** Jonas Reuter, Azubi im 3. Jahr, führt bei der Mühlgrund Verpackungen GmbH eine Überwachung mit Checkmk Raw für 29 Systeme ein.

Getestet gegen `origin/main`, Commit `8fdf911` (Skill 2.1.0), am 22.12.2026.

## Lieferumfang

| Datei | Zweck |
|---|---|
| `fertige-arbeit/projektdokumentation.pdf` | **die komplette Arbeit**, 25 Seiten mit Deckblatt, Verzeichnis, Antrag, Textteil, Anlagen, Kunden- und Admindoku |
| `fertige-arbeit/` (übrige Dateien) | Word-Fassung der Doku, Antrag und Freigabe als PDF |
| `projekt-laden.json` | alles in einer Datei für die Web-Version („Deine Dateien“ → „Projekt laden …“), ohne die Abbildungen |
| `projekt/projektantrag.md` | Antrag, 40 Stunden, absichtlich sauber |
| `projekt/betriebliche-freigabe.md` | Freigabe durch den Betrieb |
| `projekt/projektdokumentation.md` | Doku mit eingebauten Mängeln |
| `projekt/projektakte.md` | Fakten, Entscheidungen, offene Punkte (richtige Werte) |
| `projekt/wirtschaftlichkeit.md`, `projekt/nutzwertanalyse.csv` | Kosten, Amortisation, TCO, Strom, Nutzwert (richtige Werte) |
| `projekt/anlagen/` | Netzplan und Alarmweg |
| `fachgespraech-uebung.md` | 14 Prüferfragen mit Azubi-Antworten, dazu 3 schwache Antworten |
| `ki-protokoll.md` | wo KI benutzt wurde, mit Eingaben |
| `checkliste.md` | Schritt für Schritt durch die App |
| `ki-laeufe/` | Antworten der KI: Review, Kritischer Prüfer, Fachgespräch |
| `bildliste.md`, `screenshots/` | 15 echte Screenshots |

## Testziele: eingebaute Mängel

Zeilen beziehen sich auf `projekt/projektdokumentation.md`.

| Nr | Mangel | Zeile | Prüfung ohne KI | Wer soll es finden? |
|---|---|---|---|---|
| M1 | 27 Systeme statt 29 | 307 | meldet nichts | KI (**gefunden**) |
| M2 | Amortisation „rund 8 Monate“, laufende Kosten vergessen (richtig 10,12) | 164 | meldet nichts | KI (**gefunden**); von Hand mit dem Rechner |
| M3 | Muss-Anforderung A5 (SMS) ohne Test, fehlt im Abnahmeprotokoll, trotzdem „alle Anforderungen erfüllt“ | 180, 307, 428–438 | nur über den Abgleich, den Du selbst bewertest | KI (**gefunden**) |
| M4 | vier verschiedene Datumsformate | 96–100 | meldet nichts | KI (**gefunden**) |
| M5 | Abb. 2 wird im Text nicht erwähnt | 226 | **gefunden** | – |
| M6 | „79 % gesenkt“ ist nur geschätzt | 332 | **gefunden** | – |
| M7 | Floskel „reibungslos“ | 332 | **gefunden** | – |
| M8 | Textteil zu kurz (PDF: 21 Seiten gesamt, Textteil rund 12,5 statt 15 bis 25) | – | **gefunden**, wenn „Mindestens Seiten“ = 15 | – |
| M9 | zwei offene Platzhalter | 16, 18 | **gefunden** | – |

M6 bis M9 kamen beim Schreiben dazu und standen nicht im freigegebenen Vorschlag. Die Prüfung meldet außerdem 10 Absätze ohne Beleg (`beleg.absatz`). Die sind nicht eingebaut, sondern normale Hinweise.

**Sollwerte:** Antrag 0 Befunde und 40 von 40 Stunden. Doku 16 Befunde mit „Mindestens Seiten“ = 15, sonst 15.

## Beim Durchlauf aufgefallen

1. **Schritt zu früh abgehakt:** „Gefundene Aufgaben erledigen“ ist schon vor der ersten Prüfung als erledigt markiert, und der Fahrplan zählt ihn mit. Ursache: `facharbeit/gui/fisi_gui/static/guide/plan.js:176`, `fertig: !t` fragt nicht ab, ob es einen Lauf gab. Behoben auf dem Branch `fix/open-tasks-step-before-check`.
2. **Feld aus der eigenen Vorlage wird falsch gelesen:** Steht in der Projektakte unter „Prüfungstermin / Abgabefrist“ beides, landet der ganze Text im Feld „Prüfungstermin“ und der Abgabetag bleibt leer.
3. **Geführter Antrag lehnt den Testantrag ab:** Er bietet stattdessen eine Kopie an und lässt das Original unverändert. Das ist als Schutz so gebaut. Die Stunden müssen dann neu eingetragen werden.
4. **Lokal und Web unterscheiden sich:** „Antrag geführt“, der Rechner mit Reglern und die Phase „Durchführung“ gibt es nur in der Web-Version.

5. **Tabellen ohne Verweis meldet die Prüfung ohne KI nicht:** Tabelle 7 wird im Text nie genannt. `check_doc.py` prüft das nur bei Abbildungen. Gefunden hat es die KI.
6. **Schmale Tabellen in KI-Antworten:** Spalten brechen mitten im Wort um („H / 1“, „smstool / s“), siehe Screenshots 13 und 15.
7. **„Nur lesen“ hält:** Die KI wollte in Review und Fachgespräch die Projektakte ergänzen. Das wurde abgelehnt, alle Projektdateien sind unverändert.
8. **Falsche Kopfzeile im PDF-Export:** Auf der ersten Seite der Kundendokumentation steht noch der Haupttitel, auf der ersten Seite der Administratordokumentation steht „Kundendokumentation“. Ursache: `abschlussarbeit/assets/fisi.typ:94` liest den Teil, bevor die Überschrift ihn setzt. Gefunden durch ein externes Gutachten (GPT), nicht durch die App.

## Ergebnis der KI-Läufe (22.12.2026)

| Mangel | Review | Kritischer Prüfer | Fachgespräch |
|---|---|---|---|
| M1 27 statt 29 Systeme | gefunden (H2) | gefunden (H2) | Frage 3 |
| M2 Amortisation | gefunden (H1) | gefunden (H1) | Frage 2 |
| M3 SMS ohne Test | gefunden (K1) | gefunden (K1) | Frage 1 |
| M4 Datumsformate | gefunden (N1) | gefunden (N1) | – |
| M5 Abb. 2 ohne Verweis | gefunden (N2) | gefunden (N2) | – |
| M6 „79 %“ nur geschätzt | gefunden (H3) | gefunden (H3) | – |
| M7 „reibungslos“ | gefunden (M2) | gefunden (M2) | – |
| M8 Textteil zu kurz | gefunden (M7) | gefunden (M7) | – |
| M9 offene Platzhalter | gefunden (H5) | gefunden (H5) | – |

In Klammern stehen die Nummern der KI-Berichte, nicht die Mängelnummern von oben.

**Einschränkungen:**

- Die KI durfte alle Projektdateien lesen. In der Projektakte steht, dass der SMS-Test fehlt, und in `wirtschaftlichkeit.md` steht die richtige Amortisation. M2 und M3 waren dadurch leichter zu finden.
- Der Kritische Prüfer hat das Review aus dem Verlauf gelesen. Seine Treffer sind keine unabhängige Bestätigung.
- Jeder Modus lief nur einmal.

**Echte Schwächen der Geschichte, die nicht geplant waren:** Die Mitschrift über zwei Wochen passt nicht zur viertägigen Analyse. Kein kritisches System wurde im Test abgeschaltet. „Guthaben“ der SIM-Karte widerspricht dem Firmenvertrag. Die Datenschutzaussage aus dem Antrag fehlt in der Doku. Sie bleiben als zusätzliche Testfälle drin.

**Fachgespräch:** Die falsche Antwort zur Amortisation und die schwache zu SNMPv3 hat die KI nicht durchgehen lassen, sondern nachgefragt. Übungseinschätzung: 79,5 von 100 Punkten bei vier bewerteten Fragen.

**Angezeigte Kosten:** Review 2,05 USD, Kritischer Prüfer 2,44 USD, Fachgespräch 1,09 USD, zusammen 5,57 USD. Die Läufe gingen über das Claude-Abo.

Nicht getestet: „IHK-Vorgaben prüfen“, „Technik prüfen“, „Präsentation vorbereiten“, „Abschlusskontrolle“ und KI in der Web-Version.

## Gegenprobe: Gutachten von GPT-6.3 Astra (22.12.2026)

GPT hat nur die fertigen Dateien bekommen, nicht die Projektakte und nicht `wirtschaftlichkeit.md`. Ergebnis: 73 von 100 Punkten, selbst genannte Spanne 63 bis 82.

- **Gefunden:** M1, M2, M3, M4, M6, M8, M9. **Nicht genannt:** M5 (Abb. 2 ohne Verweis) und M7 („reibungslos“).
- **Nur GPT:** falsche Kopfzeile im PDF; ein erreichbares NAS belegt keine gelungene Sicherung, damit wackelt auch die Zeitersparnis; Kürzel A1 bis A5 doppelt vergeben; Zabbix fehlt im 5-Jahres-Vergleich; Wiederanlauf von MON01 zu knapp.
- **Nur die App:** kein kritisches System im Test abgeschaltet; zweiwöchige Mitschrift passt nicht zur viertägigen Analyse; Tabelle 7 ohne Verweis.
- **Vorgabe im Prompt:** GPT sollte ignorieren, dass die Arbeit ein erfundener Testfall ist. Sein Urteil zur Eigenleistung gilt deshalb nur unter dieser Annahme und sagt nichts darüber, ob es KI-Text erkennt.
