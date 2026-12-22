---
title: "Zentraler Druckserver mit Ausgabe nach Anmeldung (fiktiv)"
---

# 1 Einleitung

## 1.1 Projektumfeld

Die Muster Logistik GmbH (fiktiv) beschäftigt 85 Personen an zwei Standorten. Bisher druckte jeder Arbeitsplatz direkt auf eines von 22 Geräten. Im Mai 2026 lag eine Gehaltsliste zwei Stunden offen im Flurdrucker; daraufhin beauftragte die Geschäftsleitung das Projekt (Protokoll vom 02.06.2026, Anlage A2).

## 1.2 Projektziel

Ziel war ein zentraler Druckserver mit Ausgabe nach Anmeldung für alle 22 Drucker. Erreicht ist es, wenn kein Ausdruck mehr ohne Anmeldung ausgegeben wird; vorher galt das für keines der 22 Geräte.

# 2 Anforderungen

Tabelle 1: Anforderungen

| Nr. | Anforderung | Zielwert | Gefordert von |
|---|---|---|---|
| M1 | Druckaufträge werden zentral verwaltet | 22 von 22 Druckern über den Druckserver | IT-Leitung |
| M2 | Vertrauliche Ausdrucke liegen nicht offen aus | Ausgabe erst nach Anmeldung am Gerät | Geschäftsleitung |
| M3 | Ausfall des Druckservers | Drucken nach höchstens 30 min wieder möglich | Lagerleitung |

Die 30 Minuten in M3 nannte die Lagerleitung, weil die Lieferscheine für die Nachmittagstour sonst nicht rechtzeitig vorliegen (Gespräch vom 08.06.2026, Anlage A2).

# 3 Entwurf

## 3.1 Alternativen

Verglichen wurden ein Windows-Druckserver und CUPS unter Linux. Die Gerätehersteller-Cloud schied vorher aus, weil 9 der 22 Geräte sie nicht unterstützen (Inventarliste, Anlage A3).

## 3.2 Entscheidung

Tabelle 2: Nutzwertanalyse

| Kriterium | Gewicht | Windows-Druckserver | CUPS |
|---|---|---|---|
| Anbindung an das Active Directory | 40 % | 9 | 6 |
| Betriebsaufwand | 35 % | 8 | 6 |
| Kosten | 25 % | 6 | 9 |
| **Nutzwert** | 100 % | **7,90** | **6,75** |

Die Anbindung an das Active Directory wiegt mit 40 % am meisten, weil die Ausgabe nach Anmeldung (M2) auf den AD-Konten beruht. CUPS erhielt dort 6 Punkte: Die Anbindung gelingt, verlangt aber eine eigene Kerberos-Konfiguration, die im Team niemand betreut. Bei den Kosten liegt CUPS vorn, weil keine Lizenz anfällt. Senkt man das AD-Gewicht auf 25 % und hebt die Kosten auf 40 %, führt der Windows-Druckserver nur noch mit 7,45 zu 7,20. Ich entschied mich trotzdem für ihn, weil bei CUPS der Betrieb an einer Person hinge.

# 4 Umsetzung

Ich installierte die Rolle Druck- und Dokumentdienste unter Windows Server 2025 auf der VM PRN01, legte 22 Warteschlangen an und verteilte sie per Gruppenrichtlinie. Zuerst stellte ich die vier Geräte der Verwaltung um, weil dort die vertraulichen Ausdrucke anfallen und ein Fehler das Lager nicht trifft. Dabei fielen zwei Geräte mit alter Firmware auf, die Mitarbeiterkarten nicht lasen; nach der Aktualisierung funktionierte die Anmeldung. Das kostete 1,5 Stunden aus dem Puffer.

# 5 Test

Tabelle 3: Testergebnisse vom 14.10.2026

| Test | Anforderung | Erwartet | Ergebnis |
|---|---|---|---|
| T1 | M1 | 22 Drucker erreichbar | 22 von 22 |
| T2 | M2 | Ausgabe nur nach Anmeldung | ohne Karte keine Ausgabe, mit Karte Ausgabe |
| T3 | M3 | Drucken nach höchstens 30 min | nach 18 min über die Ersatz-VM |

T3 schlug im ersten Lauf mit 41 min fehl, weil die Ersatz-VM noch keine Druckertreiber hatte. Ich installierte sie vorab und wiederholte den Test; Tabelle 3 zeigt den zweiten Lauf (beide Protokolle in Anlage A1).

# 6 Fazit

M1 und M2 sind erfüllt. M3 ist mit 18 min erfüllt, gilt aber nur, solange die Treiber auf der Ersatz-VM gepflegt werden; das steht jetzt im Wartungsplan der Administratordokumentation. Nicht getestet ist der Ausfall des Active Directory, dann ist keine Anmeldung am Gerät möglich. Das Projekt dauerte 39 von 40 geplanten Stunden.
