# Projektakte

> **Probelauf – frei erfundenes Projekt.** Betrieb, Personen, Mengen, Preise und Termine stammen aus `projektrahmen.md` und sind vom Prüfling am 09.12.2026 als Fiktion freigegeben. Nichts davon ist ein Nachweis; der Antrag wird nicht bei der IHK eingereicht. Technische Aussagen zu Normen und Produkten müssen trotzdem belegt werden.
>
> Arbeitsgrundlage für den Skill und den Prüfling. Jede Information mit Status:
> **BELEGT** (Nachweis vorhanden, Ort angeben) · **ANGABE** (vom Prüfling gesagt, noch ohne Nachweis) · **OFFEN** (fehlt)
> BELEGT trägt nur der Prüfling ein bzw. bestätigt es mit dem Ort des Nachweises. Ergebnisse und Messwerte mit Status ANGABE stehen im Text mit `[[NACHWEIS: …]]`.
> Diese Datei wird nicht abgegeben.

## Rahmen

| Feld | Wert | Status |
|---|---|---|
| Art der Arbeit (A/B/C/D) | B – IHK-Abschlussprojekt (Probelauf, fiktiv) | ANGABE |
| Titel / Thema | Konzeption und Pilotierung einer portbasierten Netzzugangskontrolle nach IEEE 802.1X mit dynamischer VLAN-Zuweisung am Standort Plagwitz einer Steuerberatungskanzlei | ANGABE (Vorschlag aus dem Rahmen, vom Prüfling zu bestätigen) |
| Prüfling, Ausbildungsform (Ausbildung/Umschulung), Ausbildungsjahr | Jonas Brettschneider, Prüflingsnummer 4711-0815 (fiktiv); Umschüler Fachinformatiker Systemintegration; Bildungsträger Bildungswerk Mitteldeutschland, Praktikumsbetrieb Nordlicht IT-Service GmbH; Ausbildungsjahr [[OFFEN]] | ANGABE (Nachtrag 09.12.2026) |
| Zuständige Stelle (IHK zu Leipzig / Schule / Bildungsträger) | IHK zu Leipzig | ANGABE |
| Prüfungstermin / Abgabefrist | Abgabe 02.04.2027 (fiktiv); Prüfungsdurchgang [[OFFEN]] | ANGABE (Nachtrag 09.12.2026) |
| Umfang (Stunden, Seiten) laut Vorgabe | 40 h einschließlich Dokumentation (VO § 20 Abs. 2, V); Seiten siehe `ihk-anforderungen.md` §4 | ANGABE / V |
| Durchführungszeitraum | 01.03.2027 bis 26.03.2027 | ANGABE – siehe Offene Punkte (Lage zu den Leipziger Terminen) |
| Spezielle Vorgaben (Merkblatt, Lehrkraft, Formatvorlage) | [[OFFEN: Feldliste aus dem Online-Portal]] | OFFEN |
| Regeln zur KI-Nutzung (Quelle) | IHK zu Leipzig, L-KI (März 2026): Kennzeichnung an jeder Einsatzstelle, „Hilfsmittel“ im Literaturverzeichnis | V (laut Referenz) |
| Ausgabeformat | Markdown (Antragstext zur Übertragung ins Portal) | ANGABE |

## Betrieb und Auftrag

