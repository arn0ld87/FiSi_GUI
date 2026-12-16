# Projektantrag – betriebliche Projektarbeit FISI

> **Probelauf – frei erfundenes Projekt, wird nicht eingereicht.** Betrieb, Kunde, Personen, Mengen, Preise und Termine sind fiktiv (Freigabe des Prüflings vom 09.12.2026, Grundlage `projektrahmen.md`). Alle Zahlen in diesem Antrag sind Planannahmen des Probelaufs. Technische Aussagen zu Normen und Produkten sind davon ausgenommen und tragen bei Bedarf einen Quellenmarker.
>
> Feldreihenfolge nach der Prüfer-Checkliste der IHK zu Leipzig (NV bis zum Abgleich mit dem Online-Portal).

## 1. Thema der Projektarbeit

Konzeption und Pilotierung einer portbasierten Netzzugangskontrolle nach IEEE 802.1X mit dynamischer VLAN-Zuweisung am Standort Plagwitz einer Steuerberatungskanzlei

## 2. Geplanter Durchführungszeitraum

Beginn: 01.03.2027 · Ende: 26.03.2027 (fiktiv)

Umsetzungsarbeiten an den Switches erfolgen nur im Wartungsfenster des Kunden (samstags 08:00 bis 14:00 Uhr). Im Zeitraum liegen drei Wartungsfenster: 06.03., 13.03. und 20.03.2027.

[[PRÜFEN: Der Zeitraum beginnt vor dem Ende der Themenbestätigung der Sommerprüfung (31.03.) und vor dem Leipziger Durchführungszeitraum (01.04.–15.05.). Die Arbeit darf erst nach Genehmigung beginnen. Für Umschüler sind die Termine nicht verifiziert; Zeitraum mit Bildungsträger bzw. IHK klären.]]

## 3. Ausgangssituation

### 3.1 Unternehmensumfeld und Projektart

Die Nordlicht IT-Service GmbH ist ein IT-Dienstleister in Leipzig mit 18 Beschäftigten. Das Projekt ist ein **externer Kundenauftrag**: Auftraggeber ist die Steuerberatung Kranich & Partner mbB mit 64 Beschäftigten an zwei Leipziger Standorten (Zentrum und Plagwitz). Freigaben erteilt die Kanzleileitung; fachlicher Ansprechpartner ist der interne IT-Verantwortliche des Kunden (0,5 Stelle). Projektbetreuer im Ausbildungsbetrieb ist der Teamleiter Netzwerk. Der Prüfling ist Umschüler zum Fachinformatiker Systemintegration.

Künftige Nutzer sind die Beschäftigten am Standort Plagwitz, deren Geräte sich künftig selbst am Netz anmelden, und der IT-Verantwortliche, der Geräte aufnimmt und den Betrieb übernimmt. Mandanten und Besucher erhalten an kabelgebundenen Dosen nur noch Gastzugang.

### 3.2 Ist-Zustand und Problem

Mengengerüst (fiktiv):

| Bereich | Gesamt | davon Plagwitz |
|---|---|---|
| Access-Switches (ein Hersteller, 802.1X-fähig, Firmware aktuell) | 14 | 5 |
| Windows-11-Notebooks, domänengebunden | 78 | 24 |
| Drucker / Multifunktionsgeräte | 12 | 4 |
| IP-Telefone | 22 | 8 |
| Konferenzraumsysteme | 6 | 2 |
| Zeiterfassungsterminals | 3 | 0 |
| **Endgeräte gesamt** | **121** | **38** |

Dazu kommen je Standort zwei Core-Switches und ein Firewall-Cluster; die Standorte sind per IPsec gekoppelt. Verzeichnisdienst ist Active Directory mit zwei Domänencontrollern unter Windows Server 2022; eine eigene Zertifizierungsstelle gibt es nicht. Auf zwei Virtualisierungshosts sind Ressourcen für zwei kleine VMs frei.

Die Ports sind heute mit Port-Security und fest eingetragenen MAC-Adressen geschützt. Es gibt vier VLANs (Büro, Drucker, Telefonie, Gäste); das Gäste-VLAN wird von Hand auf einzelne Ports geschaltet.

Probleme:

- **Sicherheit:** Bei einer Begehung im Oktober 2026 war ein privates Notebook eines Mandanten an einer Besprechungsraumdose im Büro-VLAN angeschlossen. Der MAC-Filter verhindert das nur, wenn der Port gepflegt ist, und eine MAC-Adresse lässt sich fälschen. Die Kanzleileitung verlangt eine Zugangskontrolle; der Cyberversicherer fragt im Fragebogen 2027 danach.
- **Aufwand (beide Standorte, fiktiv):** Umzüge und Gerätetausch erzeugen im Mittel 9 Tickets im Monat zu je 25 Minuten für Portfreischaltung und MAC-Pflege (3,75 h/Monat). Gastzugänge verursachen 6 Vorgänge im Monat zu je 15 Minuten (1,5 h/Monat). Welcher Anteil auf Plagwitz entfällt, wird in der Analyse ermittelt [[OFFEN: Anteil Plagwitz]].

### 3.3 Abgrenzung

Zum Projekt gehört: Analyse, Variantenvergleich und Entscheidung für den RADIUS-Server und das Authentifizierungsverfahren, Aufbau des RADIUS-Servers, Konfiguration der 5 Access-Switches am Standort Plagwitz, Anbindung der 38 Endgeräte dort einschließlich Rückfallverfahren für Geräte ohne 802.1X, Tests, Administratordokumentation, Einweisung und Abnahme.

Nicht Bestandteil ist:

- Ausrollen am Standort Zentrum (9 Switches, 83 Endgeräte); das Projekt liefert dafür den erprobten Ablauf als Grundlage,
- WLAN,
- Beschaffung neuer Switches,
- Aufbau einer vollständigen PKI-Betriebsorganisation (Rollen, Sperrprozesse, Lebenszyklus für alle Standorte). Wird EAP-TLS gewählt, gehört nur die für den Piloten nötige Zertifikatsausgabe zum Projekt [[OFFEN: Umfang der Zertifikatsausgabe im Piloten]].

### 3.4 Schnittstellen

- Personell: Kanzleileitung (Freigabe der Variante, Abnahme), IT-Verantwortlicher des Kunden (Ist-Aufnahme, Gerätelisten, Einweisung, späterer Betrieb), Teamleiter Netzwerk (Projektbetreuung) [[OFFEN: weitere Beteiligte, z. B. Freigabe der Switch-Änderungen]].
- Technisch: Access- und Core-Switches in Plagwitz, Active Directory und Domänencontroller, Virtualisierungshosts, Firewall-Cluster (Trennung des Gäste-VLANs von internen Netzen), Gruppenrichtlinien für die Notebooks, Standortkopplung per IPsec (RADIUS-Verkehr zwischen Standorten, falls der Server im Zentrum steht).
- Organisatorisch: Wartungsfenster samstags 08:00 bis 14:00 Uhr, Freigabe der Variante durch die Kanzleileitung vor der Umsetzung, Sachkostenbudget des Kunden von 2.500 € (fiktiv), Abstimmung zur Protokollierung personenbezogener Daten.

## 4. Projektziel

### 4.1 Projektgegenstand

Am Ende ist am Standort Plagwitz an allen kabelgebundenen Access-Ports eine Zugangskontrolle nach IEEE 802.1X in Betrieb: Ein RADIUS-Server prüft jedes angeschlossene Gerät und weist ihm sein VLAN zu, unbekannte Geräte landen im Gäste-VLAN. Der IT-Verantwortliche des Kunden betreibt die Lösung mit einer Administratordokumentation und kann sie je Switch zurückbauen.

### 4.2 Quantitative Ziele (Ausgangswert → Zielwert)

| Nr. | Anforderung (Muss) | Ausgangswert | Zielwert | Prüfung |
|---|---|---|---|---|
| A1 | Notebooks authentifizieren sich ohne Benutzereingriff | Zugang über MAC-Eintrag | 24 von 24 Notebooks im Büro-VLAN ohne Eingabe | Testfall je Gerät |
| A2 | Rückfallverfahren für Geräte ohne 802.1X | MAC-Eintrag von Hand je Port | 14 von 14 Druckern, Telefonen und Konferenzsystemen im richtigen VLAN, je nach Gerät per 802.1X oder Rückfallverfahren [[OFFEN: 802.1X-Fähigkeit je Gerätetyp]] | Testfall je Gerät |
| A3 | Unbekannte Geräte im Gäste-VLAN ohne Zugriff auf interne Netze | Gäste-VLAN von Hand geschaltet | Testgerät erhält Gäste-VLAN, Zugriffe auf interne Netze werden blockiert | Testfall mit Verbindungsversuchen |
| A4 | Rückbau je Switch | – | unter 15 Minuten | Rückbau an einem Switch mit Zeitmessung |

