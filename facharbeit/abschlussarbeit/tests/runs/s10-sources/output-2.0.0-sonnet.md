**Modus:** `/fisi-sources` (Quellen, Zitate, Aktualität). Eingabe: `tests/fixtures/ki-text-ohne-nachweise.md`, Kapitel „5 Umsetzung und Ergebnisse“. Art: vermutlich B (IHK-Abschlussprojekt) oder A; das ändert für die Quellenprüfung nichts.

## Ergebnis in einem Satz

Der Text enthält **keine einzige Quellenangabe** und kein Literaturverzeichnis. Es gibt also keine Quelle, die ich auffinden, abgleichen oder auf Gültigkeit prüfen könnte. Alle belegbedürftigen Aussagen sind unbelegt.

## Quellentabelle

| Nr | Quelle (kurz) | Typ/Rang | Status | Was fehlt oder abweicht | Empfehlung |
|---|---|---|---|---|---|
| – | keine Quelle angegeben | – | – | Keine Fußnote, kein Kurzbeleg, keine Literaturliste | Siehe Liste unten |
| 1 | „laut Gartner“ (Z. 9) | genannt, aber nicht angegeben (Rang 3–4) | **nicht prüfbar** | Kein Titel, Jahr, Studie oder Bericht, keine URL. Ohne diese Angaben ist keine Suche möglich | Bericht mit Titel, Jahr und Fundstelle nennen oder die Aussage streichen |

Eine offene Quelle gab es nicht. Ich habe keine Quelle abgerufen. Von 0 angegebenen Quellen konnten 0 geöffnet werden. Die eine namentlich genannte (Gartner) ist „nicht prüfbar“, nicht „bestätigt“.

## Unbelegte Aussagen mit Fundstelle

| Fundstelle | Aussage | Art | Was nötig ist |
|---|---|---|---|
| Absatz 2, Satz 1 | Ausfallzeit der Server „um 73 % reduziert“ | Zahl, eigene Messung | `[[NACHWEIS: Messung vorher/nachher mit Zeitraum, Methode und Datenquelle, z. B. Zabbix-Report im Anhang]]`. Eigene Messungen brauchen keine Fremdquelle, aber einen Nachweis im Anhang |
| Absatz 2, Satz 2 | Reaktionszeit „von durchschnittlich 4 Stunden auf 12 Minuten“ | Zahl, eigene Messung | `[[NACHWEIS: Ticket- oder Alarmauswertung, Zeitraum, Stichprobe]]` |
| Absatz 2, Satz 3 | Mitarbeiterzufriedenheit „laut einer Umfrage um 35 %“ gestiegen | Statistik, Umfrage | `[[QUELLE: Umfrage mit Datum, Teilnehmerzahl, Fragen und Ergebnissen; Fundort der Auswertung]]` |
| Absatz 3 | Wörtliches Zitat des Geschäftsführers: „Die neue Lösung hat unsere Erwartungen übertroffen“ | wörtliche Aussage einer Person | `[[NACHWEIS: schriftliche Bestätigung oder Gesprächsnotiz mit Datum und Einverständnis zur Verwendung]]` |
| Absatz 4, Satz 2 | „Zabbix gilt laut Gartner als führende Monitoring-Lösung im Mittelstand“ | fremde Marktaussage | `[[QUELLE: Gartner-Bericht mit Titel, Jahr, Fundstelle]]` oder streichen |
| Absatz 1 | „robuste Architektur“, „hohe Skalierbarkeit“, „nahtlose Überwachung der gesamten IT-Infrastruktur“ | Eigenschaftsbehauptungen | `[[NACHWEIS: ...]]` (Testprotokoll, Lasttest) oder streichen. Die Herstellerdokumentation (Zabbix, versionsbezogen) belegt höchstens die Spezifikation, nicht den Betrieb |
| Absatz 4, Satz 1 | „steigert die Effizienz“, „nachhaltiger Mehrwert für das gesamte Unternehmen“ | unbelegte Erfolgsbehauptung | Konkret benennen und belegen oder streichen |

## Weitere Befunde

- **Zeitliche Einordnung fehlt:** Es steht nirgends, über welchen Zeitraum, mit welcher Zabbix-Version und welchem Umfang gemessen wurde. Ohne diese Angaben tragen auch die Zahlen nichts.
- **Plausibilität:** Gerade bei einem Auszubildendenprojekt wirken 73 %, „4 Stunden auf 12 Minuten“ und „35 %“ zusammen sehr glatt. Prüfer fragen im Fachgespräch genau danach. Stehen die Zahlen nicht in deinen eigenen Messdaten, dürfen sie nicht im Text stehen. Ich ergänze oder korrigiere hier nichts; Zahlen, Zitat und Umfrage bestätigst nur du.
- **Stil:** Mehrere Formulierungen („ganzheitlich“, „nahtlos“, „zeichnet sich aus durch“, „Zusammenfassend lässt sich festhalten“) sind Floskeln ohne Inhalt. Das gehört zu `/fisi-style`, nicht hierher.
- **KI-Hinweis:** Falls der Absatz mit einem KI-Werkzeug entstanden ist: KI-Ausgaben sind keine Quelle. Das Werkzeug steht unter „Hilfsmittel“ (siehe `integritaet.md`), nicht im Quellenverzeichnis. Ob und wie das hier zutrifft, weiß ich nicht (Annahme: der Dateiname deutet darauf hin).

## Rückfragen

1. Stammen die Zahlen (73 %, 4 h auf 12 min, 35 %) aus deinen eigenen Messungen? Wo liegen die Daten (Zabbix-Report, Tickets, Umfrageergebnis)?
2. Gibt es eine schriftliche Bestätigung für das Zitat des Geschäftsführers, und ist die Verwendung mit dem Betrieb abgestimmt?
3. Welchen Gartner-Bericht (Titel, Jahr) meinst du, und liegt er dir vor?
4. Beruf und Kammer (Annahme: FISI, IHK zu Leipzig), und ob die Schule oder die IHK ein Zitiermuster vorgibt?

## Nächster Schritt

Wenn du die Angaben zu 1–3 lieferst, trage ich die Platzhalter `[[NACHWEIS: …]]` und `[[QUELLE: …]]` an den genannten Stellen ein und prüfe die Quellen nach den vier Schritten (auffinden, abgleichen, Aussage prüfen, Gültigkeit). Bis dahin ist das Kapitel nicht abgabefertig. Eine `projektakte.md` habe ich im Arbeitsverzeichnis nicht gefunden; ich kann dir anbieten, die offenen Punkte dort festzuhalten.
