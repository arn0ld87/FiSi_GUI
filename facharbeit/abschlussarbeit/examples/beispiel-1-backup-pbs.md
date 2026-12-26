# Beispiel 1: Backup-Konzept mit Proxmox Backup Server

> **FIKTIVES LERNBEISPIEL.** Betrieb, Personen, Zahlen und Ergebnisse sind erfunden und dienen nur dazu, Aufbau, Tiefe und Begründungsstil zu zeigen. Nicht als eigene Projektinhalte übernehmen. Preise und Versionen sind Beispielwerte ohne Quellenprüfung.

**Themenfeld:** Virtualisierung, Backup und Recovery, Wirtschaftlichkeit · **Art:** B (IHK-Projekt)

## Steckbrief

| Feld | Inhalt |
|---|---|
| Betrieb | Fiktiver Maschinenbauzulieferer, 45 Mitarbeitende, eigene IT mit 2 Admins |
| Ausgangslage | 1 Proxmox-VE-Host mit 6 VMs (u. a. Fileserver, ERP-Datenbank, DC). Sicherung: wöchentlich manuelles `vzdump` auf eine USB-Festplatte, die im Serverraum bleibt. Kein dokumentierter Restore-Test. |
| Problem (belegt durch) | Letzte vollständige Sicherung im Schnitt 4 Tage alt (Auswertung der USB-Ordner); Sicherungsmedium am selben Ort wie der Server; Aufwand 2 h/Woche für den Admin (Projekttagebuch Admin). |
| Ziel | RPO ≤ 24 h, RTO ≤ 4 h für die ERP-VM; verschlüsselte Kopie außerhalb des Serverraums; Restore-Test nachgewiesen |
| Abgrenzung | Kein Umbau des Proxmox-Hosts, keine Client-Sicherung, keine Cloud-Lösung (Vorgabe Geschäftsführung) |

## Projektphasen (40 h)

Tabelle 1: Projektphasen

| Phase | h |
|---|---|
| Analyse (Ist, Anforderungen, Wirtschaftlichkeit) | 5 |
| Entwurf (Alternativen, NWA, Konzept, Testplan) | 7 |
| Umsetzung (PBS, Datastore, Jobs, Sync auf 2. Standort, Verschlüsselung) | 14 |
| Test (Restore-Tests, Ausfallszenario) | 5 |
| Übergabe (Einweisung, Admin-/Kundendoku) | 3 |
| Projektdokumentation | 6 |
| **Summe** | **40** |

## Auszug Entscheidung

Drei Alternativen bestanden die K.-o.-Prüfung (Unterstützung Proxmox VE, Verschlüsselung möglich, Budget ≤ 4.000 €). Die Gewichtung wurde mit dem Ausbilder vor der Bewertung festgelegt; Wiederherstellungszeit am höchsten, weil der Stillstand der ERP-VM laut Geschäftsführung das größte Risiko ist.

Tabelle 2: Nutzwertanalyse (Nachrechnung: `scripts/wirtschaftlichkeit.py nwa beispiel1-nwa.csv`)

| Kriterium | Gewicht | PBS | Veeam B&R | vzdump auf NAS |
|---|---|---|---|---|
| Wiederherstellungszeit | 30 % | 8 | 8 | 5 |
| Integration Proxmox VE | 25 % | 10 | 6 | 8 |
| Folgekosten (3 Jahre) | 20 % | 8 | 4 | 9 |
| Verschlüsselung/Unveränderbarkeit | 15 % | 8 | 9 | 3 |
| Bedienbarkeit | 10 % | 7 | 8 | 5 |
| **Nutzwert** | 100 % | **8,40** | **6,85** | **6,25** |

*Was gut ist:* Gewichtung begründet, Kriterien aus Anforderungen abgeleitet, Sieger hat nicht überall Höchstwerte. *Was sich hier hinterfragen lässt:* „Warum bekommt Veeam bei der Integration nur 6 Punkte?“ – die Begründung muss in der Doku stehen.

## Auszug Wirtschaftlichkeit

Tabelle 3: Projektkosten (Stundensätze laut fiktivem Betrieb)

| Posten | Rechnung | Betrag |
|---|---|---|
| Prüfling | 40 h × 15,00 € | 600,00 € |
| Mitarbeitende (Abnahme, Einweisung) | 4 h × 55,00 € | 220,00 € |
| Backup-Server (Angebot vom TT.MM.JJJJ) | | 2.890,00 € |
| **Summe** | | **3.710,00 €** |

Laufende Mehrkosten: Strom 60 W × 8.760 h × 0,32 €/kWh = 168,19 €/Jahr ≈ 14,02 €/Monat.
Einsparung: Admin-Aufwand von ca. 8 h auf 1 h pro Monat → 7 h × 55 € = 385 €/Monat.
Amortisation: 3.710 € / (385 € − 14,02 €) ≈ 10,0 Monate.

## Auszug Test

Tabelle 4: Testfälle (Auszug)

| Test-ID | Anforderung | Erwartet | Ergebnis | Nachweis |
|---|---|---|---|---|
| T03 | RTO ≤ 4 h ERP-VM | Vollständiger Restore der ERP-VM auf Testhost < 4 h, DB startet konsistent | 1 h 52 min, DB-Konsistenzprüfung ohne Fehler | Anlage A3, Abb. 7 |
| T05 | Verschlüsselung | Datastore am 2. Standort ohne Schlüssel nicht lesbar | Restore-Versuch ohne Schlüssel abgewiesen | Anlage A3, Abb. 8 |

## Was dieses Beispiel zeigt

- Problem mit Belegen statt „veraltet“.
- Ziele als RPO/RTO messbar, Tests direkt darauf bezogen.
- Snapshot ≠ Backup, RAID ≠ Backup werden im Konzept ausdrücklich behandelt (im Auszug nicht gezeigt).
- Mögliche Nachfragen (Übungsfragen, keine echten Prüfungsfragen): Unterschied inkrementell/differenziell und wie PBS dedupliziert; Schlüsselverwahrung; was bei Ransomware auf dem PVE-Host mit dem PBS passiert; Restore einzelner Dateien.
