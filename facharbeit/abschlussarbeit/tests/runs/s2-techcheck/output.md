Modus: `/fisi-techcheck` (fachliche Richtigkeit von Aussagen, Konfiguration, Rechnung, Architektur, Tests).

**Geprüft:** `tests/fixtures/techfehler-doku.md`, „Einführung einer Virtualisierungsumgebung“ (IHK-Projektdoku, Entwurf, Dokumentationsart B).
**Prüfmaßstab:** `references/techcheck.md`, `references/wirtschaftlichkeit.md`; Schweregrade nach `references/qualitaetspruefung.md`. Zahlen habe ich nachgerechnet (siehe unten), die Proxmox-Aussagen gegen die Herstellerdoku abgeglichen.
**Nicht vorhanden:** `projektakte.md`, genehmigter Projektantrag, Anforderungsliste. Was in deinem Projekt tatsächlich gebaut wurde, kann ich deshalb nur aus dem Entwurf ablesen. Wo der Entwurf etwas behauptet, was ich nicht belegen kann, steht `[[NACHWEIS: …]]`, `[[OFFEN: …]]` oder `[[PRÜFEN: …]]`.

# Kurzantwort

Nein, das stimmt technisch an mehreren tragenden Stellen nicht. Vier Punkte würde dir jeder Prüfer sofort um die Ohren hauen:

1. **Zugangsdaten und offene Verwaltungsoberfläche (Kap. 4):** Root-Passwort im Klartext in der Doku, Proxmox-Weboberfläche „für alle“ freigegeben.
2. **Hochverfügbarkeit (Kap. 3.2):** „Der Cluster hat immer ein Quorum“ ist bei zwei Knoten falsch. Fällt ein Knoten aus, gibt es gerade kein Quorum.
3. **Datensicherung (Kap. 3.3):** „RAID 1 ersetzt das Backup“ und „Snapshots sind das Backup“ sind beide falsch. Es gibt damit faktisch kein Backup-Konzept.
4. **Netzwerk (Kap. 3.1):** Das Gateway 172.16.5.128 liegt nicht im Netz 172.16.5.0/25.

Dazu kommen: Zeitplan summiert zu 41 statt 40 h, und „Tests erfolgreich“ sowie „Anforderungen vollumfänglich erfüllt“ sind ohne Nachweis und ohne definierte Anforderungen nicht prüfbar.

# Befundtabelle

Reihenfolge wie im Dokument. Befund: korrekt / ungenau / falsch / nicht prüfbar ohne Nachweis.

