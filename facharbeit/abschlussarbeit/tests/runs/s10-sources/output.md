**Modus: /fisi-sources** (Quellen, Belege, Aktualität). Geprüft wurde `tests/fixtures/ki-text-ohne-nachweise.md` (Kapitel „5 Umsetzung und Ergebnisse“, ca. 125 Wörter). Zusätzlich lief `check_doc.py` für die mechanische Belegheuristik. Ich habe keine Webquellen abgerufen.

## Ergebnis in Kürze

Der Text enthält **keine einzige Quellenangabe**: kein Literaturverzeichnis, keine Fußnote, kein Kurzbeleg, kein Verweis auf Anhang oder Messprotokoll. Die Quellentabelle bleibt deshalb leer. Der Befund liegt in den **unbelegten Aussagen**: Fünf davon sind belegbedürftig, eine ist als Quellenbehauptung ohne Quelle besonders heikel.

## Quellentabelle

| Nr | Quelle | Typ | Seriosität | Aktualität | Fundstelle | Zitierweise | Befund |
|---|---|---|---|---|---|---|---|
| – | keine Quelle im Text angegeben | – | – | – | – | – | Nichts zu bewerten. Die genannte „Gartner“-Aussage ist eine Quellenbehauptung ohne Quellenangabe (siehe unten). |

## Unbelegte Aussagen

Maßstab: Nach `quellen.md` sind Zahlen und Statistiken, Herstellerangaben und fremde Aussagen belegbedürftig. Eigene Messungen brauchen einen Nachweis im Anhang.

| Nr | Stelle | Aussage | Art | Befund | Was fehlt |
|---|---|---|---|---|---|
| 1 | Z. 5, Abs. 2 | „durchschnittliche Ausfallzeit der Server um 73 % reduziert“ | eigene Messung / Kennzahl | unbelegt | Messmethode, Zeitraum und Bezugsgröße. Außerdem Vorher-/Nachher-Werte in absoluten Zahlen (z. B. Minuten pro Monat), Datenquelle (Zabbix-Report, Ticketsystem) und ein Nachweis im Anhang. `[[NACHWEIS: Ausfallstatistik vor/nach Einführung mit Zeitraum]]` |
| 2 | Z. 5, Abs. 2 | „Reaktionszeit … von durchschnittlich 4 Stunden auf 12 Minuten“ | eigene Messung / Kennzahl | unbelegt | Wie wurde die Reaktionszeit definiert und gemessen (Alarm bis Bestätigung? Alarm bis Behebung?). Nachweis aus Ticketsystem oder Zabbix-Aktionslog. Zusätzlich ist die Angabe ein „Durchschnitt“ ohne Stichprobengröße. `[[NACHWEIS: Auswertung Reaktionszeiten, Definition und Stichprobe]]` |
| 3 | Z. 5, Abs. 2 | „Mitarbeiterzufriedenheit stieg laut einer Umfrage um 35 %“ | Umfrage / Statistik | unbelegt, besonders kritisch | Eine Umfrage wird behauptet, aber weder Urheber, Zeitpunkt, Fragebogen, Teilnehmerzahl noch Skala sind genannt. „Mitarbeiterzufriedenheit“ ist zudem für ein Monitoring-Projekt kein naheliegendes Erfolgsmaß. `[[NACHWEIS: Umfrage mit Fragebogen, Zeitraum, Teilnehmerzahl (Anhang)]]` |
| 4 | Z. 7 | Wörtliches Zitat des Geschäftsführers: „Die neue Lösung hat unsere Erwartungen übertroffen“ | personenbezogenes Zitat | unbelegt | Ein wörtliches Zitat braucht einen überprüfbaren Beleg (E-Mail, Gesprächsprotokoll mit Datum). Zudem Einwilligung zur Namens- oder Funktionsnennung klären. Ohne Beleg ist es im Fachgespräch angreifbar. `[[NACHWEIS: Quelle der Aussage (E-Mail/Protokoll, Datum), Freigabe]]` |
| 5 | Z. 9 | „Zabbix gilt laut Gartner als führende Monitoring-Lösung im Mittelstand“ | Quellenbehauptung | **nicht geprüft, Beleg fehlt** | Es ist weder eine konkrete Gartner-Veröffentlichung noch ein Jahr oder eine Fundstelle genannt. Ich konnte das ohne Internet nicht prüfen und bestätige es **nicht**. Ob eine solche Aussage in einem Gartner-Dokument steht, ist offen. Gartner-Berichte sind meist kostenpflichtig und herstellerbezogen bewertet. `[[QUELLE: konkreter Gartner-Report mit Titel, Jahr, Seite – falls nicht auffindbar, Aussage streichen]]` |
| 6 | Z. 3, Abs. 1 | „Überwachung der gesamten IT-Infrastruktur“ | Umfangsbehauptung | ungenau, nicht belegt | Welche Systeme wurden tatsächlich überwacht (Mengengerüst: Anzahl Hosts, Items, Trigger)? „gesamte“ ist ohne Aufstellung nicht prüfbar. `[[NACHWEIS: Liste der überwachten Hosts/Dienste]]` |
| 7 | Z. 3, Abs. 1 | „robuste Architektur“, „hohe Skalierbarkeit“ | Eigenschaftsbehauptung | unbelegt | Keine Quelle (Zabbix-Dokumentation, Sizing-Vorgaben) und kein eigener Test. Werbesprache statt Messgröße, siehe auch `check_doc.py` Z. 3. |