| Feld | Wert | Status |
|---|---|---|
| Betrieb / Abteilung (ggf. anonymisiert) | Nordlicht IT-Service GmbH, Leipzig, IT-Dienstleister, 18 Beschäftigte (fiktiv) | ANGABE |
| Auftraggeber (Rolle) | Externer Kunde: Steuerberatung Kranich & Partner mbB, 2 Standorte in Leipzig (Zentrum, Plagwitz), 64 Beschäftigte (fiktiv). Freigaben: Kanzleileitung; fachlicher Ansprechpartner: interner IT-Verantwortlicher (0,5 Stelle) | ANGABE |
| Projektbetreuer | Herr Tobias Lenk, Teamleiter Netzwerk, Nordlicht IT-Service; IT-Verantwortliche des Kunden: Frau Maren Oelschläger (fiktiv) | ANGABE |
| Projektart | Extern (Kundenauftrag) → Wirtschaftlichkeit durchgehend aus Sicht des Dienstleisters mit internen Sätzen (Nachtrag 09.12.2026) | ANGABE |
| Ausgangsproblem (mit Zahlen) | Port-Security mit fest eingetragenen MAC-Adressen; Gäste-VLAN wird von Hand geschaltet. Oktober 2026: privates Mandanten-Notebook an Besprechungsraumdose im Büro-VLAN. Kanzleileitung verlangt Zugangskontrolle; Cyberversicherer fragt im Fragebogen 2027 danach. Aufwand (beide Standorte): 9 Tickets/Monat × 25 min (Portfreischaltung, MAC-Pflege) + 6 Gastvorgänge/Monat × 15 min (fiktiv) | ANGABE |
| Ziel (messbar) | Kabelgebundener Netzzugang nur für authentifizierte Geräte; VLAN-Zuweisung dynamisch durch RADIUS. Muss: Notebooks ohne Benutzereingriff; Rückfallverfahren für Geräte ohne 802.1X; unbekannte Geräte im Gäste-VLAN ohne Zugriff auf interne Netze; Rückbau je Switch < 15 min | ANGABE |
| Abgrenzung | Pilot Plagwitz (5 Switches, 38 Endgeräte). Nicht: Standort Zentrum, WLAN, Switch-Beschaffung, vollständige PKI-Betriebsorganisation | ANGABE |

## Systeme und Umgebung

| System | Version | Rolle | Status |
|---|---|---|---|
| Access-Switches | 14 gesamt (Zentrum 9, Plagwitz 5), ein Hersteller, 802.1X-fähig; Plagwitz: 5 × Aruba 2930F-24G (JL253A), WC.16.11 | Authenticator | ANGABE |
| Core-Switches | 2; Modell [[OFFEN]] | Kern | ANGABE |
| Firewall-Cluster | 1 je Standort, Sophos XGS 2100; Standortkopplung per IPsec; alle VLAN-Gateways auf der Firewall, Core routet nicht | Standortkopplung, Inter-VLAN-Routing, Trennung Gäste-VLAN | ANGABE |
| Active Directory | DC01 (Zentrum), DC02 (Plagwitz), Windows Server 2022, NPS auf beiden; Plagwitz fragt DC02 vor DC01 | Verzeichnisdienst, RADIUS | ANGABE |
| Zertifizierungsstelle | CA01, Mitgliedsserver, einstufige Enterprise CA; CRL über HTTP und LDAP, 7 Tage gültig, 2 Tage Überlappung | EAP-TLS-Zertifikate | ANGABE (Nachtrag 09.12.2026) |
| Virtualisierung | 2 Hosts mit freien Ressourcen für 2 kleine VMs; Hypervisor [[OFFEN]] | Plattform für RADIUS-VM | ANGABE |
| Endgeräte gesamt | 121: 78 Windows-11-Notebooks (domänengebunden), 12 Drucker/MFP, 22 IP-Telefone, 6 Konferenzraumsysteme, 3 Zeiterfassungsterminals | Supplicants / MAB-Kandidaten | ANGABE |
| Endgeräte Plagwitz | 38: 24 Notebooks, 4 Drucker, 8 Telefone, 2 Konferenzraumsysteme | Pilotumfang | ANGABE |
| VLANs | 4: Büro, Drucker, Telefonie, Gäste | Zielnetze der dynamischen Zuweisung | ANGABE |

## Entscheidungen

