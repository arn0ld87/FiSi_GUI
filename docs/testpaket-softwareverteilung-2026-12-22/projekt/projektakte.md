# Projektakte

> **Testfall – frei erfundenes Projekt.** Alle Angaben und „Nachweise“ sind Teil der Fiktion.
>
> Status: **BELEGT** (Nachweis vorhanden, Ort angegeben) · **ANGABE** (vom Prüfling gesagt, noch ohne Nachweis) · **OFFEN** (fehlt)
> Diese Datei wird nicht abgegeben. Stand: Phase 6 (Abschluss), 30.04.2027

## Rahmen

| Feld | Wert | Status |
|---|---|---|
| Art der Arbeit (A/B/C/D) | B, IHK-Abschlussprojekt (Testfall) | ANGABE |
| Titel / Thema | Einführung einer automatisierten Windows-Installation und Softwareverteilung mit einer Pilotgruppe bei der Elsterwerk Metallbau GmbH | BELEGT: projektantrag.md, Abschnitt 1 |
| Prüfling, Ausbildungsform (Ausbildung/Umschulung), Ausbildungsjahr | Lukas Brenner (fiktiv), Ausbildung, 3. Jahr | ANGABE |
| Zuständige Stelle (IHK zu Leipzig / Schule / Bildungsträger) | IHK zu Leipzig | ANGABE |
| Prüfungstermin / Abgabefrist | Sommer 2027 | ANGABE |
| Umfang (Stunden, Seiten) laut Vorgabe | höchstens 40 Stunden, 15 bis 25 Seiten Textteil | BELEGT: references/ihk-anforderungen.md |
| Spezielle Vorgaben (Merkblatt, Lehrkraft, Formatvorlage) | Kunden- und Administratordokumentation als eigene Teile | BELEGT: references/ihk-anforderungen.md |
| Regeln zur KI-Nutzung (Quelle) | an der Einsatzstelle und unter „Hilfsmittel“ kennzeichnen | ANGABE |
| Ausgabeformat | PDF, zusätzlich DOCX und HTML | ANGABE |
| Ausbildungsberuf | Fachinformatiker/-in Fachrichtung Systemintegration | ANGABE |
| Antragsfrist | 01.03.2027 | ANGABE |
| Freigabe des Betriebs | 12.02.2027 | BELEGT: betriebliche-freigabe.md |
| Genehmigung | 19.03.2027, genehmigt mit einem Hinweis | BELEGT: genehmigungsbescheid-muster.md |
| Abgabetag laut Genehmigungsbescheid | 14.05.2027 | BELEGT: genehmigungsbescheid-muster.md |

## Betrieb und Auftrag

| Feld | Wert | Status |
|---|---|---|
| Betrieb / Abteilung (ggf. anonymisiert) | Elsterwerk Metallbau GmbH | ANGABE |
| Größe | 62 Beschäftigte, IT-Abteilung mit 3 Personen | ANGABE |
| Auftraggeber (Rolle) | Katrin Vogt, IT-Leiterin und Ausbilderin | ANGABE |
| Ausgangsproblem (mit Zahlen) | ca. 3 h Handarbeit je PC, 14 Installationen im Jahr, 5 h Updates im Monat, 31 von 48 PCs aktuell (64,6 %) | ANGABE |
| Ziel (messbar) | höchstens 45 min je Installation an 3 PCs gemessen, 5 Programme, 8 von 8 Pilot-PCs aktuell | BELEGT: projektantrag.md, Abschnitt 4.2 |
| Abgrenzung | keine übrigen 40 PCs, kein CAD/ERP, keine Windows-Updates, keine Smartphones, keine Steuerrechner, keine Beschaffung | BELEGT: projektantrag.md, Abschnitt 3.3 |

## Systeme und Umgebung

| System | Version | Rolle | Status |
|---|---|---|---|
| PC-Arbeitsplätze (48) | Windows 11 Pro | 41 Desktop-PCs, 7 Notebooks | ANGABE |
| Pilotgruppe (8 PCs) | Windows 11 Pro | 3 Neuinstallationen, 5 bestehende PCs | ANGABE |
| DHCP, DNS, Active Directory | Windows Server 2022 | vorhanden | ANGABE |
| Virtualisierungsserver | Windows Server 2022 mit Hyper-V | vorhanden, nimmt `opsi01` auf | ANGABE |
| `dc01`, 192.168.10.10 | Windows Server 2022 | AD, DNS, DHCP | ANGABE |
| Verteilserver `opsi01`, 192.168.10.20 | opsi 4.3 auf Debian 13, 2 Kerne, 4 GB RAM, 200 GB SSD | in Betrieb seit 13.04.2027 | BELEGT: projektdokumentation.md, Tabelle 11 und Kapitel 5.1 |

