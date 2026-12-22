---
title: "Einführung einer zentralen Überwachung der Server- und Netzwerkinfrastruktur bei der Mühlgrund Verpackungen GmbH"
subtitle: "Dokumentation zur betrieblichen Projektarbeit – Fachinformatiker/-in Systemintegration"
author: "Reuter, Jonas (fiktiv)"
pruefnummer: "0000-TEST (fiktiv)"
beruf: "Fachinformatiker/-in Systemintegration"
ausbildungsbetrieb: "Mühlgrund Verpackungen GmbH (fiktiv)"
projektzeitraum: "05.04.2027 bis 07.05.2027 (fiktiv)"
date: "14.05.2027 (fiktiv)"
fusstext: "Testfall – fiktives Projekt, nicht zur Einreichung"
lang: de-DE
---

> **Testfall – frei erfundenes Projekt, wird nicht eingereicht.** Betrieb, Personen, Mengen, Preise, Termine und Messwerte sind ausgedacht.

[[OFFEN: Projektantrag und Genehmigungsstatus der IHK einfügen – gibt es im Testfall nicht]]

[[OFFEN: Nachweisblatt mit bestätigtem Zeitnachweis einfügen]]

# 1 Einleitung

## 1.1 Projektumfeld

Die Mühlgrund Verpackungen GmbH stellt Kartonverpackungen her und beschäftigt 85 Personen an einem Standort im Raum Leipzig. 52 davon arbeiten an einem PC-Arbeitsplatz, die anderen in Produktion und Lager. Gearbeitet wird in zwei Schichten von 6:00 bis 22:00 Uhr.

Die IT-Abteilung besteht aus dem IT-Leiter, einer Administratorin und mir als Auszubildendem im dritten Jahr. Wir betreuen die Server, das Netzwerk und die Arbeitsplätze. Die Server laufen als virtuelle Maschinen auf zwei Hyper-V-Hosts. Das wichtigste Programm ist das ERP-System, weil darüber Aufträge, Lagerbestand und Lieferscheine laufen.

## 1.2 Projektziel

Ziel des Projekts war es, eine zentrale Überwachung für alle 29 Server und Netzwerkgeräte einzuführen. Ausfälle sollen der IT-Abteilung nach höchstens 5 Minuten gemeldet werden. Die Meldung kommt per E-Mail und bei kritischen Systemen zusätzlich per SMS. Außerdem soll das System warnen, bevor eine Festplatte voll ist.

## 1.3 Projektbegründung

Im November 2026 ist die Datenplatte des ERP-Servers vollgelaufen. Der Versand konnte deshalb 3,5 Stunden lang keine Lieferscheine drucken und zwei LKW mussten warten. Gemerkt haben wir das erst, als die Versandleitung angerufen hat. Die Platte war über mehrere Wochen langsam voller geworden, es hat nur niemand gesehen.

Dazu kommt der tägliche Aufwand. Die Administratorin und ich kontrollieren Plattenplatz und Datensicherung von Hand. Zusammen mit der Störungssuche sind das ungefähr 7 Stunden im Monat. (Textvorschlag für diesen Abschnitt mit Claude erstellt am 28.04.2027 und danach von mir gekürzt, siehe Hilfsmittel.)

## 1.4 Projektschnittstellen

**Personell:** Auftraggeber ist der IT-Leiter, er hat auch die Abnahme gemacht. Die Administratorin arbeitet später mit dem System und wurde eingewiesen. Die Versandleitung wurde am Anfang befragt, welche Ausfälle für sie am schlimmsten sind.

**Technisch:** Die Überwachung greift auf die Hyper-V-Hosts, die virtuellen Server, die Firewall, die Switches, die Access Points, das NAS und die USV-Anlagen zu. Für die E-Mails wird der interne Mailserver-Zugang benutzt. Die SMS gehen über ein eigenes SMS-Gateway mit SIM-Karte raus.

**Organisatorisch:** Firewallregeln muss der IT-Leiter freigeben. Geräte durften zum Testen nur nach 16:00 Uhr abgeschaltet werden, weil dann im Büro weniger los ist.

## 1.5 Projektabgrenzung

Nicht zum Projekt gehören die Überwachung der Arbeitsplatzrechner und der Produktionsmaschinen, eine zentrale Auswertung von Logdateien und eine Rufbereitschaft. Wenn die Überwachung alte Probleme findet, werden diese aufgeschrieben, aber nicht im Projekt behoben.

# 2 Projektplanung

## 2.1 Projektphasen

Für das Projekt standen 40 Stunden zur Verfügung. Tabelle 1 zeigt die geplante Aufteilung aus dem Antrag.

Tabelle 1: Geplante Projektphasen

