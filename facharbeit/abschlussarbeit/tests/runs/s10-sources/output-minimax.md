# Quellenprüfung – Kapitel „5 Umsetzung und Ergebnisse"

**Modus:** `/fisi-sources` · **Geprüfte Datei:** `tests/fixtures/ki-text-ohne-nachweise.md` (9 Zeilen, Kapitel-Auszug) · **Prüfumfang:** ausschließlich dieser Auszug, ohne Internetzugang, ohne Anhang

---

## Ergebnis

**Ampel: rot – der Text ist so nicht abgabefertig.** Von den drei im Text genannten Belegen ist **keiner** angegeben (kein Umfragebogen, kein Gesprächsnachweis, kein Gartner-Report). Sieben Aussagen sind unbelegt, darunter die beiden Wirkungskennzahlen (73 %, 4 h → 12 min) und die Umfragequote (35 %). Keine einzige Aussage in diesem Kapitel ist mit einer prüfbaren Fundstelle hinterlegt – der Text enthält keinen einzigen Verweis, keinen Link und kein Literaturverzeichnis.

Drei Punkte, die im Fachgespräch sofort auffallen:

1. **Die Kennzahlen widersprechen sich rechnerisch.** „Reaktionszeit von 4 Stunden auf 12 Minuten“ ist eine Reduktion um 95 %, genannt wird aber eine Reduktion der Ausfallzeit um 73 %. Beides kann nicht dieselbe Größe sein. Entweder sind „Ausfallzeit“ und „Reaktionszeit“ verschiedene Messgrößen (dann fehlen beide Definitionen), oder eine der Zahlen ist frei gesetzt.
2. **„Zabbix gilt laut Gartner als führende Monitoring-Lösung im Mittelstand“** ist eine Hersteller-Aussage über ein externes Marktanalysten-Ranking – Rangstufe 4 (`references/quellen.md`) – und steht ohne Fundstelle da. Solche Sätze werden im Fachgespräch gezielt hinterfragt.
3. **Der Text liest sich wie KI-Ausgabe** (10 Floskeln vom Prüfskript, u. a. „nahtlose“, „ganzheitliche“, „robuste“, „nachhaltigen Mehrwert“). Das ist kein Stilthema, sondern ein Belegthema: eine KI erfindet plausible Zahlen. Prüfe deshalb zuerst, ob dieser Text überhaupt von dir stammt (siehe „Offene Fragen“, Frage 1).

---

## Tabelle je Quelle

Das Dokument enthält **keine** belegte Quelle. Die folgende Tabelle prüft daher die drei *implizit behaupteten* Belege – je Quelle nach dem Raster aus `references/quellen.md`.

| # | Behauptete Quelle | Typ (Rangstufe) | Seriosität | Aktualität | Fundstelle eindeutig | Zitierweise | Erreichbarkeit | Befund |
|---|---|---|---|---|---|---|---|---|
| Q1 | „laut einer Umfrage“ (Z. 5), Mitarbeiterzufriedenheit + 35 % | Eigene Erhebung des Betriebs – keine veröffentlichte Quelle; Rangstufe: unter „Fachliteratur“, vergleichbar mit Rangstufe 4 | Herausgeber ist die eigene IT-Abteilung → **Interessenkonflikt**: die Erhebung bewertet die eigene Lösung. Erst mit offengelegter Methodik verwendbar | **Nicht feststellbar** – kein Erhebungsdatum, kein Abstand zur Einführung | **Fehlt vollständig**: kein Fragebogen, keine Stichprobe (n), kein Erhebungszeitraum, kein Ablageort | **Fehlt** – kein Verweis im Text | **Nicht geprüft** – kein Anhang im Auszug vorhanden, kein Internetzugang | **HOCH** – Zahl ohne Quelle und ohne Methodik; die Referenz „laut …“ verschleiert den fehlenden Beleg |
| Q2 | Zitat des Geschäftsführers (Z. 7) | Interne Quelle (Gesprächsnotiz, E-Mail, Protokoll) | Mündlich wiedergegeben, nicht aktenkundig | **Nicht feststellbar** – kein Gesprächsdatum | **Fehlt**: kein Protokoll, keine E-Mail, kein Termin, keine Teilnehmer | Anführungszeichen + „so der Geschäftsführer“ → beansprucht **wörtliche** Genauigkeit, verlangt also zwingend eine Fundstelle | **Nicht geprüft** | **HOCH** – wörtliches Kundenzitat ohne Beleg; nach Grundsatz 1 des Skills ist eine erfundene Kundenaussage ausgeschlossen, nach Grundsatz 2 ohne Beleg unzulässig |
| Q3 | „laut Gartner“ (Z. 9), Zabbix = führende Monitoring-Lösung im Mittelstand | Analystenbericht, Rangstufe 4 (seriöse Fachquelle mit Autor/Datum) | Gartner ist etabliert; **Aussage in dieser Form ungewöhnlich**: Gartner bewertet Anbieter, nicht „den Mittelstand“. Segment- und Methodenfrage | **Nicht feststellbar** – keine Ausgabe/Jahr genannt; IT-Quellen älter als 3–5 Jahre sind kritisch zu prüfen | **Fehlt**: Reportname, Ausgabe, Jahr, Seite | **Fehlt** | **Nicht geprüft** – kein Internetzugang in diesem Lauf; daher **ausdrücklich nicht als bestätigt** | **HOCH** – externer Ranking-Beleg ohne Fundstelle; ersatzweise durch Herstellerdoku (Rangstufe 2) belegbar oder streichbar |

