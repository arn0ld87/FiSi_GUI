Modus: `/fisi-techcheck` (technische Prüfung, nicht Form und Sprache). Art: IHK-Abschlussprojekt (B), Annahme: FISI, IHK zu Leipzig. Geprüft: `tests/fixtures/techfehler-doku.md`, vollständig gelesen.

**Kurzurteil:** Nein, es stimmt nicht alles. Vier Aussagen sind falsch oder sicherheitskritisch, eine davon (Stundensumme) wäre nach Leipziger Prüferpraxis ein Ablehnungsgrund.

## Nachgerechnet (tatsächlich ausgeführt)

- `ipaddress` für `172.16.5.0/25`: Maske 255.255.255.128, 126 nutzbare Hosts, Netzadresse .0, Broadcast .127. Ist `172.16.5.128` im Netz? Nein (False).
- Stundensumme Tabelle 1: 4 + 6 + 22 + 3 + 6 = 41, nicht 40.
- `203.0.113.50` liegt in `203.0.113.0/24` (TEST-NET-3, RFC 5737, Dokumentationsbereich, nicht routbar). Das ist die Python-Ausgabe, die Einordnung nach RFC 5737 ist mein Fachwissen, nicht nachgeschlagen.

## Befunde

| Nr | Stelle | Aussage | Befund | Begründung/Korrektur | Schwere |
|---|---|---|---|---|---|
| 1 | Kap. 2, Tabelle 1 | Summe 40 h | falsch | Die Zeilen ergeben 41 h. Die Summe stimmt nicht, und 41 h überschreiten den Rahmen von höchstens 40 h (VO § 20 Abs. 2, Status V). Überschreitung gilt in der Leipziger Prüferpraxis als Ablehnungsgrund (P-A, `ihk-anforderungen.md`). Entweder war die Summe falsch notiert, oder eine Phase ist zu hoch angesetzt. Das kann nur der Prüfling klären: `[[OFFEN: tatsächliche Stunden je Phase]]`. Danach Summe und Soll-Ist-Angaben angleichen. | KRITISCH |
| 2 | 3.2 | „Cluster hat immer ein Quorum“ | falsch | Bei 2 Knoten hat nach Ausfall eines Knotens nur 1 von 2 Stimmen das Cluster, also keine Mehrheit. Der Rest-Knoten verliert das Quorum, und HA startet keine VMs automatisch. Abhilfe: QDevice (dritte Stimme) oder dritter Knoten. Die Dokumentation nennt drei physische Server (1.1), aber nur zwei Knoten. Außerdem fehlt die Angabe von Shared oder Replicated Storage (z. B. ZFS-Replikation, Ceph); ohne den gibt es kein HA. Proxmox-VE-Version fehlt: `[[PRÜFEN: PVE-Version, Quorum-/HA-Verhalten gegen Herstellerdoku]]`. | KRITISCH |
| 3 | 3.3 | „RAID 1, dadurch ist ein Backup nicht mehr notwendig“ | falsch | RAID schützt vor Plattenausfall, nicht vor Löschen, Verschlüsselung (Ransomware), Controller- oder Anwenderfehlern. RAID ist kein Backup (`techcheck.md`, Storage und Backup). | KRITISCH |
| 4 | 3.3 | „Snapshots dienen als Backup“ | falsch | Snapshots liegen auf demselben Speicher und teilen dessen Schicksal. Erwartet werden die 3-2-1-Regel, eine externe oder offline gehaltene Kopie, RPO/RTO, verschlüsselte Backups und ein dokumentierter Restore-Test. Nichts davon steht im Dokument: `[[NACHWEIS: Restore-Test mit Datum und Ausgabe]]`. | KRITISCH |
| 5 | Kap. 4 | Klartext-Zugangsdaten (root, Passwort) | Sicherheitsmangel | Ein Passwort gehört nicht in die Dokumentation. Das Passwort gilt als kompromittiert und ist zu ändern, falls es real ist. In der Doku durch `[[OFFEN: Zugangsdaten über Passwortmanager, nicht in der Doku]]` ersetzen. Zusätzlich: Anmeldung direkt als root statt personalisierter Admin-Konten mit Rechten nach Least Privilege; MFA für Admin-Zugang nicht erwähnt. | KRITISCH |
| 6 | Kap. 4 | Weboberfläche (Port 8006) „in der Firewall für alle freigegeben“ | Sicherheitsmangel | Eine Verwaltungsoberfläche ist für jede Quelladresse erreichbar (Any-Regel). Besser: Freigabe nur aus dem Admin- oder Management-Netz, dazu VPN oder Jump-Host. Zusätzlich passt die öffentlich wirkende Adresse nicht zum Servernetz aus 3.1; die Adresse ist ein Dokumentationsbereich. Ist sie anonymisiert, das so kennzeichnen, sonst die tatsächliche interne Adresse nennen: `[[PRÜFEN: Adresse und Netzzuordnung]]`. | HOCH |
| 7 | 3.1 | „128 Adressen für Hosts“ | ungenau | Das /25-Netz hat 128 Adressen insgesamt, davon 126 für Hosts (Netz- und Broadcast-Adresse abziehen). | MITTEL |
| 8 | 3.1 | Gateway `172.16.5.128` | falsch | Die Adresse liegt außerhalb von 172.16.5.0/25 (Bereich .0 bis .127; Hostbereich .1 bis .126). Gateway z. B. .1 oder .126. Alternativ war /24 gemeint; dann stimmen auch die Adressanzahlen nicht. Der Prüfling muss klären, was gilt. | HOCH |
| 9 | Kap. 4 | „Alle Anforderungen wurden vollumfänglich erfüllt“ | nicht prüfbar ohne Nachweis | Im Dokument steht keine Anforderungsliste und keine Zuordnung zu Tests. Im Dokument nicht enthalten heißt nicht „nicht gemacht“, aber so ist die Aussage unbelegt: `[[NACHWEIS: Anforderungen und Abnahme]]`. | HOCH |
| 10 | Kap. 5 | „Die Tests verliefen erfolgreich.“ | nicht prüfbar ohne Nachweis | Keine Testfälle, keine erwarteten Ergebnisse, keine Positiv- und Negativtests, kein Nachweis mit Datum. Mindestens ein Test je Muss-Anforderung (z. B. Failover bei Knotenausfall, Restore, Zugriff aus nicht freigegebenem Netz geblockt): `[[NACHWEIS: Testprotokoll]]`. | HOCH |
| 11 | 1.1 / 3.2 | 30 Mitarbeitende, 3 Server, Cluster aus 2 Knoten | Konsistenz offen | Verbleib des dritten Servers ist unklar. Zudem fehlen Größenangaben (CPU, RAM, Speicher, Anzahl VMs), an denen sich ablesen ließe, ob zwei Knoten reichen oder ob ein Knoten bei Ausfall die Last des anderen tragen kann. | MITTEL |
| 12 | gesamt | Versionen (Proxmox VE, Firmware, RAID-Controller) | fehlt | Ohne Versionen ist die Konfiguration nicht nachvollziehbar (`techcheck.md`, Allgemein). | MITTEL |
| 13 | gesamt | Kosten, Variantenvergleich, Wirtschaftlichkeit | fehlt im Auszug | Im Auszug kommen keine Kosten, kein Vergleich mit Alternativen (Hyper-V, VMware, anderes) und keine Amortisation vor. Bei IHK-Doku erwartet das Raster Wirtschaftlichkeit und Entscheidungsfindung. Das ist ein Hinweis zum Auszug, kein Beweis, dass es fehlt. Für eine Rechnung wären Eingaben nötig, `scripts/wirtschaftlichkeit.py` wurde nicht angewendet. | NIEDRIG |

