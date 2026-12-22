# Projektantrag – betriebliche Projektarbeit FISI

> **Testfall – frei erfundenes Projekt, wird nicht eingereicht.** Betrieb, Personen, Mengen, Preise und Termine sind ausgedacht. **Diese Kopie enthält absichtlich falsche Summen, nur für die Bildschirmaufnahme.**

Antragsteller: Lukas Brenner (fiktiv) · Ausbildungsberuf: Fachinformatiker Fachrichtung Systemintegration · Prüfung: Sommer 2027 · Stand: 12.02.2027

## 1. Thema der Projektarbeit

Einführung einer automatisierten Windows-Installation und Softwareverteilung mit einer Pilotgruppe bei der Elsterwerk Metallbau GmbH

## 2. Geplanter Durchführungszeitraum

Beginn: 05.04.2027 · Ende: 30.04.2027

Ich führe das Projekt neben dem Tagesgeschäft durch. Deshalb verteilen sich die 40 Stunden auf vier Wochen.

## 3. Ausgangssituation

### 3.1 Unternehmensumfeld und Projektart

Die Elsterwerk Metallbau GmbH fertigt Treppen, Geländer und Stahlkonstruktionen. Sie hat 62 Beschäftigte an einem Standort im Raum Leipzig. Die IT-Abteilung besteht aus der IT-Leiterin, einem Administrator und mir als Auszubildendem. Es ist ein internes Projekt, Auftraggeberin ist die IT-Leiterin.

### 3.2 Ist-Zustand und Problem

Im Betrieb gibt es 48 PCs mit Windows 11 Pro, davon 41 Desktop-PCs und 7 Notebooks. Jeder neue PC wird mit einem USB-Stick von Hand installiert. Das dauert ungefähr 3 Stunden Arbeitszeit pro Gerät. Im Jahr kommen etwa 14 Installationen zusammen, 12 für neue PCs und 2 nach Defekten.

Auch Updates der Programme werden an jedem PC einzeln eingespielt. Dafür braucht die IT-Abteilung ungefähr 5 Stunden im Monat, trotzdem bleiben Lücken. Bei einer Zählung im Januar 2027 hatten nur 31 der 48 PCs bei allen fünf Standardprogrammen den aktuellen Stand. Veraltete Programme sind ein Sicherheitsrisiko. Außerdem sind die PCs unterschiedlich eingerichtet, das macht die Fehlersuche schwer.

Nutzer der Lösung sind die 3 Personen der IT-Abteilung. Sie wollen PCs ohne viel Handarbeit installieren und an einer Stelle sehen, welcher PC welchen Stand hat. Die Beschäftigten an den PCs sollen bei der Arbeit nicht durch Installationen gestört werden.

### 3.3 Abgrenzung

Zum Projekt gehört: Auswahl und Einrichtung der Lösung, automatische Installation von Windows 11, fünf Softwarepakete (Mozilla Firefox ESR, 7-Zip, LibreOffice, PDF24 Creator, DWG TrueView), Einbindung einer Pilotgruppe mit 8 PCs (3 Neuinstallationen und 5 bereits genutzte PCs), Test, Dokumentation und Einweisung.

Nicht Bestandteil ist: die Einbindung der übrigen 40 PCs, die Verteilung der CAD- und ERP-Software, Windows-Updates, Smartphones, die Steuerrechner der Maschinen und die Beschaffung neuer PCs. Die übrigen 40 PCs bindet der Administrator nach dem Projekt mit meiner Anleitung ein.

### 3.4 Schnittstellen

- Personell: IT-Leiterin (Auftraggeberin, Freigaben, Abnahme), Administrator (Einweisung, späterer Betrieb), 5 Beschäftigte, deren PCs zur Pilotgruppe gehören (Rückmeldung)
- Technisch: vorhandener Virtualisierungsserver, DHCP- und DNS-Server unter Windows Server 2022, Active Directory, Netzwerk-Switches, UEFI der PCs
- Organisatorisch: Freigabe von Änderungen am Netzwerk durch die IT-Leiterin, Installationen an genutzten PCs nur nach 16:00 Uhr, Information der betroffenen Beschäftigten

## 4. Projektziel

### 4.1 Projektgegenstand

Am Ende gibt es eine zentrale Lösung, die Windows 11 automatisch installiert und fünf Standardprogramme verteilt. Die IT-Abteilung steuert die Installationen in einer Oberfläche und sieht dort für die 8 PCs der Pilotgruppe den Softwarestand.

### 4.2 Quantitative Ziele (Ausgangswert → Zielwert)

- Arbeitszeit für eine PC-Installation: ca. 3 Stunden → höchstens 45 Minuten, gemessen an 3 PCs
- Automatisch verteilte Standardprogramme: 0 → 5
- PCs der Pilotgruppe mit aktuellem Stand aller fünf Programme: 8 von 8
- Zentral sichtbarer Softwarestand: 0 → 8 PCs
- Erwarteter Aufwand für Updates nach Einbindung aller 48 PCs: ca. 5 Stunden → ca. 1 Stunde im Monat (Prognose, im Projekt nicht messbar)

