**Modus:** `/fisi-ihk`, Zweig Antrag (Art B, IHK-Abschlussprojekt). Profil: FISI, IHK zu Leipzig (FIAusbV 2020). Geprüft: `examples/beispiel-4-projektantrag-logging.md` (Markdown, daher keine Konverter-Warnung).

Hinweis vorab: Die Datei ist laut Kopfzeile ein **fiktives Lernbeispiel**. Betrieb, Kunde, Zahlen und Zeitraum sind erfunden; die Prüfung zeigt nur, wie ein solcher Antrag gegen den Katalog abschneidet.

## 1. Vorab-Einschätzung

*Genehmigung wahrscheinlich.* Kein P-A- und kein P-H-Befund; nur Empfehlungen (E). Simulation zur Vorbereitung, keine Entscheidung der IHK.

## 2. Befunde je Antragsfeld

Feldliste aus dem Portal liegt nicht vor (NV); die Felder sind aus Prüfer-Checkliste und Beispielanträgen erschlossen. Textbausteine entfallen, weil es keinen P-Befund gibt.

| Nr | Feld | Befund | Stufe | Textbaustein |
|---|---|---|---|---|
| 1 | Projektthema | Kein Befund. Titel nennt Ziel (Protokollierung mit Alarmierung) und Umfeld (Kundenprojekt); passt zu Ziel und Zeitplan. | – | – |
| 2 | Durchführungszeitraum | Kein Befund. 01.10.–12.11.2027 liegt im Winterfenster (Durchführung 01.10.–15.11., V, L-TK); Beginn „nach Genehmigung“ ist benannt. Etwa 6 Wochen für 40 h sind plausibel. Ob Urlaub oder Kundentermine kollidieren, steht nicht im Antrag. | E | – |
| 3 | Ausgangssituation | Kein Befund. Umfeld, Ist-Zustand mit Mengengerüst (6 Server, 24 Arbeitsplätze, 7 Störungen/Monat à ca. 50 min), Problem, Zielgruppe, Abgrenzung (vier Ausschlüsse), Schnittstellen (personell, technisch, organisatorisch) und „extern/Kundenprojekt“ sind vorhanden. Das Logvolumen (Ereignisse pro Tag) fehlt; es ist für die Detailplanung vorgesehen. | E | – |
| 4 | Projektziel | Kein Befund. Gegenstand in einem Satz benennbar (zentraler Protokollserver mit Suche und Alarmierung, plus Dokumentation). Ziele messbar mit Ausgangs- und Zielwert. Alternativen (Graylog, Elastic, WEF), Wirtschaftlichkeit, Eigenleistung sowie Sicherheit und Datenschutz sind genannt. | – | – |
| 5 | Zeitplanung | Kein Befund. Eine Gesamtsumme (40 h), Puffer als benannte Position innerhalb des Rahmens, logische Phasenfolge (Analyse, Konzept, Detailplanung, Umsetzung, Test, Übergabe, Dokumentation), Test und Übergabe sichtbar. Hinweis: Der Antrag nennt Stunden nur je Phase, nicht je Teilaufgabe; die Phasen-Rechenprüfung des Skripts hat deshalb nichts zum Nachrechnen. | E | – |
| 6 | Anlagen (vermutlich) | Kein Befund. Fünf Anlagen, jeweils mit Aussage (Testprotokoll, Netzplan, Nutzwertanalyse/Kostenrechnung, Kunden- und Administratordokumentation, Abnahmeprotokoll). | – | – |
| 7 | Präsentationsmittel | Kein Befund. Eigener Laptop, kein Smartphone/Tablet, Demo als vorab aufgezeichnetes Video ohne Internet; entspricht P-H zu mobilen Geräten und Internet. | – | – |
| – | Allgemein | Rechtschreibung: Skript meldet nichts, prüft aber nur doppelte Wörter. Vor Einreichung gegenlesen lassen (P-H). | P-H (Routine) | „Bitte lassen Sie den Antrag auf Rechtschreibung und Grammatik prüfen.“ (sinngemäß) |

Checkliste „Projektantrag“ (`references/checklisten.md`): alle Zeilen mit ja beantwortbar, bis auf die folgenden.
- Reales Projekt (V, Hauptmaßstab): **nicht prüfbar**, die Datei ist fiktiv. Bei einem echten Antrag muss es ein reales betriebliches Projekt sein, keine Aufgabe für Ungelernte nach kurzer Einweisung.
- Portal-Pflichtfelder (V/NV): **nicht prüfbar**, Feldliste fehlt.
- Rechtschreibung: nur grob maschinell geprüft.

Empfehlungen (E, ohne Baustein):
- Dokumentation: 4 h für den Textteil plus 3 h Übergabe (inkl. Kunden- und Admin-Doku) sind knapp, wenn zusätzlich Testprotokoll, Nutzwertanalyse und Kostenrechnung anfallen. Erfahrungswert, keine Vorgabe.
- Messmethode der „ca. 50 Minuten“ Ausgangswert: Quelle ist das Ticketsystem; in der Doku mit Zahlen belegen.
- Mengengerüst um das erwartete Logvolumen ergänzen, sobald bekannt (`[[OFFEN: Ereignisse pro Tag je System]]`).

## 3. Rechenprüfung (`scripts/check_antrag.py`, Exit 0)

- Gesamtaufwand 40 h, Rahmen höchstens 40 h (VO § 20, V): eingehalten.
- Phasen: 5 + 7 + 3 + 11 + 5 + 3 + 4 + 2 = 40 h; stimmt mit der Summenzeile überein.
- Dokumentation im Zeitplan: 4 h (nur Information; keine Obergrenze, der 20-%-Wert ist E).
- Befunde: 0. Exit 0 heißt nicht „bestanden“, nur: kein Rechen- oder Rahmenbefund.

## 4. Überarbeitung

Kein P-A-Befund, daher keine Pflichtüberarbeitung. Optional bei einem echten Antrag:
- Zeitraum: `[[OFFEN: Urlaub/Betriebsabläufe/Kundentermine im Zeitraum geprüft?]]`
- Logvolumen: `[[OFFEN: geschätzte Ereignisse pro Tag je System]]`

## 5. Offene Punkte

- Gibt es neuere Unterlagen (Genehmigungsbescheid, aktuelles Merkblatt, Hinweise der IHK)? Sie gehen dieser Prüfung vor (Rangfolge: Bescheid > Merkblatt > Referenz). Bitte mitbringen.
- Feldliste aus dem Portal (Pflichtfelder) kopieren; erst dann sind Nr. 6 und 7 und die Feldprüfung belastbar.
- Bisherige IHK-Hinweise zu früheren Anträgen.
- Textbausteine wären sinngemäß formuliert (Originalwortlaut aus `research/` nicht geladen); hier ohnehin nicht benötigt.
- Soll die Projektakte angelegt werden? Das bieten die Prüfmodi am Ende an.

*Simulation zur Vorbereitung, keine Entscheidung der IHK. Exit 0 eines Skripts ist kein „bestanden“.*
