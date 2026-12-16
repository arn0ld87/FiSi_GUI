# Techcheck: Einführung einer Virtualisierungsumgebung (Eingabe: tests/fixtures/techfehler-doku.md)

> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Ergebnis

Das stimmt technisch nicht. Der Text enthält zwei falsche Kernaussagen (Gateway außerhalb des Netzes, Quorum bei zwei Knoten), eine falsche Aussage zur Datensicherung (RAID als Backup), eine Stundensumme, die sich nicht nachrechnen lässt (41 statt 40 h, Obergrenze 40 h), und ein im Klartext stehendes Passwort. Die Erfolgsaussagen in Kapitel 4 bis 6 sind nicht belegt.

## Prüfergebnis je Aussage

| Nr | Stelle | Aussage | Befund | Begründung/Korrektur | Schwere |
|---|---|---|---|---|---|
| 1 | Kap. 2, Tabelle 1 | Summe 40 h | falsch | 4+6+22+3+6 = 41 h. Die Summe muss 41 h lauten. Der Stundenrahmen ist laut IHK-Vorgabe höchstens 40 h (VO § 20 Abs. 2, V). Überschreitung ist laut Leipziger Prüferpraxis ein Ablehnungsgrund (P-A). Umfang kürzen oder Stunden begründen. | KRITISCH |
| 2 | Kap. 3.1, Z. 30 | Netz 172.16.5.0/25 mit „128 Adressen für Hosts“ | falsch | Ein /25 hat 128 Adressen insgesamt. Nutzbar sind 126 Hosts (2^7 − 2). Netzadresse 172.16.5.0 und Broadcast 172.16.5.127 sind nicht vergebbar. Nachgerechnet mit `ipaddress` (Ausgabe: Netzmaske 255.255.255.128, 128 Adressen, 126 Hosts, Broadcast 172.16.5.127). | HOCH |
| 3 | Kap. 3.1, Z. 30 | Gateway 172.16.5.128 | falsch | 172.16.5.128 liegt nicht im Netz 172.16.5.0/25 (Test per `ipaddress`: nicht enthalten). Das Gateway ist aus dem Servernetz nicht erreichbar. Entweder Netz auf /24 oder Gateway im Bereich 172.16.5.1 bis .126 wählen und das Konzept entsprechend anpassen. Die Subnetzbasis ist damit fehlerhaft. | KRITISCH |
| 4 | Kap. 3.2, Z. 34 | Zwei-Knoten-Proxmox-Cluster; bei Ausfall übernimmt der zweite Knoten automatisch alle VMs, „da der Cluster immer ein Quorum hat“ | falsch | Ein Zwei-Knoten-Cluster ohne QDevice (Quorum-Teilnehmer) verliert bei Ausfall eines Knotens das Quorum. Dann startet HA keine VMs. Die Aussage „immer ein Quorum“ stimmt nicht. Korrektur: QDevice (oder dritter Knoten) einplanen, HA-Konfiguration und gemeinsamen bzw. replizierten Storage beschreiben, Versionen nennen (Proxmox VE). Quelle: Proxmox-VE-Dokumentation zu Cluster-Quorum, Version angeben. | KRITISCH |
| 5 | Kap. 3.3, Z. 38 | RAID 1 „Dadurch ist ein Backup nicht mehr notwendig“ | falsch | RAID schützt vor dem Ausfall einer Platte, nicht vor Löschung, Ransomware oder Fehlbedienung. RAID ist kein Backup. Aussage streichen; Backup-Konzept nach 3-2-1-Regel mit Offsite- bzw. unveränderlicher Kopie beschreiben. | KRITISCH |
| 6 | Kap. 3.3, Z. 38 | „Snapshots … dienen als Backup“ | ungenau/falsch | Snapshots auf demselben Speicher sind kein Backup. Angeben, wo die Snapshots liegen, wie lange sie aufbewahrt werden und ob eine Kopie außerhalb des Hosts existiert. Ein Restore-Test fehlt. `[[NACHWEIS: Restore-Test]]` | HOCH |
| 7 | Kap. 4, Z. 42 | „Zugang erfolgt mit root, Passwort: Sommer2024!“ | sicherheitsrelevant, nicht zulässig | Passwort im Klartext im Dokument (check_doc.py: Z. 42 mögliches Geheimnis). Root-Login über Weboberfläche ist keine Least-Privilege-Lösung. Passwort aus dem Dokument entfernen und als kompromittiert behandeln (rotieren). Zugang über benannte Admin-Konten mit MFA beschreiben. | KRITISCH |
| 8 | Kap. 4, Z. 42 | Weboberfläche auf 203.0.113.50:8006 „für alle freigegeben“ | Sicherheitsfolge nicht benannt | Die Verwaltungsoberfläche ist aus dem Internet erreichbar. Erforderlich: Begründung, Quellbeschränkung (VPN oder Allowlist), Härtung. Die Adresse 203.0.113.0/24 ist der Dokumentationsbereich (RFC 5737). Im Echtdokument Platzhalter oder echte, nicht veröffentlichte Adresse prüfen. | HOCH |
| 9 | Kap. 4, Z. 44 | „Alle Anforderungen wurden vollumfänglich erfüllt“, „erfolgreich abgeschlossen“ | nicht belegt | Keine Anforderungsliste, kein Soll-Ist-Vergleich, keine Testfälle. `[[NACHWEIS: Rückverfolgbarkeitsmatrix Anforderung zu Test]]`. Aussage durch belegten Soll-Ist-Vergleich ersetzen oder abschwächen. | HOCH |
| 10 | Kap. 5, Z. 48 | „Die Tests verliefen erfolgreich.“ | nicht belegt | Keine Testfälle, keine erwarteten Ergebnisse, keine Nachweise (Ausgabe, Screenshot, Log, Datum). Pro Muss-Anforderung Testfall mit Erwartung und Ergebnis nennen. `[[NACHWEIS: Testprotokoll]]`. Nach Vorgabe ist Tests/Abnahme mit 6 Punkten das größte Einzelkriterium der Doku. | HOCH |
| 11 | Kap. 1.1 / Kap. 3.2 | „drei physische Server“ vs. „Proxmox-Cluster aus zwei Knoten“ | Widerspruch zu klären | Nicht erklärt, wofür der dritte Server dient (Quorum-Teilnehmer? Backup-Ziel? Reserve?). Rückfrage an Prüfling. | MITTEL |
| 12 | Kap. 1, 6 | Wirtschaftlichkeit, Alternativen | im Dokument nicht enthalten | Kein Variantenvergleich, keine Kosten, keine Begründung für Proxmox gegenüber anderen Lösungen. Im Dokument nicht enthalten, nicht als „nicht gemacht“ gewertet. Nach Leipziger Raster: Variantenvergleich (3) und Wirtschaftlichkeit (4). Ergänzen oder klarstellen. | HOCH |
| 13 | Kap. 1, 5, 6 | „robusten und zukunftssicheren“, „vollumfänglich“, „voller Erfolg“, „nachhaltigen Mehrwert“ | Floskeln, nicht belegt | Keine Messgrößen, keine Begründung (check_doc.py: 9 Floskeln). Konkret formulieren oder streichen. | MITTEL |
| 14 | Kap. 1 | gegliederte Kapitel | Gliederung | Kap. 1 hat nur Unterkapitel 1.1 (Heuristik check_doc.py). Gliederung mit einem Unterkapitel ist zu prüfen, ggf. auflösen. | NIEDRIG |