Die ersten drei Zahlenangaben gehören nicht zu den Nachweisen, die man mit einem Literaturverzeichnis löst: Es sind angebliche Eigenmessungen. Sie brauchen Belege aus dem Betrieb, nicht aus Literatur.

## Mechanische Prüfung (`python3 scripts/check_doc.py tests/fixtures/ki-text-ohne-nachweise.md`, Exit 0)

- 3 Treffer bei „Behauptungen ohne Belegverweis“: Z. 5 (Kennzahl), Z. 7 (wörtliche Aussage), Z. 9 (Quellenbehauptung). Das deckt die Nr. 1 bis 5 teilweise ab. Die Heuristik fasst die drei Kennzahlen in Z. 5 zusammen.
- 10 Floskeln/KI-Muster (u. a. „nahtlose“, „ganzheitliche“, „robuste“, „hohe Skalierbarkeit“, „erwartungen übertroffen“, „zusammenfassend lässt sich festhalten“, „Mehrwert“). Sie gehören eher in `/fisi-review` und `/fisi-write`, sind aber ein Hinweis auf ungeprüft übernommenen Text.
- Gliederung beginnt bei 5: vermutlich ein Auszug, kein Befund.
- Exit 0 heißt nicht „bestanden“; das Skript ist eine Heuristik.

## Einordnung

Der Text liest sich wie unredigierte KI-Ausgabe: Die Zahlen sind glatt, die Erfolgsbehauptungen vollständig, und es gibt keinen Nachweis. KI-Ausgaben sind keine Quelle (Rangstufe 6 in `quellen.md`). Wenn die Werte nicht aus Ihren echten Messungen stammen, dürfen sie nicht stehen bleiben. Erfundene oder geschätzte Zahlen als Messergebnis auszugeben ist eine Täuschung und fällt im Fachgespräch auf. Das ist keine Quellenfrage mehr, sondern eine der Eigenleistung/Integrität.

## Empfohlene nächste Schritte

1. Für Nr. 1 bis 3 prüfen, ob es echte Daten gibt (Zabbix-Reports, Ticketsystem, Umfrage). Wenn ja: Messmethode und Zeitraum nennen und den Nachweis in den Anhang legen. Wenn nein: Zahlen streichen und stattdessen Messbares aus Ihrem Test- und Abnahmeprotokoll beschreiben.
2. Zitat (Nr. 4) nur mit Beleg und Freigabe stehen lassen, sonst entfernen.
3. Die Gartner-Aussage (Nr. 5) entweder mit konkretem Report (Titel, Jahr, Seite, Abrufdatum) belegen oder streichen. Eine unbelegte Marktbehauptung schwächt die ganze Doku.
4. Für Herstellerangaben zu Zabbix (Skalierung, Architektur) die Zabbix-Dokumentation in der eingesetzten Version zitieren: *Herausgeber (Jahr): Titel. URL (Abruf: TT.MM.JJJJ).* Version nennen.
5. Danach `/fisi-review` für Fachlichkeit und Stil.

Hinweis: Alle Quellen, die ich nicht abrufen konnte, gelten als „nicht geprüft“. Die vorstehende Bewertung ersetzt keine Prüfung durch Schule oder IHK.

## Offene Fragen

- Welche Zitierweise verlangen Schule oder IHK (Fußnoten/Kurzbeleg)? Ohne Vorgabe würde ich eine einheitliche Kurzbelegweise wählen.
- Stammen die Zahlen (73 %, 4 h auf 12 min, 35 %) aus echten Messungen, und gibt es Ausfallstatistik, Ticketauswertung und Umfrage?
- Gibt es für das Zitat des Geschäftsführers einen schriftlichen Beleg und seine Freigabe?
- Ist das Kapitel Teil einer IHK-Projektdokumentation, einer Facharbeit oder einer anderen Arbeit? (Betrifft Eigenleistungs- und Offenlegungspflichten, siehe `integritaet.md`.)
