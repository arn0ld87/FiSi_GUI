# Projektakte

> **Testfall – frei erfundenes Projekt.** Alle „Nachweise“ sind Teil der Fiktion.
>
> Status: **BELEGT** (Nachweis vorhanden, Ort angegeben) · **ANGABE** (vom Prüfling gesagt, noch ohne Nachweis) · **OFFEN** (fehlt)
> Diese Datei wird nicht abgegeben.

## Rahmen

| Feld | Wert | Status |
|---|---|---|
| Art der Arbeit (A/B/C/D) | Betriebliche Projektarbeit FISI | ANGABE |
| Titel / Thema | Einführung einer zentralen Überwachung der Server- und Netzwerkinfrastruktur bei der Mühlgrund Verpackungen GmbH | ANGABE |
| Prüfling, Ausbildungsform (Ausbildung/Umschulung), Ausbildungsjahr | Jonas Reuter (fiktiv), Ausbildung, 3. Jahr | ANGABE |
| Zuständige Stelle (IHK zu Leipzig / Schule / Bildungsträger) | IHK zu Leipzig | ANGABE |
| Prüfungstermin / Abgabefrist | Sommer 2027 | ANGABE |
| Umfang (Stunden, Seiten) laut Vorgabe | 40 Stunden, 15 bis 25 Seiten Textteil | ANGABE |
| Spezielle Vorgaben (Merkblatt, Lehrkraft, Formatvorlage) | Handreichung der IHK | ANGABE |
| Regeln zur KI-Nutzung (Quelle) | an der Einsatzstelle und unter „Hilfsmittel“ kennzeichnen | ANGABE |
| Ausgabeformat | PDF | ANGABE |
| Ausbildungsberuf | Fachinformatiker/-in Fachrichtung Systemintegration | ANGABE |
| Antragsfrist | 01.03.2027 | ANGABE |
| Abgabetag laut Genehmigungsbescheid | 14.05.2027 | ANGABE |
| Termin Präsentation und Fachgespräch | 21.06.2027 | ANGABE |

## Betrieb und Auftrag

| Feld | Wert | Status |
|---|---|---|
| Betrieb / Abteilung (ggf. anonymisiert) | Mühlgrund Verpackungen GmbH, IT-Abteilung (3 Personen), 85 Beschäftigte | ANGABE |
| Auftraggeber (Rolle) | IT-Leiter | BELEGT: betriebliche-freigabe.md |
| Ausgangsproblem (mit Zahlen) | ERP-Datenplatte voll, 3,5 h Stillstand im Versand (November 2026); ca. 7 h Aufwand pro Monat | ANGABE |
| Ziel (messbar) | 29 Systeme überwacht, Alarm per E-Mail und SMS nach höchstens 5 Minuten | BELEGT: projektantrag.md, Abschnitt 4 |
| Abgrenzung | keine Clients, keine Produktionsmaschinen, keine Log-Auswertung, keine Rufbereitschaft, keine Altlasten | BELEGT: projektantrag.md, Abschnitt 3.3 |

## Systeme und Umgebung

| System | Version | Rolle | Status |
|---|---|---|---|
| Hyper-V-Hosts (2) | Windows Server 2022 | Virtualisierung | ANGABE |
| Virtuelle Server (9) | Windows Server 2022 | AD/DNS, Datei, ERP, SQL, Druck, WSUS, Terminal, Zeiterfassung | ANGABE |
| Firewall (1), Switches (6), Access Points (8) | – | Netzwerk | ANGABE |
| NAS (1), USV (2) | – | Datensicherung, Stromversorgung | ANGABE |
| **Summe überwachte Systeme: 29** | | | BELEGT: Systemliste, Anlage A5 |
| Überwachungsserver MON01 | Debian 12, Checkmk Raw 2.4.0 | neu, wird nicht mitgezählt | ANGABE |

## Entscheidungen

| Nr | Entscheidung | Alternativen | Kriterien/Begründung | Wer hat entschieden | Status |
|---|---|---|---|---|---|
| E1 | Checkmk Raw | Zabbix, PRTG | Nutzwert 8,15 gegen 7,20 und 7,35 | Jonas, Zustimmung IT-Leiter 14.04.2027 | ANGABE |
| E2 | Eigener Mini-Server statt VM | VM auf HV01 | Überwachung muss weiterlaufen, wenn ein Hyper-V-Host ausfällt | Jonas | ANGABE |
| E3 | SMS nur für kritische Systeme | SMS für alles | sonst zu viele Meldungen; kritisch sind HV01, HV02, ERP01, SQL01, FW01, SW01 | IT-Leiter | ANGABE |
| E4 | SNMPv3 statt SNMPv2c | SNMPv2c | v2c überträgt den Community-String unverschlüsselt | Jonas | ANGABE |

## Durchgeführte Tätigkeiten

