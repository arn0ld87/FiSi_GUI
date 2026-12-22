---
title: "Einführung einer automatisierten Windows-Installation und Softwareverteilung mit einer Pilotgruppe bei der Elsterwerk Metallbau GmbH"
subtitle: "Dokumentation zur betrieblichen Projektarbeit – Fachinformatiker/-in Systemintegration"
author: "Brenner, Lukas (fiktiv)"
pruefnummer: "000000 (fiktiv)"
beruf: "Fachinformatiker/-in Systemintegration"
ausbildungsbetrieb: "Elsterwerk Metallbau GmbH (fiktiv)"
projektzeitraum: "05.04.2027 bis 30.04.2027 (fiktiv)"
date: "14.05.2027 (fiktiv)"
fusstext: "Testfall – fiktives Projekt, nicht zur Einreichung"
lang: de-DE
---

> **Testfall – frei erfundenes Projekt, wird nicht eingereicht.** Betrieb, Personen, Mengen, Messwerte und Termine sind ausgedacht. Angaben zu opsi, Windows Autopilot und Microsoft Intune stammen aus den genannten Quellen. Den Text hat eine KI (Claude) geschrieben, auch dort, wo „ich“ steht.

<!-- Alle Teile fertig. Antrag mit Muster-Bescheid und Zeitnachweis kommen beim Export über ANTRAG_PDF und NACHWEIS_PDF dazu. Programmversionen: Stand 22.12.2026, weil der Testfall vor dem erfundenen Projektzeitraum geschrieben wurde. -->

# 1 Einleitung

Hinweis zur KI: Rechtschreibung und Grammatik des ganzen Textteils habe ich mit einer KI geprüft (Claude, 29.04.2027, siehe Hilfsmittel). Andere Einsätze stehen an der jeweiligen Stelle.

## 1.1 Projektumfeld

Die Elsterwerk Metallbau GmbH fertigt Treppen, Geländer und Stahlkonstruktionen. Sie hat 62 Beschäftigte an einem Standort im Raum Leipzig. Im Büro, in der Konstruktion und in der Werkstattleitung stehen 48 PCs mit Windows 11 Pro, davon 41 Desktop-PCs und 7 Notebooks.

Die IT-Abteilung besteht aus der IT-Leiterin Katrin Vogt, die auch meine Ausbilderin ist, dem Administrator Timo Berger und mir als Auszubildendem im 3. Ausbildungsjahr. Wir betreuen die PCs, das Netzwerk und die Server. Die Server laufen als virtuelle Maschinen auf einem Host mit Windows Server 2022 und Hyper-V. Active Directory, DNS und DHCP sind schon vorhanden.

## 1.2 Projektziel

Am Ende des Projekts soll es eine zentrale Lösung geben, die Windows 11 automatisch installiert und fünf Standardprogramme verteilt. Dafür habe ich im Antrag diese messbaren Ziele festgelegt:

- Die Arbeitszeit für eine PC-Installation sinkt von ca. 3 Stunden auf höchstens 45 Minuten, gemessen an 3 PCs.
- Fünf Standardprogramme werden automatisch verteilt. Bisher ist es keines.
- Auf allen 8 PCs der Pilotgruppe sind die fünf Programme aktuell.
- Der Softwarestand dieser 8 PCs ist an einer Stelle sichtbar.

## 1.3 Projektbegründung

Jeder neue PC wird bei uns mit einem USB-Stick von Hand installiert. Im Jahr sind das etwa 14 Installationen. Dazu kommen ungefähr 5 Stunden im Monat für Updates, weil wir an jeden PC einzeln gehen müssen. Zusammen sind das 102 Stunden im Jahr.

Trotz der Arbeit bleiben Lücken. Bei einer Zählung im Januar 2027 hatten nur 31 von 48 PCs bei allen fünf Standardprogrammen den aktuellen Stand, das sind 64,6 %. Auf den anderen 17 PCs können bekannte Sicherheitslücken also offen bleiben, bis jemand von uns vorbeikommt.

## 1.4 Projektschnittstellen

**Personell:** Auftraggeberin ist die IT-Leiterin. Sie gibt Änderungen am Netzwerk frei und nimmt das Projekt ab. Der Administrator betreibt die Lösung später und wird eingewiesen. 5 Beschäftigte geben Rückmeldung, weil ihre PCs zur Pilotgruppe gehören.

**Technisch:** Die Lösung braucht Platz auf dem Hyper-V-Host und muss mit dem vorhandenen DHCP- und DNS-Server, dem Active Directory, den Switches und dem UEFI der PCs zusammenarbeiten.

**Organisatorisch:** Die Genehmigung liegt seit dem 19.03.2027 vor. An genutzten PCs darf ich nur nach 16:00 Uhr installieren und muss die Beschäftigten vorher informieren.

## 1.5 Projektabgrenzung

Nicht zum Projekt gehören die Einbindung der übrigen 40 PCs, die CAD- und ERP-Software, Windows-Updates, Smartphones, die Steuerrechner der Maschinen und die Beschaffung neuer PCs. Die übrigen 40 PCs bindet der Administrator nach dem Projekt mit meiner Anleitung ein. Die Kosten dafür rechne ich in Kapitel 3.2 trotzdem mit, weil sonst der Nutzen für 48 PCs mit den Kosten für 8 PCs verglichen würde.

# 2 Projektplanung

## 2.1 Projektphasen

Für das Projekt stehen 40 Stunden zur Verfügung. Tabelle 1 zeigt die Aufteilung aus dem genehmigten Antrag. Die Stunden je Teilaufgabe stehen in Anlage A1.

Tabelle 1: Geplante Projektphasen

| Phase | geplant (h) |
|---|---|
| Analyse | 4 |
| Konzept | 7 |
| Umsetzung | 13 |
| Test und Qualitätssicherung | 4 |
| Übergabe | 4 |
| Projektdokumentation | 7 |
| Puffer | 1 |
| **Summe** | **40** |

Den Aufwand habe ich für jede Teilaufgabe einzeln geschätzt und mit der IT-Leiterin besprochen. Am unsichersten war die Vorbereitung der Windows-Installation, weil ich vorher nicht wusste, welche Treiber fehlen. Dafür sind 4 Stunden geplant, so viel wie für keine andere Teilaufgabe der Umsetzung. 1 Stunde Puffer bleibt für Unerwartetes.

## 2.2 Ressourcenplanung

Tabelle 2 zeigt, was ich für das Projekt brauche. Neu gekauft wird nur die SSD.

Tabelle 2: Ressourcen

| Art | Ressource | Herkunft |
|---|---|---|
| Hardware | Hyper-V-Host mit Windows Server 2022 | vorhanden |
| Hardware | SSD für Windows-Abbilder und Softwarepakete, 240 € | neu |
| Hardware | 3 PCs zur Neuinstallation, 5 genutzte PCs | vorhanden |
| Software | Windows 11 Pro, Installationsmedium und Lizenzen | vorhanden |
| Software | Lösung für die Verteilung | Auswahl in Kapitel 4 |
| Personal | Auszubildender, 40 h | intern |
| Personal | Ausbilderin für Freigaben, Rückfragen und Abnahme, 6 h | intern |
| Personal | Administrator für die Einweisung, 2 h | intern |

## 2.3 Vorgehensmodell

Ich arbeite nach dem Wasserfallmodell. Die Anforderungen stehen am Anfang fest und jede Phase baut auf der vorigen auf: Ohne Entscheidung kann ich keinen Server installieren und ohne Pakete nichts testen. Ein agiles Vorgehen mit mehreren Durchläufen lohnt sich bei 40 Stunden und einer Person nicht.

## 2.4 Zeitliche Ablaufplanung und Meilensteine

Die 40 Stunden verteilen sich auf vier Wochen, weil ich nebenbei im Tagesgeschäft arbeite. Abb. 1 zeigt den Ablauf, Tabelle 3 die Meilensteine. Jeder Meilenstein hat ein Ergebnis, das man prüfen kann.

![Abb. 1: Zeitplan mit Meilensteinen M1 bis M6 (eigene Darstellung)](anlagen/abb1-zeitplan.png)

Tabelle 3: Meilensteine

| Nr | Meilenstein (prüfbares Ergebnis) | geplant am |
|---|---|---|
| M1 | Ist-Zeiten gemessen, Anforderungen mit der IT-Leiterin abgestimmt | 06.04.2027 |
| M2 | Lösung ausgewählt, Soll-Konzept und Testplan fertig | 12.04.2027 |
| M3 | Server läuft, 8 PCs der Pilotgruppe sind eingebunden | 20.04.2027 |
| M4 | alle Testfälle durchgeführt und protokolliert | 23.04.2027 |
| M5 | Einweisung gemacht, Abnahmeprotokoll unterschrieben | 27.04.2027 |
| M6 | Projektdokumentation fertig | 30.04.2027 |

# 3 Analysephase

## 3.1 Ist-Analyse

Zuerst habe ich am 05.04.2027 die Installation eines PCs von Hand gemessen. Abb. 2 zeigt den Ablauf, Tabelle 4 die Zeiten. Gezählt habe ich nur die Zeit, in der ich am PC gebunden war.

![Abb. 2: Bisheriger Ablauf, jeder Schritt ist Handarbeit (mit KI erzeugt, Nano Banana, 28.04.2027)](anlagen/abb2-ablauf-bisher-ki.jpg)

Tabelle 4: Gemessene Arbeitszeit für eine Installation von Hand

| Schritt | Arbeitszeit (min) |
|---|---|
| PC anschließen, USB-Stick starten | 15 |
| Windows 11 installieren und einrichten | 45 |
| Treiber suchen und installieren | 30 |
| PC in die Domäne aufnehmen, Einstellungen setzen | 25 |
| fünf Standardprogramme installieren | 45 |
| Kontrolle und Übergabe | 20 |
| **Summe** | **180** |

Die Messung bestätigt die Schätzung von ca. 3 Stunden aus dem Antrag. Sie gilt aber nur für einen PC. Bei anderen Modellen kann vor allem die Treibersuche länger oder kürzer dauern.

Danach habe ich die Zählung vom Januar 2027 ausgewertet. Tabelle 5 zeigt, auf wie vielen der 48 PCs die fünf Programme aktuell waren.

Tabelle 5: Softwarestand der 48 PCs im Januar 2027

| Programm | aktuell | veraltet |
|---|---|---|
| Mozilla Firefox ESR | 39 | 9 |
| 7-Zip | 36 | 12 |
| LibreOffice | 34 | 14 |
| PDF24 Creator | 40 | 8 |
| DWG TrueView | 44 | 4 |
| alle fünf Programme zusammen | 31 | 17 |

Am häufigsten ist LibreOffice veraltet. Auf den ersten Blick sehen die einzelnen Zahlen nicht schlecht aus. Weil die Lücken aber auf verschiedenen PCs liegen, ist mehr als jeder dritte PC an mindestens einer Stelle veraltet.

Eine Schwachstelle ist auch, dass es keine Übersicht gibt. Für die Zählung musste ich jeden PC einzeln prüfen. Die vorhandenen Gruppenrichtlinien helfen hier nicht weiter, weil sie kein Windows installieren und keinen Softwarestand anzeigen.

