# Projektrahmen – Probelauf (frei erfunden)

> **Fiktion.** Betrieb, Personen, Mengen, Preise und Messwerte in dieser Datei sind für einen Probelauf des Skills frei erfunden und vom Prüfling am 09.12.2026 als Fiktion freigegeben. Nichts davon ist ein Nachweis. Technische Aussagen zu Normen und Produkten sind davon ausgenommen und müssen wie in einer echten Arbeit belegt werden.

## Betrieb und Auftrag

- Ausbildungsbetrieb (Dienstleister): Nordlicht IT-Service GmbH, Leipzig, 18 Beschäftigte.
- Auftraggeber (externer Kunde): Steuerberatung Kranich & Partner mbB, 2 Standorte in Leipzig (Zentrum, Plagwitz), 64 Beschäftigte.
- Ansprechpartner Kunde: Kanzleileitung (Freigaben), interner IT-Verantwortlicher (0,5 Stelle).
- Projektbetreuer im Ausbildungsbetrieb: Teamleiter Netzwerk.
- Prüfling: Umschüler Fachinformatiker Systemintegration, IHK zu Leipzig.

## Ausgangslage

- Netz: 14 Access-Switches (Zentrum 9, Plagwitz 5), ein Hersteller, 802.1X-fähig, Firmware aktuell. 2 Core-Switches, 1 Firewall-Cluster je Standort, Standortkopplung per IPsec.
- Endgeräte: 121 gesamt. 78 Windows-11-Notebooks (domänengebunden), 12 Drucker/Multifunktionsgeräte, 22 IP-Telefone, 6 Konferenzraumsysteme, 3 Zeiterfassungsterminals.
- Verzeichnisdienst: Active Directory, 2 Domänencontroller (Windows Server 2022), keine eigene Zertifizierungsstelle.
- Bisheriger Schutz: Port-Security mit fest eingetragenen MAC-Adressen, 4 VLANs (Büro, Drucker, Telefonie, Gäste). Gäste-VLAN wird von Hand auf Ports geschaltet.
- Auslöser: Bei einer Begehung im Oktober 2026 steckte ein privates Notebook eines Mandanten an einer Besprechungsraumdose im Büro-VLAN. Die Kanzleileitung verlangt eine Zugangskontrolle; der Cyberversicherer fragt im Fragebogen 2027 danach.
- Aufwand heute: Umzüge und Gerätetausch erzeugen im Mittel 9 Tickets im Monat zu je 25 Minuten (Portfreischaltung, MAC-Pflege). Gastzugänge: 6 Vorgänge im Monat zu je 15 Minuten.

## Ziel und Abgrenzung

- Ziel: Netzzugang an kabelgebundenen Ports nur für authentifizierte Geräte, VLAN-Zuweisung dynamisch durch den RADIUS-Server.
- Umfang des Projekts: **Pilot am Standort Plagwitz** (5 Switches, 38 Endgeräte: 24 Notebooks, 4 Drucker, 8 Telefone, 2 Konferenzraumsysteme).
- Nicht Teil des Projekts: Ausrollen am Standort Zentrum, WLAN, Beschaffung neuer Switches, Aufbau einer vollständigen PKI-Betriebsorganisation.
- Muss-Kriterien: Authentifizierung der Notebooks ohne Benutzereingriff; Rückfallverfahren für Geräte ohne 802.1X; unbekannte Geräte landen im Gäste-VLAN ohne Zugriff auf interne Netze; Rückbau je Switch in unter 15 Minuten möglich.

## Rahmen