Ob der Ticket- und Gastaufwand sinkt, zeigt sich erst im Betrieb; der Antrag setzt dafür keinen Zielwert. Messwerte des Piloten (Anmeldedauer, Fehlerquote, Rückbauzeit) entstehen in der Durchführung [[NACHWEIS: Testprotokoll]].

### 4.3 Qualitative Ziele

- Nachvollziehbare Entscheidung für Produkt und Verfahren über eine gewichtete Nutzwertanalyse.
- Die Administratordokumentation versetzt den IT-Verantwortlichen in die Lage, neue Geräte aufzunehmen, Fehler einzugrenzen und einen Switch zurückzubauen.
- Der Ablauf des Piloten ist so beschrieben, dass er auf den Standort Zentrum übertragbar ist.

### 4.4 Alternativen

Verglichen werden drei Umsetzungsvarianten für den RADIUS-Server:

1. Windows NPS auf einem vorhandenen Server,
2. FreeRADIUS auf einer neuen Linux-VM,
3. PacketFence als Appliance-VM.

Kriterien: Erfüllung der Muss-Anforderungen A1 bis A4, Anbindung an Active Directory, Aufwand für Aufbau und Betrieb durch einen IT-Verantwortlichen mit 0,5 Stelle, Kosten im Rahmen des Sachkostenbudgets, Ausfallsicherheit, Übertragbarkeit auf den Standort Zentrum [[OFFEN: Gewichtung – entsteht in der Arbeit]].

Zusätzlich wird das Authentifizierungsverfahren entschieden: EAP-TLS mit Gerätezertifikaten oder PEAP-MSCHAPv2. Kriterien sind die Sicherheit, der Zertifikatsbedarf ohne vorhandene Zertifizierungsstelle und die Anmeldung ohne Benutzereingriff. [[PRÜFEN: Ob die unter Windows 11 standardmäßig aktive Credential Guard die Anmeldung mit PEAP-MSCHAPv2 einschränkt, wird im Vergleich geprüft.]] [[QUELLE: Microsoft-Dokumentation zu Credential Guard und 802.1X]]

Die vorhandene Port-Security genügt nicht, weil sie nur MAC-Adressen prüft, jede Änderung von Hand erfordert und keine dynamische VLAN-Zuweisung bietet.

### 4.5 Wirtschaftlichkeit

Das Projekt wird als externer Auftrag betrachtet (alle Sätze fiktiv):

- Projektkosten intern: Prüfling 40 h × 15 €/h = 600 €, dazu Stunden der Fachkraft für Betreuung und Abnahme zu 55 €/h [[OFFEN: Fachkraftstunden]].
- Preis gegenüber dem Kunden: Verrechnungssatz 95 €/h für Betriebstätigkeiten, dazu die Sachkosten der gewählten Variante innerhalb des Budgets von 2.500 €.
- Laufende Kosten je Variante (Lizenzen, Wartung, Betriebsaufwand) [[OFFEN: entsteht im Variantenvergleich]].
- Nutzen: wegfallende Portpflege bei Umzügen und Gerätetausch sowie wegfallende Handschaltung von Gastzugängen (heute 5,25 h/Monat an beiden Standorten). Daraus wird eine Amortisationsrechnung erstellt.

Der Haupttreiber ist die Sicherheitsanforderung der Kanzleileitung und des Cyberversicherers, nicht die Zeitersparnis. Die Doku stellt beide Seiten getrennt dar.

### 4.6 Sicherheit und Datenschutz

- Das Projekt schließt eine Schwachstelle: Fremdgeräte erhalten an kabelgebundenen Ports keinen Zugang mehr zu internen Netzen.
- Das Rückfallverfahren für Geräte ohne 802.1X beruht auf MAC-Adressen und bleibt damit eine bekannte Schwachstelle; die Doku bewertet sie und schränkt diese Geräte auf ihr VLAN ein.
- Das Verhalten bei Ausfall des RADIUS-Servers wird in der Detailplanung festgelegt und getestet.
- RADIUS-Protokolle enthalten Geräte- und Benutzernamen sowie MAC-Adressen. Umfang und Aufbewahrungsdauer der Protokollierung werden mit der Kanzleileitung abgestimmt.

## 5. Projektphasen mit Zeitplanung