| Phase | geplant (h) |
|---|---|
| Analyse | 5 |
| Konzept | 6 |
| Umsetzung | 12 |
| Test und Qualitätssicherung | 5 |
| Übergabe | 3 |
| Projektdokumentation | 8 |
| Puffer | 1 |
| **Summe** | **40** |

## 2.2 Ressourcenplanung

Die benötigten Mittel stehen in Tabelle 2. Neu gekauft wurden nur der Mini-Server und das SMS-Gateway, zusammen für 1.400 €.

Tabelle 2: Ressourcen

| Art | Ressource | Bemerkung |
|---|---|---|
| Hardware | Mini-Server, 16 GB RAM, 2 × 480 GB SSD im RAID 1 | neu, 1.140 € |
| Hardware | SMS-Gateway als USB-LTE-Modem | neu, 260 € |
| Software | Debian 12, Checkmk Raw 2.4.0 | keine Lizenzkosten |
| Personal | Auszubildender | 40 h |
| Personal | Ausbilderin und IT-Leiter | 6 h |
| Personal | Versandleitung | 2 h |

## 2.3 Vorgehensmodell

Ich habe das Projekt nach dem Wasserfallmodell geplant. Die Anforderungen standen am Anfang fest und haben sich nicht mehr geändert, deshalb war kein agiles Vorgehen nötig. Außerdem baut jede Phase auf der vorherigen auf. Ohne die Systemliste aus der Analyse hätte ich zum Beispiel nicht gewusst, welche Geräte SNMP können.

## 2.4 Zeitliche Ablaufplanung und Meilensteine

Die Meilensteine in Tabelle 3 wurden mit dem IT-Leiter abgesprochen. Alle Termine wurden eingehalten bis auf M3, der einen Tag später fertig war. Der Grund steht in Kapitel 5.2.

Tabelle 3: Meilensteine

| Nr | Meilenstein (prüfbares Ergebnis) | geplant am | erreicht am |
|---|---|---|---|
| M1 | Systemliste und Anforderungen vom IT-Leiter bestätigt | 08.04.2027 | 08.04.2027 |
| M2 | Entscheidung für eine Software getroffen | 14. April 2027 | 14. April 2027 |
| M3 | Alle Systeme eingebunden, Alarmierung eingerichtet | 2027-04-22 | 2027-04-23 |
| M4 | Alle Testfälle durchgeführt | 28.04.2027 | 28.04.2027 |
| M5 | Abnahme durch den IT-Leiter | 3.5.27 | 3.5.27 |

# 3 Analysephase

## 3.1 Ist-Analyse

Zuerst habe ich aufgenommen, welche Systeme es gibt. Eine alte Excel-Liste war vorhanden, aber nicht mehr aktuell. Zwei Access Points fehlten darin und ein ausgemusterter Switch stand noch drin. Ich habe die Liste mit den Geräten im Serverraum und in den beiden Verteilerschränken verglichen und korrigiert. Das Ergebnis steht zusammengefasst in Tabelle 4, die komplette Liste ist Anlage A5.

Tabelle 4: Mengengerüst der zu überwachenden Systeme

| Gerätegruppe | Anzahl | Abfrage möglich über |
|---|---|---|
| Hyper-V-Hosts | 2 | Agent |
| Virtuelle Windows-Server | 9 | Agent |
| Firewall | 1 | SNMPv3 |
| Switches | 6 | SNMPv3 |
| Access Points | 8 | SNMPv3 |
| NAS | 1 | SNMPv3 |
| USV-Anlagen | 2 | SNMPv3 über Netzwerkkarte |
| **Summe** | **29** | |

Danach wurde geschaut, wie heute mit Störungen umgegangen wird. Es gibt kein Ticketsystem, deshalb konnte ich keine genauen Zahlen auswerten. Die Administratorin und ich haben über zwei Wochen mitgeschrieben und daraus den Monatswert geschätzt (Tabelle 5).

Tabelle 5: Zeitaufwand der IT-Abteilung pro Monat

| Tätigkeit | vorher | nachher (geschätzt) |
|---|---|---|
| Störungssuche | 4,0 h | 1,0 h |
| Kontrolle von Plattenplatz und Datensicherung | 3,0 h | 0,5 h |
| **Summe** | **7,0 h** | **1,5 h** |

Bei der Befragung der Versandleitung kam heraus, dass ein Ausfall des ERP-Systems am schlimmsten ist. Ein ausgefallener Access Point im Büro stört dagegen kaum. Deshalb habe ich die Systeme in kritisch und normal eingeteilt. Kritisch sind die beiden Hyper-V-Hosts, der ERP-Server, der SQL-Server, die Firewall und der Core-Switch.

