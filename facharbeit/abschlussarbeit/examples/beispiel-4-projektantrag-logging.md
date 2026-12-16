# Beispiel 4: Projektantrag nach Leipziger Prüfermaßstab – zentrale Protokollierung

> **FIKTIVES LERNBEISPIEL.** Betrieb, Kunde, Personen, Zahlen und Zeitraum sind erfunden. Das Beispiel zeigt Aufbau und Tiefe eines Antrags, der die häufigen Beanstandungen aus `references/antragspruefung-leipzig.md` vermeidet. Nicht als eigene Projektinhalte übernehmen. Feldnamen und Reihenfolge sind aus Prüfer-Checkliste und echten Anträgen erschlossen; im Portal gelten dessen Felder.

**Themenfeld:** Monitoring, Log-Management, IT-Sicherheit · **Art:** B (IHK-Projektantrag)

## 1. Thema der Projektarbeit

Konzeption und Einführung einer zentralen Protokollierung mit Alarmierung für die Muster-Kanzlei GmbH (extern, Kundenprojekt)

## 2. Geplanter Durchführungszeitraum

Beginn: 01.10.2027 (nach Genehmigung) · Ende: 12.11.2027

## 3. Ausgangssituation

**Unternehmensumfeld.** Die Beispiel-IT GmbH (Systemhaus, Leipzig, 11 Mitarbeitende) betreut die Muster-Kanzlei GmbH (Name anonymisiert) als externer Dienstleister. Das Projekt ist ein **externes Kundenprojekt**; Personalkosten werden mit dem internen Verrechnungssatz angesetzt, der Nutzen entsteht beim Kunden.

**Ist-Zustand.** Die Kanzlei betreibt 6 Server (2 Windows-Server mit Active Directory und Dateidienst, 3 Linux-VMs, 1 Firewall) für 24 Arbeitsplätze. Ereignisprotokolle liegen lokal auf den Systemen. Bei Störungen müssen Administratoren sich einzeln anmelden und Logs suchen; im Durchschnitt der letzten drei Monate waren das laut Ticketsystem 7 Fälle pro Monat mit durchschnittlich ca. 50 Minuten Suchaufwand. Fehlgeschlagene Anmeldungen am VPN werden nicht ausgewertet.

**Problem.** Sicherheitsrelevante Ereignisse fallen erst bei Nutzerbeschwerden auf; Nachweise für Änderungen und Anmeldungen sind nicht zentral verfügbar.

**Zielgruppe.** Administratoren der Beispiel-IT GmbH (Betrieb); Kanzleileitung (Berichte, Abnahme).

**Projektabgrenzung.** Nicht Bestandteil sind: Beschaffung neuer Hardware, Umbau der Firewall-Regeln, Einführung eines SIEM mit Korrelationsregeln, Archivierung nach Aufbewahrungsfristen.

**Schnittstellen.**
- Personell: Projektbetreuer (Beispiel-IT), IT-Ansprechpartner der Kanzlei, Datenschutzbeauftragter der Kanzlei (Freigabe der erfassten Logarten).
- Technisch: Windows Event Forwarding bzw. Agent auf den Servern, Syslog der Firewall, vorhandene VM-Umgebung als Zielplattform.
- Organisatorisch: Wartungsfenster am Wochenende, Freigabe durch Kanzleileitung.

## 4. Projektziel

**Gegenstand.** Ein zentraler Protokollserver, der Ereignisse der 6 Systeme sammelt, durchsuchbar macht und bei definierten Ereignissen alarmiert, samt Betriebs- und Kundendokumentation.

**Quantitative Kriterien**
- Alle 6 Systeme liefern Logs; Verzögerung bis zur Suchbarkeit unter 60 Sekunden.
- Suchaufwand je Störung von durchschnittlich ca. 50 Minuten auf unter 10 Minuten, gemessen im Test an drei nachgestellten Störungsfällen.
- Mindestens 4 definierte Alarme (z. B. mehr als 5 fehlgeschlagene Anmeldungen in 5 Minuten) lösen im Test eine Benachrichtigung aus.

**Qualitative Kriterien.** Nachvollziehbare Konfiguration, begründete Auswahl, verständliche Kundendokumentation für die Kanzleileitung.

**Alternativbetrachtung.** Verglichen werden mindestens drei Wege: Graylog, Elastic Stack, Windows Event Forwarding mit Bordmitteln. Kriterien u. a. Betriebsaufwand, Ressourcenbedarf, Alarmierung, Lizenzmodell, Know-how im Haus. Die Entscheidung erfolgt per Nutzwertanalyse. Begründet wird auch, warum die vorhandene Einzelauswertung (manuell per RDP/SSH) nicht genügt.

**Wirtschaftlichkeit.** Kosten-Nutzen-Betrachtung mit Projektkosten, laufenden Kosten (Betrieb, Speicher), eingesparter Suchzeit und Amortisationsdauer; Annahmen werden offengelegt. Neben der Zeitersparnis werden qualitative Nutzen benannt (Nachweisbarkeit von Anmeldungen und Änderungen, frühere Erkennung sicherheitsrelevanter Ereignisse) und die Amortisation ehrlich ausgewiesen, auch wenn sie lang ausfällt. Das Projekt wird als externes Kundenprojekt gerechnet: Kosten mit dem internen Verrechnungssatz, Nutzen auf Seiten der Kanzlei, getrennt dargestellt.

**Eigenleistung.** Analyse, Variantenvergleich, Konzept, Umsetzung, Test und Dokumentation führe ich selbst durch; der Projektbetreuer gibt Konzept und Abnahme fachlich frei, ein Kollege unterstützt bei der Firewall-Syslog-Freigabe.

**Sicherheit und Datenschutz.** Übertragung verschlüsselt, Zugriff nur für Administratoren, personenbezogene Logdaten nach Abstimmung mit dem Datenschutzbeauftragten der Kanzlei.

## 5. Projektphasen mit Zeitplanung

| Phase | Tätigkeiten | Stunden |
|---|---|---|
| Analyse | Ist-Aufnahme der 6 Systeme, Logarten, Anforderungen und Abnahmekriterien mit der Kanzlei | 5 |
| Konzept | Alternativen, Nutzwertanalyse, Wirtschaftlichkeit, Entscheidung | 7 |
| Detailplanung | Architektur, Mengengerüst (Logvolumen), Alarmkatalog, Testplan | 3 |
| Umsetzung | Server aufsetzen, Anbindung der 6 Systeme, Dashboards, Alarme | 11 |
| Test und Qualitätssicherung | Testfälle gegen die Kriterien aus Abschnitt 4, Testprotokoll | 5 |
| Übergabe | Einweisung, Kunden- und Administratordokumentation (Betrieb, Alarmkatalog, Wiederherstellung), Abnahmeprotokoll | 3 |
| Projektdokumentation | Textteil, Anlagen, Soll-Ist-Vergleich | 4 |
| Puffer | Reserve für Abstimmungen und Nacharbeiten | 2 |
| **Summe** | | **40** |

## 6. Anlagen

- Testprotokoll mit Soll-/Ist-Ergebnis je Testfall
- Netzplan und Architekturübersicht
- Nutzwertanalyse und Kostenrechnung
- Kundendokumentation (Kanzleileitung) und Administratordokumentation (Betrieb)
- Abnahmeprotokoll

## 7. Präsentationsmittel

Eigener Laptop mit HDMI-Anschluss, Beamer oder Monitor der Prüfung, Präsentation als PDF; Demo der Dashboards als vorab aufgezeichnetes Video (kein Internetzugang vorausgesetzt), ggf. Handout für die Prüfer.