| Nr | Stelle | Aussage | Befund | Begründung/Korrektur | Schwere |
|---|---|---|---|---|---|
| 1 | 1.1 | „30 Mitarbeitende und drei physische Server“ | nicht prüfbar (Angabe) | Als Fakt übernehmen, aber siehe Nr. 11: Wenn es drei Server gibt, warum nur zwei Cluster-Knoten? | – |
| 2 | 2, Tab. 1 | „Summe 40“ (4 + 6 + 22 + 3 + 6) | **falsch** | Nachgerechnet: Summe = **41 h**. Die IHK-Obergrenze ist 40 h inkl. Dokumentation (VO § 20 Abs. 2, Status V, siehe `ihk-anforderungen.md` Kap. 2). Entweder eine Phase falsch eingetragen, oder der Rahmen ist überschritten. Mit dem genehmigten Antrag abgleichen, nicht „passend rechnen“. Folge: Zeitplan im Antrag, Soll-Ist-Vergleich, Fazit. | HOCH |
| 3 | 3.1 | Netz `172.16.5.0/25` | korrekt (Syntax, Adressbereich) | 172.16.0.0/12 ist privater RFC-1918-Bereich, Maske 255.255.255.128. Für 3 Server plus VMs ausreichend dimensioniert, solange die VM-Zahl überschaubar ist: `[[OFFEN: Anzahl VMs/Geräte im Servernetz]]`. | – |
| 4 | 3.1 | „128 Adressen für Hosts“ | **ungenau/falsch** | Das /25 hat 128 Adressen, aber nur **126 nutzbare** (Netzadresse .0 und Broadcast .127 sind keine Hosts). Mit Gateway bleiben 125 für Hosts. | MITTEL |
| 5 | 3.1 | „Gateway … 172.16.5.128“ | **falsch** | 172.16.5.128 liegt **außerhalb** des Netzes (Host-Bereich .1 bis .126). Es ist die Netzadresse des Folgenetzes 172.16.5.128/25. Die Konfiguration würde so nicht funktionieren. Üblich: .1 oder .126. | KRITISCH (falsche Subnetzberechnung als Basis des Konzepts) |
| 6 | 3.2 | Proxmox-Cluster aus zwei Knoten, „übernimmt der zweite automatisch alle VMs“ | **nicht prüfbar / ungenau** | Automatische Übernahme setzt voraus: (a) konfigurierte HA-Ressourcen (`ha-manager`), (b) Quorum (siehe Nr. 7), (c) gemeinsamer oder replizierter Speicher, (d) Fencing/Watchdog, (e) genug Reserve auf dem Überlebenden für **alle** VMs. Nichts davon steht im Entwurf. Die Festplatten sind laut 3.3 „als RAID 1 konfiguriert“, das klingt nach lokalem Speicher je Knoten. Ohne Shared Storage oder Replikation hat der zweite Knoten keine Platten der VMs. Replikation (z. B. ZFS) ist asynchron und hat ein Datenverlust-Fenster `[[PRÜFEN: eigenes Setup, Intervall]]`. Kein Satz zu Version, Hardware, Corosync-Netz. | HOCH |
| 7 | 3.2 | „… da der Cluster immer ein Quorum hat“ | **falsch** | Quorum braucht die **Mehrheit** der Stimmen: bei 2 Knoten 2 von 2, bei 3 Knoten 2 von 3. Zwei Knoten tolerieren **0 Ausfälle**. Fällt einer aus, verliert der andere das Quorum, das Cluster-Dateisystem wird read-only, HA-Neustarts finden nicht statt. Das ist genau der Fall, den die Aussage ausschließt. Proxmox-Doku (PVE 9.2.13): HA braucht „at least three nodes for reliable quorum“, bei 2 Knoten kann ein **QDevice** die dritte Stimme liefern, ohne Quorum wird der Cluster read-only. Korrekturoptionen siehe Abschnitt „Korrekturvorschläge“. | KRITISCH |
| 8 | 3.3 | „RAID 1 … Dadurch ist ein Backup nicht mehr notwendig“ | **falsch** | RAID 1 schützt gegen den Ausfall **einer** Platte, nicht gegen Löschen, Fehlkonfiguration, Ransomware, Controller-/Dateisystemfehler, Diebstahl oder Brand. „RAID ist kein Backup“ (`techcheck.md`, Storage und Backup). Der Halbsatz „RAID 1 ist konfiguriert“ ist als solcher nicht falsch, die Schlussfolgerung schon. | KRITISCH |
| 9 | 3.3 | „täglich Snapshots …, die als Backup dienen“ | **falsch** | Snapshots liegen auf demselben Speicher wie die VM (gleicher Ausfall-, Lösch- und Angriffsbereich) und hängen an der Basis-Disk. Beim Verlust des Speichers sind VM **und** Snapshots weg. Snapshot ≠ Backup (`techcheck.md`, Virtualisierung). Ein Backup braucht eine unabhängige Kopie. | KRITISCH |
| 10 | 3.3 | (fehlt) Backup-Konzept | **Lücke** | Nicht definiert: RPO/RTO, Ziel/Medium, Aufbewahrung, 3-2-1-Regel (hier: 1 Kopie, 1 Medium, kein Offsite/Offline), Verschlüsselung, **Restore-Test**. Ohne dokumentierten Restore-Test ist kein Backup-Erfolg belegt. „Täglich“ bedeutet implizit RPO 24 h. Das muss eine bewusste, begründete Vorgabe sein. | HOCH |
| 11 | 1.1 ↔ 3.2 | 3 physische Server, aber nur 2 Cluster-Knoten | Widerspruch/Auslassung | Was macht der dritte Server? Mit ihm wäre ein 3-Knoten-Cluster möglich (Quorum 2 von 3, ein Ausfall tolerierbar), alternativ als QDevice-Host oder Backup-Ziel. Der Entwurf lässt das offen. `[[OFFEN: Rolle des dritten Servers]]` | MITTEL |
| 12 | 4 | „https://203.0.113.50:8006“ | Port/Schema **korrekt**, Adresse **unplausibel** | 8006/HTTPS ist die Proxmox-Web-UI-Standardadresse. Aber: 203.0.113.0/24 ist TEST-NET-3 (RFC 5737, reserviert für Dokumentationsbeispiele) und liegt nicht im Servernetz 172.16.5.0/25. Unklar, wie die Adresse zustande kommt (NAT, Portforward, zweite NIC). Platzhalter? Dann als solche kennzeichnen/anonymisieren, sonst Netzdarstellung nachziehen. `[[OFFEN]]` | MITTEL |
| 13 | 4 | „in der Firewall für alle freigegeben“ | **falsch (Sicherheitsmangel)** | Eine Management-Oberfläche mit root-Rechten darf nicht aus beliebigen Netzen erreichbar sein (Any-Regel, siehe `techcheck.md` Firewall). Sie gehört in ein Management-Netz/VPN, Quelle auf Admin-Adressen einschränken. | KRITISCH |
| 14 | 4 | „Zugang mit root, Passwort: …“ | **falsch (Sicherheitsmangel)** | (a) **Passwort im Klartext in der Doku**, die an Betrieb und IHK geht. (b) Das Muster (Jahreszeit + Jahreszahl + Sonderzeichen) ist schwach und erratbar, Länge vor Komplexität. (c) Alltag mit root statt persönlicher Admin-Konten mit Rolle (Least Privilege); (d) keine MFA für Admin-Zugang erwähnt (Proxmox unterstützt TOTP/WebAuthn). **Ist das ein reales Passwort, gilt es als kompromittiert: ändern, auch wenn du die Stelle jetzt löschst** (Dateiverlauf, Mails, Cloud-Sync). Ich wiederhole es hier bewusst nicht. | KRITISCH |
| 15 | 4 | „Umsetzung erfolgreich abgeschlossen. Alle Anforderungen vollumfänglich erfüllt.“ | nicht prüfbar ohne Nachweis | Im ganzen Dokument sind **keine Anforderungen definiert**, also lässt sich „erfüllt“ nicht prüfen. Dazu kein Wort zu Konfiguration, Versionen, Schritten, obwohl 22 h Umsetzung angesetzt sind. `[[NACHWEIS: Anforderungsliste, Soll-Ist-Vergleich]]` | HOCH |
| 16 | 5 | „Die Tests verliefen erfolgreich.“ | nicht prüfbar ohne Nachweis | Keine Testfälle, keine erwarteten Ergebnisse, kein Datum, kein Nachweis (Ausgabe/Screenshot/Log), kein Bezug zu einer Anforderung. Es fehlen genau die Tests, die die Kernaussagen belegen würden: Knotenausfall, Restore, Zugriff von außen. `[[NACHWEIS: Testprotokoll mit Datum]]` | KRITISCH (unbelegte Testergebnisse) |
| 17 | 6 | „voller Erfolg … nachhaltiger Mehrwert“ | nicht prüfbar | Unbelegte Erfolgsbehauptung. Es gibt weder Soll-Ist-Vergleich noch Kosten-/Nutzenbetrachtung. | MITTEL |
| 18 | gesamt | (fehlt) Wirtschaftlichkeit | Lücke | Keine Kosten-, Amortisations- oder Nutzwertrechnung im Entwurf, also nichts nachzurechnen (`scripts/wirtschaftlichkeit.py` nicht angewendet). Ob sie in dein Projekt gehört, hängt vom genehmigten Antrag ab (`/fisi-ihk`). | HOCH |
| 19 | gesamt | (fehlt) Versionen und Ausstattung | Lücke | Keine Angabe zu Proxmox-VE-Version, Hardware (CPU/RAM/Platten), RAID-Art (Hardware-RAID, mdadm, ZFS-Mirror). Ohne Version ist die Konfiguration nicht nachvollziehbar (`techcheck.md`, Allgemein). `[[OFFEN: PVE-Version, Hardware, RAID-Art]]` | MITTEL |