- Bearbeitungszeit: 40 Stunden einschließlich Dokumentation (FIAusbV § 20).
- Durchführungszeitraum: 01.03.2027 bis 26.03.2027.
- Wartungsfenster: samstags 08:00 bis 14:00 Uhr.
- Stundensätze (intern kalkulatorisch): Prüfling 15 €/h, Fachkraft 55 €/h. Verrechnungssatz gegenüber dem Kunden für Betriebstätigkeiten: 95 €/h.
- Budget des Kunden für den Piloten: 2.500 € Sachkosten.
- Zu vergleichende Varianten: Windows NPS auf vorhandenem Server, FreeRADIUS auf neuer Linux-VM, PacketFence als Appliance-VM.
- Virtualisierung beim Kunden vorhanden: 2 Hosts mit freien Ressourcen für 2 kleine VMs.

## Noch nicht festgelegt

- Authentifizierungsverfahren (EAP-TLS mit Zertifikaten oder PEAP-MSCHAPv2) – Entscheidung gehört in die Arbeit.
- Messwerte des Piloten (Anmeldedauer, Fehlerquote, Rückbauzeit) – entstehen erst in der Durchführung; im Probelauf werden sie bei Bedarf ausdrücklich als fiktiv nachgetragen.

## Durchführungsdaten des Piloten (frei erfunden, nachgetragen am 09.12.2026)

> Alle Werte dieses Abschnitts sind erfunden und ersetzen im Probelauf die Nachweise, die in einem echten Projekt aus Protokollen, Angeboten und Messungen stammen.

### Entscheidungen des Prüflings

- Gewählte Variante: Windows NPS auf zwei vorhandenen Domänencontrollern (redundant), Begründung über die Nutzwertanalyse.
- Verfahren: EAP-TLS mit Computerzertifikaten für die Notebooks; Zertifikate aus einer neu eingerichteten einstufigen Unternehmens-Zertifizierungsstelle (AD CS) mit automatischer Registrierung per Gruppenrichtlinie. PEAP-MSCHAPv2 verworfen, weil es an Kennwörter gebunden ist.
- Geräte ohne 802.1X (Drucker, Konferenzraumsysteme): MAC Authentication Bypass mit eigener Geräteliste im NPS, Zuweisung in das Drucker-VLAN; Telefone über Voice-VLAN mit MAB.
- Unbekannte Geräte: Gäste-VLAN 40 ohne Route in interne Netze.
- VLANs: 10 Büro, 20 Drucker, 30 Telefonie, 40 Gäste.

### Nutzwertanalyse (Gewichte und Punkte 1–10)

| Kriterium | Gewicht | NPS | FreeRADIUS | PacketFence |
|---|---|---|---|---|
| Integration in das Active Directory | 25 | 9 | 6 | 7 |
| Betriebsaufwand für den Kunden | 20 | 8 | 5 | 4 |
| Kosten im Piloten | 15 | 9 | 8 | 6 |
| Funktionsumfang (Gastportal, Profiling) | 15 | 5 | 6 | 9 |
| Vorhandenes Wissen beim IT-Verantwortlichen | 15 | 8 | 3 | 3 |
| Herstellerunabhängigkeit | 10 | 4 | 9 | 8 |

### Kosten

- Prüfling 40 h zu 15 €; Fachkraft (Betreuer, Abnahme, Firewall-Freigabe) 5 h zu 55 €.
- Sachkosten Pilot: 0 € Lizenzen (NPS und AD CS in den vorhandenen Windows-Server-Lizenzen enthalten), 180 € für zwei Samstagseinsätze (Anfahrt, Zuschlag).
- Laufende Zusatzkosten nach Einführung: 0,5 h im Monat für Zertifikats- und Gerätelistenpflege zu 95 €.
- Einsparung: 9 Tickets × 25 min und 6 Gastvorgänge × 15 min im Monat entfallen am Standort Plagwitz zu etwa einem Drittel (Anteil des Standorts): 1,75 h im Monat zu 95 €.

### Testergebnisse (Pilot Plagwitz, 20.03.2027)

