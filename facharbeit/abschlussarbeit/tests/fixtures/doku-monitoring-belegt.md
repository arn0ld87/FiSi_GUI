---
title: "Überwachung der Server und Switches"
---

<!-- Fiktive Testdaten, kein echter Betrieb. -->

# 1 Einleitung

Die Muster Verpackungen GmbH überwacht bisher nichts. Ziel ist eine zentrale Überwachung mit Alarm an die IT-Bereitschaft.

# 2 Konzept

## 2.1 Netz

Tabelle 1: Freigaben auf der Firewall

| Quelle | Ziel | Protokoll | Zweck |
|---|---|---|---|
| Portal (VLAN 40) | Monitoring (VLAN 10) | TCP 443 | Schichtansicht liest den Status |
| Monitoring (VLAN 10) | Mailserver (VLAN 20) | TCP 587 | Alarm per E-Mail |
| Monitoring (VLAN 10) | Portal (VLAN 40) | TCP 443 | Inhaltsprüfung der Portalseite |

Alle Netze laufen über die Firewall fw01. Fällt sie aus, alarmiert das SMS-Gateway über Mobilfunk; es hängt direkt am Messserver und nutzt fw01 nicht. Folgealarme der acht Ziele hinter fw01 unterdrückt die Abhängigkeit „fw01“ (Anlage A3). Messwerte, die älter als 5 Minuten sind, zeigt die Ansicht als „veraltet“.

## 2.2 Rollen

Das Portal nutzt ein Lesetoken. T04 zeigt, dass Schreiben und das Lesen fremder Ansichten mit HTTP 403 abgelehnt werden. Das Token läuft nach 90 Tagen ab, die IT-Leitung erneuert es. Jeder Zugriff steht im Protokoll (Anlage A4, geschwärzt).

## 2.3 Daten und Sicherung

Messwerte bleiben 30 Tage, Trends 12 Monate, Ereignisse 90 Tage, Zugriffslogs 30 Tage und Sicherungen 14 Tage. Die Fristen hat die IT-Leitung am 02.03.2027 freigegeben. Vereinbart sind höchstens 24 Stunden Datenverlust und 60 Minuten Wiederanlauf.

# 3 Wirtschaftlichkeit

Die Investition beträgt 1.320 €. Eingespart wird ein Zeitwert von 2.640 € im Jahr. Laufend fallen 944 € an: 504 € Betrieb und 440 € für die tägliche Leseprobe der Schichtleitung (3 min × 220 Tage × 40 €/h). Die Amortisation dauert 1.320 € / (2.640 € − 944 €) × 12 = 9,34 Monate.

# 4 Test

Tabelle 2: Tests

| Nr | Test | Ergebnis |
|---|---|---|
| T01 | fw01 getrennt | SMS nach 4 min, eine Nachricht, Entwarnung nach neuer Messung |
| T03 | Server wiederhergestellt | nach 38 min erreichbar; Konfiguration gleich dem freigegebenen Stand 1.4 (Anlage A5, Vergleich) |
| T04 | Schreibzugriff und fremde Ansicht mit dem Lesetoken | HTTP 403, bestanden |
| T05 | Inhaltsprüfung Monitoring zum Portal | bestanden |

# 5 Fazit

Das Projekt lohnt sich nach 9,34 Monaten.

# Kundendokumentation

Die Schichtleitung liest jeden Arbeitstag die Anzeige ab. Das dauert 3 Minuten an 220 Tagen im Jahr.