| Nr | Entscheidung | Alternativen | Kriterien/Begründung | Wer hat entschieden | Status |
|---|---|---|---|---|---|
| E1 | Pilot nur am Standort Plagwitz | Rollout beider Standorte | Umfang 40 h, Rückbaurisiko klein halten | Rahmen (Prüfling) | ANGABE |
| E2 | RADIUS-Produkt: Windows NPS auf beiden vorhandenen DCs (redundant) | FreeRADIUS auf neuer Linux-VM · PacketFence als Appliance-VM | Nutzwertanalyse NPS 7,55 · PacketFence 6,05 · FreeRADIUS 5,95 (`anlagen/nutzwertanalyse.csv`, nachgerechnet); Freigabe Kanzleileitung [[OFFEN: Datum]] | Prüfling, Freigabe Kanzleileitung | ANGABE (fiktiv) |
| E3 | Authentifizierungsverfahren: EAP-TLS mit Computerzertifikaten aus neuer einstufiger Enterprise CA (AD CS) auf CA01, Autoenrollment per GPO (Vorlage: Kopie „Arbeitsstationsauthentifizierung“, EKU Clientauthentifizierung, nur Domänencomputer, 1 Jahr); GPO-Modus „Computerauthentifizierung“; Erstzertifikat am Bereitstellungsport (VLAN 10 statisch) | PEAP-MSCHAPv2 | MSCHAPv2 schwach, Abgreifen über gefälschten Authenticator, Credential Guard blockiert MSCHAPv2-SSO (Begründung nach Techcheck Nr. 9 korrigiert) | Prüfling | ANGABE (fiktiv) |
| E4 | Rückfall: MAB für Drucker und Konferenzraumsysteme (VLAN 20), Telefone MAB + Voice-VLAN 30; Unbekannte → VLAN 40 | – | Geräte ohne 802.1X; MAC-Liste als AD-Konten (Name = MAC) in eigener OU mit FGPP, Gruppe je Geräteklasse, PAP nur für diese Gruppen | Prüfling | ANGABE (fiktiv) |

## Durchgeführte Tätigkeiten

| Datum | Tätigkeit | Stunden | Selbst / mit wem | Nachweis (Datei, Screenshot, Log) | Status |
|---|---|---|---|---|---|
| | (noch keine – Projekt nicht begonnen) | | | | |

## Tests und Ergebnisse

| Test-ID | Anforderung | Ergebnis | Nachweis | Status |
|---|---|---|---|---|
| (Planung) | Die IDs oben aus dem Antrag sind in der Durchführung durch T1–T8 laut `projektrahmen.md` ersetzt | | | |
| T1 | A1 Domänen-Notebook mit Zertifikat → VLAN 10 | 24 von 24 | [[NACHWEIS: Testprotokoll]] | ANGABE (fiktiv, 20.03.2027) |
| T2 | A3 Notebook ohne Zertifikat → VLAN 40 | bestanden | [[NACHWEIS]] | ANGABE (fiktiv) |
| T3 | A3 Fremdgerät → VLAN 40, kein Zugriff 10/20/30 | bestanden, Ping/SMB abgewiesen | [[NACHWEIS]] | ANGABE (fiktiv) |
| T4 | A2 Drucker per MAB → VLAN 20 | 4 von 4 | [[NACHWEIS]] | ANGABE (fiktiv) |
| T5 | A2 IP-Telefon → VLAN 30 | 7 von 8; Altgerät nicht inventarisiert, MAC fehlte (NPS-Ereignis 6273), MAB-Konto nachgetragen → VLAN 30. Frühere LLDP-MED-Erklärung war falsch | [[NACHWEIS]] | ANGABE (fiktiv, Nachtrag 09.12.2026) |
| – | A2 Konferenzraumsysteme (2) | **kein Testergebnis** | [[OFFEN]] | OFFEN |
| T6 | NPS-Ausfall | Umschaltung nach 12 s | [[NACHWEIS]] | ANGABE (fiktiv) |
| T7 | A4 Rückbau eines Switches | 9 min (nur 1 Switch) | [[NACHWEIS]] | ANGABE (fiktiv) |
| T8 | Anmeldedauer < 10 s | Mittel 4,2 s, 10 Messungen | [[NACHWEIS]] | ANGABE (fiktiv) |

## Zahlen für Wirtschaftlichkeit