Aussagen wie „robust und zukunftssicher“ (1) und „voller Erfolg“ (6) sind unbelegt, gehören aber zu Sprache und Stil: dafür `/fisi-style`.

## Nicht geprüft

- Diagramme: im Dokument keine vorhanden, die Prüfliste aus `diagramme.md` entfiel.
- Nicht ausgeführt: `check_doc.py`, Befehle gegen Systeme. Die Rechnungen oben sind lokal und gefahrlos gelaufen.
- Quellen- und Herstellerdoku (Proxmox-Quorum, RFC 5737) habe ich nicht online nachgeschlagen; die Quorum-Logik (Mehrheit der Stimmen) ist Standardwissen, die Details zu deiner PVE-Version bitte gegen die Proxmox-Doku prüfen.

## Fragen an dich (gebündelt)

1. Welche Stundensumme gilt: 41 h (dann Rahmen überschritten) oder war eine Phase kleiner?
2. Welches Netz ist tatsächlich konfiguriert (/25 oder /24) und welche Gateway-Adresse?
3. Wie sichert ihr Quorum und Storage im Cluster (QDevice, dritter Knoten, Replikation)?
4. Gibt es ein echtes Backup außerhalb des Clusters und einen durchgeführten Restore-Test?
5. Ist das Passwort real? Dann sofort ändern.

## Nächster Schritt

Zuerst Nr. 1, 5 und 2 bis 4 klären und korrigieren; danach Tests (Nr. 10) mit Nachweisen ergänzen. Die Projektakte (`projektakte.md`) habe ich nicht angelegt; Prüfmodi bieten sie nur an: Soll ich offene Punkte und die Angaben aus deinen Antworten dort festhalten?
