# Kosten- und Wirtschaftlichkeitsübersicht

> **Testfall – alle Beträge sind erfunden.** Die Preise sind keine echten Herstellerpreise. Rechenstand: 28.04.2027.

## 1 Projektkosten

Tabelle 1: Einmalige Projektkosten

| Posten | Rechnung | Betrag |
|---|---|---|
| Auszubildender | 40 h × 18,00 € | 720,00 € |
| Ausbilderin und IT-Leiter | 6 h × 58,00 € | 348,00 € |
| Versandleitung | 2 h × 45,00 € | 90,00 € |
| Mini-Server | Angebot (fiktiv) | 1.140,00 € |
| SMS-Gateway | Angebot (fiktiv) | 260,00 € |
| **Summe** | | **2.558,00 €** |

## 2 Laufende Kosten

Tabelle 2: Laufende Kosten pro Jahr

| Posten | Rechnung | Betrag |
|---|---|---|
| Pflege des Systems | 12 h × 58,00 € | 696,00 € |
| Strom Mini-Server | 35 W × 8.760 h = 306,6 kWh × 0,32 € | 98,11 € |
| **Summe** | | **794,11 €** |

Das sind 66,18 € pro Monat. Die SIM-Karte für das SMS-Gateway läuft über den vorhandenen Firmenvertrag und kostet nichts extra (Annahme).

## 3 Einsparung

Tabelle 3: Zeitaufwand der IT-Abteilung pro Monat

| Tätigkeit | vorher | nachher |
|---|---|---|
| Störungssuche | 4,0 h | 1,0 h |
| Kontrolle von Plattenplatz und Datensicherung | 3,0 h | 0,5 h |
| **Summe** | **7,0 h** | **1,5 h** |

Eingespart werden 5,5 h pro Monat. Bei 58,00 € pro Stunde sind das 319,00 € pro Monat. Die Zeiten sind geschätzt.

## 4 Amortisation

Netto-Einsparung: 319,00 € − 66,18 € = 252,82 € pro Monat

Amortisationsdauer: 2.558,00 € / 252,82 € = 10,12 Monate

Ab dem 11. Monat ist das Projekt im Plus.

## 5 Vergleich über 5 Jahre (TCO)

Tabelle 4: Gesamtkosten über 5 Jahre

| Alternative | einmalig | jährlich | Gesamt 5 Jahre |
|---|---|---|---|
| Checkmk Raw | 2.558,00 € | 794,11 € | 6.528,55 € |
| PRTG (Lizenz 1.900,00 € pro Jahr, fiktiv) | 2.558,00 € | 2.694,11 € | 16.028,55 € |

Zabbix kostet ebenfalls keine Lizenzgebühr und liegt damit rechnerisch gleich wie Checkmk Raw. Der höhere Einrichtungsaufwand steckt in der Nutzwertanalyse.

## 6 Nutzwertanalyse

Tabelle 5: Nutzwertanalyse (1 bis 10 Punkte)

| Kriterium | Gewicht | Checkmk Raw | Zabbix | PRTG |
|---|---|---|---|---|
| Kosten | 25 % | 9 | 9 | 4 |
| Einrichtungsaufwand | 20 % | 7 | 5 | 9 |
| Unterstützung der Geräte | 25 % | 9 | 8 | 8 |
| Alarmierung | 15 % | 8 | 8 | 8 |
| Einarbeitung | 15 % | 7 | 5 | 9 |
| **Nutzwert** | **100 %** | **8,15** | **7,20** | **7,35** |

## Eingaben für den Rechner der App

| Rechner | Eingaben | Erwartung |
|---|---|---|
| Amortisation | Investition 2558, Einsparung 319, laufend 66,18, Periode Monat | 10,12 Monate |
| Strom | 35 W, 8760 h, 0,32 € | 98,11 € |
| TCO | 5 Jahre, Werte aus Tabelle 4 | 6.528,55 € und 16.028,55 € |
| Nutzwertanalyse | `nutzwertanalyse.csv` | 8,15 / 7,20 / 7,35 |