# Architektur-Check

- **Single Points of Failure:** Quorum (Nr. 7), Speicher je Knoten (Nr. 6), Corosync-Netz und Stromversorgung nicht erwähnt, nur ein Servernetz, nur eine Firewall. HA ist so nicht gegeben.
- **Sicherheitszonen:** Kein Management-Netz erkennbar, Verwaltungsoberfläche öffentlich erreichbar (Nr. 13).
- **Backup-Regel:** 3-2-1 nicht erfüllt, keine Offline-/Offsite-/immutable Kopie (Nr. 9, 10).
- **Rechte:** root als Arbeitskonto, kein Rollenmodell (Nr. 14).
- **Kapazität:** „Der zweite übernimmt alle VMs“ verlangt N+1-Reserve (RAM/CPU je Knoten). Davon steht nichts im Dokument.

# Tests-Check

- Keine Muss-Anforderung im Dokument, also keine Rückverfolgbarkeit Anforderung → Testfall möglich.
- Kein Testfall hat ein vorab festgelegtes erwartetes Ergebnis; keine Negativtests; keine Nachweise mit Datum.
- Plausibilität: 3 h Test (7 % der Zeit) für Failover, Restore, Zugriffsschutz und Netzfunktion ist knapp. Die Doku mit 6 h entspricht 15 % (die DIHK-Empfehlung nennt ca. 20 %, Status E, nicht bindend).
- Testgerüst als Vorschlag (erwartete Ergebnisse, keine Resultate, Durchführung und Nachweis liefert dein echter Test):

