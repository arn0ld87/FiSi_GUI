> Unveränderte Antwort der App, Modus „IHK-Vorgaben prüfen“, 22.12.2026, erste vollständige Fassung der Dokumentation. 139 s, angezeigt 1,563 USD. Testfall, frei erfunden.

# Prüfbericht: Projektdokumentation Softwareverteilung (/fisi-ihk, 22.12.2026)
> Simulation zur Vorbereitung, keine Entscheidung der IHK und keine Notenprognose.

**Ergebnis:** Am schwersten wiegen inhaltliche Widersprüche. Anforderung A8 gilt als erfüllt, obwohl das Dokument das Gegenteil beschreibt. Die Nutzwertanalyse übergeht ein Muss-Kriterium, und die Einsparung passt nicht zum eigenen Wartungsplan. An den Formalien der PDF habe ich bei Umfang, Deckblatt und Reihenfolge nichts zu beanstanden.

**Status der Vorgaben:** V = verbindlich, E = Empfehlung

## KRITISCH (nur bei echter Abgabe)
Das Dokument ist offen als Testfall gekennzeichnet. Eingereicht wären diese Punkte ausschließend:

| Nr | Fundstelle | Befund | Grundlage | Empfehlung |
|---|---|---|---|---|
| 1 | Vermerk vor Kap. 1, Deckblatt | Projekt, Messwerte und Abnahme sind erfunden. | V, L-FISI: reales Projekt | Nicht einreichen, nur als Übung nutzen. |
| 2 | Hilfsmittel, Tab. 20 und Schlusssatz „Entscheidungen, Messungen und Tests stammen von mir“ | Laut Projektakte hat Claude das ganze Testpaket geschrieben. Tab. 20 nennt nur acht einzelne Einsätze. | V, L-KI | Tatsächlichen Einsatz angeben. |
| 3 | PDF S. 9, Zeitnachweis | Die persönliche Erklärung (ohne fremde Hilfe, KI gekennzeichnet) ist nicht enthalten. | V, L-NW | Aktuelles IHK-Formular verwenden. |

## HOCH

| Nr | Fundstelle | Befund | Grundlage | Empfehlung |
|---|---|---|---|---|
| 4 | Tab. 8 (A8), Tab. 15 (T8), Kap. 7.2, Kundendoku Kap. 2 und 3 | A8 verlangt „keine Installation während der Arbeitszeit“. T8 prüft nur, dass bis zum nächsten Start nichts passiert. In Kap. 7.2 erschien die Sperre „am Morgen“. Die Kundendoku nennt erst „nach 16:00 Uhr“, dann eine Installation beim Einschalten. A8 und A6 fehlen im Abnahmeprotokoll. | V, L-111: Tests/Abnahme (6 P.) | A8 und T8 gleich formulieren, Kundendoku angleichen, Fazit in 8.1 anpassen. |
| 5 | Kap. 4.1, Tab. 8 (A1), Tab. 10 | Intune installiert laut Text kein Windows auf eine leere Festplatte und verfehlt damit das Muss A1. Trotzdem erhält es 7 von 10 Punkten beim Funktionsumfang. Ein Ausschluss über Muss-Kriterien fehlt. Punkte für „Bedienung“ und „Weiter von Hand“ sind nicht begründet. | V, VO § 20 und L-111: Variantenvergleich (3 P.); Hinweis im Bescheid | Zuerst Muss-Kriterien prüfen, dann bewerten. An der Wahl von opsi ändert das nichts. |
| 6 | Tab. 7, Admindoku Tab. 33 | 48 von 79,5 gesparten Stunden beruhen auf 1 h Updatepflege im Monat. Tab. 33 verlangt aber drei wöchentliche und zwei monatliche Aufgaben, dazu kommt der Paketbau. Ohne Einsparung bei Updates dauert die Amortisation rund 15,2 statt 5,93 Monate. | V, L-111: Wirtschaftlichkeit (4 P.) | Die Stunde aus den Einzelaufgaben herleiten oder den Wert anpassen. |
| 7 | Kap. 5.1, 6.2, Anlagen A3 bis A5 | Alle Testergebnisse stehen nur als Text in Tabellen. Screenshots, Protokollauszüge oder Ausgaben fehlen, etwa zu `health-check`, zur opsi-Übersicht oder zu `Confirm-SecureBootUEFI`. | V, L-111: Tests/Abnahme; Nachweisform E | Für T1, T4, T6 und T7 je einen Nachweis in die Anlagen. Platz ist da: 6 von 20 Seiten. |
| 8 | Kundendoku, Textteil, Kap. 4.3 | Die KI-Einsätze vom 26.04. (Kundendoku) und 29.04. (ganzer Textteil) stehen nur in Tab. 20, nicht an der Einsatzstelle. Kap. 4.3 nennt das Datum, aber kein Werkzeug. | V, L-KI | Kennzeichnung an den drei Stellen ergänzen. |

## MITTEL

