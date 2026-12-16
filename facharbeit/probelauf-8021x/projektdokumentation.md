---
title: "Konzeption und Pilotierung einer portbasierten Netzzugangskontrolle nach IEEE 802.1X mit dynamischer VLAN-Zuweisung am Standort Plagwitz einer Steuerberatungskanzlei"
subtitle: "Dokumentation zur betrieblichen Projektarbeit – Fachinformatiker/-in Systemintegration"
author: "Brettschneider, Jonas (fiktiv)"
pruefnummer: "4711-0815 (fiktiv)"
beruf: "Fachinformatiker/-in Systemintegration"
ausbildungsbetrieb: "Bildungswerk Mitteldeutschland (Bildungsträger der Umschulung, fiktiv)"
praktikumsbetrieb: "Nordlicht IT-Service GmbH, Leipzig (fiktiv)"
projektzeitraum: "01.03.2027 bis 26.03.2027 (fiktiv)"
date: "02.04.2027 (fiktiv)"
fusstext: "Probelauf – fiktives Projekt, nicht zur Einreichung"
lang: de-DE
---

> **Probelauf – frei erfundenes Projekt, wird nicht eingereicht.** Betrieb, Kunde, Personen, Mengen, Preise, Termine, Zeiten und Testergebnisse stammen aus `projektrahmen.md` und sind vom Prüfling am 09.12.2026 als Fiktion freigegeben. Alle Zahlen in diesem Dokument sind fiktiv; die Tabellenüberschriften sagen es zusätzlich. Technische Aussagen zu Normen und Produkten sind davon ausgenommen und tragen Quellenmarker.

[[OFFEN: Projektantrag (Webversion) + Screenshot Genehmigungsstatus einfügen]]

[[OFFEN: Nachweisblatt mit bestätigtem Zeitnachweis einfügen]]

# 1 Einleitung

## 1.1 Projektumfeld

Die Nordlicht IT-Service GmbH ist ein IT-Dienstleister in Leipzig mit 18 Beschäftigten. Ich bin dort im Praktikum meiner Umschulung zum Fachinformatiker Systemintegration eingesetzt; Bildungsträger ist das Bildungswerk Mitteldeutschland. Mein Projektbetreuer ist Herr Tobias Lenk, Teamleiter Netzwerk.

Das Projekt war ein externer Kundenauftrag. Auftraggeber war die Steuerberatung Kranich & Partner mbB mit 64 Beschäftigten an zwei Leipziger Standorten (Zentrum und Plagwitz). Freigaben erteilte die Kanzleileitung; fachliche Ansprechpartnerin war Frau Maren Oelschläger, die interne IT-Verantwortliche des Kunden, die diese Aufgabe mit einer halben Stelle wahrnimmt.

Das Netz des Kunden besteht aus 14 Access-Switches eines Herstellers (Zentrum 9, Plagwitz 5), die 802.1X unterstützen. In Plagwitz sind es fünf Aruba 2930F-24G (JL253A) mit Firmware WC.16.11. Dazu kommen zwei Core-Switches und je Standort ein Firewall-Cluster (Sophos XGS 2100); die Standorte sind per IPsec gekoppelt. Die Core-Switches routen nicht zwischen den VLANs; alle VLAN-Gateways liegen auf der Firewall. Verzeichnisdienst ist Active Directory (AD) mit zwei Domänencontrollern unter Windows Server 2022: DC01 im Zentrum und DC02 in Plagwitz.

## 1.2 Projektziel

Am Standort Plagwitz sollte an allen kabelgebundenen Access-Ports nur noch ein authentifiziertes Gerät Netzzugang erhalten. Ein RADIUS-Server sollte jedem Gerät sein VLAN zuweisen, statt dass die VLANs fest auf den Ports eingetragen sind. Die Muss-Anforderungen stehen in Tabelle 8 (Abschnitt 3.3).

## 1.3 Projektbegründung

Bei einer Begehung im Oktober 2026 steckte ein privates Notebook eines Mandanten an einer Dose im Besprechungsraum und war im Büro-VLAN. Der vorhandene Schutz mit Port-Security und fest eingetragenen MAC-Adressen hatte das nicht verhindert. Die Kanzleileitung verlangte daraufhin eine Zugangskontrolle, und der Cyberversicherer fragt in seinem Fragebogen für 2027 danach.

Der zweite Grund war der Pflegeaufwand. Umzüge und Gerätetausch erzeugen an beiden Standorten im Mittel 9 Tickets im Monat zu je 25 min, Gastzugänge 6 Vorgänge im Monat zu je 15 min (Abschnitt 3.1). Der Haupttreiber war aber die Sicherheitsanforderung; die Zeitersparnis bewerte ich in Abschnitt 3.2 getrennt davon.

## 1.4 Projektschnittstellen

Tabelle 1: Projektschnittstellen

| Beteiligte oder System | Rolle im Projekt |
|---|---|
| Kanzleileitung | Freigabe der Variante, Abnahme, Festlegung der Protokollierung |
| IT-Verantwortliche des Kunden (Frau Oelschläger) | Gerätelisten, Ist-Aufnahme, Abnahme, späterer Betrieb |
| Projektbetreuer (Herr Lenk, Teamleiter Netzwerk, Nordlicht) | Projektbetreuung, Abnahme, Firewall-Freigabe für das Gäste-VLAN |
| Domänencontroller DC01 (Zentrum) und DC02 (Plagwitz), Windows Server 2022 | Träger der RADIUS-Rolle (NPS) |
| Mitgliedsserver CA01 | Zertifizierungsstelle (AD CS) |
| Access-Switches Plagwitz (5 × Aruba 2930F-24G) | Authenticator nach 802.1X |
| Firewall-Cluster Plagwitz (Sophos XGS 2100) | VLAN-Gateways, Trennung des Gäste-VLANs von den internen Netzen |
| Gruppenrichtlinien | Zertifikatsregistrierung und kabelgebundene Anmeldung der Notebooks |

Organisatorisch galt das Wartungsfenster des Kunden: samstags von 08:00 bis 14:00 Uhr. Im Projektzeitraum lagen drei Wartungsfenster (06.03., 13.03. und 20.03.2027).

## 1.5 Projektabgrenzung

Das Projekt umfasste den Piloten am Standort Plagwitz: 5 Access-Switches und 38 Endgeräte (24 Notebooks, 4 Drucker, 8 IP-Telefone, 2 Konferenzraumsysteme).

Nicht dazu gehörten:

- das Ausrollen am Standort Zentrum (9 Switches, 83 Endgeräte),
- das WLAN,
- die Beschaffung neuer Switches,
- eine vollständige PKI-Betriebsorganisation (Rollen, Sperrprozesse, Zertifikatslebenszyklus für alle Standorte). Zum Projekt gehörte nur die Zertifizierungsstelle, die der Pilot für die Computerzertifikate braucht (Abschnitt 5.1).

# 2 Projektplanung

## 2.1 Projektphasen

Tabelle 2: Geplante Projektphasen laut Antrag (Planwerte, fiktiv)

| Phase | geplant (h) |
|---|---|
| 1 Analyse | 5 |
| 2 Konzept | 6,5 |
| 3 Detailplanung | 4 |
| 4 Umsetzung | 10 |
| 5 Test und Qualitätssicherung | 5 |
| 6 Übergabe | 3,5 |
| 7 Projektdokumentation | 4,5 |
| 8 Puffer | 1,5 |
| **Summe** | **40** |

Die Teilaufgaben je Phase stehen im Projektantrag (Abschnitt 5). Den Vergleich mit dem tatsächlichen Aufwand zeigt Tabelle 13 in Abschnitt 8.1.

## 2.2 Ressourcenplanung