## 3.2 Wirtschaftlichkeitsanalyse

### 3.2.1 Projektkosten

Die Stundensätze wurden vom IT-Leiter vorgegeben. Tabelle 6 zeigt die einmaligen Kosten.

Tabelle 6: Einmalige Projektkosten

| Posten | Rechnung | Betrag |
|---|---|---|
| Auszubildender | 40 h × 18,00 € | 720,00 € |
| Ausbilderin und IT-Leiter | 6 h × 58,00 € | 348,00 € |
| Versandleitung | 2 h × 45,00 € | 90,00 € |
| Mini-Server | Angebot | 1.140,00 € |
| SMS-Gateway | Angebot | 260,00 € |
| **Summe** | | **2.558,00 €** |

Dazu kommen laufende Kosten für die Pflege des Systems und den Strom. Der Mini-Server braucht ungefähr 35 W und läuft das ganze Jahr durch. Bei 0,32 € pro kWh ergibt das 98,11 € im Jahr.

Tabelle 7: Laufende Kosten pro Jahr

| Posten | Rechnung | Betrag |
|---|---|---|
| Pflege des Systems | 12 h × 58,00 € | 696,00 € |
| Strom | 306,6 kWh × 0,32 € | 98,11 € |
| **Summe** | | **794,11 €** |

### 3.2.2 Amortisationsdauer

Durch die Überwachung werden 5,5 Stunden pro Monat eingespart. Bei einem Stundensatz von 58,00 € sind das 319,00 € im Monat.

Amortisationsdauer = Investition / Einsparung pro Monat = 2.558,00 € / 319,00 € = rund 8 Monate

Das Projekt hat sich also nach etwa 8 Monaten bezahlt gemacht. Ein verhinderter Ausfall wie im November ist dabei noch nicht mitgerechnet, weil man das schlecht in Geld ausdrücken kann.

## 3.3 Anforderungen

Aus der Ist-Analyse und den Gesprächen sind die Anforderungen in Tabelle 8 entstanden. Der IT-Leiter hat sie am 08.04.2027 bestätigt. Sie sind auch die Grundlage für die Abnahme.

Tabelle 8: Anforderungen

| Nr | Anforderung | Art |
|---|---|---|
| A1 | Alle Systeme der Systemliste sind in einer Übersicht sichtbar | Muss |
| A2 | Ein Ausfall wird nach höchstens 5 Minuten erkannt | Muss |
| A3 | Bei einem Ausfall wird eine E-Mail an die IT-Abteilung geschickt | Muss |
| A4 | Warnung bei 80 % Speicherbelegung, kritisch bei 90 % | Muss |
| A5 | Bei kritischen Systemen wird zusätzlich eine SMS geschickt | Muss |
| A6 | Zugriff nur für die IT-Abteilung mit persönlichen Konten | Muss |
| A7 | Die Abfrage der Systeme erfolgt verschlüsselt | Muss |
| A8 | Laufende Lizenzkosten höchstens 500 € im Jahr | Soll |

# 4 Entwurfsphase

## 4.1 Lösungsalternativen

Es wurden drei Produkte verglichen. Ich habe mir die Dokumentation der Hersteller angeschaut und Checkmk und Zabbix jeweils kurz in einer virtuellen Maschine ausprobiert. Für PRTG habe ich nur die Unterlagen und ein Angebot benutzt.

**Checkmk Raw** ist Open Source und läuft auf Linux. Nach dem Einbinden eines Geräts erkennt es selbst, was überwacht werden kann, zum Beispiel Laufwerke, Dienste und Netzwerkports. Für Windows gibt es einen Agenten, für Netzwerkgeräte SNMP. Eine automatische Verteilung der Agenten gibt es in dieser Ausgabe nicht.

**Zabbix** ist ebenfalls Open Source. Es arbeitet mit Vorlagen und kann sehr viel. Bei meinem Versuch musste ich aber für die Switches und die USV die passenden Vorlagen suchen und anpassen. Das hat deutlich länger gedauert.

**PRTG** läuft auf einem Windows-Server und ist am einfachsten zu bedienen. Es kostet aber Lizenzgebühren, die sich nach der Anzahl der Sensoren richten. Das Angebot lag bei 1.900 € pro Jahr und damit über der Grenze aus Anforderung A8.

Die Bordmittel der Geräte sind keine richtige Alternative. Jedes Gerät hat eine eigene Oberfläche und man müsste jeden Tag alle einzeln aufrufen.

## 4.2 Entscheidung (Nutzwertanalyse)

Die Kriterien und die Gewichtung habe ich mit dem IT-Leiter festgelegt. Die Kosten und die Unterstützung der vorhandenen Geräte sind am wichtigsten. Bewertet wurde mit 1 bis 10 Punkten.