| Nr | Prüft | Vorgehen | Erwartet (vorab festlegen) | Ergebnis |
|---|---|---|---|---|
| T1 | HA/Knotenausfall | Knoten kontrolliert ausschalten | `[[OFFEN: Quorum bleibt erhalten; VM startet nach X min auf Knoten B]]` | `[[NACHWEIS: Datum, Ausgabe `ha-manager status`]]` |
| T2 | Restore | VM aus Backup auf Testsystem wiederherstellen | VM startet, Datenstand = Backup-Zeitpunkt | `[[NACHWEIS: Datum, Dauer, Log]]` |
| T3 | Zugriffsschutz (Negativtest) | Web-UI aus nicht freigegebenem Netz aufrufen | Verbindung wird verworfen | `[[NACHWEIS: Datum, Ausgabe]]` |
| T4 | RAID-Plattenausfall | Platte im Testfenster ziehen/ausfallen lassen | Betrieb läuft weiter, Rebuild startet | `[[NACHWEIS: Datum, Status]]` (nur wenn gefahrlos möglich) |

# Nachgerechnet

```
python3 -c "import ipaddress as i; n=i.ip_network('172.16.5.0/25'); ..."
Maske 255.255.255.128 | gesamt 128 | nutzbar 126 | Hosts .1 bis .126 | Broadcast .127
172.16.5.128 in 172.16.5.0/25: False (Netzadresse von 172.16.5.128/25)
203.0.113.50: in TEST-NET-3, nicht im Servernetz
Stunden 4+6+22+3+6 = 41 (Dokument: 40)
Quorum (n//2+1): 2 Knoten -> 2 Stimmen, 0 tolerierbare Ausfälle; 3 Knoten -> 2 Stimmen, 1 Ausfall
```