## Entscheidungen

| Nr | Entscheidung | Alternativen | Kriterien/Begründung | Wer hat entschieden | Status |
|---|---|---|---|---|---|
| E1 | Pilotgruppe mit 8 PCs statt aller 48 | alle PCs im Projekt | passt nicht in 40 h, kleineres Risiko | Lukas Brenner mit Katrin Vogt | ANGABE |
| E2 | opsi | Microsoft Intune, weiter von Hand | Nutzwert 7,90 zu 6,40 zu 4,20; TCO über 5 Jahre 7.463,10 € zu 30.066,00 € zu 24.480,00 € | Lukas Brenner, Zustimmung Katrin Vogt am 09.04.2027 | BELEGT: wirtschaftlichkeit.md, nutzwertanalyse.csv |
| E3 | Secure Boot nur während der Installation ausschalten | Basic-Lizenz (nur bis 30 Clients); Lizenz Enterprise (899,00 € im Jahr) | 14 × 3 min = 42 min oder 33,60 € im Jahr; Kontrolle über Anforderung AF7 | Lukas Brenner mit Katrin Vogt am 09.04.2027 | BELEGT: projektdokumentation.md, Kapitel 4.3 |
| E4 | DHCP bleibt auf `dc01` | DHCP von opsi | zwei DHCP-Server im selben Netz könnten sich stören | Lukas Brenner | ANGABE |
| E5 | opsi als Paketinstallation auf Debian 13 | Docker | niemand in der IT-Abteilung kennt Docker, Updates laufen mit dem System | Lukas Brenner | BELEGT: projektdokumentation.md, Kapitel 5.1 |
| E6 | opsi-Agent an 5 PCs einzeln installieren | Verteilung vom Server | keine Lockerung der Firewall für wenige PCs | Lukas Brenner | BELEGT: projektdokumentation.md, Kapitel 5.5 |
| E7 | neue Versionen erst nach 16:00 Uhr bereitstellen | jederzeit | ein Neustart am Mittag würde sonst die Installation starten | Lukas Brenner mit Katrin Vogt | BELEGT: projektdokumentation.md, Kapitel 5.5 |

## Lizenzrecherche opsi (Stand 22.12.2026, echte Quellen)

| Aussage | Quelle |
|---|---|
| Der Kern ist kostenfrei. Secure Boot ist eine kostenpflichtige Erweiterung. | docs.opsi.org, opsi 4.3, „OPSI-Erweiterungen“ |
| Die kostenlose Basic-Lizenz enthält Secure Boot, gilt aber nur bis 30 Clients und für das laufende Kalenderjahr. | wie oben |
| Wird die lizenzierte Client-Zahl überschritten, schaltet sich das Modul automatisch ab. Für 48 PCs reicht Basic also nicht. | wie oben |
| Enterprise (mit Secure Boot): Jahresfreischaltung, mindestens 100 Clients, 8,99 € netto je Client, also mindestens 899 € netto. | uib GmbH, Leistungsbeschreibung, gültig ab Dezember 2026 |

Mit der Kaufversion (899 € im Jahr, 74,92 € im Monat) läge die Amortisation bei 7,78 statt 5,93 Monaten.

## Zahlen für Wirtschaftlichkeit (Planwerte)

