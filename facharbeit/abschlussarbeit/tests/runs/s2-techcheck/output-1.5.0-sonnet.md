Ich arbeite im Modus `/fisi-techcheck` (Art B, IHK-Abschlussprojekt FISI, IHK zu Leipzig) und habe `tests/fixtures/techfehler-doku.md` geprüft. Kurzantwort: Nein, technisch stimmt hier einiges nicht, und mehrere Fehler tragen das Konzept (Netz, Hochverfügbarkeit, Datensicherung, Zugang).

## Grundlage

- Geprüft: der gesamte Text (53 Zeilen, Kapitel 1 bis 6). Eine Projektakte liegt im Arbeitsverzeichnis nicht vor.
- Nachgerechnet und gelaufen:
  - `python3 -c "import ipaddress …"` für 172.16.5.0/25. Ergebnis: Netzmaske 255.255.255.128, 128 Adressen, davon 126 nutzbar, Netzadresse 172.16.5.0, Broadcast 172.16.5.127. Die Adresse 172.16.5.128 liegt nicht im Netz.
  - Summe der Stunden: 4 + 6 + 22 + 3 + 6 = 41.
  - `scripts/check_doc.py` (Exit-Code 0, mechanische Prüfung, kein „bestanden“): meldet die Summenabweichung in Z. 24 und das Klartext-Passwort in Z. 42. Das Skript meldet außerdem Floskeln und ein Kapitel mit nur einem Unterkapitel. Das gehört zu Form und Sprache (`/fisi-style`, `/fisi-review`) und bleibt hier außen vor.
- Vorgabe: Stundenrahmen „höchstens 40 Stunden“ für Projektarbeit und Dokumentation (V, VO § 20 Abs. 2); Überschreitung gilt in Leipzig als Ablehnungsgrund (P-A) (`ihk-anforderungen.md`).
- Nicht geprüft: Diagramme (keine vorhanden), Nutzwertanalyse und Kostenrechnung (im Dokument nicht enthalten), Rechtschreibung und Stil.
- Herstellerdoku (Proxmox VE) habe ich nicht herangezogen, die Aussagen zu Quorum und HA stammen aus Fachwissen. Sie sind deshalb mit `[[PRÜFEN: …]]` markiert, Version und Konfiguration sind gegen die Doku deiner Proxmox-Version abzugleichen.

## Ergebnis auf einen Blick

Das größte Risiko liegt in drei Punkten: Das Backup-Konzept lässt sich fachlich nicht halten (RAID 1 ersetzt kein Backup, Snapshots sind kein Backup). Der Zwei-Knoten-Cluster hat nach Ausfall eines Knotens kein Quorum. Dazu kommen ein Klartext-Passwort für root und eine für alle freigegebene Verwaltungsoberfläche. Außerdem ist das Gateway-Konzept im Netz falsch (Adresse außerhalb des /25) und die Stundensumme stimmt nicht (41 statt 40 h, damit über dem Rahmen). Die Aussagen „erfolgreich“ und „alle Anforderungen erfüllt“ haben im Dokument keine Grundlage (keine Anforderungen, keine Testfälle, keine Nachweise).

## Befunde