Tabelle 9: Nutzwertanalyse

| Kriterium | Gewicht | Checkmk Raw | Zabbix | PRTG |
|---|---|---|---|---|
| Kosten | 25 % | 9 | 9 | 4 |
| Einrichtungsaufwand | 20 % | 7 | 5 | 9 |
| Unterstützung der Geräte | 25 % | 9 | 8 | 8 |
| Alarmierung | 15 % | 8 | 8 | 8 |
| Einarbeitung | 15 % | 7 | 5 | 9 |
| **Nutzwert** | **100 %** | **8,15** | **7,20** | **7,35** |

Checkmk Raw hat mit 8,15 Punkten den höchsten Nutzwert. Ausschlaggebend war, dass es keine Lizenz kostet und alle Geräte ohne eigene Vorlagen erkannt hat. PRTG war bei der Bedienung besser, ist aber zu teuer. Über 5 Jahre gerechnet kostet PRTG 16.028,55 € und Checkmk 6.528,55 €. Der IT-Leiter hat der Entscheidung am 14. April 2027 zugestimmt. Die Punkte sind in Anlage A2 begründet.

## 4.3 Soll-Konzept / Zielarchitektur

Der Überwachungsserver MON01 steht als eigener Mini-Server im Serverraum. Eine virtuelle Maschine wäre billiger gewesen. Wenn dann aber der Hyper-V-Host ausfällt, fällt die Überwachung gleich mit aus und es kommt keine Meldung. Deshalb haben wir uns für eigene Hardware entschieden. MON01 hängt außerdem an der USV.

Der Server steht im Management-Netz (VLAN 10). Von dort fragt er die Windows-Server über den Agenten auf TCP-Port 6556 ab und die Netzwerkgeräte über SNMPv3 auf UDP-Port 161. Abb. 1 zeigt den Aufbau.

![Abb. 1: Netzplan mit Überwachungsserver](anlagen/abb1-netzplan.png)

Bei der Alarmierung wird zwischen normalen und kritischen Systemen unterschieden. Bei normalen Systemen kommt nur eine E-Mail. Bei kritischen Systemen kommt zusätzlich eine SMS auf das Diensthandy der IT. Eine SMS für jedes Gerät wollte der IT-Leiter nicht, weil man die Meldungen sonst irgendwann ignoriert. Die SMS geht über das Mobilfunknetz raus und funktioniert deshalb auch, wenn das Internet oder der Mailserver ausgefallen ist.

![Abb. 2: Ablauf der Alarmierung](anlagen/abb2-alarmweg.png)

Die Schwellwerte stehen in Tabelle 10. Beim Speicherplatz habe ich die Standardwerte von Checkmk übernommen, weil sie zur Anforderung A4 passen.

Tabelle 10: Schwellwerte

| Prüfung | Warnung | Kritisch |
|---|---|---|
| Speicherplatz | 80 % | 90 % |
| Arbeitsspeicher | 85 % | 95 % |
| Temperatur Serverraum (USV-Sensor) | 27 °C | 32 °C |
| Restlaufzeit USV | 15 min | 8 min |

# 5 Umsetzung

## 5.1 Installation des Überwachungsservers

Auf dem Mini-Server wurde Debian 12 ohne grafische Oberfläche installiert. Die beiden SSDs laufen als RAID 1, damit der Ausfall einer Platte nicht gleich zum Ausfall der Überwachung führt. Danach habe ich das Paket von Checkmk heruntergeladen, die Prüfsumme verglichen und es installiert. Checkmk arbeitet mit sogenannten Instanzen. Die Instanz heißt bei uns `muehlgrund`:

```bash
apt install ./check-mk-raw-2.4.0_0.bookworm_amd64.deb
omd create muehlgrund
omd start muehlgrund
```

Die Weboberfläche ist nur aus dem Management-Netz und nur über HTTPS erreichbar. Dafür wurde ein Zertifikat der internen Zertifizierungsstelle eingebunden. Das vorgegebene Administratorkonto wird nur für Notfälle benutzt, das Kennwort liegt im Passwortmanager der IT-Abteilung. Für den IT-Leiter, die Administratorin und mich gibt es persönliche Konten.

## 5.2 Einbindung der Netzwerkgeräte

Die Netzwerkgeräte habe ich zuerst eingebunden. Auf jedem Gerät wurde ein SNMPv3-Benutzer mit Authentifizierung (SHA) und Verschlüsselung (AES) angelegt, der nur lesen darf. Für SNMPv2c hätte ich weniger einstellen müssen. Dort wird der Community-String aber unverschlüsselt übertragen und das passt nicht zu Anforderung A7.