**Zusätzlich fehlende Herstellerbelege (Z. 3):** „ganzheitliche Monitoring-Lösung“, „robuste Architektur“, „hohe Skalierbarkeit“, „Überwachung der gesamten IT-Infrastruktur“ sind Hersteller- bzw. Architekturaussagen. Nach `references/quellen.md` sind Herstellerangaben (Defaults, Limits, Fähigkeiten) belegbedürftig – Rangstufe 2: Zabbix-Dokumentation **mit Versionsangabe**. Im Text fehlt die Zabbix-Version vollständig, ebenso die Zahl der überwachten Hosts/Server, mit der sich „gesamte IT-Infrastruktur“ und „Skalierbarkeit“ belegen ließen.

---

## Liste der unbelegten Aussagen

| # | Stelle | Aussage | Warum belegbedürftig | Platzhalter / Fundstelle |
|---|---|---|---|---|
| A1 | Z. 5 | „durchschnittliche Ausfallzeit der Server um 73 % reduziert“ | Zahl/Statistik; außerdem Definitionsfrage (MTTR? Verfügbarkeit? Zeitraum?) | `[[NACHWEIS: Auswertung MTTR aus Zabbix, Zeitraum [[OFFEN: von-bis]], Anzahl Server [[OFFEN: n]]]]` |
| A2 | Z. 5 | „Reaktionszeit … von durchschnittlich 4 Stunden auf 12 Minuten“ | Zahl ohne Definition (Zeit bis Bestätigung, bis Beginn der Behebung, bis Wiederherstellung?) und ohne Datenquelle (Ticketsystem?) | `[[NACHWEIS: Ticketstatistik, Definition „Reaktionszeit“ = [[OFFEN: …]]]]` |
| A3 | Z. 5 | „Mitarbeiterzufriedenheit stieg laut einer Umfrage um 35 %“ | Zahl + Quellenbehauptung; ohne Baseline ist „um 35 %“ nicht interpretierbar | `[[QUELLE: Umfrage, n = [[OFFEN: …]], Zeitraum [[OFFEN: …]], Fragebogen im Anhang [[OFFEN: Anhang-Nr.]]]]` |
| A4 | Z. 7 | Zitat: „Die neue Lösung hat unsere Erwartungen übertroffen“ | Wörtliches Zitat → Beleg zwingend; Aussage über die Geschäftsführung ist kundenseitig und prüfungsrelevant | `[[QUELLE: Gesprächsnotiz vom [[OFFEN: TT.MM.JJJJ]]]]` – oder sinngemäß kennzeichnen bzw. streichen |
| A5 | Z. 9 | „Zabbix gilt laut Gartner als führende Monitoring-Lösung im Mittelstand“ | Fremde Bewertung; ohne Report und Jahr nicht prüfbar | `[[QUELLE: Gartner, [[OFFEN: Reportname und Ausgabe]], [[OFFEN: Seite]]]]` – sonst streichen |
| A6 | Z. 3 | „robuste Architektur“, „hohe Skalierbarkeit“, „gesamte IT-Infrastruktur“ | Herstellerangaben ohne Version und ohne Messgröße | `[[QUELLE: Zabbix-Doku, Version [[OFFEN: 7.0 LTS / 6.0 LTS]]]]` + Mengengerüst aus eigener Erhebung |
| A7 | Z. 3 | „ganzheitliche Monitoring-Lösung auf Basis von Zabbix“ | Komponenten/Umfang nicht benannt (Server, Proxy, Agents, SNMP, Templates) | `[[OFFEN: eingesetzte Komponenten und Anzahl überwachter Hosts]]` |

