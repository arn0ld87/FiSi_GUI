**Modus: /fisi-ihk (Projektantrag, IHK zu Leipzig).** Geprüft wird `examples/beispiel-4-projektantrag-logging.md` gegen den Leipziger Prüfermaßstab (Beanstandungskatalog P-A / P-H aus `antragspruefung-leipzig.md`), die Checkliste "Projektantrag" und die Rahmenwerte aus `ihk-anforderungen.md`. Der Antrag ist als fiktives Lernbeispiel gekennzeichnet; ich prüfe ihn trotzdem, als läge er so im Portal.

Der Skill sieht für die unabhängige Prüfung einen frischen Agenten vor. Hier habe ich in einem eigenen, strengen Durchgang nach dem Katalog gelesen. Davor liefen `check_antrag.py` und `check_doc.py`.

## 1. Vorab-Einschätzung

**Genehmigung wahrscheinlich.** Im Katalog finde ich weder einen Ablehnungsgrund (P-A) noch einen Hinweisgrund (P-H). Es bleiben nur Empfehlungen (E), die den Antrag und später die Doku absichern.

*Simulation zur Vorbereitung, keine Entscheidung der IHK und keine verlässliche Notenprognose.*

## 2. Befunde je Antragsfeld

Die Feldnummern stammen aus der erschlossenen Feldliste (Status NV, siehe offene Punkte). Textbausteine gibt es nur für Katalog-Treffer (P-A / P-H). Bei E steht eine Empfehlung in eigenen Worten.

| Nr | Feld | Befund | Stufe | Textbaustein-Vorschlag |
|---|---|---|---|---|
| 1 | Projektthema | Der Titel nennt Ziel (Protokollierung mit Alarmierung), Umfeld (Muster-Kanzlei) und Projektart (extern). Er passt zu Ziel und Zeitplan. | kein Befund | – |
| 2 | Durchführungszeitraum | 01.10.2027 bis 12.11.2027, Beginn "nach Genehmigung". Das liegt im Fenster der Winterprüfung (Durchführung 01.10. bis 15.11., Antrag bis 01.09., laut `ihk-anforderungen.md` §3). Sechs Wochen sind für 40 h plausibel. Offen ist, ob das Wartungsfenster am Wochenende (Feld 3) in die 40 h fällt und im Kalender liegt. | kein Befund (E, siehe E1) | – |
| 3 | Ausgangssituation | Der Gegenstand ist in zwei Sätzen sagbar (zentraler Protokollserver für 6 Systeme, durchsuchbar, mit Alarmierung). Das Mengengerüst ist da (6 Server, 24 Arbeitsplätze, 7 Fälle pro Monat mit ca. 50 min). Intern oder extern ist ausdrücklich benannt (extern, Kundenprojekt). Die Nutzer sind genannt (Administratoren, Kanzleileitung). Die Abgrenzung ("nicht Bestandteil") ist vorhanden. Die Schnittstellen sind in allen drei Arten betrachtet (personell, technisch, organisatorisch). | kein Befund | – |
| 4 | Projektziel | Die Ziele haben Ausgangs- und Zielwerte und sind messbar. Drei Wege werden verglichen (Graylog, Elastic Stack, Windows Event Forwarding), mit Kriterien und Nutzwertanalyse. Begründet ist auch, warum die manuelle Einzelauswertung nicht genügt. Es ist keine Lösung vorab festgelegt. Die Wirtschaftlichkeit ist angekündigt (Kosten, Betrieb, Zeitersparnis, Amortisation, Annahmen offengelegt) und für ein externes Projekt getrennt nach Kosten und Nutzen angelegt. Die Eigenleistung ist abgegrenzt. Sicherheit und Datenschutz sind angesprochen. | kein Befund | – |
| 5 | Projektphasen / Zeitplanung | Die Phasenfolge ist logisch: Analyse, Konzept, Detailplanung, Umsetzung, Test, Übergabe, Doku, Puffer. Die Summe ist eindeutig 40 h, der Puffer (2 h) liegt innerhalb des Rahmens. Testprotokoll, Kunden- und Administratordokumentation und Abnahme sind im Plan sichtbar. Die Summe stimmt (siehe Rechenprüfung). | kein Befund | – |
| 6 | Anlagen | Alle Felder sind gefüllt. Die Anlagen sind benannt und nicht nur angekündigt (Testprotokoll, Netzplan, NWA/Kostenrechnung, Kunden-/Admindoku, Abnahmeprotokoll). Eine Empfehlung steht unter E5. | kein Befund (E5) | – |
| 7 | Präsentationsmittel | Es sind nur der eigene Laptop und ein Beamer oder Monitor der Prüfung genannt. Die Demo läuft als vorab aufgezeichnetes Video ohne Internet. Smartphone, Tablet, WLAN und Internet sind nicht beantragt. | kein Befund | – |
| – | Allgemein (Rechtschreibung, Zweifelssätze, "ODER"-Varianten) | `check_antrag.py` meldet keine Auffälligkeiten (nur grobe Heuristik, keine Rechtschreibprüfung). Beim Lesen sind mir keine Tippfehler, Zweifelssätze oder Alternativsummen aufgefallen. Der Antrag sollte trotzdem vor Einreichung noch einmal gegengelesen werden. | kein Befund | – |