| Wert | Betrag | Quelle | Status |
|---|---|---|---|
| Stundensatz Prüfling (intern kalkulatorisch) | 15 €/h (fiktiv) | Rahmen | ANGABE |
| Stundensatz Mitarbeitende (intern kalkulatorisch) | 55 €/h Fachkraft (fiktiv) | Rahmen | ANGABE |
| Verrechnungssatz gegenüber Kunde | 95 €/h (fiktiv) | Rahmen | ANGABE |
| Sachkostenbudget Kunde (Pilot) | 2.500 € (fiktiv) | Rahmen | ANGABE |
| Hardware/Lizenzen | 0 € (NPS, AD CS in vorhandenen Lizenzen); 270 € drei Samstagseinsätze à 90 € (06.03., 13.03., 20.03.) (fiktiv) | Rahmen, Nachtrag | ANGABE |
| Investition gesamt | 600 + 275 + 270 = 1.145,00 € (fiktiv) | `wirtschaftlichkeit.py kosten` | ANGABE, nachgerechnet 09.12.2026 |
| Netto-Einsparung / Amortisation | 90,75 − 27,50 = 63,25 €/Monat; 18,10 Monate, ab Monat 19 positiv (fiktiv; alt: 8,88 Monate mit gemischten Sichten) | `wirtschaftlichkeit.py amort` | ANGABE, nachgerechnet 09.12.2026; Abrechnungsform der Pflege [[OFFEN]] |
| Ist-Aufwand Tickets (beide Standorte) | 9 × 25 min = 225 min = 3,75 h/Monat (fiktiv) | Rahmen, nachgerechnet | ANGABE |
| Ist-Aufwand Gastzugänge (beide Standorte) | 6 × 15 min = 90 min = 1,5 h/Monat (fiktiv) | Rahmen, nachgerechnet | ANGABE |
| Anteil Plagwitz am Ist-Aufwand | 38/121 Endgeräte = 31 % → 1,18 + 0,47 = 1,65 h/Monat (fiktiv) | Nachtrag | ANGABE |
| Einsparung je Periode | 1,65 h × 55 € = 90,75 €/Monat; neu 0,5 h × 55 € = 27,50 €/Monat (fiktiv, interner Fachkraftsatz) | Nachtrag | ANGABE; Begründung der 0,5 h [[OFFEN]] |
| Fachkraftstunden im Projekt (Betreuung, Abnahme) | 5 h × 55 € (Betreuung, Abnahme, Firewall-Freigabe) (fiktiv) | Rahmen | ANGABE |
| Ist-Zeit | 40 h; Umsetzung 10,5 statt 10 h, Puffer 1 statt 1,5 h (fiktiv) | Rahmen | ANGABE; Verwendung der 1 h Puffer [[OFFEN]] |

## Stilprobe

150 bis 300 Wörter, die der Prüfling selbst geschrieben hat (Berichtsheft, E-Mail, ein Absatz der Doku). Der Skill richtet Satzlänge, Ich- oder Neutralform und Wortwahl daran aus (`references/schreibstil.md`, „Die Stimme des Prüflings“).

> [[OFFEN: eigener Text]]

Gewählte Form: [[OFFEN: Ich-Form / neutrale Form]] · Zeitform für Durchgeführtes: [[OFFEN: Präteritum / Perfekt]]

## KI-Einsatz

Wird laufend geführt. Grundlage für die Kennzeichnung im Dokument, die erst auf Wunsch des Prüflings eingefügt wird (IHK zu Leipzig: an jeder Einsatzstelle mit Bezugsquelle und Verwendungsdatum, dazu „Hilfsmittel“ im Literaturverzeichnis).

