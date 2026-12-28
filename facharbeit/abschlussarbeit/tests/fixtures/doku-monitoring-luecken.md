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

Alle Netze laufen über die Firewall fw01. Vier Switches sind auch ohne fw01 erreichbar. Fällt fw01 aus, sind acht Ziele einschließlich des Gateways und drei Dienstprüfungen betroffen. Alarme gehen per E-Mail und über das SMS-Gateway in VLAN 20.

## 2.2 Rollen

Die Schichtleitung sieht im Portal nur ihre eigene Ansicht. Das Portal fragt das Monitoring über einen technischen Adapter mit einem Lesetoken ab.

## 2.3 Daten und Sicherung

Messwerte werden 30 Tage gespeichert. Der Server wird täglich um 1 Uhr gesichert. Seit der letzten nächtlichen Sicherung geänderte Einstellungen können verloren gehen; dieses Risiko trägt die IT-Leitung.

# 3 Wirtschaftlichkeit

Die Investition beträgt 1.320 €. Eingespart werden 66 Stunden im Jahr zu 40 €, also 2.640 €. Der Betrieb kostet 504 € im Jahr. Die Amortisation dauert 1.320 € / (2.640 € − 504 €) × 12 = 7,42 Monate.

# 4 Test

Tabelle 2: Tests

| Nr | Test | Ergebnis |
|---|---|---|
| T01 | Messserver gestoppt, Ersatzkontrolle meldet den Ausfall | Alarm nach 6 min |
| T02 | Mailweg unterbrochen, Alarm kommt per SMS | bestanden |
| T03 | Server aus der Sicherung wiederhergestellt | nach 38 min wieder erreichbar |

# 5 Fazit und Ausblick

Das Projekt lohnt sich nach 7,42 Monaten. Künftig soll das Monitoring den Inhalt der Portalseite per HTTPS selbst abrufen und prüfen. Fallen Messserver und Ersatzkontrolle gleichzeitig aus, bemerkt das erst die Schicht. Dieses Restrisiko ist mit der IT-Leitung abgesprochen.

# Kundendokumentation

Die Schichtleitung liest jeden Arbeitstag die Anzeige ab und vergleicht sie mit der Anlage. Das dauert 3 Minuten an 220 Tagen im Jahr.