- **Hardware:** keine Beschaffung. NPS lief auf den beiden vorhandenen Domänencontrollern, die Zertifizierungsstelle auf dem Mitgliedsserver CA01 [[OFFEN: CA01 neu angelegt (VM auf einem der beiden Virtualisierungshosts) oder vorhandener Server?]]. Die Switches waren bereits 802.1X-fähig.
- **Software:** Windows Server 2022 mit den Rollen Netzwerkrichtlinienserver (NPS) und Active Directory-Zertifikatdienste (AD CS); beide sind in den vorhandenen Windows-Server-Lizenzen enthalten [[QUELLE: Microsoft-Lizenzbedingungen bzw. Produktdokumentation zu NPS und AD CS als Serverrollen]]. Switch-Firmware Aruba WC.16.11. Windows 11 auf den Notebooks [[OFFEN: Windows-11-Version und Edition]].
- **Personal:** ich selbst mit 40 h; Herr Lenk als Fachkraft mit 5 h für Betreuung, Firewall-Freigabe und Abnahme; Frau Oelschläger für Gerätelisten und Abnahme [[OFFEN: Stunden der IT-Verantwortlichen, falls erfasst]].

## 2.3 Vorgehensmodell

Ich arbeitete nach einem Phasenmodell (Analyse, Konzept, Detailplanung, Umsetzung, Test, Übergabe). Das passte, weil die Anforderungen vor Beginn mit der Kanzleileitung feststanden und Eingriffe in die Switches nur in festen Wartungsfenstern möglich waren: Die Konfiguration musste vor dem Samstag vollständig geplant sein, einschließlich Rückbauweg.

## 2.4 Zeitliche Ablaufplanung und Meilensteine

Tabelle 3: Meilensteine (Termine fiktiv)

| Nr | Meilenstein (prüfbares Ergebnis) | geplant am | erreicht am |
|---|---|---|---|
| M1 | Ist-Aufnahme und Anforderungen abgestimmt | [[OFFEN]] | [[OFFEN]] |
| M2 | Entscheidungsvorlage von der Kanzleileitung freigegeben | [[OFFEN]] | [[OFFEN]] |
| M3 | NPS und Zertifizierungsstelle betriebsbereit, Notebooks mit Zertifikat | [[OFFEN]] | [[OFFEN]] |
| M4 | 5 Access-Switches umgestellt | [[OFFEN: Verteilung der Switches auf die Wartungsfenster 06.03. und 13.03.2027]] | [[OFFEN]] |
| M5 | Tests T1 bis T8 durchgeführt | 20.03.2027 | 20.03.2027 |
| M6 | Abnahme durch Projektbetreuer und IT-Verantwortliche des Kunden | [[OFFEN]] | 24.03.2027 |
| M7 | Projektende | 26.03.2027 | [[OFFEN]] |

# 3 Analysephase

## 3.1 Ist-Analyse

**Endgeräte.** Am Standort Plagwitz waren 38 Endgeräte angeschlossen. Tabelle 4 zeigt sie im Verhältnis zum Gesamtbestand.

Tabelle 4: Mengengerüst der Endgeräte (fiktiv)

| Gerätegruppe | Gesamt | davon Plagwitz | 802.1X-Supplicant |
|---|---|---|---|
| Windows-11-Notebooks, domänengebunden | 78 | 24 | ja (Windows-Bordmittel) |
| Drucker / Multifunktionsgeräte | 12 | 4 | [[OFFEN: geprüft je Modell?]] |
| IP-Telefone | 22 | 8 | [[OFFEN]] |
| Konferenzraumsysteme | 6 | 2 | [[OFFEN]] |
| Zeiterfassungsterminals | 3 | 0 | – |
| **Summe** | **121** | **38** | |

[[NACHWEIS: Inventarliste bzw. Export der Portbelegung Plagwitz als Anlage]]

**Netz.** Es gab vier VLANs: Büro, Drucker, Telefonie und Gäste. Jeder Port war mit Port-Security auf fest eingetragene MAC-Adressen beschränkt; das Gäste-VLAN wurde bei Bedarf von Hand auf einen Port geschaltet [[OFFEN: Anzahl belegter Access-Ports in Plagwitz, Lage der Besprechungsraumdosen]].

**Schwachstellen.** Der bisherige Schutz hatte drei Lücken:

1. Er wirkt nur, solange jeder Port gepflegt ist. Im Oktober 2026 war ein Port im Besprechungsraum offenbar nicht beschränkt, sonst hätte das Fremdgerät keinen Zugang erhalten [[PRÜFEN: Ursache des Vorfalls belegen, z. B. Portkonfiguration zum Zeitpunkt der Begehung]].
2. Eine MAC-Adresse lässt sich am Endgerät ändern. Wer die Adresse eines Druckers kennt, kann sie übernehmen [[QUELLE: Beleg zur Fälschbarkeit von MAC-Adressen, z. B. BSI IT-Grundschutz-Baustein NET.3.1 oder Fachliteratur]].
3. Das VLAN hängt am Port, nicht am Gerät. Jeder Umzug erfordert eine Änderung am Switch.

**Aufwand.** Aus den Tickets ergab sich der heutige Aufwand in Tabelle 5. Den Anteil des Standorts Plagwitz bemaß ich nach Endgeräten: 38 von 121, also 31 %. Die Endgeräte sind die bessere Basis als die Switches (5 von 14), weil die Tickets durch Umzüge und Gerätetausch entstehen, also an den Geräten hängen.

Tabelle 5: Pflegeaufwand je Monat (fiktiv)

| Vorgang | Anzahl/Monat | Dauer je Vorgang | Aufwand beide Standorte | Anteil Plagwitz (38/121) |
|---|---|---|---|---|
| Portfreischaltung und MAC-Pflege | 9 | 25 min | 3,75 h | 1,18 h |
| Gastzugang schalten | 6 | 15 min | 1,50 h | 0,47 h |
| **Summe** | | | **5,25 h** | **1,65 h** |

[[NACHWEIS: Ticketauswertung mit Zeitraum und Filterkriterien]]

## 3.2 Wirtschaftlichkeitsanalyse

### 3.2.1 Projektkosten

Tabelle 6: Projektkosten (Sätze und Beträge fiktiv, netto)

| Posten | Rechnung | Betrag |
|---|---|---|
| Prüfling | 40 h × 15,00 €/h | 600,00 € |
| Fachkraft (Betreuung, Firewall-Freigabe, Abnahme) | 5 h × 55,00 €/h | 275,00 € |
| Lizenzen NPS und AD CS | in vorhandenen Lizenzen enthalten | 0,00 € |
| Drei Samstagseinsätze (06.03., 13.03., 20.03.2027; Anfahrt, Zuschlag) | 3 × 90,00 € | 270,00 € |
| **Summe** | | **1.145,00 €** |

Die Sachkosten von 270,00 € liegen deutlich unter dem Budget des Kunden von 2.500,00 €.

**Sicht der Rechnung.** Ich rechne durchgehend aus Sicht von Nordlicht als Dienstleister und bewerte alle Stunden mit den internen kalkulatorischen Sätzen: 15,00 €/h für mich, 55,00 €/h für die Fachkraft. Der Verrechnungssatz von 95,00 €/h gegenüber dem Kunden kommt in der Rechnung nicht vor, weil er ein Preis ist und keine Kosten. So stehen Investition und Einsparung auf derselben Basis.

### 3.2.2 Amortisationsdauer

Nach der Einführung entfallen in Plagwitz die Portfreischaltungen und das Schalten von Gastzugängen, also 1,65 h im Monat (Tabelle 5). Diese Arbeit erledigt bei Nordlicht eine Fachkraft, deshalb bewerte ich sie mit 55,00 €/h. Dafür kommt neuer Aufwand hinzu: 0,5 h im Monat für die Pflege der Zertifikate und der MAB-Konten. Die Computerzertifikate verlängern sich per automatischer Registrierung selbst; Handarbeit bleibt bei den 14 MAB-Geräten in Plagwitz, wenn ein Drucker, Telefon oder Konferenzraumsystem getauscht wird und ein neues Konto mit der MAC-Adresse angelegt werden muss, und bei der Erstausstattung neuer Notebooks am Bereitstellungsport (Abschnitt 5.1) [[OFFEN: erwartete Anzahl solcher Vorgänge je Monat als Begründung für die 0,5 h]].