### 4.3 Qualitative Ziele

Alle PCs der Pilotgruppe sind gleich eingerichtet, das prüfe ich mit einer Soll-Liste. Der Administrator kann nach der Anleitung selbst einen PC installieren und ein Paket aktualisieren. Eine fehlerhafte Softwareversion kann wieder durch die vorherige ersetzt werden, das teste ich an einem Paket.

### 4.4 Alternativen

Verglichen werden opsi, Microsoft Intune und die bisherige Installation von Hand. Kriterien sind Kosten, Funktionsumfang, Sicherheit, Einrichtungsaufwand, Bedienung und Datenhaltung. Die Entscheidung treffe ich mit einer Nutzwertanalyse und stimme sie mit der IT-Leiterin ab. Die vorhandenen Gruppenrichtlinien reichen allein nicht aus, weil sie kein Windows installieren und keine Übersicht über den Softwarestand liefern.

### 4.5 Wirtschaftlichkeit

Ich erstelle eine Kosten-Nutzen-Betrachtung mit Projektkosten, laufenden Kosten und Amortisationsdauer. Geplant sind 1.866 € ohne Lizenzkosten. Darin sind 240 € für eine SSD enthalten, auf der Windows-Abbilder und Softwarepakete liegen sollen, und 480 € für die spätere Einbindung der übrigen 40 PCs. Der Rest sind interne Personalkosten. Lizenzkosten der verglichenen Lösungen prüfe ich im Produktvergleich und rechne sie dann mit ein. Sobald alle 48 PCs eingebunden sind, erwarte ich eine Zeitersparnis von ungefähr 79,5 Stunden im Jahr.

### 4.6 Sicherheit und Datenschutz

Die Lösung kann auf allen eingebundenen PCs Software installieren. Die Verwaltungsoberfläche ist deshalb nur für die IT-Abteilung und nur verschlüsselt erreichbar. Im Konzept kläre ich, wie eine Installation über das Netzwerk abgesichert wird, ob sie mit aktivem Secure Boot möglich ist und was das kostet. Pakete werden vor der Verteilung an einem Test-PC geprüft. Erfasst werden nur Daten zu Hardware und installierter Software, kein Verhalten der Beschäftigten.

## 5. Projektphasen mit Zeitplanung

| Phase | Tätigkeiten | Stunden |
|---|---|---|
| Analyse | Ist-Aufnahme mit Zeitmessung (2 h), Anforderungen und Abnahmekriterien (2 h) | 4 |
| Konzept | Produktvergleich und Nutzwertanalyse (3 h), Wirtschaftlichkeit (1 h), Soll-Konzept (2 h), Testplan (1 h) | 7 |
| Umsetzung | Verteilserver installieren (3 h), DHCP und Netzwerkstart einrichten (1 h), Windows-Installation mit Treibern vorbereiten (4 h), fünf Softwarepakete erstellen (3 h), Pilotgruppe einbinden (2 h) | 14 |
| Test und Qualitätssicherung | Testfälle mit Zeitmessung an 3 PCs durchführen und protokollieren (3 h), Fehler beheben (1 h) | 4 |
| Übergabe | Kunden- und Administratordokumentation (3 h), Einweisung und Abnahme (1 h) | 4 |
| Projektdokumentation | Textteil und Anlagen (7 h) | 7 |
| Puffer | Reserve innerhalb des Rahmens (1 h) | 1 |
| **Summe** | | **42** |

Die Stunden der Umsetzung sind für eine Lösung mit eigenem Server geplant. Fällt die Entscheidung im Konzept anders aus, passe ich die Teilaufgaben an und begründe das in der Dokumentation.

## 6. Anlagen

Zeitmessung der Ist-Aufnahme, Nutzwertanalyse, Kostenrechnung, Netzplan, Auszüge aus Konfiguration und Paketskript, Testprotokoll, Abnahmeprotokoll. Als eigene Teile füge ich die Kundendokumentation (Bedienung der Oberfläche für die IT-Abteilung und Hinweise für die Beschäftigten) und die Administratordokumentation (Aufbau, Betrieb, Sicherung, Fehlerbehebung) bei.

## 7. Präsentationsmittel

Eigener Laptop, Beamer der Prüfungsstelle, Handout. Die automatische Installation zeige ich als vorher aufgenommenes Video, einen Internetzugang brauche ich nicht.

## 8. Hinweis auf Eigenleistung

Analyse, Auswahl, Installation, Paketerstellung, Tests und Dokumentation mache ich selbst. Die IT-Leiterin gibt Änderungen am Netzwerk frei und nimmt das Projekt ab. Der Administrator nimmt an der Einweisung teil und stellt den Platz auf dem Virtualisierungsserver bereit. KI nutze ich als Hilfsmittel, zum Beispiel für Recherche und Textkorrektur, und kennzeichne das in der Projektdokumentation.