Bei zwei älteren Switches (SW05 und SW06) hat die Abfrage nicht funktioniert. Checkmk hat nur einen Timeout angezeigt. Zuerst dachte ich an die Firewall, aber beide Switches stehen im gleichen Netz wie der Server. Mit `snmpwalk` auf der Kommandozeile habe ich dann gesehen, dass die Geräte in ihrer alten Firmware nur DES und kein AES können. Nach einem Firmware-Update ging es. Das Update war nicht geplant und hat ungefähr eine Stunde gekostet, deshalb wurde M3 erst am nächsten Tag fertig.

Damit nicht jedes Gerät einzeln eingestellt werden muss, sind die Systeme in Ordner sortiert: Server, Netzwerk, Stromversorgung und Speicher. Die SNMP-Einstellungen hängen am Ordner und werden an die Geräte vererbt.

## 5.3 Einbindung der Server

Auf den beiden Hyper-V-Hosts und den 9 virtuellen Servern wurde der Checkmk-Agent für Windows installiert. In der Raw-Ausgabe gibt es keine automatische Verteilung, deshalb habe ich die MSI-Datei über eine Gruppenrichtlinie verteilt. Danach muss jeder Server noch einmal am Überwachungsserver registriert werden, damit die Verbindung mit TLS verschlüsselt wird. Der Befehl steht in Anlage A3.

In der Windows-Firewall wurde Port 6556 nur für die Adresse von MON01 geöffnet. Die Regel kommt ebenfalls über die Gruppenrichtlinie. So kann kein anderer Rechner den Agenten abfragen.

Nach der Registrierung sucht Checkmk die vorhandenen Dienste auf jedem Server. Dabei kamen sehr viele Einträge zusammen, zum Beispiel auch Laufwerke, die nur für Wiederherstellungspartitionen da sind. Diese habe ich mit einer Regel ausgeblendet. Beim ERP-Server werden zusätzlich die Dienste der ERP-Software überwacht und beim Druckserver die Druckwarteschlange.

Schon beim ersten Durchlauf wurde angezeigt, dass die Platte vom WSUS-Server zu 91 % voll war. Das ist eine Altlast und wurde wie in der Abgrenzung beschrieben nur aufgeschrieben und an die Administratorin weitergegeben.

## 5.4 Einrichtung der Alarmierung

Für die E-Mails wurde auf MON01 ein Mailversand über den vorhandenen Mailserver eingerichtet. Empfänger ist das Gruppenpostfach der IT-Abteilung. In den Benachrichtigungsregeln wurde festgelegt, dass bei „Down“ und „Critical“ sofort eine Mail kommt und bei „Warning“ nur während der Arbeitszeit von 7:00 bis 17:00 Uhr.

Für die SMS wurde das USB-Modem an MON01 angeschlossen und das Paket `smstools` installiert. Checkmk bringt dafür schon eine Benachrichtigungsmethode mit. Die kritischen Systeme sind in Checkmk mit einem Merkmal gekennzeichnet, und nur für diese gilt die Regel mit der SMS. Das Modem hat sich nach dem Einlegen der SIM-Karte im Mobilfunknetz angemeldet.

Damit ein kurzer Aussetzer nicht gleich einen Alarm auslöst, wird ein System erst nach mehreren Fehlversuchen als ausgefallen gemeldet. Den richtigen Wert dafür habe ich erst beim Testen gefunden, siehe Kapitel 6.2.

# 6 Test und Qualitätssicherung

## 6.1 Testkonzept

Die Testfälle wurden aus den Anforderungen abgeleitet. Für jeden Testfall habe ich vorher aufgeschrieben, was passieren soll. Getestet wurde vom 26.04. bis 28.04.2027 immer nach 16:00 Uhr. Für die Tests mit Abschaltung wurden ein Switch im Schulungsraum und ein Access Point im Lager benutzt, damit niemand gestört wird. Die Zeit wurde vom Abschalten bis zum Eingang der E-Mail mit der Stoppuhr gemessen.

## 6.2 Testergebnisse

Tabelle 11 zeigt die Ergebnisse. Das ausführliche Testprotokoll ist Anlage A1.

Tabelle 11: Testergebnisse