Tabelle 7: Laufende Einsparung je Monat (fiktiv)

| Posten | Rechnung | Betrag/Monat |
|---|---|---|
| Entfallender Pflegeaufwand | 1,65 h × 55,00 €/h | 90,75 € |
| Neuer Pflegeaufwand | 0,5 h × 55,00 €/h | −27,50 € |
| **Netto-Einsparung** | | **63,25 €** |

Amortisationsdauer = Investition / Netto-Einsparung je Monat = 1.145,00 € / 63,25 € = 18,10 Monate. Ab dem 19. Monat ist der Saldo positiv (nach Monat 18: −6,50 €, nach Monat 19: +56,75 €). Die Rechnung habe ich mit `wirtschaftlichkeit.py kosten` und `amort` nachgeprüft; die Monatstabelle steht in Anlage A3.

[[PRÜFEN: Ob die eingesparte Zeit für Nordlicht frei werdende Kapazität ist oder entgangener Umsatz, hängt davon ab, wie die Portpflege bisher abgerechnet wurde (Pauschale im Wartungsvertrag oder Einzelabrechnung je Ticket). Die Rechnung oben unterstellt freie Kapazität.]] [[OFFEN: Abrechnungsform der Pflegetätigkeiten beim Kunden]]

Die Amortisation ist nicht der Hauptgrund für das Projekt. Die Zugangskontrolle war eine Forderung der Kanzleileitung und wird vom Cyberversicherer abgefragt; ihr Nutzen lässt sich nicht in Euro je Monat ausdrücken.

## 3.3 Anforderungen

Die Muss-Anforderungen stimmte ich mit der Kanzleileitung und der IT-Verantwortlichen ab. Sie sind die Grundlage für die Testfälle in Kapitel 6.

Tabelle 8: Muss-Anforderungen

| Nr. | Anforderung | Ausgangswert | Zielwert |
|---|---|---|---|
| A1 | Notebooks authentifizieren sich ohne Benutzereingriff | Zugang über MAC-Eintrag | 24 von 24 Notebooks im Büro-VLAN ohne Eingabe |
| A2 | Rückfallverfahren für Geräte ohne 802.1X | MAC-Eintrag von Hand je Port | 14 von 14 Druckern, Telefonen und Konferenzraumsystemen im richtigen VLAN |
| A3 | Unbekannte Geräte im Gäste-VLAN ohne Zugriff auf interne Netze | Gäste-VLAN von Hand geschaltet | Testgerät erhält VLAN 40, Zugriffe auf VLAN 10, 20 und 30 werden blockiert |
| A4 | Rückbau je Switch | – | unter 15 min |

Zusätzlich legte ich zwei Prüfkriterien fest, die nicht im Antrag standen: Fällt ein NPS-Server aus, übernimmt der zweite (T6), und die Anmeldung am Port dauert unter 10 s (T8) [[OFFEN: Wer hat diese Kriterien festgelegt und warum gerade 10 s?]].

# 4 Entwurfsphase

## 4.1 Lösungsalternativen

**Beibehalten der Port-Security** schied aus, weil sie die drei Schwachstellen aus Abschnitt 3.1 nicht beseitigt.

Für den RADIUS-Server verglich ich drei Varianten:

1. **Windows NPS** auf den beiden vorhandenen Domänencontrollern. NPS ist die RADIUS-Serverrolle von Windows Server und liest Benutzer, Computer und Gruppen direkt aus dem AD [[QUELLE: Microsoft Learn, Network Policy Server Overview]].
2. **FreeRADIUS** auf einer neuen Linux-VM. FreeRADIUS ist ein quelloffener RADIUS-Server; die AD-Anbindung erfolgt über LDAP bzw. Samba/winbind [[QUELLE: FreeRADIUS-Dokumentation, Active-Directory-Integration]].
3. **PacketFence** als Appliance-VM. PacketFence ist eine quelloffene NAC-Lösung mit Gastportal und Geräteerkennung (Profiling), die intern FreeRADIUS verwendet [[QUELLE: PacketFence-Administrationshandbuch]].

Für alle drei Varianten reichten die freien Ressourcen der beiden Virtualisierungshosts bzw. die vorhandenen Server. Die Zertifizierungsstelle für EAP-TLS braucht jede der drei Varianten; sie unterscheidet die Varianten also nicht.

**Authentifizierungsverfahren.** Zur Wahl standen EAP-TLS mit Computerzertifikaten und PEAP-MSCHAPv2 mit Kennwort. Bei EAP-TLS weisen sich Client und Server gegenseitig mit Zertifikaten aus [[QUELLE: RFC 5216, EAP-TLS]]; bei PEAP-MSCHAPv2 meldet sich das Gerät in einem TLS-Tunnel mit Kontoname und Kennwort an [[QUELLE: Microsoft-Dokumentation zu PEAP]].

## 4.2 Entscheidung (Nutzwertanalyse)

Die Kriterien und Gewichte leitete ich aus der Lage des Kunden ab: Das AD ist die einzige Benutzerverwaltung, und der Betrieb liegt bei einer IT-Verantwortlichen mit halber Stelle. Deshalb erhielten die AD-Integration (25 %) und der Betriebsaufwand (20 %) das höchste Gewicht. Die Punkte reichen von 1 (schlecht) bis 10 (sehr gut).

Tabelle 9: Nutzwertanalyse der RADIUS-Varianten (Bewertung fiktiv; Punkte / gewichteter Teilnutzen)

| Kriterium | Gewicht | NPS | FreeRADIUS | PacketFence |
|---|---|---|---|---|
| Integration in das Active Directory | 25 % | 9 / 2,25 | 6 / 1,50 | 7 / 1,75 |
| Betriebsaufwand für den Kunden | 20 % | 8 / 1,60 | 5 / 1,00 | 4 / 0,80 |
| Kosten im Piloten | 15 % | 9 / 1,35 | 8 / 1,20 | 6 / 0,90 |
| Funktionsumfang (Gastportal, Profiling) | 15 % | 5 / 0,75 | 6 / 0,90 | 9 / 1,35 |
| Vorhandenes Wissen bei der IT-Verantwortlichen | 15 % | 8 / 1,20 | 3 / 0,45 | 3 / 0,45 |
| Herstellerunabhängigkeit | 10 % | 4 / 0,40 | 9 / 0,90 | 8 / 0,80 |
| **Nutzwert** | **100 %** | **7,55** | **5,95** | **6,05** |

Quelle der Rohdaten: Anlage A2 (`nutzwertanalyse.csv`), nachgerechnet mit `wirtschaftlichkeit.py nwa`.

Begründung der Punkte, soweit sie aus dem Projekt hervorgeht:

- **Kosten:** NPS braucht keine neue VM und keine Lizenz, weil die Rolle in Windows Server enthalten ist. FreeRADIUS und PacketFence verursachen keine Lizenzkosten, aber Aufwand für Aufbau und Härtung einer neuen VM [[OFFEN: eigene Begründung für 8 bzw. 6 Punkte]].
- **Funktionsumfang:** PacketFence bringt Gastportal und Profiling mit, NPS keines von beiden; das erklärt 9 gegenüber 5 Punkten.
- **Herstellerunabhängigkeit:** NPS bindet den Kunden an Windows Server; die beiden anderen Varianten sind quelloffen.
- [[OFFEN: Begründung für AD-Integration, Betriebsaufwand und vorhandenes Wissen – z. B. welche Windows-Kenntnisse der IT-Verantwortliche hat und was er von Linux kennt]]