| Nr. | Testfall | Soll | Ist |
|---|---|---|---|
| T1 | Domänen-Notebook mit Zertifikat | VLAN 10, ohne Benutzereingriff | bestanden, 24 von 24 Geräten |
| T2 | Notebook ohne Zertifikat | VLAN 40 | bestanden |
| T3 | Privates Fremdgerät | VLAN 40, kein Zugriff auf 10/20/30 | bestanden, Ping und SMB abgewiesen |
| T4 | Drucker per MAB | VLAN 20 | bestanden, 4 von 4 |
| T5 | IP-Telefon | VLAN 30 | 7 von 8; ein Altgerät ohne LLDP-MED blieb im Gäste-VLAN, statisch nachkonfiguriert |
| T6 | Ausfall eines NPS-Servers | Anmeldung über den zweiten Server | bestanden, Umschaltung nach 12 s |
| T7 | Rückbau eines Switches | unter 15 min | 9 min |
| T8 | Anmeldedauer am Port | unter 10 s | Mittel 4,2 s bei 10 Messungen |

- Abweichung: T5 (ein Telefon). Nacharbeit 0,5 h aus dem Puffer.
- Abnahme durch den Projektbetreuer und den IT-Verantwortlichen des Kunden am 24.03.2027.
- Tatsächlicher Zeitaufwand: 40 h; Umsetzung 10,5 h statt 10 h, Puffer 1 h statt 1,5 h.

## Nachträge nach dem Technik-Check (frei erfunden, 09.12.2026)

- Prüfling: Jonas Brettschneider, Prüflingsnummer 4711-0815, Umschulung; Bildungsträger Bildungswerk Mitteldeutschland, Praktikumsbetrieb Nordlicht IT-Service GmbH. Projektbetreuer: Herr Tobias Lenk. IT-Verantwortlicher des Kunden: Frau Maren Oelschläger. Abgabedatum 02.04.2027.
- Access-Switches in Plagwitz: 5 × Aruba 2930F-24G (JL253A), Firmware WC.16.11. Core im Zentrum routet zwischen den VLANs nicht; alle VLAN-Gateways liegen auf der Firewall (Sophos XGS 2100).
- Domänencontroller: DC01 im Zentrum, DC02 in Plagwitz; NPS auf beiden. Plagwitz fragt zuerst DC02, dann DC01 über den Tunnel. Die Zertifizierungsstelle läuft auf einem eigenen Mitgliedsserver (CA01), nicht auf einem DC; Sperrliste über HTTP und LDAP, Gültigkeit 7 Tage, Überlappung 2 Tage.
- MAB: je Gerät ein AD-Konto mit der MAC als Name in einer eigenen OU mit eigener Kennwortrichtlinie (Fine-Grained Password Policy), Gruppe je Geräteklasse; NPS-Richtlinie erlaubt dafür PAP nur für diese Gruppen.
- Gruppenrichtlinie: Authentifizierungsmodus „Computerauthentifizierung“. Zertifikatvorlage: Kopie von „Arbeitsstationsauthentifizierung“, EKU Clientauthentifizierung, automatische Registrierung nur für Domänencomputer, Gültigkeit 1 Jahr.
- Telefon aus T5: Ursache laut NPS-Ereignisprotokoll (Ereignis 6273) war eine fehlende MAC in der Geräteliste; das Altgerät war nicht inventarisiert. Behoben durch Nachtrag der MAC, nicht durch statische Konfiguration. Die frühere Erklärung über LLDP-MED war falsch.
- Wirtschaftlichkeit durchgehend aus Sicht des Dienstleisters mit internen Sätzen; Anteil Plagwitz nach Endgeräten 38/121 = 31 %.
- Drei Samstagseinsätze (06.03., 13.03., 20.03.) zu je 90 €, Sachkosten 270 €.
- Neue Notebooks erhalten ihr erstes Zertifikat an einem Bereitstellungsport im IT-Raum (statisch VLAN 10, abgeschlossen).
- Nicht durchgeführt und deshalb als Grenze zu nennen: Test mit gefälschter Drucker-MAC, Test „beide NPS ausgefallen“, Critical-VLAN.