## 3.2 Wirtschaftlichkeitsanalyse

Alle Preise in diesem Kapitel sind netto. Die Stundensätze hat mir die IT-Leiterin genannt.

### 3.2.1 Projektkosten

Tabelle 6: Einmalige Projektkosten

| Posten | Rechnung | Betrag |
|---|---|---|
| Auszubildender | 40 h × 18,00 € | 720,00 € |
| Ausbilderin | 6 h × 55,00 € | 330,00 € |
| Administrator, Einweisung | 2 h × 48,00 € | 96,00 € |
| SSD | Angebot | 240,00 € |
| Einbindung der übrigen 40 PCs | 10 h × 48,00 € | 480,00 € |
| **Summe** | | **1.866,00 €** |

Für die übrigen 40 PCs rechne ich in Tabelle 6 mit 15 Minuten je PC, zusammen also 10 Stunden.

### 3.2.2 Laufende Kosten und Einsparung

Tabelle 7: Arbeitszeit im Jahr vorher und nachher

| Aufgabe | vorher | nachher | gespart |
|---|---|---|---|
| 14 Installationen | 42,0 h | 10,5 h | 31,5 h |
| Updates, 12 Monate | 60,0 h | 12,0 h | 48,0 h |
| **Summe** | **102,0 h** | **22,5 h** | **79,5 h** |

Die Werte „nachher“ in Tabelle 7 sind die Zielwerte: 0,75 Stunden je Installation und 1 Stunde im Monat für Updates. Die Stunde setzt sich so zusammen: zwei neue Pakete bauen und verteilen (30 min), Meldungen der Hersteller und fehlgeschlagene Installationen einmal pro Woche ansehen (16 min), Server aktualisieren mit Selbsttest (10 min) und Sicherungsdatei prüfen (4 min). Das ist knapp geschätzt, deshalb rechne ich in Kapitel 3.2.3 auch mit schlechteren Werten. Bei 48,00 € je Stunde ergeben 79,5 Stunden eine Einsparung von 3.816,00 € im Jahr oder **318,00 € im Monat**.

Dazu kommt Strom. Der Host läuft sowieso, die zusätzliche virtuelle Maschine und die SSD schätze ich auf 15 W mehr. Das sind 15 W × 8.760 h = 131,4 kWh im Jahr. Bei 0,30 € je kWh kostet das 39,42 € im Jahr oder **3,29 € im Monat**. Ersatz für die SSD habe ich nicht eingerechnet, weil ich mit einer Nutzung von mindestens 5 Jahren plane.

### 3.2.3 Amortisationsdauer

Amortisationsdauer = Projektkosten ÷ (Einsparung im Monat − laufende Kosten im Monat)

1.866,00 € ÷ (318,00 € − 3,29 €) = 1.866,00 € ÷ 314,71 € = **5,93 Monate**

Das Projekt macht sich also im 6. Monat bezahlt. Der Zeitraum beginnt erst, wenn alle 48 PCs eingebunden sind. Weil die Einsparung eine Prognose ist, habe ich auch einen schlechteren Fall gerechnet: Wird nur die Hälfte der Zeit gespart, also 159,00 € im Monat, dauert es 11,98 Monate. Auch dann lohnt sich das Projekt innerhalb eines Jahres. Kosten die Updates 2 Stunden statt 1 Stunde im Monat, sind es 7,00 Monate. Würde bei den Updates gar nichts gespart, sondern nur bei den Installationen, wären es 15,21 Monate.

## 3.3 Anforderungen

Die Anforderungen habe ich am 06.04.2027 mit der IT-Leiterin und dem Administrator festgelegt. Tabelle 8 zeigt, was die Lösung können muss (Muss) und was schön wäre (Kann). Jede Anforderung bekommt in Kapitel 6 mindestens einen Test.

Tabelle 8: Anforderungen

| Nr | Anforderung | Art | Woran erkenne ich, dass sie erfüllt ist? |
|---|---|---|---|
| AF1 | Windows 11 Pro wird über das Netzwerk installiert | Muss | Ein leerer PC ist danach in der Domäne und startbereit |
| AF2 | weniger Handarbeit je Installation | Muss | höchstens 45 min Arbeitszeit, gemessen an 3 PCs |
| AF3 | fünf Standardprogramme werden automatisch verteilt | Muss | alle fünf sind ohne Handarbeit installiert |
| AF4 | der Softwarestand ist zentral sichtbar | Muss | Übersicht zeigt 8 von 8 PCs mit aktuellem Stand |
| AF5 | Rückkehr zur vorherigen Version | Muss | ältere Version eines Pakets läuft wieder |
| AF6 | Zugriff nur für die IT-Abteilung, verschlüsselt | Muss | Anmeldung ohne Berechtigung wird abgelehnt, Zugriff nur über HTTPS |
| AF7 | Secure Boot ist bei der Übergabe eingeschaltet | Muss | Windows meldet den sicheren Startzustand als „Ein“ |
| AF8 | Beschäftigte werden bei der Arbeit nicht unterbrochen | Muss | solange jemand angemeldet ist, startet zwischen 07:00 und 16:00 Uhr keine Installation |
| K1 | Übersicht über die Hardware der PCs | Kann | Prozessor, RAM und Datenträger sind sichtbar |

# 4 Entwurfsphase

## 4.1 Lösungsalternativen

Verglichen habe ich drei Wege. Die Auswahl steht schon im Antrag, die Details habe ich am 08.04.2027 in den Herstellerseiten nachgelesen.

**opsi** ist eine Open-Source-Lösung der uib GmbH aus Mainz. Ein eigener Linux-Server installiert Windows über das Netzwerk und verteilt Programme an Windows-PCs [1]. Der Kern ist kostenlos, einige Erweiterungen kosten Geld. Dazu gehört auch die Unterstützung für Secure Boot [2].

**Microsoft Intune** verwaltet PCs aus der Cloud. Neue Geräte werden mit Windows Autopilot eingerichtet. Autopilot nutzt dafür das Windows, das der Hersteller schon vorinstalliert hat [3]. Auf eine leere Festplatte installiert es kein Windows, bei einem Defekt müsste also weiter jemand mit dem USB-Stick installieren. Für die automatische Anmeldung der Geräte braucht man außerdem Microsoft Entra ID P1 oder P2 [3].

**Weiter von Hand** bedeutet, dass alles so bleibt wie in Kapitel 3.1. Es kostet kein Geld für Software, aber 102 Stunden Arbeit im Jahr.

Für den Kostenvergleich in Tabelle 9 rechne ich mit 5 Jahren, weil die PCs im Betrieb ungefähr so lange genutzt werden.

Tabelle 9: Gesamtkosten (TCO) über 5 Jahre

| Alternative | einmalig | jährlich | 5 Jahre |
|---|---|---|---|
| opsi ohne Lizenz | 1.866,00 € | 1.119,42 € | **7.463,10 €** |
| opsi mit Lizenz Enterprise | 1.866,00 € | 2.018,42 € | **11.958,10 €** |
| Microsoft Intune | 1.626,00 € | 5.688,00 € | **30.066,00 €** |
| Weiter von Hand | 0,00 € | 4.896,00 € | **24.480,00 €** |

So setzen sich die jährlichen Kosten zusammen:

- **opsi:** 22,5 h × 48,00 € = 1.080,00 € Arbeitszeit und 39,42 € Strom. Mit der Lizenz Enterprise kommen 100 × 8,99 € = 899,00 € dazu, weil mindestens 100 Clients gekauft werden müssen [4].
- **Microsoft Intune:** 1.080,00 € Arbeitszeit und 48 × 8,00 € × 12 = 4.608,00 € Lizenzen. Microsoft nennt für Plan 1 einen Listenpreis von 8,00 USD je Benutzer und Monat [5], ich rechne vereinfacht mit 8,00 €. Einmalig fällt die SSD weg. Entra ID P1 ist nicht eingerechnet, Intune wäre in Wirklichkeit also noch teurer.
- **Weiter von Hand:** 102 h × 48,00 € = 4.896,00 €.

Bei Intune sind die Lizenzen mit 4.608,00 € teurer als die Arbeitszeit, die wir sparen (3.816,00 €). Hätte der Betrieb schon ein Microsoft-365-Paket mit Intune, wäre das Ergebnis anders. Das ist bei uns nicht der Fall.

## 4.2 Entscheidung (Nutzwertanalyse)

Zuerst habe ich geprüft, ob die Alternativen die Muss-Anforderungen erfüllen können. Bei AF1 scheiden Microsoft Intune und die Installation von Hand aus, weil beide Windows nicht über das Netzwerk auf einen leeren PC bringen. Streng genommen bleibt damit nur opsi übrig. Ich habe trotzdem alle drei bewertet. So sieht man, ob opsi auch sonst die bessere Wahl ist oder ob es sich lohnen würde, auf AF1 zu verzichten.

Die Gewichte habe ich mit der IT-Leiterin festgelegt, bevor ich Punkte vergeben habe. Der Funktionsumfang zählt am meisten, weil ohne automatische Windows-Installation das wichtigste Ziel fehlt. Die Skala geht von 1 (sehr schlecht) bis 10 (sehr gut). Vorschläge für Kriterien habe ich mir von einer KI geben lassen (Claude, 08.04.2027, siehe Hilfsmittel) und daraus sechs ausgewählt.

Tabelle 10: Nutzwertanalyse, Punkte und Teilnutzen

| Kriterium | Gewicht | opsi | Microsoft Intune | Weiter von Hand |
|---|---|---|---|---|
| Funktionsumfang | 30 % | 9 / 2,70 | 7 / 2,10 | 2 / 0,60 |
| Sicherheit | 20 % | 7 / 1,40 | 9 / 1,80 | 3 / 0,60 |
| Laufende Kosten | 20 % | 9 / 1,80 | 3 / 0,60 | 4 / 0,80 |
| Einrichtungsaufwand | 10 % | 5 / 0,50 | 6 / 0,60 | 10 / 1,00 |
| Bedienung | 10 % | 6 / 0,60 | 8 / 0,80 | 4 / 0,40 |
| Datenhaltung | 10 % | 9 / 0,90 | 5 / 0,50 | 8 / 0,80 |
| **Nutzwert** | **100 %** | **7,90** | **6,40** | **4,20** |

Die wichtigsten Punkte aus Tabelle 10 begründe ich so:

- **Funktionsumfang:** opsi installiert Windows auch auf eine leere Festplatte und verteilt Programme. Intune verteilt Programme, setzt aber ein vorhandenes Windows voraus. Dafür gibt es drei Punkte Abzug. Von Hand geht zwar alles, aber nichts davon automatisch.
- **Sicherheit:** Bei Intune wartet Microsoft den Dienst und Secure Boot bleibt immer an. Bei opsi müssen wir den Server selbst aktuell halten und Secure Boot extra beachten.
- **Laufende Kosten:** Grundlage sind die jährlichen Kosten aus Tabelle 9. Die einmaligen Kosten bewerte ich hier nicht noch einmal.
- **Einrichtungsaufwand:** opsi braucht einen eigenen Server und Wissen über Linux, das kostet am meisten Zeit.
- **Bedienung:** Intune läuft im Browser und braucht keinen eigenen Server. Bei opsi muss man die Oberfläche und den Paketbau erst lernen. Von Hand ist es einfach, dauert aber bei jedem PC gleich lang.
- **Datenhaltung:** Bei opsi bleiben die Daten über PCs und Software im eigenen Haus.