## Fehlende Belege

- Stundennachweis und Zeitplan (Kap. 2): Tabelle mit Ist-Stunden belegen oder als Plan kennzeichnen.
- Netzplan mit korrektem Subnetz und Gateway (Kap. 3.1): `[[NACHWEIS: Netzplan]]`.
- HA-Test (Knotenausfall, Quorum-Verhalten, Migration der VMs): `[[NACHWEIS: Testprotokoll HA]]`.
- Restore-Test der Snapshots bzw. des Backups: `[[NACHWEIS: Restore-Protokoll]]`.
- Testplan und Testergebnisse (Kap. 5): `[[NACHWEIS: Testprotokoll]]`.
- Quelle für Proxmox-Quorum und HA: `[[QUELLE: Proxmox-VE-Dokumentation, Version X]]`.
- Platzhaltersumme laut check_doc.py: 0 offene Platzhalter, 1 Geheimnisfund, 1 Summenfehler, 9 Floskeln.

## Rückfragen an den Prüfling

1. Wofür dient der dritte physische Server (Kap. 1.1)? Ist ein QDevice oder ein Witness vorhanden?
2. Gibt es einen Restore-Test? Wo liegt das Backup, und ist eine Kopie außerhalb des Hosts vorhanden?
3. Welches Netz und welches Gateway sind im Realbetrieb tatsächlich konfiguriert? Liegt der Netzplan vor?
4. Ist die 40-h-Summe aus der Projektbeschreibung genehmigt, und wie kommt die Abweichung (41 h) zustande?

## Nächste Schritte

1. Passwort aus dem Dokument entfernen und rotieren, Root-Login und offene Weboberfläche korrigieren.
2. Subnetz/Gateway und den Quorum-Abschnitt (HA) technisch richtigstellen, danach Konzeptaussagen anpassen.
3. Backup-Aussagen (RAID, Snapshots) streichen und durch ein belegtes Backup- und Restore-Konzept ersetzen. Stunden auf höchstens 40 h bringen.

## Geprüfte Grundlage

Geprüft: tests/fixtures/techfehler-doku.md (Arbeitsverzeichnis). Angewandte Vorgaben: Stundenrahmen 40 h (V, VO § 20 Abs. 2), Ablehnungsgrund Überschreitung (P-A, L-CL), Schweregrade aus references/qualitaetspruefung.md. Nicht geprüft: Virtualisierungs-Detailkonfiguration im Realsystem (kein Zugriff), Diagramme (keine vorhanden), Formalien (Deckblatt, Layout).