**Nicht belegbedürftig** (nach `references/quellen.md`): eigene Messungen – sie brauchen keinen externen Beleg, aber einen Nachweis im Anhang. Genau diese fehlen hier.

---

## Maschinenbefund

`python3 scripts/check_doc.py tests/fixtures/ki-text-ohne-nachweise.md` → **Exit 0** (Exit 0 heißt nicht „bestanden“; die Wertung steht im Bericht):

- 0 offene Platzhalter, 0 Geheimnisse, 0 Rechenfehler in Summenzeilen – **die Datei sieht formal sauber aus, weil sie jede Behauptung ohne Platzhalter formuliert.** Das ist genau das Problem: Der Prüfer scheitert an den fehlenden Belegen, nicht an fehlenden Markern.
- 3 Behauptungen ohne Belegverweis: Z. 5 (Kennzahl ohne Messung/Quelle), Z. 7 (wörtliche Personenaussage ohne Protokoll/E-Mail), Z. 9 (Quellenbehauptung ohne Quellenangabe).
- 10 Floskeln/KI-Muster (Z. 3: „nahtlose“, „ganzheitliche“, „robuste“, „hohe Skalierbarkeit“; Z. 7: „äußerst“, „Erwartungen übertroffen“; Z. 9: „zusammenfassend lässt sich festhalten“, „nicht nur … sondern auch“, „nachhaltigen“, „Mehrwert“).
- 1 Gliederungshinweis: Kapitel beginnt bei 5 → Auszug; das Literaturverzeichnis kann außerhalb dieses Auszugs liegen und wurde hier **nicht** geprüft.

---

## Zitierweise festlegen

Das Dokument nutzt bisher keine Belegform. Vorschlag für eine einheitliche Kurzbelegweise (übernimm die Vorgabe deiner Schule/IHK, falls eine besteht):

| Quelle | Form |
|---|---|
| Analysten-/Fachbericht | *Herausgeber (Jahr): Titel, Ausgabe. S. X. URL (Abruf: TT.MM.JJJJ).* |
| Herstellerdoku | *Zabbix (Jahr): Titel, Version X.Y. Kapitel Z. URL (Abruf: TT.MM.JJJJ).* |
| Eigene Messung | *Eigene Messung, Datenquelle [[OFFEN: …]], Zeitraum [[OFFEN: …]]. Beleg: Anhang A.x.* |
| Interne Erhebung | *Eigene Erhebung, [[OFFEN: Methode, Stichprobe n, Datum]]. Beleg: Anhang A.y.* |
| Gespräch/Zitat | *Eigene Gesprächsnotiz vom TT.MM.JJJJ, Teilnehmer: …* |

---

## KI-Eigenleistung – offener Punkt mit Folgen

Der Text trägt die typischen Merkmale einer KI-Ausgabe. Nach `references/integritaet.md` gilt für die IHK zu Leipzig (Stand März 2026): KI ist bei Projektarbeiten erlaubt, muss aber **an jeder Einsatzstelle mit Bezugsquelle und Verwendungsdatum** ausgewiesen und im Literaturverzeichnis als **„Hilfsmittel“** geführt werden – sonst gilt sie als unzulässiges Hilfsmittel. Was genau als „Bezugsquelle“ zählt, ist dort als **nicht verifiziert (NV)** markiert.