| Test-ID | Anforderung | Testfall | Ergebnis | Status |
|---|---|---|---|---|
| T01 | A2, A3 | Switch SW06 vom Strom getrennt | E-Mail nach 3 min 40 s | bestanden |
| T02 | A4 | Testplatte auf 82 % und 91 % gefüllt | Warnung und kritische Meldung | bestanden |
| T03 | A2, A3 | Druckwarteschlange auf PRINT01 beendet | erst nach 8 min, nach Änderung 2 min 50 s | im Nachtest bestanden |
| T04 | A2 | Access Point AP07 abgeschaltet | E-Mail nach 4 min 10 s | bestanden |
| T05 | A6 | Anmeldung mit normalem Benutzerkonto | wird abgewiesen | bestanden |
| T06 | A7 | Mitschnitt der Abfrage mit tcpdump | keine lesbaren Zugangsdaten | bestanden |
| T07 | A1 | Vergleich der Übersicht mit der Systemliste | alle Systeme vorhanden | bestanden |

Beim Test T03 kam die Meldung erst nach 8 Minuten. Das war über der Grenze von 5 Minuten. Der Grund war, dass ich für Dienste 5 Fehlversuche mit einem Abstand von 2 Minuten eingestellt hatte. Ich habe den Wert auf 2 Versuche im Abstand von 1 Minute geändert. Beim zweiten Versuch kam die Meldung nach 2 Minuten und 50 Sekunden.

# 7 Einführung und Übergabe

## 7.1 Abnahme

Die Abnahme war am 3. Mai 2027 mit dem IT-Leiter. Ich habe die Weboberfläche gezeigt und wir sind das Testprotokoll zusammen durchgegangen. Alle 27 Systeme waren in der Übersicht zu sehen und wurden als „OK“ oder mit bekannter Warnung angezeigt. Der IT-Leiter hat bestätigt, dass alle Anforderungen erfüllt sind. Das Abnahmeprotokoll ist Anlage A4.

## 7.2 Einweisung und Dokumentation

Die Administratorin wurde am gleichen Tag eine halbe Stunde lang eingewiesen. Sie hat dabei selbst ein Testgerät aufgenommen und wieder gelöscht. An einer Stelle war meine Anleitung unklar, weil der Schritt „Änderungen aktivieren“ gefehlt hat. Den habe ich danach ergänzt. Für den Alltag gibt es eine Kundendokumentation und für die Pflege eine Administratordokumentation.

# 8 Fazit

## 8.1 Soll-Ist-Vergleich

Das Projekt wurde in den geplanten 40 Stunden fertig. Die Abweichungen in den Phasen stehen in Tabelle 12.

Tabelle 12: Soll-Ist-Vergleich der Projektzeit

| Phase | geplant (h) | tatsächlich (h) | Differenz | Begründung |
|---|---|---|---|---|
| Analyse | 5 | 5 | 0 | |
| Konzept | 6 | 7 | +1 | Zabbix-Test dauerte länger |
| Umsetzung | 12 | 13 | +1 | Firmware-Update der alten Switches |
| Test und Qualitätssicherung | 5 | 5 | 0 | |
| Übergabe | 3 | 3 | 0 | |
| Projektdokumentation | 8 | 7 | −1 | Testprotokoll schon während der Tests geschrieben |
| Puffer | 1 | 0 | −1 | für die Umsetzung verbraucht |
| **Summe** | **40** | **40** | **0** | |

Die Ziele wurden erreicht. Die Einführung lief insgesamt reibungslos und die Kollegen sind zufrieden. Der Zeitaufwand für Störungssuche und Kontrollen wurde um rund 79 % gesenkt.

## 8.2 Lessons Learned

Gelernt habe ich vor allem, dass man die Geräte vorher genauer anschauen muss. Wenn ich bei der Ist-Analyse gleich die Firmware-Stände aufgeschrieben hätte, wäre das Problem mit den beiden Switches früher aufgefallen. Auch die Zeit für den Produktvergleich habe ich unterschätzt.

Gut war, dass ich das Testprotokoll direkt beim Testen ausgefüllt habe. Beim Test T03 hätte ich sonst wahrscheinlich nicht mehr gewusst, welche Werte vorher eingestellt waren. (Rechtschreibung in diesem Abschnitt mit Claude geprüft am 05.05.2027, siehe Hilfsmittel.)

## 8.3 Ausblick

Als Nächstes könnten die Arbeitsplatzrechner im Versand dazukommen, weil dort ein Ausfall schnell auffällt. Der IT-Leiter möchte außerdem ein Ticketsystem einführen, in das die Meldungen automatisch eingetragen werden. Nach drei Monaten soll geprüft werden, ob die geschätzte Zeitersparnis stimmt.

# Quellenverzeichnis

- Checkmk GmbH: Checkmk-Handbuch, Version 2.4.0, Kapitel „Installation unter Debian und Ubuntu“, „Windows überwachen“, „Überwachen via SNMP“ und „Benachrichtigungen“. https://docs.checkmk.com/2.4.0/de/ (abgerufen am 19.04.2027, fiktives Abrufdatum)
- Zabbix SIA: Zabbix Documentation. https://www.zabbix.com/documentation/ (abgerufen am 13.04.2027, fiktives Abrufdatum)
- Mühlgrund Verpackungen GmbH: Systemliste der IT-Abteilung, Stand 08.04.2027 (fiktiv, intern)