| Nr | Fundstelle | Befund | Grundlage | Empfehlung |
|---|---|---|---|---|
| 9 | Kap. 1.2 und 8.1, Antrag 4.3 | „Alle vier Ziele aus dem Antrag“ lässt die qualitativen Ziele weg. „Alle PCs gleich eingerichtet“ ist nicht belegt: Anlage A4 prüft nur Programmversionen, und fünf PCs behielten ihr altes Windows. | V, L-111: Abweichungen begründen | Qualitative Ziele in Tab. 17 aufnehmen, Abweichung begründen. |
| 10 | Quellenverzeichnis, Kap. 4.1 | Alle Quellen wurden „am 22.12.2026 abgerufen“, die Recherche fand laut Text aber am 08.04.2027 statt. Die Erklärung steht nur in einem unsichtbaren Kommentar. | V: Quellenangabe; Stimmigkeit E | Abrufdaten angleichen oder sichtbar erklären. |
| 11 | Tab. 2 und 6, Anlage A1 (27.04.), Kap. 7.2 | Für die Einweisung sind 2 h des Administrators angesetzt, Einweisung und Abnahme dauerten zusammen aber 1 h. In diese Stunde fallen auch eine PC-Neuinstallation und ein Paketbau. | V, L-111: Ablaufplanung (3 P.) | Stunden erklären oder korrigieren. |
| 12 | Tab. 14, Anlagen A1 und A3 (22.04.) | Von 3 h Testzeit entfallen 98 min auf T2. Für die übrigen acht Tests bleiben 82 min, darunter 40 Programmstarts und die Kontrolle an 8 PCs. | wie Nr. 11 | Ablauf des Testtags erläutern, zum Beispiel parallele Schritte. |
| 13 | Kap. 6.3 und 7.2, Anlagen A4 und A6 | Nach den Tests wurde das 7-Zip-Paket geändert und am Abnahmetag neu gebaut, `pc041` wurde neu installiert. Für diesen Stand ist keine Prüfung dokumentiert, auch keine ausgefüllte Checkliste. | V, L-111: Tests/Abnahme | Ausgefüllte Checkliste zu `pc041` beilegen, falls vorhanden. |
| 14 | Kap. 7.1, Anlage A5, Admindoku Kap. 10 | Die Wiederherstellung ist ungetestet, die Abnahme lautet dennoch „keine Mängel“. In Tab. 8 fehlt eine Anforderung zur Datensicherung. | V, VO § 20 Nr. 5: Schutzmaßnahmen | Als Restrisiko benennen und im Protokoll „abgenommen mit offenen Punkten“ schreiben. |
| 15 | Kundendoku Kap. 3 und 7 | Sperrbildschirm und opsi-configed werden nur beschrieben, es gibt keine Bildschirmansicht. | V: Kundendoku (10 P.); Screenshots E | Je einen Screenshot einfügen. |

## NIEDRIG

| Nr | Fundstelle | Befund | Grundlage | Empfehlung |
|---|---|---|---|---|
| 16 | Tab. 8 und 22 | A1 bis A6 bezeichnet sowohl Anforderungen als auch Anlagen. | E | Anforderungen zum Beispiel M1 bis M8 nennen und die Meilensteine dann umbenennen. |
| 17 | Admindoku Kap. 5, Schritt 5 | „Kapitel 6.3“ steht ohne „der Projektdokumentation“, die Admindoku hat eigene Kapitelnummern. | V: Verweise nachvollziehbar | Verweis ergänzen. |
| 18 | Tab. 12 und 15 (T6) | Der HTTP-Test steht nicht im Testplan, obwohl Kap. 6.1 sagt, das erwartete Ergebnis habe vorher festgestanden. | E | Tab. 12 ergänzen oder als Zusatztest nennen. |
| 19 | Tab. 2 und 6 | „Ausbilderin“ wird nicht eingeführt. Dass es die IT-Leiterin ist, steht nur in anderen Dateien. | E | In Kap. 1.1 ergänzen. |
| 20 | Kap. 4.1, 8.2 | Umgangssprache: „mit dem USB-Stick ran“, „schönreden“, „was wirklich los war“. | V, L-111: Gestaltung | Sachlich formulieren. |

## Prüfumfang
- **Nicht maschinell geprüft:** `check_doc.py` lief nicht, weil die Freigabe fehlte; `check_pdf.py` habe ich nicht gestartet.
- **Von Hand geprüft:** Summen, Amortisation, Gesamtkosten und Nutzwerte habe ich nachgerechnet und keinen Rechenfehler gefunden. Offene Platzhalter gibt es keine.
- **PDF:** Gelesen habe ich S. 1 bis 10, die übrigen Seitenzahlen stammen aus dem Inhaltsverzeichnis. Der Textteil hat 21 Seiten. Ob die PDF dem letzten Stand der Markdown-Datei entspricht, ist offen.
- **Nicht geprüft:** Internetquellen und opsi-Befehle. Ein unabhängiger zweiter Prüfer war nicht beteiligt.

## Rückfragen
1. Gibt es neuere Unterlagen der IHK, zum Beispiel ein aktuelles Merkblatt? Sie hätten Vorrang.
2. Soll ich die fehlenden KI-Kennzeichnungen (Nr. 8) einfügen?

**Nächster Schritt:** Zuerst Nr. 4 bis 6 klären, weil sie Tests, Entscheidung und Wirtschaftlichkeit betreffen. Danach die Nachweise aus Nr. 7 ergänzen.
