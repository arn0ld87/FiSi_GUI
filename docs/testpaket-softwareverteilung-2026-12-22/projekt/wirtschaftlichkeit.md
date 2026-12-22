# Wirtschaftlichkeit – Rechenblatt

> **Testfall – frei erfundene Zahlen.** Gerechnet mit dem Rechner von FISI-GUI. Alle Preise netto.

## Projektkosten

| Posten | Rechnung | Betrag |
|---|---|---|
| Auszubildender | 40 h × 18,00 € | 720,00 € |
| Ausbilderin | 6 h × 55,00 € | 330,00 € |
| Administrator, Einweisung | 2 h × 48,00 € | 96,00 € |
| SSD | Betrag | 240,00 € |
| Einbindung der übrigen 40 PCs | 10 h × 48,00 € | 480,00 € |
| **Summe** | | **1.866,00 €** |

## Strom für den Verteilserver

15 W × 8760 h = 131,4 kWh × 0,30 €/kWh = 39,42 € pro Jahr

## Amortisation

Investition: 1.866,00 €
Einsparung je Monat: 318,00 €; zusätzliche laufende Kosten: 3,29 €
Netto-Einsparung je Monat: 314,71 €
Amortisationsdauer: 5,93 Monate (Formel: 1.866,00 / (318,00 - 3,29))
→ ab Monat 6 positiv

| Monat | kumulierte Einsparung | Saldo |
|---|---|---|
| 0 | 0,00 € | -1.866,00 € |
| 1 | 314,71 € | -1.551,29 € |
| 2 | 629,42 € | -1.236,58 € |
| 3 | 944,13 € | -921,87 € |
| 4 | 1.258,84 € | -607,16 € |
| 5 | 1.573,55 € | -292,45 € |
| 6 | 1.888,26 € | 22,26 € |
| 7 | 2.202,97 € | 336,97 € |

## Amortisation mit Lizenz opsi Enterprise (899 € im Jahr)

Investition: 1.866,00 €
Einsparung je Monat: 318,00 €; zusätzliche laufende Kosten: 78,21 €
Netto-Einsparung je Monat: 239,79 €
Amortisationsdauer: 7,78 Monate (Formel: 1.866,00 / (318,00 - 78,21))
→ ab Monat 8 positiv

| Monat | kumulierte Einsparung | Saldo |
|---|---|---|
| 0 | 0,00 € | -1.866,00 € |
| 1 | 239,79 € | -1.626,21 € |
| 2 | 479,58 € | -1.386,42 € |
| 3 | 719,37 € | -1.146,63 € |
| 4 | 959,16 € | -906,84 € |
| 5 | 1.198,95 € | -667,05 € |
| 6 | 1.438,74 € | -427,26 € |
| 7 | 1.678,53 € | -187,47 € |
| 8 | 1.918,32 € | 52,32 € |
| 9 | 2.158,11 € | 292,11 € |

## Amortisation, wenn nur die Hälfte der Zeit gespart wird

Investition: 1.866,00 €
Einsparung je Monat: 159,00 €; zusätzliche laufende Kosten: 3,29 €
Netto-Einsparung je Monat: 155,71 €
Amortisationsdauer: 11,98 Monate (Formel: 1.866,00 / (159,00 - 3,29))
→ ab Monat 12 positiv

| Monat | kumulierte Einsparung | Saldo |
|---|---|---|
| 0 | 0,00 € | -1.866,00 € |
| 1 | 155,71 € | -1.710,29 € |
| 2 | 311,42 € | -1.554,58 € |
| 3 | 467,13 € | -1.398,87 € |
| 4 | 622,84 € | -1.243,16 € |
| 5 | 778,55 € | -1.087,45 € |
| 6 | 934,26 € | -931,74 € |
| 7 | 1.089,97 € | -776,03 € |
| 8 | 1.245,68 € | -620,32 € |
| 9 | 1.401,39 € | -464,61 € |
| 10 | 1.557,10 € | -308,90 € |
| 11 | 1.712,81 € | -153,19 € |
| 12 | 1.868,52 € | 2,52 € |
| 13 | 2.024,23 € | 158,23 € |

## TCO über 5 Jahre

Betrachtungszeitraum: 5 Jahre

| Alternative | einmalig | jährlich | TCO |
|---|---|---|---|
| opsi | 1.866,00 € | 1.119,42 € | 7.463,10 € |
| opsi mit Lizenz Enterprise | 1.866,00 € | 2.018,42 € | 11.958,10 € |
| Microsoft Intune | 1.626,00 € | 5.688,00 € | 30.066,00 € |
| Weiter von Hand | 0,00 € | 4.896,00 € | 24.480,00 € |