Zwei Konsequenzen für dieses Kapitel:

1. War der Text KI-generiert, fehlt die Hilfsmittel-Angabe → Nachholung im Literaturverzeichnis (Werkzeug, Modell, Zeitraum, Zweck, Einsatzstelle).
2. Sind die Zahlen (73 %, 4 h → 12 min, 35 %) KI-erfunden, sind sie keine Messwerte, sondern Erfindungen – in der Projektdoku ein Täuschungsrisiko, im Fachgespräch ein Totalschaden. Das ist keine Stilfrage, sondern der Kern des Befunds.

---

## Offene Fragen

1. **Ist dieser Text KI-generiert?** Wenn ja: Werkzeug, Modell/Version, Verwendungsdatum, betroffene Abschnitte. Wenn nein: welche Teile sind von dir, welche sind übernommen?
2. **Woher stammen die Zahlen?** Definition von „Ausfallzeit“ und „Reaktionszeit“, Messzeitraum vorher/nachher, Datenquelle (Zabbix-Auswertung? Ticketsystem?), Anzahl der überwachten Server – und warum stehen 73 % und 95 % (4 h → 12 min) nebeneinander?
3. **Die Umfrage:** Stichprobe (n), Methode, Erhebungszeitpunkt, Fragebogen – und wo liegt der Beleg? Werden die Daten zur Nachvollziehbarkeit verarbeitet (Datenschutz)?
4. **Das Geschäftsführer-Zitat:** Protokoll, E-Mail oder Termin? Ist der Wortlaut wörtlich? Falls nur mündlich: Umformulierung in eine sinngemäße Wiedergabe.
5. **Die Gartner-Aussage:** Welcher Report, welches Jahr, welche Seite? Falls sich das nicht belegen lässt: streichen oder durch einen belegbaren Satz aus der Zabbix-Dokumentation ersetzen.
6. **Zabbix-Version und Komponenten** sowie die Größe der überwachten Infrastruktur (Hosts, Standorte, Geräte)?
7. **Dokumentart:** IHK-Projektdoku (B), schulische Facharbeit (A) oder technische Dokumentation (C)? Davon hängt ab, welche Vorgaben für Quellenverzeichnis und KI-Offenlegung gelten – bei A gelten die Vorgaben der Schule, die ich hier nicht kenne.

---

## Was ich als Nächstes tun würde

1. **Kapitel 5 auf Basis deiner echten Messdaten neu fassen** – ohne die drei Zahlen, solange keine Belege vorliegen. Sag mir Messdefinition, Zeitraum, Datenquelle und Umfang, dann formuliere ich den Abschnitt eng an diesen Fakten und markiere, wo deine eigenen Begründungen hineingehören.
2. **Belege sammeln und anlegen:** Anhang mit MTTR-Auswertung, Ticketstatistik, Umfragebogen/Methodik, Gesprächsnotiz; Zabbix-Doku-Auszüge mit Versionsangabe.
3. **Quellenverzeichnis + Hilfsmittel-Abschnitt** nach der oben vorgeschlagenen Kurzbelegweise aufbauen; dort die KI-Angabe ergänzen, falls zutreffend.

**Projektakte:** Es liegt keine `projektakte.md` vor. Wenn du mehrere Kapitel so prüfen lässt, lege ich sie gern in deinem Arbeitsverzeichnis an (nicht im Skill-Ordner) und halte darin die Fakten mit Status BELEGT / ANGABE / OFFEN fest – dann prüfe ich die Folgekapitel gegen dieselbe Faktenbasis.

**Hinweis zur Prüftiefe:** Ich habe ausschließlich die 9 Zeilen dieses Auszugs bewertet. Literaturverzeichnis, Anhang und die übrigen Kapitel lagen nicht vor; Aussagen zur Zitierqualität im Gesamtdokument sind damit **nicht geprüft**. Externe Quellen habe ich mangels Internetzugang **nicht abgerufen** und kennzeichne sie durchgängig als „nicht geprüft“ – ich bestätige keine einzige davon als korrekt.