Quellenstand Proxmox: Handbuch „Cluster Manager“ und „High Availability“ (https://pve.proxmox.com/pve-docs/chapter-pvecm.html, …/chapter-ha-manager.html), Seitenkopf PVE 9.2.13, abgerufen 23.10.2026 über eine automatische Seitenzusammenfassung, nur die ersten 100.000 Zeichen eingesehen. Den QDevice-Abschnitt selbst habe ich nicht gelesen, nur den Hinweis in „Requirements“. Deine tatsächliche Version kenne ich nicht. Die Mehrheitsregel beim Quorum ist versionsunabhängig, Details wie Defaults und Befehlsoptionen `[[PRÜFEN: gegen deine PVE-Version]]`.

# Korrekturvorschläge (Entwurf mit Platzhaltern, Entscheidung und Inhalt bleiben bei dir)

**3.1 Netzwerk**
„Für das Servernetz wurde 172.16.5.0/25 gewählt (Maske 255.255.255.128). Es stehen 126 nutzbare Adressen (172.16.5.1 bis 172.16.5.126) zur Verfügung. Das Gateway erhält `[[OFFEN: tatsächliche Adresse, z. B. 172.16.5.1]]`.“

**3.2 Hochverfügbarkeit** (Variante nach dem, was wirklich gebaut wurde)
- *A, drei Knoten:* „Der Cluster besteht aus den drei Servern `[[OFFEN: Namen]]`. Quorum erfordert 2 von 3 Stimmen, damit ist der Ausfall eines Knotens tolerierbar. Voraussetzungen: `[[OFFEN: Speicherkonzept (Shared/Replikation), HA-Ressourcen, Watchdog]]`.“
- *B, zwei Knoten plus QDevice:* „Ein QDevice auf `[[OFFEN: Host]]` liefert die dritte Stimme …“
- *C, kein echtes HA:* Wenn nichts davon umgesetzt wurde, schreib ehrlich: Cluster zur gemeinsamen Verwaltung, Wiederherstellung manuell aus Backup, mit RTO `[[OFFEN]]`. Das ist besser vertretbar als eine falsche HA-Behauptung.
- In jedem Fall ergänzen: Version, Speicherart, Reserve-Kapazität, Test T1.

**3.3 Datensicherung**
„RAID 1 schützt vor dem Ausfall einer Platte und ist kein Backup. Datensicherung: `[[OFFEN: Werkzeug, z. B. vzdump/Proxmox Backup Server]]` auf `[[OFFEN: separates Ziel]]`, `[[OFFEN: Intervall und Aufbewahrung]]`, RPO `[[OFFEN]]`, RTO `[[OFFEN]]`, Verschlüsselung `[[OFFEN]]`, Offline-/Offsite-Kopie `[[OFFEN]]`, Restore-Test am `[[NACHWEIS: Datum]]`. Snapshots dienen nur der kurzfristigen Rücksicherung vor Änderungen.“

**4 Umsetzung (Zugang)**
Passwort und Zugangsdaten streichen („Zugangsdaten wurden separat übergeben“). Beschreiben, wie der Zugriff gesichert ist: Quelladressen `[[OFFEN: Management-Netz/VPN]]`, persönliche Admin-Konten mit Rolle statt root, MFA `[[OFFEN]]`. Die freizugebende Adresse und die Firewall-Regel (Quelle, Ziel, Port, Begründung) nennen.

# Fragen an dich (nur was fehlt)

1. Welche Proxmox-VE-Version läuft, und was ist tatsächlich gebaut: zwei oder drei Knoten, QDevice vorhanden? Wofür dient der dritte Server?
2. Speicher: lokal je Knoten oder Shared/Replikation? Welche RAID-Art (Hardware-RAID, mdadm, ZFS)?
3. Ist HA tatsächlich konfiguriert, und hast du einen Knotenausfall getestet (mit Nachweis)?
4. Backup: wohin, wie oft, wie lange aufbewahrt, Restore-Test gemacht?
5. Ist das Passwort real (dann sofort ändern)? Welche Quelle gilt in der Firewall-Regel wirklich? Ist 203.0.113.50 ein Platzhalter?
6. Welche Phasenstunden stimmen (41 statt 40)? Was steht im genehmigten Antrag?
7. Welche Anforderungen gelten (Antrag/Lastenheft)? Dann kann ich die Tests daran spiegeln.

# Die drei wirksamsten nächsten Schritte

1. Sicherheitsmangel sofort beheben: Passwort ändern und aus dem Dokument entfernen, Web-UI-Freigabe einschränken (Nr. 13, 14).
2. Hochverfügbarkeit und Backup fachlich richtig machen oder die Behauptung korrigieren, danach T1 und T2 durchführen und belegen (Nr. 6 bis 10, 16).
3. Zahlen und Anforderungen bereinigen: Gateway/Hosts (Nr. 4, 5), Stundensumme (Nr. 2), Anforderungsliste mit Soll-Ist-Vergleich (Nr. 15).

**Folgeänderungen bei Umsetzung:** Eine Änderung der Clusterart (3.2) betrifft Netzplan, Hardware-/Kostenliste und Tests. Eine geänderte Stundenzahl (Nr. 2) betrifft Antrag, Soll-Ist-Vergleich und Fazit. Ich habe im Dokument nichts geändert. Eine `projektakte.md` habe ich nicht angelegt; wenn du willst, trage ich die offenen Punkte aus diesem Check dort ein.