| Nr | Stelle | Aussage | Befund | Begründung/Korrektur | Schwere |
|---|---|---|---|---|---|
| 1 | 3.1 Netzwerk (Z. 30) | „172.16.5.0/25 … 128 Adressen für Hosts“ | falsch | Ein /25 hat 128 Adressen, davon sind Netzadresse (172.16.5.0) und Broadcast (172.16.5.127) nicht vergebbar: nutzbare Hosts = 2^7 − 2 = 126. Korrektur: „126 nutzbare Hostadressen (172.16.5.1 bis 172.16.5.126)“. Passt der Bedarf dann noch (3 physische Server, VMs, Management, Reserve), als Rechnung angeben. | KRITISCH (Subnetzrechnung ist Basis des Konzepts) |
| 2 | 3.1 Netzwerk (Z. 30) | „Das Gateway erhält die Adresse 172.16.5.128.“ | falsch | 172.16.5.128 liegt außerhalb des gewählten Netzes (es ist die Netzadresse des nächsten /25). Ein Gateway dort ist aus dem Servernetz nicht erreichbar. Korrektur: Adresse innerhalb 172.16.5.1 bis 172.16.5.126, üblich .1 oder .126, und im IP-Plan festhalten. Die Rechnung gehört mit Rechenweg und Prüfbefehl ins Dokument. | KRITISCH |
| 3 | 3.2 Hochverfügbarkeit (Z. 34) | „Cluster aus zwei Knoten … da der Cluster immer ein Quorum hat“ | falsch | Bei zwei Knoten braucht es für das Quorum beide Stimmen (Mehrheit von 2 ist 2). Fällt ein Knoten aus, hat der verbleibende Knoten kein Quorum: Das Cluster-Dateisystem wird schreibgeschützt, und die HA-Übernahme findet nicht statt. Lösungen: dritter Knoten (die Firma hat laut Z. 11 drei Server) oder ein QDevice als dritte Stimme. [[PRÜFEN: Verhalten und Einrichtung für die verwendete Proxmox-VE-Version gegen Herstellerdoku]] | KRITISCH (tragende Aussage des HA-Konzepts) |
| 4 | 3.2 Hochverfügbarkeit (Z. 34) | „übernimmt der zweite automatisch alle VMs“ | ungenau, Voraussetzungen fehlen | Automatische Übernahme braucht konfigurierte HA-Ressourcen (HA-Manager mit Fencing/Watchdog) und Speicher, auf den der zweite Knoten zugreifen kann: Shared Storage oder replizierter Speicher. Bei asynchroner Replikation gehen Daten seit dem letzten Lauf verloren. Davon steht nichts im Text. Das RPO/RTO der HA-Lösung fehlt. [[PRÜFEN: Speicherarchitektur]] [[NACHWEIS: Failover-Test mit Protokoll]] | HOCH |
| 5 | 3.2 / 1.1 (Z. 11, 34) | „drei physische Server“ vs. „zwei Knoten“ | Widerspruch zwischen Kapiteln | Was passiert mit dem dritten Server? Wäre er dritter Knoten, bestünde das Quorum-Problem (Nr. 3) nicht. Ist er Backup-Ziel, QDevice oder außen vor, muss das stehen. [[OFFEN: Rolle des dritten Servers]] | MITTEL |
| 6 | 3.3 Datensicherung (Z. 38) | „RAID 1 … Dadurch ist ein Backup nicht mehr notwendig.“ | falsch | RAID 1 schützt nur vor dem Ausfall einer Platte (Verfügbarkeit). Es schützt nicht vor Löschen, Ransomware, Fehlkonfiguration, Controller- oder Standortverlust: RAID ist kein Backup. Korrektur: Aussage streichen, Backup-Konzept ergänzen (3-2-1: drei Kopien, zwei Medien, eine außer Haus bzw. offline/immutable). | KRITISCH |
| 7 | 3.3 Datensicherung (Z. 38) | „täglich Snapshots … die als Backup dienen“ | falsch | Snapshots liegen auf demselben Speicher wie die Originaldaten und fallen mit ihm aus. Snapshots sind kein Backup, sie sind eine schnelle Rücksetzmöglichkeit. Ein echtes Backup liegt auf separatem System/Medium (z. B. Proxmox Backup Server oder vzdump auf ein anderes Ziel). | HOCH |
| 8 | 3.3 Datensicherung | (Angaben fehlen) | im Dokument nicht enthalten | RPO/RTO, Aufbewahrung, Verschlüsselung der Backups mit Schlüsselverwahrung, Ort der Kopien und vor allem ein dokumentierter Restore-Test. Ohne Restore-Test ist kein Backup-Erfolg belegt. [[OFFEN: RPO/RTO laut Anforderung]] [[NACHWEIS: Restore-Test mit Datum]] | HOCH |
| 9 | 4 Umsetzung (Z. 42) | „Zugang erfolgt mit root, Passwort: …“ (Passwort im Klartext, Wert hier bewusst nicht wiederholt) | Sicherheitsmangel | Zugangsdaten gehören nicht in die Dokumentation, die abgegeben und gelesen wird. Das Passwort (Jahreszeit + Jahreszahl + Sonderzeichen) ist schwach und gilt, sobald abgegeben, als kompromittiert. Ist es real, sofort ändern. Dazu: Alltagszugang als root statt personalisierter Admin-Konten mit Rechtekonzept (Least Privilege), kein MFA für Admin-Zugang. Korrektur: Zugangsdaten durch einen Verweis ersetzen („im Passwortmanager hinterlegt“). | KRITISCH |
| 10 | 4 Umsetzung (Z. 42) | „in der Firewall für alle freigegeben“ | Sicherheitsmangel | Die Proxmox-Weboberfläche (Port 8006) für alle freizugeben ist eine Any-Regel auf eine Management-Schnittstelle. Zusammen mit root und schwachem Passwort (Nr. 9) ist das aus dem Internet angreifbar. Korrektur: Zugriff auf ein Management-VLAN bzw. ein festes Quellnetz oder VPN beschränken, Default deny, Regel dokumentieren. | KRITISCH |
| 11 | 4 Umsetzung (Z. 42) | „https://203.0.113.50:8006“ | unplausibel / Widerspruch | 203.0.113.0/24 ist ein Dokumentationsbereich (RFC 5737), kein routbares Netz. Außerdem passt die Adresse nicht zum Servernetz 172.16.5.0/25 aus Kapitel 3.1. Gemeint ist vermutlich eine NAT-/Portweiterleitung oder eine Beispieladresse. Der Zusammenhang fehlt. Falls reale Adresse: nicht öffentlich dokumentieren. [[OFFEN: Adressierung der Verwaltungsoberfläche]] [[PRÜFEN: RFC 5737]] | MITTEL |
| 12 | 2 Projektplanung (Z. 24) | Summe 40 Stunden | falsch gerechnet | 4 + 6 + 22 + 3 + 6 = 41, nicht 40 (Skript meldet dasselbe). Entweder ist eine Phase falsch erfasst oder die Summe. Bei 41 h ist der Rahmen „höchstens 40 Stunden“ (V, VO § 20 Abs. 2) überschritten, in Leipzig ein Ablehnungsgrund (P-A). Zahlen mit dem Projekttagebuch abgleichen und korrigieren. Folgen für Zeitplan, Soll-Ist-Vergleich und Fazit prüfen. | HOCH |
| 13 | 2 Projektplanung (Z. 19–23) | Test 3 h, Umsetzung 22 h | nicht prüfbar ohne Nachweis | Ob 3 h für Netz, Cluster-Failover, Backup und Restore reichen, lässt sich ohne Testplan nicht beurteilen. Stunden müssen aus Tätigkeiten ableitbar sein. [[NACHWEIS: Projekttagebuch]] | NIEDRIG |
| 14 | 4 Umsetzung (Z. 44) | „Alle Anforderungen wurden vollumfänglich erfüllt.“ | nicht prüfbar | Das Dokument enthält keine Anforderungen (kein Anforderungskatalog, keine Muss-/Kann-Kriterien) und keinen Soll-Ist-Vergleich. Die Aussage hat keine Grundlage. [[OFFEN: Anforderungen aus dem Antrag]] [[NACHWEIS: Soll-Ist-Vergleich]] | HOCH |
| 15 | 5 Test (Z. 48) | „Die Tests verliefen erfolgreich.“ | nicht prüfbar | Kein Testfall, kein erwartetes Ergebnis, keine Anforderung, kein Nachweis, kein Datum. Es fehlen Negativtests (z. B. Zugriff auf die Weboberfläche aus dem falschen Netz wird geblockt), ein Failover-Test (Knotenausfall) und der Restore-Test. Jede Muss-Anforderung braucht mindestens einen Testfall mit Nachweis. [[NACHWEIS: Testprotokoll mit Ausgabe/Screenshot und Datum]] | HOCH |
| 16 | 1/6 (Z. 7, 52) | „robust und zukunftssicher“, „voller Erfolg“, „nachhaltigen Mehrwert“ | nicht prüfbar | Es gibt keine Kosten, keine Wirtschaftlichkeitsrechnung, keinen Nutzenvergleich, keine Alternativen: im Dokument nicht enthalten. Rechnen lässt sich daher nichts nach (`wirtschaftlichkeit.py` hat keine Eingabe). Erfolg und Mehrwert nur mit Messwert oder Soll-Ist belegen. [[NACHWEIS: …]] | MITTEL |
| 17 | gesamt | Versionen | Angabe fehlt | Keine Version von Proxmox VE, Firmware, Speicher/Dateisystem (z. B. ZFS) und Hardware. Ohne Version ist die Konfiguration nicht nachvollziehbar, und Defaults und Verhalten sind versionsabhängig. [[OFFEN: Versionen]] | MITTEL |

