# Wirtschaftlichkeit – Methoden und Rechenwege

Alle Rechnungen mit `scripts/wirtschaftlichkeit.py` nachprüfen. Annahmen (Stundensätze, Preise, Laufzeiten) immer mit Quelle oder als Annahme kennzeichnen – Stundensätze kommen vom Betrieb, nicht ausgedacht: `[[OFFEN: interner Stundensatz laut Betrieb]]`.

## Projektkosten

| Position | Rechnung |
|---|---|
| Personal Prüfling | Stunden × Stundensatz Auszubildende/Umschüler (Betrieb) |
| Personal Mitarbeitende (Fachgespräche, Abnahme, Schulung) | Stunden × Stundensatz |
| Hardware | Anschaffung (ggf. anteilig) |
| Software/Lizenzen | Einmalig + laufend (Abo, Subscription, Support) |
| Ressourcen (Arbeitsplatz, Strom, Räume) | Pauschale je Stunde, wenn Betrieb sie vorgibt |

**Stundensatz ohne Lücke (E):** Der Satz zeigt, was eine Stunde den Betrieb kostet, nicht was jemand verdient. Bruttogehalt oder Ausbildungsvergütung geteilt durch Arbeitsstunden ist zu niedrig. Es fehlen:
- die Arbeitgeberanteile zur Sozialversicherung,
- bezahlte Zeit ohne Projektarbeit (Urlaub, Krankheit, Berufsschule),
- Gemeinkosten (Arbeitsplatz, Verwaltung, Räume).

Kennt der Betrieb einen internen Satz, gilt dieser, mit einem Satz zu seiner Zusammensetzung. Sonst steht dabei, was der Satz enthält und was nicht. Zuschläge nicht erfinden: `[[OFFEN: Lohnneben- und Gemeinkosten laut Betrieb]]`. Bei einer Umschulung ohne Vergütung den Satz vom Betrieb nennen lassen oder als Annahme kennzeichnen. Im Text heißt es „Stundensatz“, nicht „Stundenlohn“.

## Laufende Kosten und Einsparungen

- Betriebskosten pro Jahr/Monat: Lizenzen, Wartung, Strom (Leistung kW × Stunden × Preis/kWh), Administrationsaufwand, Ersatz für Verschleiß und Ausfall (Datenträger, Akkus, Netzteile).
- Fehlt eine dieser Positionen, steht im Text, warum (nicht relevant, trägt der Kunde, nicht ermittelbar). Eine Tabelle „Laufende Kosten“ ohne Strom oder Ersatz wirkt vollständig und ist es nicht.
- Alle Preise einheitlich netto oder einheitlich brutto, und es steht dabei, welches von beiden gilt.
- Einsparung: vorher/nachher je Periode (Zeitersparnis × Stundensatz × Häufigkeit; vermiedene Ausfallkosten nur mit begründeter Schätzung und als solche gekennzeichnet).

**Verlagerter Aufwand (E):** Eine richtige Summe belegt keine vollständige Kostenbasis. Wiederkehrende Aufgaben im ganzen Dokument suchen, auch in Kunden- und Admindoku, Übergabe und Betriebskonzept: `Aufgabe | Rolle | Häufigkeit × Dauer | in den laufenden Kosten? | Fundstellen`.
- Steckt die Aufgabe schon in einem Posten, zählt sie nicht noch einmal. Ist das unklar, nachfragen.
- Fehlt Dauer, Häufigkeit oder Stundensatz, nachfragen, nichts schätzen.
- Mit vollständigen Angaben neu rechnen und die Folge nennen. Beispiel: 3 min × 220 Tage × 40 €/h = 440 € im Jahr. Bei 1.320 € Investition, 2.640 € Einsparung und 504 € Betrieb steigen die laufenden Kosten auf 944 €, der Nettonutzen sinkt auf 1.696 €, die Amortisation dauert 9,34 statt 7,42 Monate.
- Sagen, welche Stellen danach nicht mehr stimmen: schlechterer Verlauf, Fazit, Folien.

**Zeitwert ist kein Geldzufluss (E):** Eingesparte Arbeitszeit × Stundensatz ist ein Zeitwert. Geld fließt nur, wenn eine Ausgabe wegfällt, etwa eine Lizenz oder ein Dienstleister. Stehen zwei Nutzenbeträge im Text, gehört der Weg dazwischen dazu: 2.640 € Zeitwert − 504 € Betrieb − 440 € Leseprobe = 1.696 € netto.

## Amortisation (statisch)

`Amortisationsdauer = Investition / (Einsparung pro Periode − zusätzliche laufende Kosten pro Periode)`

Ist der Nenner ≤ 0, amortisiert sich das Projekt nicht monetär → qualitative Gründe (Sicherheit, Compliance, Verfügbarkeit) ehrlich darstellen. Grafik: kumulierte Kosten alt vs. neu über Zeit, Schnittpunkt = Amortisationszeitpunkt.

**Schlechterer Verlauf (E):** Dieselbe Rechnung mit halber Einsparung wiederholen (zweiter Aufruf von `wirtschaftlichkeit.py amort`) und in ein bis zwei Sätzen sagen, was das für die Entscheidung heißt. Amortisiert sich das Projekt dann nicht mehr, tragen es die nicht monetären Gründe; auch das ist eine Aussage.

## TCO-Vergleich

Summe über den Betrachtungszeitraum (z. B. 3 oder 5 Jahre): Anschaffung + Implementierung + Betrieb + Lizenzen + Wartung + Entsorgung/Migration. Gleicher Zeitraum für alle Alternativen.

## Nutzwertanalyse

1. Kriterien aus den Anforderungen ableiten (K.-o.-Kriterien vorher separat prüfen, nicht gewichten).
2. Gewichtung festlegen **bevor** bewertet wird; Summe = 100 %.
3. Bewertungsskala definieren (z. B. 1–10) mit Bedeutung der Stufen.
4. Teilnutzen = Gewicht × Punkte; Nutzwert = Summe.
5. Bewertungen begründen (Fußnote/Tabelle). Empfindlichkeit prüfen: Ändert sich das Ergebnis bei leicht anderer Gewichtung?

Warnsignale (Redteam): Gewichte summieren nicht auf 100 %; Kosten in NWA und separater Kostenrechnung doppelt gewertet, ohne das zu begründen; Sieger hat überall Höchstpunkte; Kriterien so gewählt, dass nur die Wunschlösung passt.

## Make-or-Buy / Lizenzmodelle

Eigenbetrieb vs. Dienstleister/Cloud: Kosten, Know-how, Abhängigkeit, Datenschutz/Standort, SLA, Exit-Strategie. Lizenzmodelle (pro Kern, pro Nutzer, Subscription, Open Source mit Support) – Preise nur mit Datum und Quelle.