### Empfehlungen (E, ohne Textbaustein, nicht aus dem Katalog)

| Nr | Stelle | Empfehlung |
|---|---|---|
| E1 | Feld 2 / 3 | Das Wartungsfenster am Wochenende und die 40 h Arbeitszeit sollten zusammenpassen. Es hilft ein Satz, in welcher Kalenderwoche die Umsetzung und der Test am Wochenende liegen und dass Freizeitausgleich oder Arbeitszeit mit dem Betrieb geklärt sind. |
| E2 | Feld 4, Messmethode | Der Ausgangswert (ca. 50 min) stammt aus echten Tickets, der Zielwert (unter 10 min) wird an nachgestellten Störungsfällen gemessen. Das ist methodisch nicht ganz vergleichbar. Besser wäre, den Ausgangswert an denselben drei nachgestellten Fällen vorab zu messen (Messung ohne zentrales Log) oder den Unterschied in der Doku offen zu benennen. |
| E3 | Feld 4, Abgrenzung | Ausgeschlossen ist "SIEM mit Korrelationsregeln". Gleichzeitig soll ein Alarm bei "mehr als 5 fehlgeschlagenen Anmeldungen in 5 Minuten" auslösen. Das ist eine Zählregel (Schwellwert), keine Korrelation über mehrere Quellen. Ein Halbsatz zur Abgrenzung beugt Rückfragen im Fachgespräch vor. |
| E4 | Feld 4, Wirtschaftlichkeit | Mein Überschlag (eigene Rechnung, keine Angabe aus dem Antrag): 7 Fälle mal (50 min minus 10 min) sind 280 min, also etwa 4,7 h Ersparnis pro Monat. Gegen ca. 40 h Projektaufwand ergibt das grob über 8 Monate Amortisation, vor Betriebskosten und Verrechnungssätzen, also eher länger. Der Antrag kündigt an, die Amortisation ehrlich auszuweisen und qualitative Nutzen zu nennen (Nachweisbarkeit, frühere Erkennung). Das ist der richtige Weg. In der Doku muss die Rechnung dann sauber nachvollziehbar sein (`scripts/wirtschaftlichkeit.py`). |
| E5 | Feld 6 / Doku | Kunden- und Administratordokumentation stehen im Antrag unter "Anlagen". Für die spätere Abgabe verlangt die Handreichung (L-149, Status V) beide als eigenen Teil und nicht nur als Anlage, je höchstens 10 Seiten mit eigener Seitenzählung. Das ist für den Antrag kein Mangel, aber der Prüfling sollte es in der Doku so anlegen. Ergänzend wäre es hilfreich, bei den Anlagen kurz zu sagen, welche Anlage welches Ziel belegt (z. B. Testprotokoll belegt Ziel 1 bis 3). |
| E6 | Feld 5, Zeitansatz | Die Doku hat 4 h (Textteil mit 15 bis 25 Seiten, Anlagen und Soll-Ist-Vergleich), Kunden- und Admindoku liegen in der Übergabe mit 3 h gemeinsam mit Einweisung und Abnahme. Beides ist knapp, aber nicht unglaubwürdig. Sinnvoll ist, früh mitzuschreiben (Testprotokoll und Konfigurationsstände während der Umsetzung) und den Puffer bei Bedarf der Doku zuzuschlagen. Für den Konzeptblock (7 h) wäre ein Satz sinnvoll, ob der Variantenvergleich auf dem Papier oder mit Testinstallationen läuft. |
| E7 | Feld 3 / 4, Datenschutz | Die Abstimmung mit dem Datenschutzbeauftragten der Kanzlei ist genannt. Die DIHK-Umsetzungsempfehlung (E) rät außerdem zu einer Datenschutz-/Vertraulichkeitsbestätigung des Betriebs. Zu klären ist, ob eine Vereinbarung zur Auftragsverarbeitung zwischen Systemhaus und Kanzlei besteht und ob die Kanzlei besondere Geheimhaltungspflichten hat. Das gehört in die Doku (Sicherheit, Datenschutz). |
| E8 | Feld 7 | Wird ein HDMI-Adapter oder ein anderer Anschluss gebraucht, bringt der Prüfling ihn selbst mit (Nicht-Standardtechnik, L-149). Bei "Beamer oder Monitor der Prüfung" ist das ein Satz wert. |

