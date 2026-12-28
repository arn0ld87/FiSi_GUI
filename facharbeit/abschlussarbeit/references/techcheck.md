# Techcheck – Prüfregeln und typische Fehler

Inhalt: [Allgemein](#allgemein) · [Netzwerk](#netzwerk) · [Betriebssysteme und Verzeichnisdienste](#betriebssysteme-und-verzeichnisdienste) · [Virtualisierung und Container](#virtualisierung-und-container) · [Überwachung und Alarmierung](#überwachung-und-alarmierung) · [Storage und Backup](#storage-und-backup) · [Betriebsübergabe](#betriebsübergabe) · [IT-Sicherheit](#it-sicherheit) · [Automatisierung](#automatisierung) · [Tests](#tests)

Grundsatz: Prüfe, was belegbar ist. Bei versionsabhängigen Details (Defaults, Befehlssyntax, Lizenzmodelle, Preise) aktuelle Herstellerdoku heranziehen und Version nennen; ohne Zugriff als `[[PRÜFEN: …]]` markieren statt aus dem Gedächtnis zu bestätigen.

## Allgemein

- Versionen genannt (OS, Software, Firmware)? Ohne Version ist eine Konfig nicht nachvollziehbar.
- Stimmen Angaben über Kapitel hinweg überein (IP-Adressen, Hostnamen, Mengen, Stunden, Kosten)?
- Befehle: Würden sie so laufen? Rechte (root/Admin)? Seiteneffekte (Neustart, Datenverlust)? Wie prüft man das Ergebnis?
- Gefahrlos nachrechnen statt schätzen: `python3 -c "import ipaddress as i; n=i.ip_network('10.0.20.0/23'); print(n.netmask, n.num_addresses-2, n.broadcast_address)"`

## Netzwerk

| Prüfpunkt | Typische Fehler |
|---|---|
| Subnetting | Netz-/Broadcast-Adresse als Host vergeben; nutzbare Hosts = 2^n statt 2^n − 2; überlappende Netze; /31 und /32 falsch eingeordnet |
| IPv6 | /64 für LAN-Segmente nicht eingehalten; „NAT für Sicherheit“ als Argument; Link-Local vergessen; Privacy Extensions/SLAAC/DHCPv6 verwechselt |
| VLAN | Native VLAN = Management-VLAN; Trunk erlaubt alle VLANs; VLAN als alleinige Sicherheitsmaßnahme ohne ACL/Firewall zwischen Segmenten |
| Routing | Inter-VLAN-Routing ohne Filter; Default-Route fehlt/doppelt; asymmetrisches Routing durch Firewall |
| Firewall | Any-Any-Regeln; Reihenfolge der Regeln; „Default deny“ behauptet, aber nicht konfiguriert; stateful vs. stateless verwechselt |
| WLAN/802.1X | PEAP-MSCHAPv2 nur sicher mit erzwungener Serverzertifikatsprüfung (sonst Credential-Abgriff über Fake-AP möglich); MSCHAPv2 selbst ist kryptografisch schwach – EAP-TLS als stärkere Alternative nennen; Credential Guard verhindert MSCHAPv2-SSO auf neueren Windows-Clients (Version prüfen); RADIUS-Shared-Secret stark und je Client |
| VPN | Veraltete Verfahren (PPTP, IKEv1 mit Aggressive Mode, schwache Ciphers); Split-Tunnel ohne Begründung; Authentisierung nur per PSK für viele Nutzer |
| DNS/DHCP | DHCP-Scope überschneidet statische Adressen; DNS ohne Redundanz; Reverse-Zone fehlt; AD-DNS-Clients mit externem DNS |
| OSI/TCP-IP | Protokolle falschen Schichten zugeordnet (z. B. ARP, ICMP, TLS – zumindest Zuordnung begründen) |
| Monitoring | Schwellwerte ohne Begründung; keine Alarmierung; Monitoring des Monitorings fehlt |

### Verbindungen und Freigaben

Beschreibt oder plant die Arbeit eine Verbindung, hält die Prüfung sie gegen die dokumentierte Freigabe: `Quelle | Ziel | Protokoll und Port | wer baut auf | Freigabe | Fundstelle Verbindung | Fundstelle Freigabe`.

- **Richtung ist, wer die Verbindung aufbaut.** Antworten einer erlaubten Verbindung lässt eine zustandsbehaftete Firewall durch; sie brauchen keine eigene Freigabe. Baut die Gegenseite selbst auf, ist das eine neue Verbindung mit eigener Freigabe.
- Fehlt die Freigabe im Dokument, heißt der Befund „nicht dokumentiert“. „Blockiert“ nur, wenn ein Test oder eine Regel das zeigt.
- Ist die Topologie unklar, nachfragen, welche Netze beteiligt sind. Keine Sperre und keinen Weg annehmen.
- Steht die Verbindung nur im Ausblick, genügt ein Hinweis auf die nötige Freigabe (NIEDRIG). Einschränkungen, die das Dokument schon nennt, als vorhanden anerkennen.

## Betriebssysteme und Verzeichnisdienste

- Linux: Dienste als root ohne Not; SSH mit Passwort-Login und root-Login; fehlende Updates/unattended-upgrades nicht erwähnt; `chmod 777`.
- Windows Server/AD: Domänen-Admin für Alltag; GPO-Verknüpfung/Vererbung/Filterung falsch erklärt; FSMO-Rollen, Zeit-Synchronisation, mindestens zwei DCs; Tiering-Modell als Hinweis.
- Berechtigungen: AGDLP/AGUDLP bzw. Rollenmodell; NTFS- vs. Freigabeberechtigungen; Least Privilege.
- Patchmanagement: Prozess (Test → Rollout → Kontrolle), nicht nur „Updates installiert“.

## Virtualisierung und Container

- Proxmox VE: Cluster mit 2 Knoten ohne QDevice → Quorum-Problem; HA ohne Shared/Replicated Storage; ZFS-Speicherbedarf (RAM) und RAID-Controller im HBA-Modus; Snapshots ≠ Backup; Version nennen.
- VMware/Hyper-V: Lizenzmodell aktuell prüfen (VMware-Lizenzierung hat sich ab 2024 stark geändert – Preise/Editionen nur mit aktueller Quelle).
- Docker: Container als root, `--privileged`, Docker-Socket gemountet, Secrets in Images/Compose im Klartext, `latest`-Tags, Port-Freigaben auf 0.0.0.0 und Umgehung der Host-Firewall (iptables-Regeln von Docker); persistente Daten in Volumes und deren Backup.

## Überwachung und Alarmierung

Nur bei Projekten, die etwas überwachen oder alarmieren. Je wichtigem Ausfall eine Zeile: `Ausfall | gemessen von wo | Alter der letzten Daten | angezeigter Status | Alarmweg | Empfänger | Ersatzkontrolle`. Was die Arbeit nicht sagt, ist eine Nachfrage, kein Befund.

- **Gemeinsame Ursache:** Hängen Messung, Alarmweg (Mail, SMS-Gateway, Portal) und überwachtes System an derselben Firewall, Leitung oder Stromversorgung, meldet beim Ausfall niemand etwas. Fragen, welcher Weg dann bleibt.
- **Eigenüberwachung:** Wer merkt, dass der Messserver selbst steht? Fallen beide Beobachter aus, reicht ein benanntes Restrisiko mit Ersatzkontrolle.
- **Folgealarme:** Die Zahl betroffener Prüfungen ist nicht die Zahl der Nachrichten. Abhängigkeiten, Unterdrückung und Zustellbarkeit getrennt betrachten; eine Zahl nur nennen, wenn sie gemessen oder konfiguriert ist.
- **Veraltete Daten:** Zeigt die Ansicht nach einer Messpause noch „in Ordnung“? Fällt in der Pause ein Dienst aus, gehört auch die Entwarnung geprüft: Kommt sie erst, wenn wirklich wieder gemessen wird?
- **Maß halten:** Ein zweiter Beobachter, zusätzliche Hardware oder ein echter Totalausfall sind keine Pflicht. Ein abgegrenztes Restrisiko als vorhanden anerkennen. Ungetestete Gegenmaßnahmen heißen „Vorschlag“.

## Storage und Backup

- RAID ist kein Backup. RAID 5 mit großen HDDs: Rebuild-Risiko erwähnen. Nettokapazitäten korrekt rechnen (RAID 1: n/2, RAID 5: n−1, RAID 6: n−2, RAID 10: n/2 bei gleich großen Platten).
- 3-2-1-Regel (bzw. 3-2-1-1-0) erklärt und umgesetzt? Offline/immutable Kopie gegen Ransomware?
- RPO/RTO definiert und durch Konzept erreichbar? **Restore-Test** dokumentiert – ohne Restore-Test ist kein Backup-Erfolg belegt.
- **Dauer und Verlust trennen:** Wie lange dauert die Wiederherstellung (RTO)? Wie alt darf der wiederhergestellte Stand sein (RPO)? Ein Sicherungsintervall zeigt nur den möglichen Verlust; eine vereinbarte Grenze steht im Auftrag oder ist offen.
- **Stand vergleichen:** Nach dem Restore die Konfiguration gegen den letzten freigegebenen Stand halten. Änderungen seit der letzten Sicherung fehlen sonst unbemerkt. Nennt die Arbeit dieses Risiko schon, gilt es als vorhanden.
- Verschlüsselung von Backups und Schlüsselverwahrung.

## Betriebsübergabe

Für jede Komponente, die das Projekt neu in Betrieb nimmt: Wer betreut sie, wer spielt Updates ein, wer merkt einen Ausfall, wie wird sie gesichert und wiederhergestellt? Ein Satz „nicht Teil des Projekts, weil …“ mit Zuständigem genügt. Typisch vergessen: Datenbank oder Schlüssel einer neuen Zertifizierungsstelle, eines Passwortmanagers oder des Backup-Servers selbst.

## IT-Sicherheit

- BSI IT-Grundschutz: Bausteinbezeichnungen und Edition aktuell prüfen (Kompendium-Edition nennen). Schutzbedarfsfeststellung (normal/hoch/sehr hoch) nach Vertraulichkeit, Integrität, Verfügbarkeit.
- ISO/IEC 27001: nur Grundprinzipien (ISMS, PDCA, Risikobehandlung) – keine Zertifizierungsbehauptungen.
- DSGVO: personenbezogene Daten identifiziert? Rechtsgrundlage/Löschkonzept/AV-Vertrag bei Dienstleistern als Hinweis; keine Rechtsberatung.
- **Rechte belegen, wo das Projekt Rollen oder technische Konten einführt:** Was darf ein Konto **nicht**, und wurde das probiert? Wer erneuert ein Token, wann läuft es ab, was wird protokolliert? Eine Rollenansicht allein zeigt nicht die Rechte des technischen Kontos dahinter.
- **Datenarten unterscheiden:** Messwerte, Trends, Ereignisse, Zugriffslogs, Sicherungen und Listen von Hand haben je eigene Fristen. Eine genannte Frist gilt nur für ihre Datenart. Gesetzliche Fristen nur mit Quelle nennen; ein Löschkonzept nicht pauschal verlangen.
- **Belege, die genügen:** Konfigurationsauszug, geschwärztes Protokoll, Testfall mit Ergebnis. Simulationen und KI-Bilder belegen keinen echten Test.
- Authentisierung vs. Autorisierung korrekt unterschieden; MFA für Admin-Zugänge; Passwortrichtlinie (aktuelle BSI-/NIST-Linie: Länge vor Komplexität, kein erzwungener Wechsel ohne Anlass – Quelle angeben).
- Logging: zentral, manipulationsgeschützt, Aufbewahrung, Datenschutz.
- Risikoanalyse: Eintrittswahrscheinlichkeit × Schadenshöhe, Maßnahmen, Restrisiko (`templates/risikoanalyse.md`).

## Automatisierung

- Bash: `set -euo pipefail`, Quoting von Variablen, keine Passwörter im Skript, Idempotenz, Logging, Exit-Codes.
- PowerShell: Execution Policy korrekt erklärt (kein Sicherheitsfeature), `-WhatIf`, Credentials über SecretManagement statt Klartext.
- Ansible: Idempotenz, `become` nur wo nötig, Vault für Secrets, `--check --diff` als Test.
- Git: keine Secrets im Repo, `.gitignore`, sinnvolle Commits.
- CI/CD/IaC: nur Grundlagen erwarten; Pipeline-Secrets, Review vor Deploy.
- REST-APIs: Authentifizierung (Token), HTTPS, Fehlerbehandlung, Rate-Limits.

## Tests

- Jede Muss-Anforderung → mindestens ein Testfall (Rückverfolgbarkeitsmatrix).
- Testfall hat erwartetes Ergebnis *vor* der Durchführung.
- Positiv- **und** Negativtests (z. B. Zugriff aus falschem VLAN wird geblockt).
- Ergebnis mit Nachweis (Ausgabe, Screenshot, Log) und Datum. Kein Nachweis → `[[NACHWEIS: …]]`.
- Last-/Performance-Aussagen nur mit Messmethode (Werkzeug, Dauer, Wiederholungen).