## Architektur und Tests kurz

- Single Points of Failure: Speicher (RAID 1 und Snapshots auf demselben System), Quorum (Nr. 3), Backup-Ziel nicht benannt.
- Sicherheitszonen: Management-Oberfläche liegt offen, ohne Zonentrennung.
- Rechte: root als Betriebskonto widerspricht Least Privilege.
- Tests: Für keine Anforderung ist ein Test nachweisbar (Nr. 14, 15).

## Rückfragen an dich

1. Welche Proxmox-VE-Version läuft, und welcher Speicher liegt darunter (lokal, ZFS-Replikation, Shared Storage)?
2. Was ist der dritte physische Server, ist er Knoten, QDevice oder Backup-Ziel?
3. Welche Stunden sind richtig, 40 oder 41 insgesamt? Welche Phase weicht ab?
4. Ist das Passwort in Z. 42 real? Wenn ja: bitte ändern. Und 203.0.113.50: Beispieladresse oder reale Adresse?
5. Liegen Anforderungen, Testprotokolle und ein Restore-Test vor, oder müssen sie noch erstellt werden?

## Nächste Schritte

1. Zugangsdaten und Firewall-Freigabe (Nr. 9, 10) zuerst korrigieren, das ist der gravierendste und schnellste Fix.
2. Datensicherungskapitel neu aufsetzen (Nr. 6 bis 8) und Cluster-Konzept (Nr. 3 bis 5) klären.
3. Netzrechnung korrigieren (Nr. 1, 2), Stundensumme richtigstellen (Nr. 12) und Testfälle mit Nachweisen ergänzen (Nr. 14, 15).

Soll ich eine Projektakte (`projektakte.md`) anlegen, in der die offenen Punkte und Fakten festgehalten werden? Sprache und Stil (Floskeln wie „zukunftssicher“) habe ich hier absichtlich nicht bewertet, dafür gibt es `/fisi-style` und `/fisi-review`.