## 3. Rechenprüfung

Ergebnis von `scripts/check_antrag.py`: Gesamtaufwand 40 h bei einem Rahmen von 40 h, keine Befunde.

Eigene Gegenrechnung der Phasen: 5 + 7 + 3 + 11 + 5 + 3 + 4 + 2 = **40 h**.

| Prüfpunkt | Ergebnis |
|---|---|
| Eine eindeutige Gesamtsumme | ja, 40 h |
| Summe höchstens 40 h (VO § 20, P-A bei Überschreitung) | erfüllt |
| Puffer innerhalb des Rahmens und benannt | ja, 2 h als eigene Zeile |
| Summenfehler | keiner |
| Teilaufgaben je Phase mit Einzelstunden | nicht angegeben (Aufgaben stehen als Stichpunkte, Stunden nur je Phase). Die Phasensummen sind deshalb nicht gegen Teilsummen prüfbar. Das ist kein Mangel. |

Hinweis: `check_doc.py` meldet für den Antrag eine Tabelle ohne Beschriftung "Tabelle N". Diese Regel gilt für die Projektdoku, nicht für den Portal-Antrag, und bleibt hier außer Betracht.

## 4. Überarbeitung bei Ablehnungsgründen

Es gibt keinen P-A-Befund, deshalb ist keine Pflichtüberarbeitung nötig. Wenn der Antrag im Portal noch geschärft werden soll, genügen die Empfehlungen E1 bis E3 und E5. Beispiele für Platzhalter, die der Prüfling selbst füllen muss, ohne dass ich etwas erfinde:

- `[[OFFEN: Zeitraum der Umsetzung im Wartungsfenster (KW) und Regelung zur Arbeitszeit]]`
- `[[OFFEN: Ausgangswert der Suchdauer an denselben drei Störungsfällen messen, Messmethode]]`
- `[[OFFEN: Zuordnung Anlage zu Ziel]]`

## 5. Hinweise zur Aussagekraft

- Die Stufen stammen aus dem Katalog der Prüfer-Checkliste (L-CL, Status P). Der Originalwortlaut der Textbausteine wurde nicht geladen. Es gibt hier keine Bausteine, weil kein Katalogtreffer vorliegt. Das ist keine Verordnung.
- Die Feldliste des Portals ist nicht verifiziert (NV, aus Prüfer-Checkliste und Beispielanträgen erschlossen). Im Portal gelten dessen Felder.
- Das Beispiel nennt keine Namen des Betreuers und keine Prüflingsnummer. Das ist für ein Lernbeispiel in Ordnung.
- Der Antrag ist ein fiktives Lernbeispiel. Als eigener Antrag dürfen Zahlen, Systeme und Kunden nicht übernommen werden. Für ein echtes Projekt muss der Prüfling die Fakten selbst belegen (Tickets, Systemliste).

## 6. Die drei wirksamsten nächsten Schritte

1. Den Ausgangswert der Suchdauer methodisch absichern (E2). Das stärkt später das Kapitel Tests und Abnahme (6 Punkte im Doku-Raster).
2. Die Wirtschaftlichkeitsrechnung früh nachrechnen (E4), damit eine lange Amortisation offen und sauber begründet wird.
3. Kunden- und Administratordokumentation von Anfang an als eigenen Teil planen (E5).

## 7. Offene Fragen an den Prüfling

1. Gibt es betriebs- oder bildungsträgerspezifische oder neuere IHK-Vorgaben (aktuelles Merkblatt, Antragsformular im Portal, Hinweise der IHK aus einem früheren Versuch)? Diese gelten vorrangig.
2. Bitte die Feldliste aus dem Portal kopieren, damit die Feldnummern verifiziert werden können.
3. Liegt schon ein Genehmigungsbescheid vor, und wie lautet der konkrete Abgabetermin der Doku?
4. Liegen die Wochenend-Wartungsfenster im geplanten Zeitraum, und ist die Arbeitszeit mit dem Betrieb abgestimmt (E1)?
5. Gibt es eine Vereinbarung zur Auftragsverarbeitung und eine Vertraulichkeitsbestätigung des Betriebs (E7)?
6. Soll ich eine `projektakte.md` anlegen, damit die Fakten mit Status (BELEGT / ANGABE / OFFEN) nachvollziehbar bleiben? Das biete ich an und lege sie nicht ungefragt an.