**Kosten in Nutzwertanalyse und Kostenrechnung.** Das Kriterium „Kosten im Piloten“ vergleicht den Aufwand der drei Varianten untereinander (neue VM, Aufbau, Härtung). Die Kostenrechnung in Abschnitt 3.2 rechnet dagegen nur die gewählte Variante. Die Kosten fließen also einmal in die Auswahl und einmal in den Nachweis der Wirtschaftlichkeit ein, nicht zweimal in dieselbe Entscheidung. Nimmt man das Kriterium ganz heraus und rechnet die übrigen Gewichte anteilig auf 100 % hoch, bleibt NPS mit 7,29 vorn, vor PacketFence (6,06) und FreeRADIUS (5,59) (von Hand gerechnet).

**Ergebnis:** NPS erreichte mit 7,55 den höchsten Nutzwert, vor PacketFence (6,05) und FreeRADIUS (5,95). Der Abstand hält auch einer veränderten Gewichtung stand:

- Verschiebt man 10 Prozentpunkte von „Vorhandenes Wissen“ zu „Herstellerunabhängigkeit“ (5 % und 20 %), kommt NPS auf 7,15 und beide Alternativen auf 6,55.
- Die RADIUS-Variante entschied ich vor dem Verfahren. Mit EAP-TLS wiegt die AD-Integration weniger, weil auch FreeRADIUS Zertifikate ohne AD-Anbindung prüfen kann [[QUELLE: FreeRADIUS-Dokumentation, EAP-TLS-Modul]]. Senkt man die AD-Integration deshalb von 25 % auf 15 % und gibt die 10 Punkte der Herstellerunabhängigkeit, kommt NPS auf 7,05, FreeRADIUS auf 6,25 und PacketFence auf 6,15 (mit `wirtschaftlichkeit.py nwa` gerechnet).

Die Kanzleileitung gab die Variante NPS frei [[NACHWEIS: Entscheidungsvorlage mit Freigabevermerk und Datum]].

**Verfahren:** Ich entschied mich für EAP-TLS mit Computerzertifikaten. Eine Anmeldung ohne Benutzereingriff (A1) hätte auch PEAP-MSCHAPv2 geschafft, mit dem Kennwort des Computerkontos. Gegen PEAP-MSCHAPv2 sprachen andere Gründe:

- MSCHAPv2 gilt als kryptografisch schwach; wer den Austausch mitschneidet, kann das Kennwort angreifen [[QUELLE: Fachliteratur oder Herstellerhinweis zur Schwäche von MSCHAPv2]].
- Prüft ein Client das Serverzertifikat nicht zwingend, kann ein gefälschter Authenticator die Anmeldedaten abgreifen [[QUELLE: Microsoft Learn, PEAP – Prüfung des Serverzertifikats]]. Bei EAP-TLS gibt der Client kein Kennwort preis.
- Windows Defender Credential Guard blockiert die Einmalanmeldung mit MSCHAPv2. Auf geeigneten, domänengebundenen Geräten mit Windows 11 Enterprise oder Education ist Credential Guard ab Version 22H2 standardmäßig aktiv [[QUELLE: Microsoft Learn, Credential Guard – Überlegungen und bekannte Probleme]] [[PRÜFEN: Edition und Version der Notebooks des Kunden; ist Credential Guard dort aktiv?]].

Der Preis für EAP-TLS war eine Zertifizierungsstelle, die es beim Kunden noch nicht gab.

## 4.3 Soll-Konzept / Zielarchitektur

Abbildung 1 zeigt den Soll-Zustand am Standort Plagwitz.

![Abbildung 1: Netzplan des Soll-Zustands, Standorte Zentrum und Plagwitz (Illustration, KI-erzeugt, kein Nachweis)](anlagen/abb1-netzplan.jpeg)

Abbildung 2 zeigt den Ablauf der Anmeldung an einem Port.

![Abbildung 2: Ablauf der Anmeldung und VLAN-Zuweisung (Illustration, KI-erzeugt, kein Nachweis)](anlagen/abb2-anmeldeablauf.jpeg)

**Ablauf der Anmeldung.** Wird ein Gerät an einen Port gesteckt, fragt der Switch als Authenticator die Identität ab und leitet sie per RADIUS an NPS weiter [[QUELLE: IEEE 802.1X-2020, Rollen Supplicant, Authenticator, Authentication Server]]. NPS prüft das Gerät gegen seine Netzwerkrichtlinien und teilt dem Switch in der Antwort das VLAN mit. Dafür dienen die RADIUS-Attribute Tunnel-Type = 13 (VLAN), Tunnel-Medium-Type = 6 (802) und Tunnel-Private-Group-ID (VLAN-Nummer) [[QUELLE: RFC 3580, Abschnitt zur VLAN-Zuweisung – Abschnittsnummer prüfen]] [[QUELLE: RFC 2868, Werte von Tunnel-Type und Tunnel-Medium-Type]].

Tabelle 10: Zuordnung von Gerätegruppe, Verfahren und VLAN

| Gerätegruppe | Verfahren | VLAN |
|---|---|---|
| Domänen-Notebooks mit Computerzertifikat | EAP-TLS | 10 Büro |
| Drucker / Multifunktionsgeräte | MAC Authentication Bypass (MAB) | 20 Drucker |
| Konferenzraumsysteme | MAB | 20 Drucker |
| IP-Telefone | MAB | 30 Telefonie (Voice-VLAN) |
| alle übrigen Geräte (Fehlschlag oder unbekannt) | – | 40 Gäste |

**Rückfallverfahren (A2).** Drucker und Konferenzraumsysteme haben keinen 802.1X-Supplicant [[OFFEN: je Modell geprüft?]]. Für sie und für die Telefone meldet der Switch die MAC-Adresse an NPS (MAB). NPS führt keine eigene MAC-Liste [[QUELLE: Microsoft Learn, NPS – MAC-Adressautorisierung]]. Die Geräteliste setzte ich deshalb im AD um: Je Gerät gibt es ein Konto, dessen Name die MAC-Adresse ist, in einer eigenen Organisationseinheit. Für diese Konten gilt eine eigene Kennwortrichtlinie (Fine-Grained Password Policy), weil die MAC-Adresse zugleich als Kennwort dient und die Kennwortrichtlinie der Domäne sie ablehnen würde [[QUELLE: Microsoft Learn, Fine-Grained Password Policies]]. Je Geräteklasse gibt es eine Gruppe (Drucker, Telefone, Konferenzraumsysteme). Der Switch übergibt bei MAB Kontoname und Kennwort als einfache PAP-Anmeldung [[QUELLE: Aruba Access Security Guide, MAC-Authentifizierung]]. Die NPS-Richtlinie muss dafür PAP („unverschlüsselte Authentifizierung“) erlauben; das habe ich auf genau diese Gruppen beschränkt.

MAB beruht wieder auf der MAC-Adresse und ist damit fälschbar (Abschnitt 3.1). Ein Angreifer mit gefälschter Druckeradresse erreicht das Drucker-VLAN 20, nicht das Büro-VLAN. Was er von dort aus erreicht, bestimmen die Firewall-Regeln für VLAN 20 [[PRÜFEN: Welche Verbindungen erlaubt die Firewall aus VLAN 20 in VLAN 10? Wenn Drucker Scans auf Freigaben im Büro-VLAN ablegen, ist dieser Weg offen.]]. Die Konferenzraumsysteme teilen sich das VLAN mit den Druckern. Das ist eine Vereinfachung für den Piloten: Wer die MAC-Adresse eines Konferenzraumsystems übernimmt, erreicht dasselbe wie mit einer Druckeradresse, und braucht ein Konferenzraumsystem Internetzugang, gilt der auch für die Drucker [[OFFEN: Netzbedarf der Konferenzraumsysteme, z. B. Cloud-Dienste]]. Ein eigenes VLAN steht im Ausblick (Abschnitt 8.3).

**Voice-VLAN.** Die Telefone senden ihren Sprachverkehr getaggt in VLAN 30. Wie der Aruba 2930F das Voice-VLAN einem per MAB angemeldeten Telefon zuordnet, ist herstellerspezifisch [[OFFEN: Umsetzung am Port, z. B. VLAN 30 statisch getaggt oder per RADIUS-Attribut zugewiesen; Konfigurationsauszug in Anlage A4]] [[QUELLE: Aruba Access Security Guide für 2930F, Firmware WC.16.11]]. [[OFFEN: Hängen Notebooks hinter Telefonen? Dann authentifizieren sich zwei Geräte an einem Port, und der Port braucht einen Modus für mehrere Clients.]]

