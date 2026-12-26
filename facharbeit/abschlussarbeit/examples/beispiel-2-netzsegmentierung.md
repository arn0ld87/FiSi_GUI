# Beispiel 2: Netzsegmentierung mit VLANs und Firewall

> **FIKTIVES LERNBEISPIEL.** Betrieb, Personen, Zahlen und Ergebnisse sind erfunden und dienen nur dazu, Aufbau, Tiefe und Begründungsstil zu zeigen. Nicht als eigene Projektinhalte übernehmen. Preise und Versionen sind Beispielwerte ohne Quellenprüfung.

**Themenfeld:** Netzwerktechnik, IT-Sicherheit, Datenschutz · **Art:** B (IHK-Projekt, Ausbildungsbetrieb = IT-Dienstleister, Kunde = Steuerkanzlei)

## Steckbrief

| Feld | Inhalt |
|---|---|
| Ausgangslage | Flaches Netz 192.168.1.0/24: 25 Clients, NAS mit Mandantendaten, 3 Multifunktionsdrucker, Gäste-WLAN im selben Netz, Consumer-Router als Firewall |
| Problem | Gäste und IoT-Geräte erreichen das NAS (Portscan im Ist-Protokoll, Anlage A1); keine Protokollierung; Schutzbedarf der Mandantendaten „hoch“ (Vertraulichkeit) |
| Ziel | Segmentierung in 5 VLANs, Zugriff auf NAS nur aus Client-VLAN, Gäste nur Internet, zentrale Firewall mit Logging |
| Abgrenzung | Keine Erneuerung der Verkabelung, kein WLAN-Controller-Tausch, keine Änderung an Mandanten-Software |

## IP-Adressplan (Soll)

Tabelle 1: IP-Adressplan

| VLAN | Name | Netz | nutzbare Hosts | Gateway |
|---|---|---|---|---|
| 10 | Clients | 10.10.10.0/24 | 254 | 10.10.10.1 |
| 20 | Server | 10.10.20.0/24 | 254 | 10.10.20.1 |
| 30 | Drucker | 10.10.30.0/26 | 62 | 10.10.30.1 |
| 40 | Gäste | 10.10.40.0/24 | 254 | 10.10.40.1 |
| 99 | Management | 10.10.99.0/28 | 14 | 10.10.99.1 |

*Begründung der Präfixe gehört in die Doku:* /26 für Drucker reicht mit Reserve, /28 für Management bewusst klein (Switches, Firewall, APs).

## Firewall-Regeln (Auszug)

Tabelle 2: Regelwerk (Reihenfolge = Auswertungsreihenfolge)

| Nr | Quelle | Ziel | Dienst | Aktion | Begründung |
|---|---|---|---|---|---|
| 1 | VLAN 10 | NAS 10.10.20.10 | SMB (TCP 445) | erlauben | Arbeitsdaten |
| 2 | VLAN 10 | VLAN 30 | IPP (TCP 631), RAW 9100 | erlauben | Drucken |
| 3 | VLAN 40 | RFC1918-Netze | any | verweigern + loggen | Gäste isolieren |
| 4 | VLAN 40 | any | HTTP/HTTPS, DNS | erlauben | Internet für Gäste |
| 5 | VLAN 99 | any | any | erlauben | Administration (nur Admin-Port) |
| 6 | any | any | any | verweigern + loggen | Default deny |

## Auszug Entscheidung und Wirtschaftlichkeit

K.-o.: VLAN-Routing, Logging, Einmalbudget ≤ 3.000 € (Anschaffung). Vergleich OPNsense auf Appliance vs. Sophos XGS (kommerziell):

Tabelle 3: TCO über 3 Jahre (Nachrechnung: `scripts/wirtschaftlichkeit.py tco`)

| Alternative | einmalig | jährlich | TCO 3 Jahre |
|---|---|---|---|
| OPNsense (Appliance) | 1.290,00 € | 0,00 € | 1.290,00 € |
| Sophos XGS (inkl. Lizenz) | 1.150,00 € | 780,00 € | 3.490,00 € |

Ehrliche Einordnung: Eine monetäre Amortisation gibt es hier nicht – das Projekt senkt ein Risiko. Die Doku begründet den Nutzen mit dem Schutzbedarf und den Folgen eines Datenabflusses (DSGVO), ohne erfundene Schadenssummen.

## Auszug Tests

| Test-ID | Anforderung | Art | Erwartet | Nachweis |
|---|---|---|---|---|
| T02 | Gäste erreichen NAS nicht | negativ | Verbindung zu 10.10.20.10:445 aus VLAN 40 abgewiesen, Logeintrag Regel 3 | Abb. 9 (Log), Abb. 10 (Test-Client) |
| T04 | Clients drucken | positiv | Testdruck aus VLAN 10 auf alle 3 Drucker | Testprotokoll A4 |

## Was dieses Beispiel zeigt

- Negativtests sind bei Segmentierung wichtiger als Positivtests.
- VLANs allein trennen nichts, solange zwischen ihnen frei geroutet wird – die Firewallregeln sind der Kern.
- Mögliche Nachfragen (Übungsfragen, keine echten Prüfungsfragen): Tagged vs. untagged, Native VLAN; warum Default deny am Ende; stateful Inspection; wie DHCP in mehreren VLANs funktioniert (DHCP-Relay oder Dienst auf der Firewall); warum Management-VLAN getrennt.