Von Hand gibt es beim Einrichtungsaufwand volle Punkte, weil nichts eingerichtet werden muss. Bei der Sicherheit sind es nur 3 Punkte, weil Updates zu lange liegen bleiben (siehe Tabelle 5).

Zur Kontrolle habe ich die Gewichte verändert. Zählt die Bedienung 20 % und die Kosten nur 10 %, steht es 7,60 zu 6,90 für opsi. Zählt die Sicherheit 30 % und der Funktionsumfang 20 %, steht es 7,70 zu 6,60. opsi liegt also in allen drei Rechnungen vorn. Am 09.04.2027 hat die IT-Leiterin der Entscheidung für **opsi** zugestimmt.

## 4.3 Umgang mit Secure Boot

Secure Boot sorgt dafür, dass beim Start nur signierte Software geladen wird. Bei opsi ist die Netzwerkinstallation mit aktivem Secure Boot eine kostenpflichtige Erweiterung [6]. Bei meiner ersten Recherche für den Antrag hatte die KI (Claude, 08.02.2027, siehe Hilfsmittel) behauptet, bei opsi sei alles kostenlos. Das stimmt nicht. Gemerkt habe ich es, weil ich die Aussage in der Dokumentation des Herstellers nachgelesen habe.

Es gibt drei Möglichkeiten:

1. **Kostenlose Basic-Lizenz:** Sie enthält Secure Boot, gilt aber nur bis 30 Clients. Wird die Zahl überschritten, schaltet sich die Erweiterung ab [2]. Für die Pilotgruppe würde das reichen, für 48 PCs nicht.
2. **Lizenz Enterprise:** Sie kostet mindestens 899,00 € im Jahr [4]. Die Amortisation würde dann 7,78 statt 5,93 Monate dauern.
3. **Secure Boot nur während der Installation ausschalten:** Das kostet kein Geld, aber zwei zusätzliche Handgriffe im UEFI, geschätzt 3 Minuten je PC. Bei 14 Installationen sind das 42 Minuten oder 33,60 € im Jahr.

Ich habe mich mit der IT-Leiterin für die **dritte Möglichkeit** entschieden, weil 33,60 € deutlich weniger sind als 899,00 €. Das Risiko ist, dass jemand das Einschalten vergisst. Deshalb steht Secure Boot als Muss-Anforderung AF7 in Tabelle 8 und als eigener Punkt auf der Checkliste für die Übergabe eines PCs. Die BitLocker-Verschlüsselung wird erst danach eingeschaltet, weil eine spätere Änderung an Secure Boot sonst den Wiederherstellungsschlüssel verlangen kann.

## 4.4 Soll-Konzept

Der neue Server heißt `opsi01` und läuft als virtuelle Maschine auf dem vorhandenen Hyper-V-Host. Abb. 3 zeigt, wie er ins Netzwerk passt.

![Abb. 3: Netzplan, Orange umrandet ist neu im Projekt, die PC-Symbole zeigen nicht die genaue Anzahl (mit KI erzeugt, Nano Banana, 28.04.2027)](anlagen/abb3-netzplan-ki.jpg)

Tabelle 11: Geplante Ausstattung von opsi01

| Eigenschaft | Planung | Begründung |
|---|---|---|
| Betriebssystem | Debian 13 | der Hersteller empfiehlt eine aktuelle Debian-Version oder Docker [7] |
| Prozessor | 2 virtuelle Kerne | Mindestwert des Herstellers [7], reicht für wenige PCs gleichzeitig |
| RAM | 4 GB | doppelter Mindestwert von 2 GB [7] als Reserve |
| Speicher | 200 GB auf der neuen SSD | empfohlen sind mindestens 60 GB für `/var/lib/opsi` [7], dazu kommen Windows-Abbilder und alte Paketversionen |
| Netzwerk | feste Adresse 192.168.10.20 | die PCs müssen den Server immer unter derselben Adresse finden |

So soll eine Installation ablaufen:

1. Ich lege den PC in der Verwaltungsoberfläche mit Name und MAC-Adresse an und wähle Windows 11 aus.
2. Am PC schalte ich Secure Boot aus und starte ihn über das Netzwerk.
3. Der DHCP-Server auf `dc01` nennt dem PC den Boot-Server (Option 66: `192.168.10.20`) und die Startdatei für UEFI (Option 67: `opsi/loader/opsi-netboot.x64.efi`) [8].
4. opsi installiert Windows, den opsi-Agenten und danach die fünf Programme.
5. Ich schalte Secure Boot wieder ein und gehe die Checkliste durch.

Der DHCP-Server bleibt auf `dc01`. opsi bringt zwar einen eigenen mit, aber zwei DHCP-Server im selben Netz könnten sich stören.

**Sicherheit:** Die Startdatei wird mit TFTP übertragen und dieses Protokoll ist unverschlüsselt. Deshalb liegen im Startbereich keine Passwörter und der Netzwerkstart wird nur im internen Netz angeboten. Die Verwaltungsoberfläche ist nur über HTTPS auf Port 4447 erreichbar. Anmelden dürfen sich nur die 3 Personen der IT-Abteilung.

**Datenschutz:** opsi speichert den Namen des PCs, seine Hardware und die installierte Software. Welche Programme jemand benutzt oder wie lange, wird nicht erfasst.

**Rückweg bei Fehlern:** Von jedem Paket bleibt die vorherige Version auf dem Server. Neue Versionen gehen zuerst auf einen Test-PC und erst dann an die Pilotgruppe. Die virtuelle Maschine wird mit der vorhandenen Datensicherung gesichert.

## 4.5 Testplan

Die Tests habe ich vor der Umsetzung festgelegt, damit ich sie nicht an das Ergebnis anpasse. Danach habe ich eine KI nach fehlenden Testfällen gefragt (Claude, 12.04.2027, siehe Hilfsmittel). Von ihr stammt die Idee für T6, also auch einen verbotenen Zugriff zu testen. Tabelle 12 ordnet jeder Anforderung einen Testfall zu.

Tabelle 12: Geplante Testfälle

| Test | Anforderung | Testfall | erwartetes Ergebnis |
|---|---|---|---|
| T1 | AF1 | leeren PC über das Netzwerk installieren | Windows 11 startet, PC ist in der Domäne |
| T2 | AF2 | Arbeitszeit an 3 PCs messen | jeder PC höchstens 45 min |
| T3 | AF3 | fünf Programme auf den 8 PCs verteilen | alle fünf sind installiert und starten |
| T4 | AF4 | Übersicht mit einer Soll-Liste vergleichen | 8 von 8 PCs stimmen überein |
| T5 | AF5 | bei einem Paket zur vorherigen Version zurückkehren | ältere Version läuft |
| T6 | AF6 | Anmeldung mit einem Konto ohne Berechtigung und Aufruf ohne HTTPS | beides wird abgelehnt |
| T7 | AF7 | Secure Boot auf den 3 neu installierten PCs prüfen | Startzustand „Ein“ |
| T8 | AF8 | Programm für einen genutzten PC während der Arbeitszeit bereitstellen | nichts passiert, solange jemand angemeldet ist; Installation erst beim nächsten Start |
| T9 | K1 | Hardware eines PCs in der Übersicht nachsehen | stimmt mit dem Gerät überein |

# 5 Umsetzung

## 5.1 Verteilserver installieren

Am 13.04.2027 habe ich zuerst die neue SSD in den Hyper-V-Host eingebaut und darauf die virtuelle Maschine `opsi01` mit den Werten aus Tabelle 11 angelegt. Darin habe ich Debian 13 ohne grafische Oberfläche installiert und die feste Adresse 192.168.10.20 eingetragen. Im DNS auf `dc01` gibt es dafür jetzt einen Eintrag, damit die PCs den Server auch über seinen Namen finden.

opsi habe ich nach der Anleitung des Herstellers über dessen Paketquelle für Debian 13 installiert [9]. Das hat zwei Vorteile: Die Pakete sind signiert und opsi wird später zusammen mit dem System aktualisiert. Die Alternative wäre Docker gewesen. Damit kennt sich in der IT-Abteilung aber niemand aus und der Administrator muss den Server später allein betreiben.

Danach habe ich drei persönliche Konten angelegt, für die IT-Leiterin, den Administrator und mich. Sie sind Mitglied der Gruppen `opsiadmin` und `opsifileadmins`. Die erste Gruppe darf opsi verwalten, die zweite darf Dateien auf dem Server ändern [10]. Ein gemeinsames Konto wollte ich nicht, weil man dann nicht sieht, wer etwas geändert hat. Die Passwörter liegen im Passwortmanager der IT-Abteilung.

**Geprüft:** Der eingebaute Selbsttest `opsiconfd health-check` hat keinen Fehler gemeldet. Die Verwaltungsoberfläche war von meinem PC aus über HTTPS auf Port 4447 erreichbar.

## 5.2 Netzwerkstart einrichten

Am 14.04.2027 hat die IT-Leiterin die Änderung am DHCP-Server freigegeben. Ich habe auf `dc01` im Bereich 192.168.10.0 die Optionen 66 und 67 mit den Werten aus dem Soll-Konzept eingetragen. Vorher waren beide Optionen leer. Der Rückweg ist deshalb einfach: Man löscht die zwei Einträge wieder.

Die Optionen gelten für alle PCs in diesem Netz (siehe Abb. 3), nicht nur für die Pilotgruppe. Das ist nur dann ein Risiko, wenn ein PC zuerst vom Netzwerk startet. Bei uns steht im UEFI die Festplatte an erster Stelle. Den Netzwerkstart wähle ich bei einer Installation einmalig über das Startmenü des PCs aus.

**Geprüft:** Der erste neue PC (`pc041`) hat die Startdatei von `opsi01` geladen. Ein schon genutzter PC ist nach einem Neustart wie immer von seiner Festplatte gestartet.

## 5.3 Windows-Installation vorbereiten

opsi bringt für Windows 11 ein fertiges Installationsprodukt mit, aber ohne die Dateien von Microsoft. Die muss man selbst dazulegen [11]. Dafür habe ich drei Dinge gemacht:

1. Ich habe den Inhalt unseres Installationsmediums für Windows 11 Pro in den Ordner `installfiles` kopiert.
2. Ich habe ein Windows PE erstellt. Das ist ein kleines Windows, das nur das Setup startet. opsi erzeugt es mit dem Paket `opsi-winpe` auf einem PC, auf dem das Windows ADK von Microsoft installiert ist.
3. Ich habe Sprache, Zeitzone und Lizenzschlüssel als Vorgabe eingetragen, damit während der Installation keine Frage kommt.

