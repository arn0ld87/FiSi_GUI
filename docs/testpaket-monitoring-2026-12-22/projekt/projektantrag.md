# Projektantrag – betriebliche Projektarbeit FISI

> **Testfall – frei erfundenes Projekt, wird nicht eingereicht.** Betrieb, Personen, Mengen, Preise und Termine sind ausgedacht.

Antragsteller: Jonas Reuter (fiktiv) · Ausbildungsberuf: Fachinformatiker Fachrichtung Systemintegration · Prüfung: Sommer 2027 · Stand: 10.02.2027

## 1. Thema der Projektarbeit

Einführung einer zentralen Überwachung der Server- und Netzwerkinfrastruktur bei der Mühlgrund Verpackungen GmbH

## 2. Geplanter Durchführungszeitraum

Beginn: 05.04.2027 · Ende: 07.05.2027

Das Projekt wird neben dem Tagesgeschäft durchgeführt, deshalb sind die 40 Stunden auf knapp fünf Wochen verteilt.

## 3. Ausgangssituation

### 3.1 Unternehmensumfeld und Projektart

Die Mühlgrund Verpackungen GmbH stellt Kartonverpackungen her und hat 85 Beschäftigte an einem Standort im Raum Leipzig. 52 davon arbeiten an einem PC-Arbeitsplatz. Die IT-Abteilung besteht aus dem IT-Leiter, einer Administratorin und mir als Auszubildendem. Es handelt sich um ein internes Projekt, Auftraggeber ist der IT-Leiter.

### 3.2 Ist-Zustand und Problem

Im Betrieb laufen 2 Hyper-V-Hosts mit 9 virtuellen Servern, dazu kommen 1 Firewall, 6 Switches, 8 Access Points, 1 NAS für die Datensicherung und 2 USV-Anlagen. Zusammen sind das 29 Systeme. Eine zentrale Überwachung gibt es nicht. Störungen werden meistens erst bemerkt, wenn sich Anwender telefonisch melden.

Im November 2026 ist die Datenplatte des ERP-Servers vollgelaufen. Der Versand konnte dadurch 3,5 Stunden lang keine Lieferscheine drucken. Eine Warnung vorher gab es nicht. Außerdem kontrolliert die IT-Abteilung freie Plattenplätze und die Datensicherung von Hand. Für Störungssuche und Kontrollen werden zusammen ungefähr 7 Stunden im Monat gebraucht.

Nutzer der Lösung sind die 3 Personen der IT-Abteilung. Sie brauchen eine Übersicht über alle Systeme und eine Meldung, bevor die Anwender anrufen.

### 3.3 Abgrenzung

Zum Projekt gehört: Auswahl der Software, Installation des Überwachungsservers, Einbindung der 29 Systeme, Einrichtung der Alarmierung, Test, Dokumentation und Einweisung.

Nicht Bestandteil ist: die Überwachung der Arbeitsplatzrechner und der Produktionsmaschinen, eine zentrale Auswertung von Logdateien, eine Rufbereitschaft und die Behebung von Altlasten, die durch die Überwachung gefunden werden.

### 3.4 Schnittstellen

- Personell: IT-Leiter (Auftraggeber, Abnahme), Administratorin (Einweisung, Rückfragen), Versandleitung (Anforderungen aus Sicht der Anwender)
- Technisch: Hyper-V, Windows-Server, Switches, Firewall, Access Points, NAS, USV, interner Mailserver, Mobilfunk für SMS
- Organisatorisch: Freigabe der Firewallregeln durch den IT-Leiter, Tests mit Abschaltung nur nach 16:00 Uhr

## 4. Projektziel

### 4.1 Projektgegenstand

Am Ende steht ein eigener Überwachungsserver im Netzwerk, der den Zustand aller 29 Systeme in einer Weboberfläche anzeigt. Bei Ausfällen und bei knappem Speicherplatz benachrichtigt er die IT-Abteilung automatisch per E-Mail und bei kritischen Systemen zusätzlich per SMS.

### 4.2 Quantitative Ziele (Ausgangswert → Zielwert)

- Überwachte Systeme: 0 → 29
- Zeit bis zur Meldung eines Ausfalls: bisher zufällig durch Anruf → höchstens 5 Minuten
- Alarm per SMS: keiner → bei jedem Ausfall eines kritischen Systems
- Warnung bei Speicherplatz: keine → ab 80 % Belegung, kritisch ab 90 %
- Aufwand für Störungssuche und Kontrollen: ca. 7 Stunden → ca. 1,5 Stunden im Monat

### 4.3 Qualitative Ziele

Die Übersicht soll auch für die Administratorin ohne lange Einarbeitung verständlich sein. Neue Systeme sollen nach der Anleitung selbst aufgenommen werden können.

### 4.4 Alternativen

Verglichen werden Checkmk Raw, Zabbix und PRTG. Kriterien sind Kosten, Einrichtungsaufwand, Unterstützung der vorhandenen Geräte, Alarmierung und Einarbeitung. Die Entscheidung erfolgt mit einer Nutzwertanalyse. Die Bordmittel der einzelnen Geräte reichen nicht aus, weil jedes System seine eigene Oberfläche hat und niemand 29 Oberflächen täglich kontrolliert.

### 4.5 Wirtschaftlichkeit

Es wird eine Kosten-Nutzen-Betrachtung mit Projektkosten, laufenden Kosten und Amortisationsdauer erstellt. Geplant sind Sachkosten von 1.400 € für einen Mini-Server und ein SMS-Gateway.

### 4.6 Sicherheit und Datenschutz

Die Abfrage erfolgt verschlüsselt (SNMPv3 bzw. TLS) und nur aus dem Management-Netz. Es werden nur technische Zustände der Systeme erfasst, keine Daten über das Verhalten einzelner Beschäftigter.

## 5. Projektphasen mit Zeitplanung

| Phase | Tätigkeiten | Stunden |
|---|---|---|
| Analyse | Ist-Aufnahme (2 h), Anforderungen (2 h), Abnahmekriterien (1 h) | 5 |
| Konzept | Produktvergleich und Nutzwertanalyse (3 h), Wirtschaftlichkeit (1 h), Soll-Konzept mit Alarmierung (2 h) | 6 |
| Umsetzung | Server installieren (3 h), Netzwerkgeräte einbinden (4 h), Agenten auf den Servern (3 h), Alarmierung (2 h) | 12 |
| Test und Qualitätssicherung | Testfälle durchführen (3 h), Fehler beheben und Testprotokoll (2 h) | 5 |
| Übergabe | Kunden- und Administratordokumentation (2 h), Einweisung und Abnahme (1 h) | 3 |
| Projektdokumentation | Textteil und Anlagen (8 h) | 8 |
| Puffer | Reserve innerhalb des Rahmens (1 h) | 1 |
| **Summe** | | **40** |

## 6. Anlagen

Testprotokoll, Nutzwertanalyse, Konfigurationsauszüge, Abnahmeprotokoll, Systemliste, Kundendokumentation und Administratordokumentation.

## 7. Präsentationsmittel

Eigener Laptop, Beamer der Prüfungsstelle, Handout. Die Vorführung der Weboberfläche wird vorher als Video aufgezeichnet, ein Internetzugang wird nicht benötigt.

## 8. Hinweis auf Eigenleistung

Analyse, Auswahl, Installation, Konfiguration, Test und Dokumentation führe ich selbst durch. Die Firewallregeln werden nach meiner Vorgabe vom IT-Leiter freigegeben. Die Administratorin nimmt an der Einweisung teil.
