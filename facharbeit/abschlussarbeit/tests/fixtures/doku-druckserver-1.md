---
title: "Zentraler Druckserver mit Ausgabe nach Anmeldung (fiktiv)"
---

# 1 Einleitung

## 1.1 Projektumfeld

Die Muster Logistik GmbH (fiktiv) beschäftigt 85 Personen an zwei Standorten. Bisher druckte jeder Arbeitsplatz direkt auf eines von 22 Geräten.

## 1.2 Projektziel

Ziel war ein zentraler Druckserver mit Ausgabe nach Anmeldung für alle 22 Drucker.

# 2 Anforderungen

Tabelle 1: Anforderungen

| Nr. | Anforderung | Zielwert |
|---|---|---|
| M1 | Druckaufträge werden zentral verwaltet | 22 von 22 Druckern über den Druckserver |
| M2 | Vertrauliche Ausdrucke liegen nicht offen aus | Ausgabe erst nach Anmeldung am Gerät |
| M3 | Ausfall des Druckservers | Drucken nach höchstens 30 min wieder möglich |

Tabelle 1 zeigt die Anforderungen.

# 3 Entwurf

## 3.1 Alternativen

Verglichen wurden ein Windows-Druckserver und CUPS unter Linux. Beide verwalten Warteschlangen zentral und unterstützen die vorhandenen Drucker.

## 3.2 Entscheidung

Tabelle 2: Nutzwertanalyse

| Kriterium | Gewicht | Windows-Druckserver | CUPS |
|---|---|---|---|
| Anbindung an das Active Directory | 40 % | 9 | 6 |
| Betriebsaufwand | 35 % | 8 | 6 |
| Kosten | 25 % | 6 | 9 |
| **Nutzwert** | 100 % | **7,90** | **6,75** |

Die Nutzwertanalyse in Tabelle 2 ergab 7,90 für den Windows-Druckserver und 6,75 für CUPS. Ich wählte den Windows-Druckserver.

# 4 Umsetzung

Ich installierte die Rolle Druck- und Dokumentdienste unter Windows Server 2025 auf der VM PRN01, legte 22 Warteschlangen an und verteilte sie per Gruppenrichtlinie. Die Ausgabe nach Anmeldung richtete ich an den Geräten mit den vorhandenen Mitarbeiterkarten ein.

# 5 Test

Tabelle 3: Testergebnisse vom 14.10.2026

| Test | Anforderung | Erwartet | Ergebnis |
|---|---|---|---|
| T1 | M1 | 22 Drucker erreichbar | 22 von 22 |
| T2 | M2 | Ausgabe nur nach Anmeldung | ohne Karte keine Ausgabe, mit Karte Ausgabe |
| T3 | M3 | Drucken nach höchstens 30 min | nach 18 min über die Ersatz-VM |

Alle Tests aus Tabelle 3 entsprachen der Erwartung (Protokoll in Anlage A1).

# 6 Fazit

Die Anforderungen M1 bis M3 sind erfüllt. Das Projekt dauerte 39 von 40 geplanten Stunden.