In die Domäne kommt der PC mit dem opsi-Paket `windomain` [12]. Dafür gibt es ein eigenes Konto, das nur Computer in die Organisationseinheit `Pilot` aufnehmen darf. Die Einstellungen setzen danach die vorhandenen Gruppenrichtlinien. Abb. 4 zeigt den neuen Ablauf.

![Abb. 4: Neuer Ablauf, nur die Schritte mit dickem Rand und Hand sind Handarbeit (mit KI erzeugt, Nano Banana, 28.04.2027)](anlagen/abb4-ablauf-neu-ki.jpg)

**Problem mit dem Notebook:** Auf dem Desktop-PC `pc041` lief die Installation am 14.04.2027 durch. Beim Notebook `nb043` wurde am 15.04.2027 zwar Windows installiert, danach fehlten aber die fünf Programme und der PC war nicht in der Domäne. In opsi stand das Notebook als nicht erreichbar.

Im Geräte-Manager habe ich die Ursache gesehen: Für die Netzwerkkarte war kein Treiber installiert. Der Start über das Netzwerk hatte trotzdem funktioniert, weil opsi dabei ein eigenes kleines Linux benutzt. Es kopiert alle Dateien auf die Festplatte, bevor das Setup von Windows beginnt [18]. Deshalb fiel der Fehler erst am Ende auf, als der opsi-Agent den Server gesucht hat.

Der Hersteller des Notebooks bietet den Treiber als EXE-Datei an. opsi braucht aber einen Ordner mit einer INF-Datei [11]. Ich habe die Datei also entpackt, den Ordner auf den Server kopiert und dem Notebook über die Eigenschaft `additional_drivers` zugewiesen. Die zweite Installation lief ohne Fehler durch.

Die Suche hat 1 Stunde länger gedauert als geplant. Dafür habe ich am 16.04.2027 die Pufferstunde verwendet. Für die Umsetzung habe ich deshalb 14 statt 13 Stunden gebraucht.

## 5.4 Softwarepakete erstellen

Ein opsi-Paket besteht aus der Installationsdatei des Programms und einem Skript, das sie ohne Rückfragen startet. Am 19.04.2027 habe ich die fünf Pakete aus Tabelle 13 erstellt.

Tabelle 13: Erstellte Softwarepakete

| Paket | Version | Installationsdatei | Besonderheit |
|---|---|---|---|
| `ew-firefox-esr` | 153.9.0 | MSI | Version mit langer Unterstützung |
| `ew-7zip` | 26.06 | MSI | entfernt vorher eine alte 32-Bit-Version |
| `ew-libreoffice` | 26.8.4 | MSI | größtes Paket |
| `ew-pdf24` | 11.36.1 | EXE | eigene Update-Suche ist ausgeschaltet |
| `ew-dwgtrueview` | 2027 | EXE | muss vorher entpackt werden |

Der Name beginnt immer mit `ew` für Elsterwerk. So kann man unsere Pakete nicht mit denen des Herstellers verwechseln. Der Ablauf war bei jedem Paket gleich:

1. Installationsdatei von der Seite des Herstellers laden und die Signatur prüfen
2. Skript schreiben und das Paket mit `opsi-makepackage` bauen
3. Paket mit `opsi-package-manager -i` auf dem Server installieren
4. auf dem Test-PC `pc041` installieren, starten und wieder deinstallieren

Für das erste Skript habe ich mir von einer KI einen Entwurf geben lassen (Claude, 19.04.2027, siehe Hilfsmittel). Der Entwurf hat 7-Zip richtig installiert. Zur Kontrolle habe ich absichtlich einen falschen Dateinamen eingetragen. opsi hat trotzdem „erfolgreich“ gemeldet, obwohl nichts installiert war. Der Entwurf hat nämlich nicht geprüft, welchen Rückgabewert die Installation liefert. In der Vorlage des Herstellers gibt es diese Prüfung [13]. Ich habe sie in alle fünf Skripte eingebaut. Seitdem meldet opsi bei einem falschen Dateinamen einen Fehler. Das wäre sonst gefährlich gewesen, weil die Übersicht dann aktuelle PCs anzeigt, die es gar nicht sind. Ein Auszug aus dem fertigen Skript steht in Anlage A2.

## 5.5 Pilotgruppe einbinden

Am 20.04.2027 habe ich die Pilotgruppe eingebunden. Die drei neuen PCs `pc041`, `pc042` und `nb043` habe ich in opsi angelegt. Sie werden komplett neu installiert, zuletzt für die Messung am 22.04.2027. Auf den fünf genutzten PCs bleibt Windows so, wie es ist. Dort kommt nur der opsi-Agent dazu.

Den Agenten kann man vom Server aus auf viele PCs verteilen oder an jedem PC einzeln installieren [14]. Für die Verteilung vom Server aus müssen die Freigaben `c$` und `admin$` offen sein und die Firewall muss die Fernwartung erlauben. Für fünf PCs wollte ich die Firewall nicht lockern. Ich habe den Agenten deshalb nach 16:00 Uhr an jedem PC einzeln installiert. Die fünf Beschäftigten wussten seit dem 16.04.2027 per E-Mail Bescheid.

Wann etwas installiert wird, hängt vom Agenten ab. Er fragt den Server beim Start des PCs, ob es etwas zu tun gibt, und zwar bevor sich jemand anmelden kann [15]. Während der Arbeit passiert also nichts. Startet jemand seinen PC aber mittags neu, würde die Installation genau dann laufen. Deshalb haben wir eine Regel festgelegt: Neue Versionen werden erst nach 16:00 Uhr bereitgestellt und an eingeschalteten PCs direkt danach ausgelöst. Ist ein PC dann schon aus, wird am nächsten Morgen vor der Anmeldung installiert. Die Person muss in diesem Fall ein paar Minuten warten. Ganz ohne Wartezeit geht es also nicht. Die IT-Leiterin hat dem am 20.04.2027 zugestimmt, weil niemand mitten in der Arbeit unterbrochen wird.

# 6 Test und Qualitätssicherung

## 6.1 Testkonzept

Getestet habe ich am 22.04.2027 die neun Testfälle aus Tabelle 12. Geplant waren dafür 3 Stunden. Die Zeitmessung (T2) hat 98 Minuten gebraucht, die Kontrolle der Programme auf den 8 PCs (T3 und T4) etwa 40 Minuten und die übrigen Tests zusammen etwa 35 Minuten. Das ging nur, weil die Installationen allein laufen und ich in der Wartezeit an anderen PCs testen konnte. Das erwartete Ergebnis stand schon vorher fest. Die meisten Tests prüfen, ob etwas funktioniert. T6 prüft das Gegenteil, also ob ein Zugriff abgelehnt wird.

Für T4 habe ich mich nicht auf die Übersicht verlassen. Ich habe an jedem der 8 PCs selbst nachgesehen, welche Versionen installiert sind, und das mit opsi verglichen. Nur so merkt man, ob die Übersicht stimmt. Die Soll-Liste steht in Anlage A4, das ausführliche Testprotokoll in Anlage A3. Die Ausgaben zu den Tests T1, T4 und T7 zeigt Anlage A7.

## 6.2 Testergebnisse

Das wichtigste Ziel war weniger Handarbeit. Tabelle 14 zeigt die Messung an den drei neuen PCs. Gezählt habe ich wie in Kapitel 3.1 nur die Zeit, in der ich am PC gebunden war.

Tabelle 14: Gemessene Arbeitszeit mit opsi (T2)

| Schritt | pc041 (min) | pc042 (min) | nb043 (min) |
|---|---|---|---|
| PC anschließen und in opsi anlegen | 8 | 8 | 10 |
| Secure Boot ausschalten, Netzwerkstart | 4 | 4 | 6 |
| Ergebnis kontrollieren | 5 | 4 | 5 |
| Secure Boot einschalten, BitLocker starten | 4 | 4 | 5 |
| Checkliste und Übergabe | 10 | 9 | 12 |
| **Summe** | **31** | **29** | **38** |

Der Durchschnitt ist 98 ÷ 3 = 32,7 Minuten, vorher waren es 180 Minuten. Das Ziel von höchstens 45 Minuten ist bei allen drei PCs erreicht. Das Notebook hat am längsten gebraucht, weil das Menü für Secure Boot dort anders aufgebaut ist. Mit nur drei PCs und zwei Modellen ist der Durchschnitt aber nur ein Anhaltspunkt.

Tabelle 15: Testergebnisse

| Test | Ergebnis am 22.04.2027 | Status | Nachtest am 23.04.2027 |
|---|---|---|---|
| T1 | 3 von 3 PCs installiert und in der Domäne | bestanden | – |
| T2 | 31, 29 und 38 min | bestanden | – |
| T3 | fünf Programme auf 8 von 8 PCs, alle starten | bestanden | – |
| T4 | 7 von 8 PCs stimmen überein | nicht bestanden | 8 von 8, bestanden |
| T5 | 7-Zip 26.05 läuft statt 26.06 | bestanden | – |
| T6 | Anmeldung abgelehnt, HTTP nicht möglich | bestanden | – |
| T7 | Secure Boot auf 2 von 3 PCs „Ein“ | nicht bestanden | 3 von 3, bestanden |
| T8 | keine Installation bis zum nächsten Start | bestanden | – |
| T9 | Prozessor, RAM und Datenträger stimmen | bestanden | – |

Wie Tabelle 15 zeigt, waren sieben von neun Tests sofort erfolgreich. Zwei habe ich nach der Fehlerbehebung wiederholt.

## 6.3 Fehler und Behebung

Tabelle 16 zeigt die zwei Fehler aus den Tests. Beide habe ich am 23.04.2027 behoben. F1 betrifft ein Softwarepaket und hätte auch andere PCs treffen können. F2 ist ein vergessener Handgriff bei der Übergabe eines PCs und lag an mir.

Tabelle 16: Gefundene Fehler

| Fehler | Ursache | Behebung |
|---|---|---|
| F1 (T4): Auf `pc019` gab es zwei Versionen von 7-Zip | Eine alte 32-Bit-Version liegt in einem anderen Ordner. Das neue Paket hat sie nicht ersetzt. | Das Skript sucht jetzt die alte Version und entfernt sie zuerst. |
| F2 (T7): Auf `pc042` war Secure Boot noch aus | Ich habe das Einschalten vergessen. | Die Checkliste verlangt jetzt einen Befehl, der den Zustand anzeigt. BitLocker kommt erst danach. |

**F1** hätte ich in der Übersicht allein nicht bemerkt. Dort stand für `pc019` richtig 7-Zip 26.06, weil unser Paket installiert war. Die alte Version hat erst mein Vergleich am PC gezeigt. Sie wäre ein Sicherheitsrisiko geblieben. Nach der Änderung am Skript habe ich das Paket auf allen 8 PCs neu verteilt und noch einmal verglichen.

**F2** ist genau das Risiko, das ich in Kapitel 4.3 beschrieben habe. Auf der Checkliste stand der Punkt zwar, ich habe ihn aber abgehakt, ohne nachzusehen. Ein Haken allein reicht also nicht. Jetzt muss man in der PowerShell `Confirm-SecureBootUEFI` ausführen und das Ergebnis `True` eintragen. Die neue Checkliste ist Anlage A6.