**Gäste-VLAN (A3).** Geräte, die sich weder per EAP-TLS noch per MAB anmelden, erhalten VLAN 40. Die Core-Switches routen nicht zwischen den VLANs; jedes Gateway liegt auf der Firewall. Damit ist die Firewall der einzige Weg aus VLAN 40 heraus, und ihre Regeln lassen aus VLAN 40 nur Internetzugang zu [[NACHWEIS: Auszug der Firewall-Regeln für VLAN 40, geschwärzt]]. [[OFFEN: Wer liefert in VLAN 40 DHCP und DNS? Liegt DHCP auf einem DC, braucht es eine Relay-Freigabe zum DC, die als Ausnahme zu „nur Internet“ zu nennen ist.]]

**Ausfallsicherheit.** Beide Domänencontroller tragen die NPS-Rolle. Die Switches in Plagwitz fragen zuerst DC02 am eigenen Standort und erst bei dessen Ausfall DC01 im Zentrum über den IPsec-Tunnel. Fällt der Tunnel aus, läuft die Anmeldung in Plagwitz über DC02 weiter; erst wenn zusätzlich DC02 ausfällt, kann sich in Plagwitz kein Gerät mehr anmelden. Für diesen Fall gibt es kein Critical-VLAN; er wurde auch nicht getestet (Abschnitt 6.2, Grenzen der Tests). Die Richtlinien beider Server müssen gleich sein [[OFFEN: Verfahren des Abgleichs, z. B. Export auf DC02 und Import auf DC01 mit `Export-NpsConfiguration`/`Import-NpsConfiguration`, und wann er erfolgt]] [[QUELLE: Microsoft Learn, NPS-Konfiguration exportieren und importieren]].

**Sperren eines Zertifikats.** Wird ein Computerzertifikat gesperrt, merkt das NPS erst bei der nächsten Anmeldung des Geräts. Ein Change of Authorization (CoA) ist nicht eingerichtet [[OFFEN: Reauthentifizierungsintervall an den Switches]]. Ein gesperrtes Gerät bleibt also am Netz, bis es sich neu anmeldet: nach erneutem Einstecken oder bei einer Reauthentifizierung durch den Switch.

**Rückbau (A4).** Für jeden Switch bereitete ich vor dem Wartungsfenster einen Rückbauweg vor: Sicherung der bisherigen Konfiguration und die Befehlsfolge, mit der die Ports zur Port-Security zurückkehren [[NACHWEIS: Umstellungs- und Rückbauplan als Anlage]].

**Protokollierung.** NPS protokolliert Geräte- und Benutzernamen sowie MAC-Adressen, also personenbezogene Daten. [[OFFEN: mit der Kanzleileitung vereinbarter Umfang und Aufbewahrungsdauer der Protokolle]]

# 5 Umsetzung

Die Umsetzung erfolgte in der Reihenfolge Zertifizierungsstelle → NPS → Gruppenrichtlinie → Switches, weil jeder Schritt den vorigen voraussetzt: Ohne Computerzertifikate schlägt EAP-TLS fehl, und erst wenn NPS antwortet, darf ein Switch auf 802.1X umgestellt werden.

## 5.1 Zertifizierungsstelle und Computerzertifikate

Ich richtete eine einstufige Unternehmens-Zertifizierungsstelle (Enterprise CA) mit AD CS auf dem Mitgliedsserver CA01 ein, nicht auf einem Domänencontroller [[QUELLE: Microsoft Learn, AD CS – Planung und bewährte Methoden]] [[OFFEN: Name der CA, Schlüssellänge, Gültigkeit des CA-Zertifikats]].

**Computerzertifikate.** Die Zertifikatvorlage für die Notebooks ist eine Kopie der Vorlage „Arbeitsstationsauthentifizierung“ mit der erweiterten Schlüsselverwendung (EKU) Clientauthentifizierung und einer Gültigkeit von einem Jahr. Registrieren und automatisch registrieren dürfen nur Domänencomputer; zu weit gefasste Vorlagenrechte sind ein bekannter Angriffsweg gegen AD CS [[QUELLE: Fachbeitrag zu Fehlkonfigurationen von AD-CS-Zertifikatvorlagen]]. Verteilt werden die Zertifikate per automatischer Registrierung über eine Gruppenrichtlinie; damit verlängern sie sich auch selbst, solange das Notebook im Netz ist [[QUELLE: Microsoft Learn, automatische Registrierung von Zertifikaten]].

**Serverzertifikat für NPS.** NPS erhielt ein Serverzertifikat derselben Zertifizierungsstelle, damit die Notebooks den Server prüfen können [[OFFEN: Vorlage des NPS-Serverzertifikats, z. B. „RAS- und IAS-Server“ mit EKU Serverauthentifizierung, bestätigen]].

**Sperrliste.** NPS prüft bei EAP-TLS standardmäßig, ob das Clientzertifikat gesperrt ist [[QUELLE: Microsoft Learn, NPS – Zertifikatsperrprüfung bei EAP-TLS]]. Ist die Sperrliste abgelaufen oder ihr Verteilungspunkt nicht erreichbar, schlagen alle EAP-TLS-Anmeldungen fehl. Deshalb veröffentlicht CA01 die Sperrliste über zwei Verteilungspunkte, HTTP und LDAP, mit einer Gültigkeit von 7 Tagen und 2 Tagen Überlappung. Fällt CA01 aus, bleibt die zuletzt veröffentlichte Sperrliste bis zu ihrem Ablauf gültig; so lange laufen die Anmeldungen weiter [[OFFEN: Server, auf dem der HTTP-Verteilungspunkt liegt; Überwachung des Ablaufdatums der Sperrliste]].

**Erstes Zertifikat und abgelaufene Zertifikate.** Ein Notebook ohne gültiges Zertifikat landet in VLAN 40 und erreicht von dort weder Domänencontroller noch CA01; es kann sich also nicht selbst ein Zertifikat holen. Neue Notebooks erhalten ihr erstes Zertifikat deshalb an einem Bereitstellungsport im abgeschlossenen IT-Raum, der statisch auf VLAN 10 steht. Über denselben Port kommt ein Notebook wieder ins Netz, dessen Zertifikat abgelaufen ist, etwa nach langer Abwesenheit.

Eine einstufige CA ist zugleich Stammzertifizierungsstelle und muss dauerhaft online sein. Für den Piloten nahm ich das in Kauf, weil eine zweistufige PKI mit Offline-Root zur ausgeschlossenen PKI-Betriebsorganisation gehört (Abschnitt 1.5) [[OFFEN: eigene Begründung bestätigen oder ergänzen]].

Prüfung: [[NACHWEIS: Screenshot der Zertifikatsverwaltung eines Notebooks bzw. Liste der ausgestellten Zertifikate – 24 von 24 Notebooks]]

Abbildung 4 zeigt die Berechtigungen der Zertifikatvorlage.

![Abbildung 4: Zertifikatvorlage, Reiter Sicherheit (Illustration, KI-erzeugt, kein Nachweis)](anlagen/abb4-zertifikatvorlage.jpeg)

## 5.2 NPS auf beiden Domänencontrollern

Ich installierte die NPS-Rolle auf beiden Domänencontrollern und registrierte sie im AD, damit NPS die Einwähleigenschaften der Konten lesen darf [[QUELLE: Microsoft Learn, NPS im Active Directory registrieren]]. Die fünf Access-Switches trug ich als RADIUS-Clients ein [[OFFEN: gemeinsamer geheimer Schlüssel je Switch oder gemeinsam? – Wert nicht in die Doku]].