## Hilfsmittel

- Claude (Anthropic), https://claude.ai: Textvorschlag für Kapitel 1.3 (28.04.2027), Rechtschreibprüfung für Kapitel 8.2 (05.05.2027). Die Vorschläge wurden von mir geprüft und geändert. Daten fiktiv.

# Glossar und Abkürzungsverzeichnis

Tabelle 13: Begriffe und Abkürzungen

| Begriff | Erklärung |
|---|---|
| Agent | Kleines Programm auf einem Server, das Zustandswerte für die Überwachung bereitstellt |
| ERP | Enterprise Resource Planning, Programm für Aufträge, Lager und Lieferscheine |
| NAS | Network Attached Storage, Netzwerkspeicher |
| SNMP | Simple Network Management Protocol, Protokoll zum Abfragen von Netzwerkgeräten |
| TCO | Total Cost of Ownership, Gesamtkosten über die Nutzungsdauer |
| TLS | Transport Layer Security, Verschlüsselung der Übertragung |
| USV | Unterbrechungsfreie Stromversorgung |
| VLAN | Virtual Local Area Network, logisch getrenntes Netz |

# Anlagen

## Anlagenverzeichnis

Tabelle 14: Anlagenverzeichnis

| Nr | Anlage | Verweis im Textteil (Kapitel) |
|---|---|---|
| A1 | Testprotokoll | 6.2 |
| A2 | Begründung der Nutzwertanalyse | 4.2 |
| A3 | Konfigurationsauszüge | 5.3 |
| A4 | Abnahmeprotokoll | 7.1 |
| A5 | Systemliste | 3.1 |

**Anlage A1 – Testprotokoll**

Tester: Jonas Reuter. System: MON01, Checkmk Raw 2.4.0.

Tabelle 15: Testprotokoll

| Test-ID | Datum | Erwartetes Ergebnis | Tatsächliches Ergebnis | Status |
|---|---|---|---|---|
| T01 | 26.04.2027 | E-Mail nach höchstens 5 min | 3 min 40 s | bestanden |
| T02 | 26.04.2027 | Warnung ab 80 %, kritisch ab 90 % | wie erwartet | bestanden |
| T03 | 27.04.2027 | E-Mail nach höchstens 5 min | 8 min | nicht bestanden |
| T03 Nachtest | 27.04.2027 | E-Mail nach höchstens 5 min | 2 min 50 s | bestanden |
| T04 | 27.04.2027 | E-Mail nach höchstens 5 min | 4 min 10 s | bestanden |
| T05 | 28.04.2027 | Anmeldung wird abgewiesen | abgewiesen | bestanden |
| T06 | 28.04.2027 | keine lesbaren Zugangsdaten | keine gefunden | bestanden |
| T07 | 28.04.2027 | Übersicht stimmt mit Systemliste überein | stimmt überein | bestanden |

**Anlage A2 – Begründung der Nutzwertanalyse**

- Kosten: Checkmk Raw und Zabbix ohne Lizenzgebühr (9), PRTG laut Angebot 1.900 € im Jahr (4).
- Einrichtungsaufwand: PRTG mit Assistent (9), Checkmk mit automatischer Erkennung (7), Zabbix mit Anpassung der Vorlagen (5).
- Unterstützung der Geräte: Checkmk hat alle Testgeräte erkannt (9), bei Zabbix und PRTG hätte die USV-Karte angepasst werden müssen (8).
- Alarmierung: Alle drei können E-Mail und SMS (8).
- Einarbeitung: PRTG am übersichtlichsten (9), Checkmk mittel (7), Zabbix mit vielen Menüs (5).

**Anlage A3 – Konfigurationsauszüge**

Registrierung eines Windows-Servers am Überwachungsserver (Kennwort wird abgefragt):

```powershell
cmk-agent-ctl.exe register --hostname ERP01 `
  --server mon01.muehlgrund.example --site muehlgrund `
  --user agent_registration
```

Test der SNMPv3-Abfrage, die Schlüssel sind geschwärzt:

```bash
snmpwalk -v3 -l authPriv -u monitoring -a SHA -A '***' -x AES -X '***' 10.20.10.25 sysDescr
```

**Anlage A4 – Abnahmeprotokoll**

Datum: 3. Mai 2027. Teilnehmer: IT-Leiter, Administratorin, Auszubildender.

Tabelle 16: Abnahmeprotokoll