## Nutzwertanalyse

| Kriterium | Gewicht | opsi (P / TN) | Microsoft Intune (P / TN) | Weiter von Hand (P / TN) |
|---|---|---|---|---|
| Funktionsumfang | 30 % | 9 / 2,70 | 7 / 2,10 | 2 / 0,60 |
| Sicherheit | 20 % | 7 / 1,40 | 9 / 1,80 | 3 / 0,60 |
| Laufende Kosten | 20 % | 9 / 1,80 | 3 / 0,60 | 4 / 0,80 |
| Einrichtungsaufwand | 10 % | 5 / 0,50 | 6 / 0,60 | 10 / 1,00 |
| Bedienung | 10 % | 6 / 0,60 | 8 / 0,80 | 4 / 0,40 |
| Datenhaltung | 10 % | 9 / 0,90 | 5 / 0,50 | 8 / 0,80 |
| **Nutzwert** | 100 % | **7,90** | **6,40** | **4,20** |

Höchster Nutzwert: opsi (7,90)

## Amortisation mit gemessener Installationszeit (32,7 min statt 45 min)

82,38 h gespart im Jahr × 48 € ÷ 12 = 329,51 € im Monat

Investition: 1.866,00 €
Einsparung je Monat: 329,51 €; zusätzliche laufende Kosten: 3,29 €
Netto-Einsparung je Monat: 326,22 €
Amortisationsdauer: 5,72 Monate (Formel: 1.866,00 / (329,51 - 3,29))
→ ab Monat 6 positiv

| Monat | kumulierte Einsparung | Saldo |
|---|---|---|
| 0 | 0,00 € | -1.866,00 € |
| 1 | 326,22 € | -1.539,78 € |
| 2 | 652,44 € | -1.213,56 € |
| 3 | 978,66 € | -887,34 € |
| 4 | 1.304,88 € | -561,12 € |
| 5 | 1.631,10 € | -234,90 € |
| 6 | 1.957,32 € | 91,32 € |
| 7 | 2.283,54 € | 417,54 € |

## Amortisation, wenn Updates 2 Stunden im Monat kosten

31,5 h + 36 h = 67,5 h im Jahr × 48 € ÷ 12 = 270,00 € im Monat

Investition: 1.866,00 €
Einsparung je Monat: 270,00 €; zusätzliche laufende Kosten: 3,29 €
Netto-Einsparung je Monat: 266,71 €
Amortisationsdauer: 7,00 Monate (Formel: 1.866,00 / (270,00 - 3,29))
→ ab Monat 7 positiv

| Monat | kumulierte Einsparung | Saldo |
|---|---|---|
| 0 | 0,00 € | -1.866,00 € |
| 1 | 266,71 € | -1.599,29 € |
| 2 | 533,42 € | -1.332,58 € |
| 3 | 800,13 € | -1.065,87 € |
| 4 | 1.066,84 € | -799,16 € |
| 5 | 1.333,55 € | -532,45 € |
| 6 | 1.600,26 € | -265,74 € |
| 7 | 1.866,97 € | 0,97 € |
| 8 | 2.133,68 € | 267,68 € |

## Amortisation, wenn nur bei den Installationen gespart wird

31,5 h im Jahr × 48 € ÷ 12 = 126,00 € im Monat

Investition: 1.866,00 €
Einsparung je Monat: 126,00 €; zusätzliche laufende Kosten: 3,29 €
Netto-Einsparung je Monat: 122,71 €
Amortisationsdauer: 15,21 Monate (Formel: 1.866,00 / (126,00 - 3,29))
→ ab Monat 16 positiv

| Monat | kumulierte Einsparung | Saldo |
|---|---|---|
| 0 | 0,00 € | -1.866,00 € |
| 1 | 122,71 € | -1.743,29 € |
| 2 | 245,42 € | -1.620,58 € |
| 3 | 368,13 € | -1.497,87 € |
| 4 | 490,84 € | -1.375,16 € |
| 5 | 613,55 € | -1.252,45 € |
| 6 | 736,26 € | -1.129,74 € |
| 7 | 858,97 € | -1.007,03 € |
| 8 | 981,68 € | -884,32 € |
| 9 | 1.104,39 € | -761,61 € |
| 10 | 1.227,10 € | -638,90 € |
| 11 | 1.349,81 € | -516,19 € |
| 12 | 1.472,52 € | -393,48 € |
| 13 | 1.595,23 € | -270,77 € |
| 14 | 1.717,94 € | -148,06 € |
| 15 | 1.840,65 € | -25,35 € |
| 16 | 1.963,36 € | 97,36 € |
| 17 | 2.086,07 € | 220,07 € |