Danach legte ich die Netzwerkrichtlinien an: für Domänencomputer mit EAP-TLS und VLAN 10, für die drei MAB-Gruppen mit PAP und VLAN 20 bzw. 30 (Abschnitt 4.3) [[OFFEN: Reihenfolge der Richtlinien und weitere Bedingungen, z. B. NAS-Port-Type]]. Die VLAN-Zuweisung erfolgt über die Attribute aus Abschnitt 4.3. Die Richtlinien legte ich auf einem Server an und übertrug sie auf den zweiten [[OFFEN: Verfahren bestätigen, siehe Abschnitt 4.3]].

Prüfung: [[NACHWEIS: Screenshot der Netzwerkrichtlinien und NPS-Ereignisse einer erfolgreichen Anmeldung]]

Abbildung 3 zeigt die Netzwerkrichtlinie für die Notebooks.

![Abbildung 3: NPS-Netzwerkrichtlinie mit den VLAN-Attributen (Illustration, KI-erzeugt, kein Nachweis)](anlagen/abb3-nps-richtlinie.jpeg)

## 5.3 Gruppenrichtlinie für die kabelgebundene Anmeldung

Damit sich die Notebooks ohne Benutzereingriff anmelden (A1), erstellte ich eine Gruppenrichtlinie für kabelgebundene Netzwerke (IEEE 802.3): Dienst „Automatische Konfiguration für Kabelnetzwerke“ (dot3svc) auf automatischen Start, weil er standardmäßig nur manuell startet; EAP-TLS mit Computerzertifikat; Prüfung des Serverzertifikats gegen die eigene Stammzertifizierungsstelle; Authentifizierungsmodus „Computerauthentifizierung“ [[QUELLE: Microsoft Learn, Richtlinien für kabelgebundene Netzwerke (IEEE 802.3)]].

Den Modus „Computerauthentifizierung“ wählte ich, weil die Notebooks nur Computerzertifikate haben. Mit „Benutzer- oder Computerauthentifizierung“ versucht Windows nach der Benutzeranmeldung eine Anmeldung mit Benutzerzertifikat; ohne ein solches schlägt sie fehl, und das Notebook fiele in VLAN 40.

Abbildung 5 zeigt die Einstellung in der Gruppenrichtlinie.

![Abbildung 5: Gruppenrichtlinie für Kabelnetzwerke (Illustration, KI-erzeugt, kein Nachweis)](anlagen/abb5-gpo-kabelnetz.jpeg)

## 5.4 Umstellung der Access-Switches

Die fünf Access-Switches stellte ich in den Wartungsfenstern um [[OFFEN: welcher Switch an welchem Samstag]]. Je Switch ging ich gleich vor:

1. Konfiguration sichern,
2. beide NPS-Server als RADIUS-Server eintragen, DC02 vor DC01,
3. auf den Access-Ports 802.1X mit MAB als Rückfall und das Gäste-VLAN 40 für fehlgeschlagene Anmeldungen aktivieren, auf Telefonports zusätzlich das Voice-VLAN 30,
4. Uplinks und Ports zu Infrastrukturgeräten ausnehmen,
5. Stichprobe mit einem Notebook und einem Drucker.

Wann der Switch von 802.1X auf MAB zurückfällt, hängt von seinen Zeitgebern ab: Ein Gerät ohne Supplicant wird erst per MAB angemeldet, wenn der Switch keine 802.1X-Antwort mehr erwartet [[QUELLE: Aruba Access Security Guide, Zusammenspiel von 802.1X und MAC-Authentifizierung]] [[OFFEN: eingestellte Zeitgeber und Reihenfolge von 802.1X und MAB am Aruba 2930F]].

[[OFFEN: Konfigurationsauszug eines Ports (herstellerspezifisch, ohne Schlüssel) als Anlage A4; Ports, die bewusst ohne 802.1X bleiben, darunter der Bereitstellungsport im IT-Raum]]

[[OFFEN: Vier-Augen-Prüfung der Switch-Konfiguration durch den Teamleiter Netzwerk – ja/nein]]

Abbildung 6 zeigt die Portkonfiguration eines Access-Switches.

![Abbildung 6: Portkonfiguration am Aruba 2930F (Illustration, KI-erzeugt, kein Nachweis)](anlagen/abb6-switch-port.jpeg)

## 5.5 Firewall-Freigabe für das Gäste-VLAN

Die Regeln für VLAN 40 auf dem Firewall-Cluster (Sophos XGS 2100) setzte Herr Lenk; ich lieferte die Vorgabe: aus VLAN 40 nur Internetzugang, kein Zugriff auf VLAN 10, 20 und 30. Weil alle VLAN-Gateways auf der Firewall liegen, genügt diese eine Stelle [[OFFEN: Rollenverteilung so bestätigen]].

# 6 Test und Qualitätssicherung

## 6.1 Testkonzept

Jede Muss-Anforderung erhielt mindestens einen Testfall; dazu kamen T6 (Ausfall eines NPS-Servers) und T8 (Anmeldedauer). Die Tests liefen am 20.03.2027 im Wartungsfenster. Getestet wurde an den echten Endgeräten des Standorts, bei T3 mit einem privaten Fremdgerät [[OFFEN: welches Gerät, welches Betriebssystem]].

Tabelle 11: Zuordnung von Anforderungen und Testfällen

| Anforderung | Testfälle |
|---|---|
| A1 Notebooks ohne Benutzereingriff | T1 |
| A2 Rückfallverfahren | T4, T5 [[OFFEN: Testfall für die 2 Konferenzraumsysteme fehlt]] |
| A3 Gäste-VLAN ohne Zugriff auf interne Netze | T2, T3 |
| A4 Rückbau unter 15 min | T7 |
| zusätzlich: Ausfallsicherheit | T6 |
| zusätzlich: Anmeldedauer | T8 |

## 6.2 Testergebnisse

Tabelle 12: Soll-Ist-Vergleich der Tests, Pilot Plagwitz, 20.03.2027 (Ergebnisse fiktiv)

| Nr. | Testfall | Soll | Ist | Bewertung |
|---|---|---|---|---|
| T1 | Domänen-Notebook mit Zertifikat | VLAN 10, ohne Benutzereingriff | 24 von 24 Geräten in VLAN 10 | erfüllt |
| T2 | Notebook ohne Zertifikat | VLAN 40 | VLAN 40 | erfüllt |
| T3 | Privates Fremdgerät | VLAN 40, kein Zugriff auf VLAN 10/20/30 | VLAN 40; Ping und SMB in interne Netze abgewiesen | erfüllt |
| T4 | Drucker per MAB | VLAN 20 | 4 von 4 in VLAN 20 | erfüllt |
| T5 | IP-Telefon | VLAN 30 | 7 von 8 in VLAN 30; ein nicht inventarisiertes Altgerät landete in VLAN 40, weil seine MAC-Adresse in der Geräteliste fehlte | nicht erfüllt, nachgearbeitet |
| T6 | Ausfall eines NPS-Servers | Anmeldung über den zweiten Server | Anmeldung über den zweiten Server nach 12 s | erfüllt (Umschaltzeit ohne vorab festgelegten Grenzwert) |
| T7 | Rückbau eines Switches | unter 15 min | 9 min | erfüllt |
| T8 | Anmeldedauer am Port | unter 10 s | Mittel 4,2 s aus 10 Messungen | erfüllt |

[[NACHWEIS: Testprotokoll mit Datum, Gerät, Port, zugewiesenem VLAN und NPS-Ereignis je Testfall (Anlage A1)]]

Zu einzelnen Tests:

- **T3:** [[OFFEN: Ziele der Verbindungsversuche (welche Adressen in VLAN 10, 20, 30) und Werkzeug]].
- **T5:** Das NPS-Ereignisprotokoll zeigte für das Telefon das Ereignis 6273 (Zugriff verweigert) [[QUELLE: Microsoft Learn, NPS-Ereignis 6273]]. Ursache war, dass seine MAC-Adresse in der Geräteliste fehlte: Das Altgerät war nicht inventarisiert, also gab es kein MAB-Konto dafür. Ich legte das Konto nach und prüfte erneut; das Telefon kam in VLAN 30 [[NACHWEIS: NPS-Ereignis 6273 und Nachtest T5 mit Datum]]. Das Telefon läuft damit wie die übrigen sieben über MAB; eine statische Sonderkonfiguration gibt es nicht.
- **T6:** [[OFFEN: Wie wurde der Ausfall herbeigeführt (Dienst gestoppt, Netzwerk getrennt) und wie die 12 s gemessen?]] Ein Grenzwert für die Umschaltzeit war vorab nicht festgelegt. Die 12 s liegen über den 10 s aus T8, messen aber etwas anderes: T8 die normale Anmeldung, T6 die Anmeldung, bei der der Switch den ersten Server erst als ausgefallen erkennen muss. Wie lange das dauert, bestimmen am Switch die Wartezeit auf eine RADIUS-Antwort und die Zahl der Wiederholungen [[QUELLE: Aruba Access Security Guide, RADIUS-Timeout und Wiederholungen]] [[OFFEN: eingestellte Werte]].
- **T7:** gemessen an einem der fünf Switches [[OFFEN: welcher, wie viele Ports]]. Die Zeit gilt für diesen Switch; an den übrigen vier wurde der Rückbau nicht gemessen.
- **T8:** gemessen nur an Notebooks per EAP-TLS [[OFFEN: Messverfahren, z. B. Zeit vom Einstecken bis zum Ereignis „Zugriff gewährt“ im NPS-Protokoll; Streuung der 10 Werte]]. Für MAB-Geräte und für unbekannte Geräte bis zur Zuweisung von VLAN 40 liegt keine Messung vor; dort kommt die Wartezeit bis zum Rückfall auf MAB hinzu (Abschnitt 5.4).

**Ergebnis je Anforderung:**

- A1 erfüllt (T1: 24 von 24).
- A2 teilweise erfüllt: Drucker 4 von 4, Telefone 8 von 8 nach der Nacharbeit aus T5; für die 2 Konferenzraumsysteme liegt kein Testergebnis vor. Damit sind 12 von 14 Geräten nachweislich über das Rückfallverfahren im richtigen VLAN.
- A3 erfüllt für die getesteten Fälle (T2, T3), mit den Grenzen unten.
- A4 erfüllt nur für den gemessenen Switch (T7: 9 min); für die übrigen vier ist der Rückbau nicht nachgewiesen.

**Grenzen der Tests.** Folgende Fälle habe ich nicht getestet; die Aussagen in Kapitel 8 gelten nur ohne sie:

- ein Notebook mit der gefälschten MAC-Adresse eines Druckers (was erreicht es aus VLAN 20?),
- der Ausfall beider NPS-Server; ein Critical-VLAN für diesen Fall gibt es nicht (Abschnitt 4.3),
- ein gesperrtes oder abgelaufenes Computerzertifikat,
- DHCP, DNS und Internetzugang in VLAN 40,
- ein Notebook hinter einem Telefon,
- in T3 weitere Zugriffe als Ping und SMB, etwa RDP, LDAP und DNS zu den Domänencontrollern, die Weboberflächen der Drucker und die Verwaltung von Switches und Firewall.

Abbildung 7 zeigt das NPS-Ereignis zu T5, Abbildung 8 den Test T3 aus dem Gäste-VLAN.

![Abbildung 7: Ereignis 6273 zum Telefon aus T5 (Illustration, KI-erzeugt, kein Nachweis)](anlagen/abb7-ereignis-6273.jpeg)

![Abbildung 8: Test T3 aus dem Gäste-VLAN (Illustration, KI-erzeugt, kein Nachweis)](anlagen/abb8-test-gaeste-vlan.jpeg)

# 7 Einführung und Übergabe

## 7.1 Abnahme

Herr Lenk als Projektbetreuer und Frau Oelschläger als IT-Verantwortliche des Kunden nahmen den Piloten am 24.03.2027 ab [[NACHWEIS: Abnahmeprotokoll, Anlage A5]]. [[PRÜFEN: Laut Antrag sollte die Kanzleileitung abnehmen – war sie beteiligt oder wurde die Abnahme delegiert?]] [[OFFEN: Vorbehalte im Abnahmeprotokoll, z. B. zum Telefon aus T5 oder zu den Konferenzraumsystemen]]

## 7.2 Einweisung und Dokumentation

Frau Oelschläger erhielt eine Einweisung in die Aufnahme neuer Geräte (erstes Zertifikat am Bereitstellungsport bzw. MAB-Konto im AD), die Fehlersuche über die NPS-Ereignisse und den Rückbau eines Switches [[OFFEN: Datum und Dauer der Einweisung]]. Grundlage ist die Administratordokumentation am Ende dieses Dokuments.

# 8 Fazit

## 8.1 Soll-Ist-Vergleich

Tabelle 13: Soll-Ist-Vergleich der Projektzeit gegen den Antrag (Stunden fiktiv)

| Phase | geplant (h) | tatsächlich (h) | Differenz (h) | Begründung |
|---|---|---|---|---|
| 1 Analyse | 5 | 5 | 0 | – |
| 2 Konzept | 6,5 | 6,5 | 0 | – |
| 3 Detailplanung | 4 | 4 | 0 | – |
| 4 Umsetzung | 10 | 10,5 | +0,5 | Nacharbeit am Telefon aus T5 (Ursache suchen, MAB-Konto nachlegen) |
| 5 Test und Qualitätssicherung | 5 | 5 | 0 | – |
| 6 Übergabe | 3,5 | 3,5 | 0 | – |
| 7 Projektdokumentation | 4,5 | 4,5 | 0 | – |
| 8 Puffer | 1,5 | 1 | −0,5 | 0,5 h an die Umsetzung abgegeben |
| **Summe** | **40** | **40** | **0** | |

[[NACHWEIS: Zeitnachweis bzw. Projekttagebuch mit den tatsächlichen Stunden je Phase]]
Der Puffer ist keine Tätigkeit. Laut Planung waren 1,5 h Puffer vorgesehen; davon gingen 0,5 h in die Nacharbeit aus T5, die in der Umsetzung gebucht ist. Die verbleibende 1 h steht in der Tabelle als Puffer, weil ihre Zuordnung zu einer Tätigkeit nicht belegt ist [[OFFEN: Wofür wurde die 1 h verwendet? Tätigkeit zuordnen; falls ungenutzt, beträgt der Ist-Aufwand 39 h]].

Der Rahmen von 40 h wurde eingehalten. Die einzige Abweichung war die Nacharbeit aus T5; sie ließ sich aus dem Puffer decken.

**Abweichungen vom Antrag in der Sache:**

- Ein Telefon war nicht inventarisiert und kam erst nach dem Nachtrag seines MAB-Kontos in VLAN 30 (T5).
- Für die Konferenzraumsysteme fehlt ein Testergebnis; A2 ist nur zu 12 von 14 Geräten nachgewiesen.
- Die Abnahme erfolgte durch Projektbetreuer und IT-Verantwortliche, nicht wie im Antrag geplant mit der Kanzleileitung (Abschnitt 7.1).
- Zusätzlich zum Antrag wurde eine Zertifizierungsstelle auf CA01 aufgebaut; der Antrag hatte den Umfang der Zertifikatsausgabe noch offengelassen.
- Statt zwei Wartungsfenstern wurden drei genutzt (06.03., 13.03., 20.03.2027); die Sachkosten stiegen dadurch auf 270,00 €.

**Zielerreichung.** Am Standort Plagwitz erhielten in den Tests ein Notebook ohne Zertifikat und ein privates Fremdgerät nur das Gäste-VLAN, und aus VLAN 40 wurden Ping und SMB in die internen Netze abgewiesen (T2, T3). Für den Anlass des Projekts, ein Mandantengerät im Büro-VLAN, ist das der Fall, den die Tests abdecken. Die Aussage gilt nicht für:

- ein Gerät mit der gefälschten MAC-Adresse eines MAB-Geräts; es erhält VLAN 20 bzw. 30 (Abschnitt 4.3),
- Ports, die bewusst ohne 802.1X bleiben (Abschnitt 5.4),
- die ungetesteten Fälle aus Abschnitt 6.2 („Grenzen der Tests“).

A2 ist zu 12 von 14 Geräten nachgewiesen, A4 an einem von fünf Switches.

## 8.2 Lessons Learned

[[OFFEN: eigene Erfahrungen, z. B. dass ein Abgleich der Inventarliste mit den tatsächlich angeschlossenen MAC-Adressen vor dem Wartungsfenster das nicht inventarisierte Telefon aus T5 gezeigt hätte]]

## 8.3 Ausblick

- **Standort Zentrum:** 9 Switches und 83 Endgeräte nach demselben Ablauf. Vorab sollte die Inventarliste gegen die tatsächlich angeschlossenen MAC-Adressen abgeglichen und die 802.1X-Fähigkeit der 4 Konferenzraumsysteme und 3 Zeiterfassungsterminals geklärt werden.
- **Nachholen der fehlenden Tests:** gefälschte Drucker-MAC, Ausfall beider NPS-Server, gesperrtes Zertifikat, Notebook hinter Telefon (Abschnitt 6.2).
- **Critical-VLAN:** festlegen, was an den Ports geschieht, wenn kein NPS-Server erreichbar ist.
- **Eigenes VLAN für Konferenzraumsysteme:** trennt sie von den Druckern (Abschnitt 4.3).
- **NPS auf eigenen Mitgliedsservern:** Heute sprechen die Switches direkt mit den Domänencontrollern, also mit den am stärksten zu schützenden Systemen des AD. NPS auf eigenen Servern würde das trennen.
- **PKI:** Sperrprozess, Zertifikatslebenszyklus und die Überwachung der Sperrliste sind nicht Teil des Projekts und müssen vor dem Ausrollen am Zentrum geregelt werden.
- [[OFFEN: weitere Punkte, z. B. WLAN mit demselben NPS]]

# Quellenverzeichnis

[[QUELLE: IEEE 802.1X-2020 – Port-Based Network Access Control; Fundstelle der Rollenbeschreibung]]
[[QUELLE: RFC 3580 – IEEE 802.1X RADIUS Usage Guidelines; Abschnitt zur VLAN-Zuweisung, Abrufdatum]]
[[QUELLE: RFC 5216 – The EAP-TLS Authentication Protocol; Abrufdatum]]
[[QUELLE: Microsoft Learn – Network Policy Server (NPS); URL, Abrufdatum]]
[[QUELLE: Microsoft Learn – NPS MAC-Adressautorisierung; URL, Abrufdatum]]
[[QUELLE: Microsoft Learn – Active Directory-Zertifikatdienste, Planung; URL, Abrufdatum]]
[[QUELLE: Microsoft Learn – Credential Guard, bekannte Probleme mit MSCHAPv2; URL, Abrufdatum]]
[[QUELLE: Microsoft Learn – Richtlinien für kabelgebundene Netzwerke (IEEE 802.3); URL, Abrufdatum]]
[[QUELLE: FreeRADIUS-Dokumentation; URL, Version, Abrufdatum]]
[[QUELLE: PacketFence-Administrationshandbuch; URL, Version, Abrufdatum]]
[[QUELLE: Beleg zur Fälschbarkeit von MAC-Adressen, z. B. BSI IT-Grundschutz]]
[[QUELLE: RFC 2868 – RADIUS Attributes for Tunnel Protocol Support; Werte von Tunnel-Type und Tunnel-Medium-Type, Abrufdatum]]
[[QUELLE: Microsoft Learn – Fine-Grained Password Policies; URL, Abrufdatum]]
[[QUELLE: Microsoft Learn – NPS-Zertifikatsperrprüfung bei EAP-TLS; URL, Abrufdatum]]
[[QUELLE: Microsoft Learn – automatische Registrierung von Zertifikaten; URL, Abrufdatum]]
[[QUELLE: Microsoft Learn – NPS-Konfiguration exportieren/importieren (Export-NpsConfiguration); URL, Abrufdatum]]
[[QUELLE: Microsoft Learn – NPS-Ereignis 6273; URL, Abrufdatum]]
[[QUELLE: Microsoft Learn – PEAP, Prüfung des Serverzertifikats; URL, Abrufdatum]]
[[QUELLE: Beleg zur Schwäche von MSCHAPv2; Fundstelle]]
[[QUELLE: Fachbeitrag zu Fehlkonfigurationen von AD-CS-Zertifikatvorlagen; Fundstelle]]
[[QUELLE: Aruba Access Security Guide für 2930F, Firmware WC.16.11 (802.1X, MAC-Authentifizierung, Voice-VLAN, RADIUS-Timeouts); URL, Abrufdatum]]

## Hilfsmittel

[[OFFEN: wird auf Wunsch des Prüflings ergänzt (Werkzeug, Modell, Zeitraum, Zweck); Einsatz ist in der Projektakte protokolliert]]

# Glossar und Abkürzungsverzeichnis

Tabelle 15: Abkürzungen

| Abkürzung | Bedeutung |
|---|---|
| AD | Active Directory |
| AD CS | Active Directory Certificate Services (Active Directory-Zertifikatdienste) |
| CA | Certificate Authority (Zertifizierungsstelle) |
| CoA | Change of Authorization: RADIUS-Nachricht, mit der der Server eine bestehende Portfreigabe nachträglich ändert |
| CRL | Certificate Revocation List (Sperrliste) |
| EAP | Extensible Authentication Protocol |
| EAP-TLS | EAP mit Transport Layer Security, gegenseitige Authentifizierung über Zertifikate |
| EKU | Extended Key Usage (erweiterte Schlüsselverwendung eines Zertifikats) |
| FGPP | Fine-Grained Password Policy: Kennwortrichtlinie im AD für einzelne Gruppen |
| MAB | MAC Authentication Bypass: Anmeldung über die MAC-Adresse als Rückfall |
| NAC | Network Access Control |
| NPS | Network Policy Server, RADIUS-Serverrolle von Windows Server |
| PAP | Password Authentication Protocol, einfache Anmeldung mit Name und Kennwort |
| PEAP-MSCHAPv2 | Protected EAP mit Kennwortanmeldung über MSCHAPv2 |
| PKI | Public-Key-Infrastruktur |
| RADIUS | Remote Authentication Dial-In User Service |
| VLAN | Virtual Local Area Network |

# Anlagen

## Anlagenverzeichnis

Tabelle 14: Anlagenverzeichnis

| Nr | Anlage | Verweis im Textteil (Kapitel) |
|---|---|---|
| A1 | Testprotokoll T1 bis T8 mit Nachtest T5 [[NACHWEIS]] | 6.2 |
| A2 | Nutzwertanalyse (`nutzwertanalyse.csv`, Rechenausgabe) | 4.2 |
| A3 | Kosten- und Amortisationsrechnung mit Monatstabelle | 3.2 |
| A4 | Konfigurationsauszug Access-Port, geschwärzt [[OFFEN]] | 5.4 |
| A5 | Abnahmeprotokoll vom 24.03.2027 [[NACHWEIS]] | 7.1 |
| A6 | Netzplan Plagwitz (Abbildung 1) [[NACHWEIS]] | 4.3 |
| A7 | Umstellungs- und Rückbauplan je Switch [[NACHWEIS]] | 4.3 |

# Kundendokumentation

[[OFFEN: Kurzinformation für die Beschäftigten in Plagwitz (was sich am Arbeitsplatz ändert, was bei „kein Netz“ zu tun ist) – oder begründen, warum sie entfällt; Vorlage templates/kunden-dokumentation.md]]

# Administratordokumentation

[[OFFEN: Geräteaufnahme (Zertifikat, MAB-Eintrag), Fehlersuche über NPS-Ereignisse, Rückbau eines Switches; Vorlage templates/admin-dokumentation.md, max. 10 Seiten]]