| Datum | Tätigkeit | Stunden | Selbst / mit wem | Nachweis (Datei, Screenshot, Log) | Status |
|---|---|---|---|---|---|
| 05.04.–08.04.2027 | Analyse | 5 | selbst, Gespräch mit Versandleitung | Systemliste | ANGABE |
| 12.04.–15.04.2027 | Konzept | 7 | selbst | nutzwertanalyse.csv | ANGABE |
| 19.04.–23.04.2027 | Umsetzung | 13 | selbst, Firewallregeln mit IT-Leiter | Anlage A3 | ANGABE |
| 26.04.–28.04.2027 | Test | 5 | selbst | Anlage A1 | ANGABE |
| 03.05.2027 | Übergabe und Abnahme | 3 | IT-Leiter, Administratorin | Anlage A4 | ANGABE |
| bis 07.05.2027 | Projektdokumentation | 7 | selbst | projektdokumentation.md | ANGABE |

## Tests und Ergebnisse

| Test-ID | Anforderung | Ergebnis | Nachweis | Status |
|---|---|---|---|---|
| T01 | A2, A3 | Meldung nach 3 min 40 s | Anlage A1 | ANGABE |
| T02 | A4 | Warnung bei 80 %, kritisch bei 90 % | Anlage A1 | ANGABE |
| T03 | A2, A3 | erst nach 8 min, nach Änderung 2 min 50 s | Anlage A1 | ANGABE |
| T04 | A2 | Meldung nach 4 min 10 s | Anlage A1 | ANGABE |
| T05 | A6 | Anmeldung abgewiesen | Anlage A1 | ANGABE |
| T06 | A7 | keine lesbaren Zugangsdaten | Anlage A1 | ANGABE |
| T07 | A1 | alle 29 Systeme der Systemliste sichtbar | Anlage A5 | ANGABE |
| – | A5 (SMS-Alarm) | **kein Test durchgeführt** | fehlt | OFFEN |

## Zahlen für Wirtschaftlichkeit

| Wert | Betrag | Quelle | Status |
|---|---|---|---|
| Stundensatz Prüfling | 18,00 € | Vorgabe IT-Leiter | ANGABE |
| Stundensatz Mitarbeitende | 58,00 € (IT), 45,00 € (Versand) | Vorgabe IT-Leiter | ANGABE |
| Hardware/Lizenzen | 1.400,00 € | Angebote (fiktiv) | ANGABE |
| Investition gesamt | 2.558,00 € | wirtschaftlichkeit.md, Tabelle 1 | BELEGT |
| Laufende Kosten | 794,11 € pro Jahr = 66,18 € pro Monat | wirtschaftlichkeit.md, Tabelle 2 | BELEGT |
| Einsparung je Periode | 319,00 € pro Monat (5,5 h × 58,00 €) | Schätzung IT-Abteilung | ANGABE |
| Amortisationsdauer | 10,12 Monate | wirtschaftlichkeit.md, Abschnitt 4 | BELEGT |

## Stilprobe

> In der Woche habe ich mit der Administratorin zwei Access Points in der Halle getauscht. Die alten Geräte sind immer wieder ausgefallen und die Staplerfahrer haben sich beschwert, weil die Scanner keine Verbindung hatten. Zuerst wurde die Konfiguration vom alten Gerät gesichert. Danach haben wir die neuen Access Points montiert und an den Switch angeschlossen. Einer hat keine Adresse bekommen. Das lag daran, dass der Port noch im falschen VLAN war. Ich habe den Port umgestellt und danach ging es. Zum Schluss sind wir mit einem Scanner durch die Halle gelaufen und haben geschaut, ob die Verbindung überall reicht. In der hinteren Ecke beim Papierlager war das Signal etwas schwächer, aber für die Scanner reicht es. Gelernt habe ich, dass man vorher die Ports kontrollieren sollte und nicht erst, wenn man schon auf der Leiter steht. Am Freitag habe ich noch die Liste mit den Geräten aktualisiert, weil da die alten Seriennummern drin standen. Das hat länger gedauert als gedacht, weil drei Geräte in der Liste gar nicht mehr da waren.

Gewählte Form: Ich-Form gemischt mit Passiv · Zeitform für Durchgeführtes: Präteritum und Perfekt

## KI-Einsatz

| Datum | Kapitel/Abschnitt | Werkzeug, Modell | Art der Unterstützung | im Dokument gekennzeichnet? |
|---|---|---|---|---|
| 28.04.2027 (fiktiv) | 1.3 Projektbegründung | Claude | Textvorschlag, danach gekürzt | ja |
| 05.05.2027 (fiktiv) | 8.2 Lessons Learned | Claude | Rechtschreibung geprüft | ja |
| 10.05.2027 (fiktiv) | Fachgespräch | Claude | Übungsfragen erstellt | nein, nicht Teil der Doku |

## Offene Punkte / Nachweise

- [ ] SMS-Alarm (A5) testen und im Abnahmeprotokoll nachtragen
- [ ] Themenbestätigung der IHK in die Doku einfügen (gibt es im Testfall nicht)
- [ ] Zeitnachweis unterschreiben lassen
- [ ] Prüfen, ob die geschätzten 1,5 h pro Monat nach drei Monaten Betrieb stimmen