# 7 Einführung und Übergabe

## 7.1 Abnahme

Am 27.04.2027 hat die IT-Leiterin das Projekt mit einem offenen Punkt abgenommen. Grundlage waren die vier messbaren Ziele aus dem Antrag. Tabelle 17 zeigt das Ergebnis, das Protokoll ist Anlage A5.

Tabelle 17: Ziele und Ergebnisse bei der Abnahme

| Ziel | vorher | Vorgabe | erreicht |
|---|---|---|---|
| Arbeitszeit je Installation | 180 min | höchstens 45 min | 29 bis 38 min |
| automatisch verteilte Programme | 0 | 5 | 5 |
| Pilot-PCs mit aktuellem Softwarestand | 2 von 8 | 8 von 8 | 8 von 8 |
| Softwarestand an einer Stelle sichtbar | nein | ja | ja |

Den Wert „vorher“ für die Pilot-PCs habe ich am 20.04.2027 aufgenommen, bevor ich etwas verändert habe. Nur zwei der fünf genutzten PCs waren auf dem neuesten Stand. Auf den drei neuen PCs war noch keines der fünf Programme installiert.

Im Antrag stehen außerdem drei Ziele ohne Zahl. Zwei davon sind erfüllt: Der Administrator kommt mit der Anleitung allein zurecht (Kapitel 7.2) und die Rückkehr zur vorherigen Version funktioniert (T5). Das dritte Ziel „alle PCs gleich eingerichtet“ ist nur zum Teil erfüllt. Bei den fünf Programmen sind alle 8 PCs gleich, das zeigt Anlage A4. Die fünf genutzten PCs haben aber ihr altes Windows behalten, damit niemand seine Einstellungen verliert. Ganz gleich sind sie erst nach einer Neuinstallation.

Die übrigen 40 PCs bindet der Administrator ein, das war von Anfang an so abgegrenzt. Offen ist dagegen ein echter Prüfpunkt: Der Administrator testet bis zum 31.05.2027, ob sich der Server aus der Datensicherung wiederherstellen lässt. Diesen Test habe ich in den 40 Stunden nicht geschafft. Dass die Sicherung jede Nacht eine Datei anlegt, habe ich geprüft. Bis zum Test bleibt ein Restrisiko: Klappt die Wiederherstellung nicht, müsste der Server neu aufgebaut werden. Die PCs laufen in dieser Zeit weiter.

## 7.2 Einweisung und Dokumentation

Bei der Einweisung am 27.04.2027 habe ich nicht vorgeführt, sondern zugesehen. Der Administrator hat mit der Administratordokumentation selbst `pc041` neu installiert und das Paket für 7-Zip neu gebaut und verteilt. Der PC war noch nicht ausgegeben, deshalb konnte dabei nichts verloren gehen. Eine Stelle war unklar: In der Anleitung fehlte der Befehl, der nach dem Kopieren die Dateirechte setzt. Den habe ich noch am selben Tag ergänzt.

Die Installation von `pc041` lief nebenbei, während wir das Paket gebaut und die Abnahme besprochen haben. Danach hat der Administrator allein weitergemacht, dafür war seine zweite Stunde geplant. Er hat `pc041` mit der Checkliste geprüft und dort auch das neu gebaute Paket kontrolliert. Die ausgefüllte Checkliste ist in Anlage A6.

Die fünf Beschäftigten der Pilotgruppe haben die Kundendokumentation am 26.04.2027 bekommen. Vier haben keinen Unterschied bemerkt. Eine Person hat gefragt, warum am Morgen ein Schloss auf dem Bildschirm war. Ihr PC war am Abend vorher schon aus, deshalb lief die Installation vor der Anmeldung (siehe Kapitel 5.5). Diese Frage steht jetzt mit Antwort in der Kundendokumentation.

# 8 Fazit

## 8.1 Soll-Ist-Vergleich

Alle vier messbaren Ziele aus dem Antrag sind erreicht (siehe Tabelle 17). Von den drei Zielen ohne Zahl ist eines nur zum Teil erfüllt (siehe Kapitel 7.1). Auch die acht Muss-Anforderungen und die Kann-Anforderung aus Tabelle 8 sind erfüllt, AF4 und AF7 aber erst nach einer Korrektur. Den Zeitrahmen von 40 Stunden habe ich eingehalten, wie Tabelle 18 zeigt.

Tabelle 18: Soll-Ist-Vergleich der Projektzeit

| Phase | geplant (h) | tatsächlich (h) | Differenz (h) | Begründung |
|---|---|---|---|---|
| Analyse | 4 | 4 | 0 | – |
| Konzept | 7 | 7 | 0 | – |
| Umsetzung | 13 | 14 | +1 | Treiber für das Notebook |
| Test und Qualitätssicherung | 4 | 4 | 0 | – |
| Übergabe | 4 | 4 | 0 | – |
| Projektdokumentation | 7 | 7 | 0 | – |
| Puffer | 1 | 0 | −1 | für die Umsetzung verbraucht |
| **Summe** | **40** | **40** | **0** | |

Die sechs Meilensteine habe ich an den geplanten Tagen erreicht. Der Fehler am Notebook lag zwischen M2 und M3 und ließ sich mit der Pufferstunde auffangen.

Bei den Kosten gab es keine Abweichung. Gekauft wurde nur die SSD für 240,00 €. Die 480,00 € für die übrigen 40 PCs sind weiter eine Schätzung, weil diese Arbeit noch vor uns liegt. Neu ist, dass ich für die Installation jetzt gemessene Zeiten habe. Damit habe ich die Wirtschaftlichkeit in Tabelle 19 noch einmal gerechnet.

Tabelle 19: Wirtschaftlichkeit vor und nach der Messung

| Wert | Planung | mit Messwert |
|---|---|---|
| Arbeitszeit je Installation | 45 min | 32,7 min |
| 14 Installationen im Jahr | 10,5 h | 7,6 h |
| Gesparte Zeit im Jahr | 79,5 h | 82,4 h |
| Einsparung im Monat | 318,00 € | 329,51 € |
| Amortisationsdauer | 5,93 Monate | 5,72 Monate |

Der Unterschied ist klein, weil der größere Teil der Einsparung von den Updates kommt. Dafür gibt es noch keinen Messwert. Ob wirklich nur 1 Stunde im Monat nötig ist, sieht man erst nach ein paar Monaten Betrieb.

Den Hinweis aus der Genehmigung, den Vergleich der Alternativen und die Entscheidung nachvollziehbar darzustellen, habe ich in den Kapiteln 4.1 bis 4.3 umgesetzt.

## 8.2 Reflexion

**Das lief gut:** Der Testplan war vor der Umsetzung fertig. Dadurch konnte ich die Erwartungen nicht nachträglich an die Ergebnisse anpassen. Den Fehler auf `pc019` hätte ich ohne die festgelegte Kontrolle am PC nicht gefunden. Gut war auch, dass der Administrator bei der Einweisung selbst gearbeitet hat. So ist der fehlende Befehl in der Anleitung sofort aufgefallen.

**Das würde ich anders machen:**

- **Treiber früher prüfen:** Ich hätte bei jedem PC-Modell vorher nachsehen sollen, ob Windows die Netzwerkkarte kennt. Das dauert wenige Minuten und hätte die Pufferstunde gespart.
- **Mehr als einen PC messen:** Die 180 Minuten vom Anfang stammen von nur einem PC. Mit zwei oder drei Messungen wäre der Vergleich genauer.
- **Wiederherstellung einplanen:** Der Test der Datensicherung stand weder in den Anforderungen noch im Zeitplan. Bei einem neuen Server gehört er dazu. Beim nächsten Projekt plane ich dafür mindestens 1 Stunde ein.

**Das habe ich gelernt:** Eine Meldung wie „erfolgreich“ oder ein Haken auf einer Liste ist noch kein Beweis. Beim Paketskript (Kapitel 5.4), bei der Übersicht und bei Secure Boot (Tabelle 16) war es immer dasselbe: Erst die Kontrolle am PC hat den tatsächlichen Zustand gezeigt. Das gilt auch für KI. Sie hat mir bei Kriterien, Testideen und Skript Zeit gespart, lag aber bei den Lizenzkosten falsch und hat im Skript eine wichtige Prüfung weggelassen.

## 8.3 Ausblick

Als Nächstes bindet der Administrator die übrigen 40 PCs ein. Ich habe vorgeschlagen, mit Gruppen von 10 PCs zu arbeiten. Dann betrifft ein fehlerhaftes Paket nicht gleich alle. Bis zum 31.05.2027 steht außerdem der Test der Wiederherstellung an.

Nach drei Monaten soll geprüft werden, wie viel Zeit die Updates wirklich kosten. Erst dann ist die Amortisation richtig belegt. Über die Lizenz für Secure Boot muss man neu nachdenken, wenn der Betrieb stark wächst. Rechnet man nur die Arbeitszeit, lohnt sie sich ab etwa 375 Installationen im Jahr (899,00 € ÷ 2,40 €). Davon sind wir mit 14 weit entfernt.

Später könnten auch die CAD-Software und die Windows-Updates über opsi verteilt werden. Beides braucht vorher einen eigenen Test, weil die Konstruktion ohne CAD nicht arbeiten kann.

# Quellenverzeichnis

Alle Internetquellen wurden am 22.12.2026 abgerufen. Das liegt vor dem erfundenen Projektzeitraum, weil der Testfall an diesem Tag geschrieben wurde. Auch die Programmversionen haben diesen Stand.

1. uib GmbH: Willkommen bei opsi!, opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-de/4.3/
2. uib GmbH: OPSI-Erweiterungen, opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-de/4.3/opsi-modules/modules.html
3. Microsoft: Übersicht über Windows Autopilot, https://learn.microsoft.com/de-de/autopilot/overview
4. uib GmbH: Leistungsbeschreibung, gültig ab Dezember 2026, Abschnitt 3.4, https://uib.de/files/docs/opsi-Leistungsbeschreibung.pdf
5. Microsoft: Microsoft Intune – Preise, https://www.microsoft.com/de-de/security/microsoft-intune-pricing
6. uib GmbH: OPSI mit Secure Boot, opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-de/4.3/opsi-modules/secureboot.html
7. uib GmbH: Installation and Setup, opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-en/4.3/server/installation/installation.html
8. uib GmbH: DHCP-Server/PXE-Boot, opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-de/4.3/server/components/dhcp-server.html
9. uib GmbH: Installation on Debian/Ubuntu, opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-en/4.3/server/installation/deb.html
10. uib GmbH: Users and Groups, opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-en/4.3/server/components/authorization.html
11. uib GmbH: Windows Installation, opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-en/4.3/clients/windows-client/os-installation.html
12. uib GmbH: Localboot Products, opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-en/4.3/opsi-products/localboot-products.html
13. uib GmbH: Software Integration (Windows), opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-en/4.3/clients/windows-client/softwareintegration.html
14. uib GmbH: Adding Clients (Windows), opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-en/4.3/clients/windows-client/adding-clients.html
15. uib GmbH: Client Agent (Windows), opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-en/4.3/clients/windows-client/windows-client-agent.html
16. uib GmbH: Security, opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-en/4.3/security/security.html
17. uib GmbH: Backup of the OPSI server, opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-en/4.3/server/components/backup.html
18. uib GmbH: Netboot Products, opsi-Dokumentation 4.3, https://docs.opsi.org/opsi-docs-en/4.3/opsi-products/netboot-products.html