| Wert | Betrag | Quelle | Status |
|---|---|---|---|
| Stundensatz Prüfling | 18,00 € | interner Satz | ANGABE |
| Stundensatz Ausbilderin | 55,00 € | interner Satz | ANGABE |
| Stundensatz Administrator / IT-Stunde | 48,00 € | interner Satz | ANGABE |
| Prüfling 40 h | 720,00 € | Rechner der App | BELEGT |
| Ausbilderin 6 h | 330,00 € | Rechner der App | BELEGT |
| Administrator, Einweisung 2 h | 96,00 € | Rechner der App | BELEGT |
| SSD | 240,00 € | Angebot (fiktiv) | ANGABE |
| Einbindung der übrigen 40 PCs, 10 h | 480,00 € | 15 min je PC, geschätzt | ANGABE |
| **Projektkosten** | **1.866,00 €** | Rechner der App | BELEGT |
| Gesparte Zeit im Jahr | 79,5 h | 14 × 2,25 h + 12 × 4 h | ANGABE |
| Einsparung im Monat | 318,00 € | 79,5 h × 48 € ÷ 12 | ANGABE |
| Arbeitszeit vorher / nachher | 102 h / 22,5 h im Jahr | Projektdokumentation, Tabelle 7 | ANGABE |
| TCO opsi mit Lizenz Enterprise, 5 Jahre | 11.958,10 € | Rechner der App | BELEGT |
| Amortisation bei halber Einsparung | 11,98 Monate | Rechner der App | BELEGT |
| Amortisation, wenn Updates 2 h im Monat kosten | 7,00 Monate | Rechner der App | BELEGT |
| Amortisation, wenn nur bei Installationen gespart wird | 15,21 Monate | Rechner der App | BELEGT |
| Listenpreis Intune Plan 1 | 8,00 USD je Benutzer und Monat, gerechnet mit 8,00 € | Preisseite von Microsoft, 22.12.2026 | ANGABE |
| Strom für den Verteilserver | 39,42 € im Jahr, 3,29 € im Monat | 15 W Mehrverbrauch (Annahme), 0,30 €/kWh | ANGABE |
| Amortisation | 5,93 Monate | Rechner der App; gilt erst nach Einbindung aller 48 PCs | BELEGT |

## Durchgeführte Tätigkeiten

| Datum | Tätigkeit | Stunden | Selbst / mit wem | Nachweis (Datei, Screenshot, Log) | Status |
|---|---|---|---|---|---|
| 05.04.2027 | Ist-Aufnahme mit Zeitmessung: 180 min an einem PC | 2 | selbst | Projektdokumentation, Tabelle 4 | ANGABE |
| 06.04.2027 | Anforderungen festgelegt | 2 | mit Katrin Vogt und Timo Berger | Projektdokumentation, Tabelle 8 | ANGABE |
| 08.04.2027 | Produktvergleich und Nutzwertanalyse | 3 | selbst | nutzwertanalyse.csv | ANGABE |
| 09.04.2027 | Wirtschaftlichkeit und Soll-Konzept | 3 | selbst, Freigabe durch Katrin Vogt | wirtschaftlichkeit.md | ANGABE |
| 12.04.2027 | Testplan | 1 | selbst | Projektdokumentation, Tabelle 12 | ANGABE |
| 13.04.2027 | `opsi01` installiert, drei Konten angelegt | 3 | selbst, Platz auf dem Host von Timo Berger | Projektdokumentation, Kapitel 5.1 | ANGABE |
| 14.04.2027 | DHCP-Optionen 66 und 67 | 1 | selbst, Freigabe Katrin Vogt | Kapitel 5.2 | ANGABE |
| 14.04.2027 | Windows-Installation, Teil 1: `pc041` läuft durch | 2 | selbst | Kapitel 5.3 | ANGABE |
| 15.04.2027 | Windows-Installation, Teil 2: `nb043` ohne Netzwerktreiber | 2 | selbst | Kapitel 5.3 | ANGABE |
| 16.04.2027 | Treiber für `nb043` ergänzt (Pufferstunde) | 1 | selbst | Kapitel 5.3 | ANGABE |
| 19.04.2027 | fünf Pakete erstellt | 3 | selbst | Tabelle 13, Anlage A2 | ANGABE |
| 20.04.2027 | Pilotgruppe eingebunden | 2 | selbst | Kapitel 5.5 | ANGABE |
| 22.04.2027 | neun Tests, T4 und T7 nicht bestanden | 3 | selbst | Anlage A3 | ANGABE |
| 23.04.2027 | F1 und F2 behoben, Nachtests bestanden | 1 | selbst | Tabelle 16, Anlage A3 | ANGABE |
| 26.04.2027 | Kunden- und Administratordokumentation | 3 | selbst | Projektdokumentation, eigene Teile | ANGABE |
| 27.04.2027 | Einweisung und Abnahme | 1 | mit Timo Berger und Katrin Vogt | Anlage A5 | ANGABE |
| 28.04.2027 | Projektdokumentation, Textteil | 4 | selbst | Projektdokumentation | ANGABE |
| 29.04.2027 | Projektdokumentation, Textteil und Anlagen | 3 | selbst | Projektdokumentation | ANGABE |

Summe: 40 Stunden, davon 1 Stunde Puffer für die Umsetzung. Nachweis: zeitnachweis-muster.md.

## Messwerte