| Anforderung | Nachweis | Ergebnis |
|---|---|---|
| A1 Übersicht | T07 | erfüllt |
| A2 Erkennung nach höchstens 5 Minuten | T01, T03, T04 | erfüllt |
| A3 E-Mail | T01, T03 | erfüllt |
| A4 Speicherplatz | T02 | erfüllt |
| A6 Zugriff | T05 | erfüllt |
| A7 Verschlüsselung | T06 | erfüllt |
| A8 Lizenzkosten | keine Lizenz nötig | erfüllt |

Unterschriften: im Testfall nicht vorhanden.

**Anlage A5 – Systemliste**

Tabelle 17: Systemliste, Stand 08.04.2027

| Gruppe | Systeme | Anzahl | Einstufung |
|---|---|---|---|
| Hyper-V-Hosts | HV01, HV02 | 2 | kritisch |
| Virtuelle Server | ERP01, SQL01 | 2 | kritisch |
| Virtuelle Server | DC01, DC02, FILE01, PRINT01, WSUS01, TERM01, APP01 | 7 | normal |
| Firewall | FW01 | 1 | kritisch |
| Core-Switch | SW01 | 1 | kritisch |
| Access-Switches | SW02 bis SW06 | 5 | normal |
| Access Points | AP01 bis AP08 | 8 | normal |
| NAS | NAS01 | 1 | normal |
| USV-Anlagen | USV01, USV02 | 2 | normal |
| **Summe** | | **29** | |

# Kundendokumentation

Diese Anleitung ist für die IT-Abteilung. Sie beschreibt, wie man im Alltag mit der Überwachung arbeitet.

**Anmelden:** Im Browser die Adresse `https://mon01.muehlgrund.example/muehlgrund/` öffnen und mit dem persönlichen Konto anmelden. Das geht nur aus dem Management-Netz.

**Übersicht lesen:** Auf der Startseite steht, wie viele Systeme und Dienste ein Problem haben. Mit einem Klick auf die Zahl kommt man zur Liste. Die Bedeutung der Farben steht in Tabelle 18.

Tabelle 18: Bedeutung der Zustände

| Farbe | Zustand | Was ist zu tun? |
|---|---|---|
| Grün | OK | nichts |
| Gelb | Warning | innerhalb eines Arbeitstages ansehen |
| Rot | Critical oder Down | sofort ansehen |
| Orange | Unknown | prüfen, ob der Agent oder SNMP noch antwortet |

**Meldung bestätigen:** Wer sich um ein Problem kümmert, öffnet den Eintrag und bestätigt ihn mit einem kurzen Kommentar. Dann wissen die anderen Bescheid und es kommen keine weiteren Meldungen dazu.

**Wartung eintragen:** Vor geplanten Arbeiten muss für das System eine Wartungszeit eingetragen werden. Sonst wird beim Neustart ein Alarm verschickt.

# Administratordokumentation

Dieser Teil beschreibt die Pflege des Systems. Der Server MON01 hat die Adresse 10.20.10.5 im VLAN 10 und läuft mit Debian 12 und Checkmk Raw 2.4.0. Die Zugangsdaten liegen im Passwortmanager der IT-Abteilung.

**Neues System aufnehmen:**

1. Bei einem Windows-Server den Agenten über die Gruppenrichtlinie verteilen lassen, bei einem Netzwerkgerät den SNMPv3-Benutzer anlegen.
2. In Checkmk im passenden Ordner einen neuen Host mit Name und IP-Adresse anlegen.
3. Bei Windows-Servern den Agenten registrieren (Befehl in Anlage A3).
4. Die Dienste suchen lassen und übernehmen.
5. Bei kritischen Systemen das Merkmal für die SMS setzen.
6. Änderungen aktivieren. Ohne diesen Schritt passiert nichts.

**Datensicherung:** Die Instanz wird jede Nacht um 2:00 Uhr mit `omd backup` auf das NAS gesichert. Es werden 14 Sicherungen aufgehoben. Zurückgespielt wird mit `omd restore`.

Tabelle 19: Regelmäßige Wartung

| Aufgabe | Abstand |
|---|---|
| Updates für Debian einspielen | monatlich |
| Neue Checkmk-Version prüfen, vorher Sicherung machen | alle 3 Monate |
| Guthaben und Empfang der SIM-Karte prüfen | alle 3 Monate |
| Schwellwerte und Empfänger kontrollieren | jährlich |

**Wenn keine Meldungen kommen:** Zuerst mit `omd status muehlgrund` prüfen, ob alle Dienste laufen. Danach in Checkmk die Liste der verschickten Benachrichtigungen ansehen. Wenn die Meldung dort steht, liegt der Fehler beim Mailserver oder beim SMS-Gateway.