## Hilfsmittel

Tabelle 20 zeigt, wo ich KI benutzt habe. Werkzeug war Claude (Anthropic, https://claude.ai, Modell Claude Sonnet 5.5). Die Abbildungen 2 bis 5 hat Nano Banana (Google Gemini, https://gemini.google.com) erzeugt. Die Angaben gehören zur erfundenen Geschichte.

Tabelle 20: Einsatz von KI

| Datum und Stelle | Eingabe | Ergebnis | Was ich geändert habe | Wie ich geprüft habe |
|----------------|------------------------------|--------------------|------------------|------------------|
| 08.02.2027, Antrag, Alternativen | „Welche Lösungen gibt es, um Windows 11 über das Netzwerk zu installieren und Programme auf 48 PCs zu verteilen? Nenne Vor- und Nachteile und die Lizenzkosten.“ | opsi und Intune; falsche Aussage, bei opsi sei alles kostenlos | Aussage zu den Kosten gestrichen | Dokumentation von opsi gelesen [2] |
| 11.02.2027, Antrag | „Prüfe nur Rechtschreibung und Grammatik, ändere den Inhalt nicht.“ | kleine Korrekturen | übernommen | Zahlen mit der alten Fassung verglichen |
| 11.02.2027, Antrag | Prüfung mit FISI-GUI, „IHK-Vorgaben prüfen“ | 1 Hinweis, 8 Empfehlungen | Titel, Stunden und Kosten angepasst | jeden Punkt im Antrag nachgelesen |
| 08.04.2027, Kapitel 4.2 | „Nenne mir zehn Kriterien, mit denen man Lösungen zur Softwareverteilung in einem Betrieb mit 48 PCs vergleichen kann.“ | zehn Kriterien | sechs ausgewählt, Gewichte und Punkte selbst festgelegt | mit den Anforderungen in Tabelle 8 verglichen |
| 12.04.2027, Kapitel 4.5 | „Das sind meine Anforderungen und Testfälle. Welche wichtigen Testfälle fehlen?“ | vier Vorschläge, darunter ein Zugriff ohne Berechtigung | einen übernommen (T6), drei weggelassen, weil sie nicht zum Projekt gehören | mit den Anforderungen in Tabelle 8 verglichen |
| 19.04.2027, Kapitel 5.4 | „Schreibe ein opsi-Skript, das 7-Zip aus einer MSI-Datei ohne Rückfragen installiert.“ | lauffähiger Entwurf, aber ohne Prüfung des Rückgabewerts | Prüfung und Entfernen der alten Version ergänzt | absichtlich falsche Datei angegeben, Vorlage des Herstellers gelesen [13] |
| 26.04.2027, Kundendokumentation | „Markiere Wörter, die jemand ohne IT-Kenntnisse nicht versteht. Schreibe den Text nicht um.“ | drei Wörter: Client, Reboot, Deployment | selbst ersetzt | Text noch einmal gelesen, Rückfragen der Pilotgruppe ausgewertet |
| 28.04.2027, Abb. 2 bis 5 | Beschreibung von Inhalt, Beschriftung und Farben, zum Beispiel „Erstelle einen flachen, sachlichen Netzplan …“ | fünf Bilder | vier zugeschnitten, der Zeitplan ist verworfen, weil Balken an falschen Tagen begannen | jede Beschriftung und Zahl mit dem Text verglichen, Balken nachgemessen |
| 29.04.2027, ganzer Textteil | „Prüfe nur Rechtschreibung und Grammatik, ändere den Inhalt nicht.“ | Tippfehler und Kommas | übernommen | Zahlen danach mit den Rechnungen verglichen |

Drei Ergebnisse der KI waren falsch oder unvollständig: die Aussage zu den Lizenzkosten (Kapitel 4.3), das Paketskript (Kapitel 5.4) und ein Zeitplan mit falschen Tagen, der nicht verwendet ist. Alle Fehler habe ich vor der Verwendung gefunden. Entscheidungen, Messungen und Tests stammen von mir.

# Glossar und Abkürzungsverzeichnis

Tabelle 21: Begriffe und Abkürzungen

| Begriff | Erklärung |
|---|---|
| BitLocker | Verschlüsselung der Festplatte in Windows |
| Client | PC, der von opsi verwaltet wird |
| DHCP | Dynamic Host Configuration Protocol, verteilt IP-Adressen und Startangaben an die PCs |
| INF-Datei | Beschreibung eines Treibers, die Windows zum Installieren braucht |
| MSI | Dateiformat für Installationen unter Windows |
| opsi-Agent | Programm auf dem PC, das Aufträge vom opsi-Server holt und ausführt |
| Secure Boot | Funktion im UEFI, die nur signierte Startsoftware zulässt |
| TCO | Total Cost of Ownership, Gesamtkosten über die Nutzungsdauer |
| TFTP | Trivial File Transfer Protocol, einfache Dateiübertragung beim Netzwerkstart |
| UEFI | Unified Extensible Firmware Interface, startet den PC vor dem Betriebssystem |
| Windows PE | kleines Windows, das nur das Setup startet |

# Anlagen

## Anlagenverzeichnis

Tabelle 22: Anlagenverzeichnis

| Nr | Anlage | Verweis im Textteil |
|---|---|---|
| A1 | Zeitplan mit Teilaufgaben | Kapitel 2.1 |
| A2 | Auszug aus dem Paketskript für 7-Zip | Kapitel 5.4 |
| A3 | Testprotokoll | Kapitel 6.1 |
| A4 | Soll-Liste der Pilotgruppe | Kapitel 6.1 |
| A5 | Abnahmeprotokoll | Kapitel 7.1 |
| A6 | Checkliste für die Übergabe eines PCs, leer und ausgefüllt | Kapitel 6.3 und 7.2 |
| A7 | Ausgaben zu den Tests | Kapitel 6.1 |

# Anlage A1: Zeitplan mit Teilaufgaben

Tabelle 23: Zeitplan mit Teilaufgaben

| Datum | Phase | Teilaufgabe | Stunden |
|---|---|---|---|
| 05.04.2027 | Analyse | Ist-Aufnahme mit Zeitmessung | 2 |
| 06.04.2027 | Analyse | Anforderungen und Abnahmekriterien | 2 |
| 08.04.2027 | Konzept | Produktvergleich und Nutzwertanalyse | 3 |
| 09.04.2027 | Konzept | Wirtschaftlichkeit | 1 |
| 09.04.2027 | Konzept | Soll-Konzept | 2 |
| 12.04.2027 | Konzept | Testplan | 1 |
| 13.04.2027 | Umsetzung | Verteilserver installieren | 3 |
| 14.04.2027 | Umsetzung | DHCP und Netzwerkstart einrichten | 1 |
| 14.04.2027 | Umsetzung | Windows-Installation mit Treibern, Teil 1 | 2 |
| 15.04.2027 | Umsetzung | Windows-Installation mit Treibern, Teil 2 | 2 |
| 19.04.2027 | Umsetzung | fünf Softwarepakete erstellen | 3 |
| 20.04.2027 | Umsetzung | Pilotgruppe einbinden | 2 |
| 22.04.2027 | Test | Testfälle mit Zeitmessung an 3 PCs | 3 |
| 23.04.2027 | Test | Fehler beheben | 1 |
| 26.04.2027 | Übergabe | Kunden- und Administratordokumentation | 3 |
| 27.04.2027 | Übergabe | Einweisung und Abnahme | 1 |
| 28.04.2027 | Dokumentation | Textteil | 4 |
| 29.04.2027 | Dokumentation | Textteil und Anlagen | 3 |
| 30.04.2027 | Puffer | Reserve | 1 |
| **Summe** | | | **40** |

# Anlage A2: Auszug aus dem Paketskript für 7-Zip

Der Auszug zeigt die Stellen, die ich nach dem Entwurf der KI und nach Fehler F1 geändert habe. Grundlage ist die Vorlage des Herstellers [13].

```
[Actions]
importlib "uib_exitcode.opsiscript"
DefVar $ExitCode$
DefVar $ErrorString$
DefVar $OldUninstaller$
Set $OldUninstaller$ = "%ProgramFiles32Dir%\7-Zip\Uninstall.exe"

; F1: remove an old 32-bit version first
if FileExists($OldUninstaller$)
    Winbatch_uninstall_old
    Set $ExitCode$ = getLastExitCode
    if "true" = isGenericExitcodeFatal($ExitCode$, "true", $ErrorString$)
        LogError $ErrorString$
        isFatalError $ErrorString$
    endif
endif

Winbatch_install
Set $ExitCode$ = getLastExitCode
; this check was missing in the AI draft
if "true" = isMsiExitcodeFatal($ExitCode$, "true", $ErrorString$)
    LogError $ErrorString$
    isFatalError $ErrorString$
else
    Comment $ErrorString$
endif

[Winbatch_uninstall_old]
"$OldUninstaller$" /S

[Winbatch_install]
msiexec /i "%ScriptPath%\7z2606-x64.msi" /qb-! ALLUSERS=1 REBOOT=ReallySuppress
```

# Anlage A3: Testprotokoll

Tester: Lukas Brenner. Testumgebung: `opsi01` mit opsi 4.3 auf Debian 13, 8 PCs mit Windows 11 Pro. Die erwarteten Ergebnisse stehen in Tabelle 12.

Tabelle 24: Testprotokoll

| Test | Vorgehen | Tatsächliches Ergebnis | Datum | Status |
|---|---|---|---|---|
| T1 | drei leere PCs in opsi anlegen, über das Netzwerk starten, warten, mit Domänenkonto anmelden | Anmeldung auf 3 von 3 PCs möglich | 22.04.2027 | bestanden |
| T2 | Arbeitszeit je Schritt mit der Stoppuhr messen | 31, 29 und 38 min | 22.04.2027 | bestanden |
| T3 | fünf Pakete für 8 PCs bereitstellen, danach jedes Programm öffnen | 40 von 40 Installationen erfolgreich | 22.04.2027 | bestanden |
| T4 | installierte Versionen an jedem PC ablesen und mit opsi vergleichen | `pc019`: zusätzlich alte 32-Bit-Version von 7-Zip | 22.04.2027 | nicht bestanden |
| T4 | Nachtest nach Änderung am Skript | 8 von 8 PCs stimmen überein | 23.04.2027 | bestanden |
| T5 | auf `pc041` 7-Zip 26.06 deinstallieren, Paket 26.05 auf dem Server installieren und verteilen, danach wieder 26.06 | 7-Zip zeigt 26.05, später wieder 26.06 | 22.04.2027 | bestanden |
| T6 | Anmeldung an der Verwaltungsoberfläche mit einem Testkonto ohne Gruppe | Zugriff abgelehnt | 22.04.2027 | bestanden |
| T6 | Aufruf mit `http://` statt `https://` auf Port 4447 | keine Verbindung zur Oberfläche | 22.04.2027 | bestanden |
| T7 | auf den drei neuen PCs `Confirm-SecureBootUEFI` ausführen | `pc042` zeigt `False` | 22.04.2027 | nicht bestanden |
| T7 | Nachtest nach dem Einschalten | 3 von 3 PCs zeigen `True` | 23.04.2027 | bestanden |
| T8 | um 10:15 Uhr ein Paket für `pc012` bereitstellen und bis 11:15 Uhr beobachten | keine Installation und kein Hinweis, Installation beim nächsten Start | 22.04.2027 | bestanden |
| T9 | Hardware von `pc041` in opsi mit dem Lieferschein vergleichen | Prozessor, RAM und Datenträger gleich | 22.04.2027 | bestanden |

Für T8 habe ich von der 16-Uhr-Regel abgesehen. Die IT-Leiterin und die betroffene Person waren einverstanden.

# Anlage A4: Soll-Liste der Pilotgruppe

Tabelle 25: Soll-Liste, Stand nach dem Nachtest am 23.04.2027

| PC | Art | Firefox ESR | 7-Zip | LibreOffice | PDF24 | DWG TrueView | Übersicht stimmt |
|---|---|---|---|---|---|---|---|
| Soll | | 153.9.0 | 26.06 | 26.8.4 | 11.36.1 | 2027 | |
| `pc041` | neu | ja | ja | ja | ja | ja | ja |
| `pc042` | neu | ja | ja | ja | ja | ja | ja |
| `nb043` | neu | ja | ja | ja | ja | ja | ja |
| `pc007` | genutzt | ja | ja | ja | ja | ja | ja |
| `pc012` | genutzt | ja | ja | ja | ja | ja | ja |
| `pc019` | genutzt | ja | ja | ja | ja | ja | ja |
| `pc023` | genutzt | ja | ja | ja | ja | ja | ja |
| `pc031` | genutzt | ja | ja | ja | ja | ja | ja |

„ja“ heißt: Die Version auf dem PC ist gleich dem Soll in der ersten Zeile.

# Anlage A5: Abnahmeprotokoll

> **Testfall – frei erfunden.** Personen und Unterschriften gibt es nicht.

Projekt: Einführung einer automatisierten Windows-Installation und Softwareverteilung mit einer Pilotgruppe bei der Elsterwerk Metallbau GmbH. Datum der Abnahme: 27.04.2027.

Tabelle 26: Abnahmeprotokoll

| Nr | Prüfpunkt | Nachweis | Ergebnis |
|---|---|---|---|
| 1 | Windows-Installation mit höchstens 45 min Arbeitszeit an 3 PCs | Tabelle 14 | erfüllt |
| 2 | fünf Programme werden automatisch verteilt | T3, Anlage A3 | erfüllt |
| 3 | 8 von 8 Pilot-PCs sind aktuell | Anlage A4 | erfüllt |
| 4 | Softwarestand ist zentral sichtbar | bei der Abnahme gezeigt | erfüllt |
| 5 | Rückkehr zur vorherigen Version | T5, Anlage A3 | erfüllt |
| 6 | Secure Boot auf den neuen PCs eingeschaltet | T7, Nachtest | erfüllt |
| 7 | Zugriff nur für die IT-Abteilung und nur über HTTPS | T6, Anlage A3 | erfüllt |
| 8 | keine Installation, solange jemand angemeldet ist | T8, Anlage A3 | erfüllt |
| 9 | Administrator eingewiesen, Dokumentationen übergeben | Kapitel 7.2 | erfüllt |
| 10 | Wiederherstellung des Servers aus der Sicherung | nicht getestet | offen bis 31.05.2027 |

Verantwortlich für Nr. 10: Timo Berger. Die übrigen 40 PCs gehören nicht zum Projekt.

Ergebnis: **abgenommen mit einem offenen Punkt (Nr. 10).**

Auftraggeberin: gez. Vogt (erfunden). Auszubildender: gez. Brenner (erfunden).

# Anlage A6: Checkliste für die Übergabe eines PCs

Tabelle 27: Checkliste, Fassung vom 23.04.2027

| Nr | Prüfung | Woran erkenne ich es? | eintragen |
|---|---|---|---|
| 1 | Windows ist installiert | Anmeldung mit Domänenkonto klappt | ja / nein |
| 2 | fünf Programme sind da | opsi zeigt fünfmal `installed` und keinen Fehler | Anzahl |
| 3 | alle Treiber sind da | Geräte-Manager ohne gelbes Zeichen | ja / nein |
| 4 | Secure Boot ist im UEFI eingeschaltet | `Confirm-SecureBootUEFI` zeigt `True` | angezeigter Wert |
| 5 | BitLocker ist an, erst nach Nr. 4 | `manage-bde -status` zeigt „Schutz aktiviert“ | angezeigter Wert |
| 6 | Wiederherstellungsschlüssel ist gespeichert | Eintrag beim Computer im Active Directory | ja / nein |
| 7 | PC ist beschriftet | Name auf dem Aufkleber und in Windows gleich | ja / nein |

Tabelle 28: Ausgefüllte Checkliste für `pc041`, 27.04.2027, geprüft von Timo Berger (erfunden)

| Nr | Eintrag |
|---|---|
| 1 | ja |
| 2 | 5, kein Fehler, 7-Zip 26.06 |
| 3 | ja |
| 4 | `True` |
| 5 | Schutz aktiviert |
| 6 | ja |
| 7 | ja |

# Anlage A7: Ausgaben zu den Tests

> **Testfall – nachgestellt.** Die Befehle sind echt, die Werte sind erfunden. In einer echten Arbeit stehen hier eigene Bildschirmfotos.

T1, `pc041` ist in der Domäne (22.04.2027):

```
PS> Get-CimInstance Win32_ComputerSystem | Select-Object Name, Domain, PartOfDomain

Name  Domain            PartOfDomain
----  ------            ------------
PC041 elsterwerk.example         True
```

T4, `pc019` hat 7-Zip doppelt (22.04.2027, vor der Behebung):

```
PS> Get-ChildItem "C:\Program Files\7-Zip\7z.exe", "C:\Program Files (x86)\7-Zip\7z.exe" |
      Select-Object FullName

FullName
--------
C:\Program Files\7-Zip\7z.exe
C:\Program Files (x86)\7-Zip\7z.exe
```

T7, `pc042` vor und nach der Behebung (22. und 23.04.2027):

```
PS> Confirm-SecureBootUEFI
False

PS> Confirm-SecureBootUEFI
True
```

# Kundendokumentation

**Neue Softwareverteilung: Was ändert sich an meinem PC?**

Kapitel 1 bis 6 sind für alle Beschäftigten, deren PC zur Pilotgruppe gehört. Kapitel 7 ist für die IT-Abteilung und zeigt, wie man den Softwarestand abliest. Version 1.1 vom 27.04.2027, Lukas Brenner, IT-Abteilung. Neu in Version 1.1: die Frage zum Schloss auf dem Bildschirm. Schwer verständliche Wörter habe ich mit einer KI gesucht (Claude, 26.04.2027, siehe Hilfsmittel). Das Bild kam am 28.04.2027 dazu.

## 1 Wozu ist das gut?

Bisher ist jemand von der IT an Ihren PC gekommen, wenn ein Programm erneuert werden musste. Das passiert jetzt automatisch. Ihre Programme bleiben aktuell und Sicherheitslücken werden schneller geschlossen.

Es geht um fünf Programme: Firefox, 7-Zip, LibreOffice, PDF24 und DWG TrueView. An allen anderen Programmen und an Ihren Dateien ändert sich nichts.

## 2 Was muss ich tun?

Fast nichts. Bitte achten Sie nur auf zwei Dinge:

1. **Speichern Sie vor Feierabend Ihre Arbeit** und schließen Sie alle Programme. Neue Versionen kommen nach 16:00 Uhr. Ist Ihr PC dann schon aus, kommen sie am nächsten Morgen beim Einschalten.
2. **Schalten Sie den PC nicht aus, solange eine Installation läuft.**

Arbeiten Sie einmal länger als 16:00 Uhr? Sagen Sie der IT-Abteilung kurz Bescheid, dann warten wir mit Ihrem PC.

## 3 So läuft ein Start mit neuen Programmen ab

Das passiert nur, wenn Ihr PC am Abend vorher schon aus war.

1. Sie schalten den PC ein.
2. Auf dem Bildschirm erscheint ein Schloss. Der PC installiert jetzt die neuen Versionen. Das dauert meistens ein paar Minuten. Sie können in dieser Zeit etwas anderes tun.
3. Das Schloss verschwindet und Sie sehen die normale Anmeldung.
4. Sie melden sich an wie immer.

Geklappt hat es, wenn Sie sich anmelden können und Ihre Programme sich öffnen lassen. Abb. 5 zeigt den Ablauf.

![Abb. 5: Start des PCs mit neuen Programmen, vereinfacht dargestellt (mit KI erzeugt, Nano Banana, 28.04.2027)](anlagen/abb5-start-pc-ki.jpg)

## 4 Was wird über meinen PC gespeichert?

Die IT-Abteilung sieht den Namen des PCs, die eingebaute Technik und welche Programme in welcher Version installiert sind. Sie sieht damit **nicht**, welche Programme Sie benutzen, wie lange Sie arbeiten oder was in Ihren Dateien steht.

## 5 Fragen und Probleme

Tabelle 29: Häufige Fragen

| Frage oder Problem | Antwort |
|---|---|
| Warum ist beim Start ein Schloss auf dem Bildschirm? | Es werden gerade Programme erneuert. Bitte warten Sie, bis die Anmeldung erscheint. |
| Das Schloss ist nach 30 Minuten noch da. | Lassen Sie den PC an und rufen Sie die IT-Abteilung an. |
| Ein Programm startet nach der Erneuerung nicht. | Starten Sie den PC einmal neu. Hilft das nicht, melden Sie sich. Wir können die alte Version zurückholen. |
| Ein Programm sieht anders aus als gestern. | Das kann bei einer neuen Version vorkommen. Ihre Dateien sind noch da. |
| Der PC fragt nach einem langen „Wiederherstellungsschlüssel“. | Geben Sie nichts ein und rufen Sie die IT-Abteilung an. |
| Kann ich selbst ein Programm installieren? | Nein. Sagen Sie uns, was Sie brauchen. |

## 6 Hilfe

IT-Abteilung, Telefon intern 100 (erfunden), montags bis freitags von 07:00 bis 16:00 Uhr. Bitte nennen Sie den Namen Ihres PCs. Er steht auf dem Aufkleber am Gehäuse.

## 7 Für die IT-Abteilung: Softwarestand ansehen

1. Das Programm opsi-configed öffnen und mit dem persönlichen Konto anmelden.
2. Links die Gruppe `Pilot` auswählen. Rechts erscheinen die 8 PCs.
3. Einen PC anklicken und den Reiter „Localboot-Produkte“ öffnen. Neben jedem Programm stehen Status und Version.
4. Den Reiter „Hardware-Information“ öffnen, wenn Prozessor, RAM oder Datenträger gefragt sind.

Tabelle 30: Bedeutung des Status

| Anzeige | Bedeutung | Was ist zu tun? |
|---|---|---|
| `installed`, Version wie auf dem Server | Programm ist aktuell | nichts |
| `installed`, ältere Version | Update steht noch aus | bis zum nächsten Start warten |
| `failed` | Installation ist fehlgeschlagen | Administratordokumentation, Kapitel „Fehlersuche“ |

Die Übersicht zeigt nur Programme, die opsi installiert hat. Von Hand installierte Programme sieht man im Reiter mit der Software-Inventarisierung.

# Administratordokumentation

**opsi-Server `opsi01`: Betrieb, Installation und Pakete**

Für die IT-Abteilung. Version 1.1 vom 27.04.2027, Lukas Brenner. Neu in Version 1.1: Befehl für die Dateirechte nach dem Kopieren. Hier stehen keine Passwörter, nur der Name des Eintrags im Passwortmanager.

## 1 Übersicht

Tabelle 31: Beteiligte Systeme

| System | Adresse | Software | Aufgabe |
|---|---|---|---|
| `opsi01` | 192.168.10.20 | opsi 4.3 auf Debian 13 | Windows-Installation, Softwareverteilung |
| `dc01` | 192.168.10.10 | Windows Server 2022 | Active Directory, DNS, DHCP |
| Hyper-V-Host | vorhanden | Windows Server 2022 | führt `opsi01` auf der neuen SSD aus |
| Pilotgruppe | per DHCP | Windows 11 Pro, opsi-Agent | 8 PCs |

Der Netzplan ist Abb. 3 der Projektdokumentation.

## 2 Zugänge

Tabelle 32: Zugänge

| Zugang | Weg | Wer | Eintrag im Passwortmanager |
|---|---|---|---|
| Verwaltung | opsi-configed, Server `https://opsi01:4447` | Gruppe `opsiadmin` | „opsi01, persönliches Konto“ |
| Server | SSH mit Schlüssel, nur aus dem internen Netz | IT-Abteilung | „opsi01, SSH“ |
| Dateien | Freigabe `\\opsi01\opsi_depot_rw` | Gruppe `opsifileadmins` | „opsi01, persönliches Konto“ |
| Domänenbeitritt | Paket `windomain` | eigenes Dienstkonto | „opsi, Domänenbeitritt“ |

Neues Konto anlegen (Name anpassen):

```bash
sudo useradd -m -s /bin/bash vorname
sudo passwd vorname
sudo smbpasswd -a vorname
sudo usermod -aG opsiadmin,opsifileadmins vorname
id vorname
```

Der letzte Befehl muss beide Gruppen zeigen. Verlässt jemand die IT-Abteilung, wird das Konto am selben Tag gesperrt.

## 3 Wichtige Einstellungen

Tabelle 33: Abweichungen vom Standard

| Einstellung | Ort | Wert | Grund |
|---|---|---|---|
| Boot-Server | DHCP auf `dc01`, Option 66 | `192.168.10.20` | Netzwerkstart |
| Startdatei | DHCP auf `dc01`, Option 67 | `opsi/loader/opsi-netboot.x64.efi` | Start mit UEFI |
| DHCP von opsi | `opsi01` | nicht benutzt | nur ein DHCP-Server im Netz |
| Schreibrechte von `pcpatch` | `/etc/samba/smb.conf` | `read list = pcpatch` | Die PCs müssen Pakete nur lesen [16] |

So wird der Netzwerkstart wieder abgeschaltet (PowerShell auf `dc01`):

```powershell
Remove-DhcpServerv4OptionValue -ScopeId 192.168.10.0 -OptionId 66,67
```

## 4 Einen PC installieren

**Achtung:** Dabei wird die Festplatte gelöscht. Vorher prüfen, ob auf dem PC noch Dateien liegen, die jemand braucht.

1. In opsi-configed „Client“ → „Neuen OPSI-Client erstellen“ wählen. Name und MAC-Adresse eintragen.
2. Den neuen PC auswählen. Im Reiter „Netboot-Produkte“ `win11-x64` auf `setup` stellen.
3. Im Reiter „Localboot-Produkte“ `windomain` und die fünf Pakete mit `ew-` auf `setup` stellen. Speichern.
4. Am PC das UEFI öffnen und Secure Boot ausschalten.
5. Im Startmenü des PCs den Netzwerkstart (UEFI, IPv4) wählen. Ab hier läuft alles allein.
6. Wenn die Anmeldung erscheint, in opsi-configed prüfen: Alle Pakete stehen auf `installed`, keines auf `failed`.
7. Secure Boot wieder einschalten und die Checkliste aus Anlage A6 der Projektdokumentation ausfüllen. BitLocker erst danach einschalten.

## 5 Einen genutzten PC einbinden

1. Die Person informieren und einen Termin nach 16:00 Uhr vereinbaren.
2. Am PC `https://opsi01:4447/public/opsi-client-agent/` öffnen und `opsi-client-agent-installer.exe` laden.
3. Das Programm starten. Als Client-ID den vollen Namen des PCs und als Server `https://opsi01:4447` eintragen, dann mit dem eigenen opsi-Konto anmelden.
4. In opsi-configed die fünf Pakete auf `setup` stellen, speichern und „Client“ → „opsiclientd-Event auslösen“ → `on_demand` wählen.
5. Am PC unter „Installierte Apps“ prüfen, ob es ein Programm doppelt gibt (siehe Fehler F1 in Kapitel 6.3 der Projektdokumentation).

## 6 Ein Paket aktualisieren

1. Die neue Installationsdatei nur von der Seite des Herstellers laden und die Signatur prüfen.
2. Datei nach `/var/lib/opsi/workbench/ew-7zip/CLIENT_DATA/` kopieren und den Dateinamen in `setup.opsiscript` ändern.
3. In der Datei `OPSI/control.toml` die Version erhöhen.
4. Rechte setzen, Paket bauen und installieren:

```bash
opsi-set-rights /var/lib/opsi/workbench/ew-7zip
cd /var/lib/opsi/workbench/ew-7zip
opsi-makepackage
opsi-package-manager -i ew-7zip_26.06-1.opsi
```

5. Das Paket zuerst nur auf dem Test-PC auf `setup` stellen. Programm öffnen und Version ablesen.
6. Einen Arbeitstag warten. Dann nach 16:00 Uhr alle anderen PCs auf `setup` stellen.

Die alte Paketdatei nicht löschen. Sie wird für die Rückkehr gebraucht.

## 7 Zur vorherigen Version zurückkehren

1. Das Paket auf den betroffenen PCs auf `uninstall` stellen und `on_demand` auslösen.
2. Auf dem Server die alte Paketdatei installieren, zum Beispiel `opsi-package-manager -i ew-7zip_26.05-1.opsi`.
3. Das Paket auf `setup` stellen, `on_demand` auslösen und die Version am PC ablesen.

Auf dem Server ist von jedem Paket immer nur eine Version aktiv. Bis der Fehler geklärt ist, bekommen also auch neue PCs die alte Version.

## 8 Einen Treiber ergänzen

Nötig, wenn ein PC nach der Installation in opsi nicht erreichbar ist oder im Geräte-Manager ein gelbes Zeichen steht.

1. Treiber beim Hersteller laden und entpacken. Im Ordner muss eine INF-Datei liegen.
2. Ordner nach `/var/lib/opsi/depot/win11-x64/drivers/drivers/additional/` kopieren, zum Beispiel als `notebook-b`.
3. Rechte setzen: `opsi-set-rights /var/lib/opsi/depot/win11-x64/drivers`
4. In opsi-configed beim PC unter `win11-x64` die Eigenschaft `additional_drivers` auf `notebook-b` setzen.
5. Den PC neu installieren.

## 9 Wartung

Tabelle 34: Regelmäßige Aufgaben

| Aufgabe | Wie oft | Vorgehen |
|---|---|---|
| neue Versionen der fünf Programme prüfen | wöchentlich, Firefox auch bei Sicherheitsmeldungen | Seiten der Hersteller, dann „Ein Paket aktualisieren“ |
| PCs mit Status `failed` suchen | wöchentlich | opsi-configed, Protokoll des PCs lesen |
| Debian und opsi aktualisieren | monatlich | vorher Prüfpunkt in Hyper-V anlegen, `sudo apt update && sudo apt upgrade`, danach Selbsttest, Prüfpunkt löschen |
| Selbsttest | monatlich | `opsiconfd health-check` |
| Sicherungsdatei prüfen | wöchentlich | Datum und Größe von `/var/backups/opsi-backup.msgpack.lz4` |
| Wiederherstellung testen | jährlich, zum ersten Mal bis 31.05.2027 | siehe „Sicherung und Wiederherstellung“ |

## 10 Sicherung und Wiederherstellung

- **Einstellungen und Datenbank:** Jede Nacht um 22:00 Uhr läuft auf `opsi01` der folgende Befehl [17].

```bash
opsiconfd backup --quiet --overwrite /var/backups/opsi-backup.msgpack.lz4
```

- **Ganzer Server:** Danach sichert die vorhandene Datensicherung die virtuelle Maschine. Darin sind auch die Pakete, Treiber und Windows-Dateien unter `/var/lib/opsi/depot` enthalten. Die Sicherungsdatei allein enthält sie nicht.

So wird wiederhergestellt:

1. Virtuelle Maschine aus der Datensicherung zurückholen und starten.
2. Nur wenn die Datenbank beschädigt ist: `opsiconfd restore /var/backups/opsi-backup.msgpack.lz4`
3. `opsiconfd health-check` ausführen.
4. Einen Test-PC neu starten und prüfen, ob er sich in opsi meldet.

**Noch nicht getestet:** Die Wiederherstellung wurde im Projekt nicht ausprobiert. Der erste Test ist bis zum 31.05.2027 eingeplant.

Fällt `opsi01` aus, können alle normal weiterarbeiten. Es gibt nur keine neuen Installationen und Updates.

## 11 Fehlersuche

Tabelle 35: Häufige Fehler

| Fehler | Mögliche Ursache | Prüfen und beheben |
|---|---|---|
| PC startet nicht über das Netzwerk | Secure Boot ist an | im UEFI ausschalten |
| PC startet nicht über das Netzwerk | DHCP-Optionen fehlen | auf `dc01` die Optionen 66 und 67 prüfen |
| Windows ist da, aber keine Programme | Treiber für die Netzwerkkarte fehlt | Geräte-Manager, dann „Einen Treiber ergänzen“ |
| Paket steht auf `failed` | falscher Dateiname oder Fehler im Installationsprogramm | Protokoll des PCs in opsi-configed lesen |
| Programm ist doppelt installiert | alte Version aus einer Installation von Hand | alte Version entfernen, Skript wie in Anlage A2 ergänzen |
| Oberfläche ist nicht erreichbar | Dienst läuft nicht | `systemctl status opsiconfd`, Protokolle in `/var/log/opsi/opsiconfd` |
| Windows fragt nach dem BitLocker-Schlüssel | Secure Boot wurde nach BitLocker geändert | Schlüssel im Active Directory nachsehen |