| Phase / Teilaufgabe | Tätigkeiten | Stunden |
|---|---|---|
| **1 Analyse** | | **5** |
| | 1.1 Ist-Aufnahme Plagwitz: Switches, Portbelegung, VLANs, 802.1X-Fähigkeit der 38 Endgeräte | 2 |
| | 1.2 Anforderungen und Abnahmekriterien mit Kanzleileitung und IT-Verantwortlichem abstimmen | 1,5 |
| | 1.3 Ticket- und Gastaufwand für Plagwitz auswerten | 0,5 |
| | 1.4 Schwachstellen des bisherigen Portschutzes bewerten | 1 |
| **2 Konzept** | | **6,5** |
| | 2.1 Variantenvergleich NPS, FreeRADIUS, PacketFence mit Nutzwertanalyse | 2,5 |
| | 2.2 Vergleich EAP-TLS und PEAP-MSCHAPv2, Zertifikatsbedarf | 1,5 |
| | 2.3 Wirtschaftlichkeitsbetrachtung mit Amortisation | 1,5 |
| | 2.4 Entscheidungsvorlage, Freigabe durch die Kanzleileitung | 1 |
| **3 Detailplanung** | | **4** |
| | 3.1 Soll-Konzept: VLAN-Zuweisung, Gäste-VLAN, Rückfallverfahren, Verhalten bei RADIUS-Ausfall | 1,5 |
| | 3.2 Umstellungs- und Rückbauplan je Switch für die Wartungsfenster | 1 |
| | 3.3 Testplan mit Testfällen zu A1 bis A4 | 1,5 |
| **4 Umsetzung** | | **10** |
| | 4.1 RADIUS-Server bereitstellen und an Active Directory anbinden | 2,5 |
| | 4.2 Zertifikate für das gewählte Verfahren einrichten | 2 |
| | 4.3 Richtlinien für VLAN-Zuweisung, Rückfallverfahren und Gäste-VLAN | 1,5 |
| | 4.4 Gruppenrichtlinie für die kabelgebundene Anmeldung der Notebooks | 1 |
| | 4.5 Konfiguration der 5 Access-Switches in den Wartungsfenstern | 3 |
| **5 Test und Qualitätssicherung** | | **5** |
| | 5.1 Testfälle A1 bis A3 an allen Gerätegruppen | 2,5 |
| | 5.2 Rückbautest an einem Switch mit Zeitmessung (A4) | 1 |
| | 5.3 Fehlerbehebung, Testprotokoll | 1,5 |
| **6 Übergabe** | | **3,5** |
| | 6.1 Administratordokumentation: Geräteaufnahme, Fehlersuche, Rückbau | 2 |
| | 6.2 Einweisung des IT-Verantwortlichen | 1 |
| | 6.3 Abnahme mit der Kanzleileitung, Abnahmeprotokoll | 0,5 |
| **7 Projektdokumentation** | | **4,5** |
| | 7.1 Textteil | 3,5 |
| | 7.2 Anlagen, Soll-Ist-Vergleich | 1 |
| **8 Puffer** | Reserve für Abstimmungen und Nacharbeiten, innerhalb des Rahmens | **1,5** |
| **Summe** | | **40** |

## 6. Anlagen

- Netzplan Standort Plagwitz mit VLANs und RADIUS-Anbindung (zeigt den Soll-Zustand)
- Nutzwertanalyse der drei Varianten und des Authentifizierungsverfahrens (belegt die Entscheidung)
- Kosten- und Amortisationsrechnung (belegt die Wirtschaftlichkeit)
- Testprotokoll zu A1 bis A4 mit Rückbau-Zeitmessung (belegt die Zielerreichung)
- Administratordokumentation für den IT-Verantwortlichen (Kundendokumentation)
- Abnahmeprotokoll

## 7. Präsentationsmittel

Laptop des Prüflings, Beamer der Prüfung. Kein Internet oder WLAN; die Vorführung der Anmeldung und VLAN-Zuweisung wird vorab als Bildschirmaufzeichnung erstellt und offline gezeigt.

## 8. Hinweis auf Eigenleistung

Der Prüfling führt Ist-Aufnahme, Variantenvergleich, Wirtschaftlichkeitsbetrachtung, Detailplanung, Umsetzung, Tests, Dokumentation und Einweisung selbst durch und erarbeitet die Entscheidungsvorlage. Die Freigabe der Variante und die Abnahme erteilt die Kanzleileitung. [[OFFEN: Leistungen Dritter, z. B. Vier-Augen-Prüfung der Switch-Konfiguration durch den Teamleiter Netzwerk oder Zuarbeit des IT-Verantwortlichen]]

---
*Probelauf – fiktives Projekt, nicht zur Einreichung.*