| Datum | Kapitel/Abschnitt | Werkzeug, Modell | Art der Unterstützung | im Dokument gekennzeichnet? |
|---|---|---|---|---|
| 09.12.2026 | Projektakte (gesamt) | Claude Code, Claude Opus 5.5 (Vorschlag, vom Prüfling zu bestätigen) | Übertrag der Angaben aus `projektrahmen.md` in die Vorlage | nein |
| 09.12.2026 | projektantrag.md, alle Felder 1–8 | Claude Code, Claude Opus 5.5 (Vorschlag, vom Prüfling zu bestätigen) | Ausformulierter Antragsentwurf aus dem Rahmen (Probelauf, auf Auftrag ohne Stichpunktgerüst), Zeitplan, Prüfung gegen L-CL und `check_antrag.py` | nein |
| 09.12.2026 | projektdokumentation.md, Kapitel 1–8, Verzeichnisse | Claude Code, Claude Opus 5.5 (Vorschlag, vom Prüfling zu bestätigen) | Ausformulierte Projektdoku aus Rahmen und Antrag (Probelauf, auf Auftrag in einem Durchgang, Ich-Form/Präteritum gewählt mangels Stilprobe), Nachrechnung mit `wirtschaftlichkeit.py`, Prüfung mit `check_doc.py` | nein |
| 09.12.2026 | projektdokumentation.md (gesamt) | Claude Code, Claude Opus 5.5 (Vorschlag, vom Prüfling zu bestätigen) | `/fisi-techcheck`: nur Prüfung, Befunde in `pruefung/techcheck-ergebnis.md` | nein |
| 09.12.2026 | projektdokumentation.md, Kapitel 1–8, Deckblatt, Verzeichnisse | Claude Code, Claude Opus 5.5 (Vorschlag, vom Prüfling zu bestätigen) | `/fisi-write`, Überarbeitung: Techcheck-Befunde 1–27 mit den Nachträgen aus `projektrahmen.md` eingearbeitet, Platzhalter aufgelöst, Wirtschaftlichkeit mit `wirtschaftlichkeit.py` neu gerechnet, Prüfung mit `check_doc.py` | nein |

## Offene Punkte / Nachweise

- [ ] Durchführungszeitraum 01.–26.03.2027 liegt vor den Leipziger Terminen der Sommerprüfung (Themenbestätigung bis 31.03., Durchführung 01.04.–15.05.; `ihk-anforderungen.md` §3, V). Für Umschüler sind die Termine NV (§8a). Beginn erst nach Genehmigung → Zeitraum mit Bildungsträger/IHK klären.
- [ ] Im Zeitraum liegen nur 3 Wartungsfenster (Sa 06.03., 13.03., 20.03.2027, je 08:00–14:00) für 5 Switches.
- [x] Hersteller, Modell und Firmware der Access-Switches: Aruba 2930F-24G, WC.16.11 (Nachtrag 09.12.2026). Offen bleibt die Umsetzung von Voice-VLAN, MAB-Zeitgebern und Reauthentifizierung am Aruba (Konfigurationsauszug A4).
- [ ] Anzahl belegter Access-Ports in Plagwitz; Lage der Besprechungsraumdosen.
- [ ] 802.1X-Fähigkeit von Druckern, IP-Telefonen und Konferenzraumsystemen in Plagwitz.
- [x] Bei EAP-TLS: CA auf CA01, Vorlage, CRL und Bereitstellungsport festgelegt (Nachtrag 09.12.2026). Offen: Vorlage des NPS-Serverzertifikats, Host des HTTP-CDP, CA-Kenndaten.
- [ ] Eigen- und Fremdleistung: Was macht der Teamleiter Netzwerk bzw. der IT-Verantwortliche des Kunden?
- [x] Anteil Plagwitz: 38/121 = 31 % (Nachtrag). Fachkraftstunden 5 h (Rahmen).
- [ ] Ausbildungsjahr, Prüfungsdurchgang, Portal-Feldliste.
- [ ] Stilprobe und gewählte Form (Ich-/Neutralform).
- [ ] Nach Techcheck-Überarbeitung (09.12.2026) offen: Verfahren des NPS-Abgleichs; DHCP/DNS in VLAN 40; Netzbedarf der Konferenzraumsysteme; Notebooks hinter Telefonen; Abrechnungsform der Portpflege (entscheidet „freie Kapazität“ vs. „entgangener Umsatz“); Begründung der 0,5 h neuen Pflegeaufwands; Verwendung der 1 h Puffer; T6-Messverfahren und RADIUS-Timeouts.
- [ ] Als Grenze der Arbeit benannt (nicht getestet): gefälschte Drucker-MAC, Ausfall beider NPS, Critical-VLAN, gesperrtes/abgelaufenes Zertifikat, DHCP/DNS/Internet in VLAN 40, PC hinter Telefon, erweiterte Zugriffe in T3.
- [ ] Techcheck Nr. 28–30 erledigt (RADIUS-Werte 13/6 ergänzt, CA nicht auf DC); Nr. 29 nur Quellenmarker auflösen.