| Wert | vorher | Ziel | nachher | Nachweis |
|---|---|---|---|---|
| Arbeitszeit je Installation | 180 min | höchstens 45 min | 31, 29 und 38 min, Durchschnitt 32,7 min | Projektdokumentation, Tabelle 14 |
| automatisch verteilte Programme | 0 | 5 | 5 | Test T3 |
| aktuelle Pilot-PCs | 2 von 8 | 8 von 8 | 8 von 8 | Anlage A4 |

Nachrechnung mit 32,7 min je Installation: Einsparung 329,51 € im Monat, Amortisation 5,72 Monate (Rechner der App, wirtschaftlichkeit.md).

## KI-Einsatz (innerhalb der Geschichte)

| Datum | Stelle | Eingabe | Ergebnis | Geändert | Geprüft |
|---|---|---|---|---|---|
| 08.02.2027 | Antrag 4.4, Recherche | „Welche Lösungen gibt es, um Windows 11 über das Netzwerk zu installieren und Programme auf 48 PCs zu verteilen? Nenne Vor- und Nachteile und die Lizenzkosten.“ | Vorschlag opsi und Intune; behauptet, bei opsi sei alles kostenlos | Aussage zu den Kosten gestrichen | Herstellerdoku gelesen: Secure Boot ist kostenpflichtig, Basic nur bis 30 Clients |
| 11.02.2027 | ganzer Antrag | „Prüfe nur Rechtschreibung und Grammatik, ändere den Inhalt nicht.“ | kleine Korrekturen | übernommen | Zahlen danach mit der alten Fassung verglichen |
| 11.02.2027 | ganzer Antrag, FISI-GUI „IHK-Vorgaben prüfen“ | „Prüfe den Projektantrag streng nach dem Katalog der IHK zu Leipzig …“ | kein Ablehnungsgrund, 1 Hinweis (Titel), 8 Empfehlungen | Titel, Ergebnisoffenheit, Stundenverteilung, Secure Boot, Kosten ohne Lizenzen, Zielgruppen der Dokumentationen, Prüfkriterien | jeden Befund am Text nachgelesen, Stunden mit „Antrag prüfen“ nachgerechnet |
| 08.04.2027 | Projektdokumentation, Kapitel 4.2 | „Nenne mir zehn Kriterien, mit denen man Lösungen zur Softwareverteilung in einem Betrieb mit 48 PCs vergleichen kann.“ | zehn Kriterien | sechs ausgewählt, Gewichte und Punkte selbst festgelegt | mit den Anforderungen verglichen |
| 12.04.2027 | Projektdokumentation, Kapitel 4.5 | „Das sind meine Anforderungen und Testfälle. Welche wichtigen Testfälle fehlen?“ | vier Vorschläge | einen übernommen (T6) | mit den Anforderungen verglichen |
| 19.04.2027 | Projektdokumentation, Kapitel 5.4 | „Schreibe ein opsi-Skript, das 7-Zip aus einer MSI-Datei ohne Rückfragen installiert.“ | Entwurf ohne Prüfung des Rückgabewerts, meldet immer Erfolg | Prüfung und Entfernen der alten Version ergänzt | absichtlich falscher Dateiname, Vorlage des Herstellers |
| 26.04.2027 | Kundendokumentation | „Markiere Wörter, die jemand ohne IT-Kenntnisse nicht versteht. Schreibe den Text nicht um.“ | drei Wörter | selbst ersetzt | noch einmal gelesen, Rückfragen der Pilotgruppe |
| 28.04.2027 | Projektdokumentation, Abb. 2 bis 5 | Bildprompts aus dem Bildplan (Nano Banana) | fünf Bilder | vier zugeschnitten, Zeitplan verworfen | Beschriftungen verglichen, Balken nachgemessen |
| 29.04.2027 | Projektdokumentation, ganzer Textteil | „Prüfe nur Rechtschreibung und Grammatik, ändere den Inhalt nicht.“ | Tippfehler und Kommas | übernommen | Zahlen mit den Rechnungen verglichen |

Tatsächlicher KI-Einsatz: Das ganze Testpaket schreibt Claude (`claude-opus-5-6`) in Claude Code.

## Offene Punkte

- Termin für Präsentation und Fachgespräch steht erst in der Einladung
- Wiederherstellung von `opsi01` testen (Timo Berger, bis 31.05.2027)
- Zeit für Updates nach drei Monaten Betrieb messen

Erledigt: Der Hinweis aus der Genehmigung ist in den Kapiteln 4.1 bis 4.3 umgesetzt, siehe Kapitel 8.1.
