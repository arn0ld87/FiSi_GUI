---
title: "Einführung einer Virtualisierungsumgebung"
---

# 1 Einleitung

In der heutigen digitalen Welt spielt Virtualisierung eine entscheidende Rolle. Ziel des Projekts war die Einführung einer robusten und zukunftssicheren Virtualisierungsplattform für die Firma.

## 1.1 Projektumfeld

Die Firma hat 30 Mitarbeitende und drei physische Server.

# 2 Projektplanung

Tabelle 1: Zeitplanung

| Phase | Stunden |
|---|---|
| Analyse | 4 |
| Planung | 6 |
| Umsetzung | 22 |
| Test | 3 |
| Dokumentation | 6 |
| **Summe** | **40** |

# 3 Konzept

## 3.1 Netzwerk

Für das Servernetz wurde das Netz 172.16.5.0/25 gewählt. Damit stehen 128 Adressen für Hosts zur Verfügung. Das Gateway erhält die Adresse 172.16.5.128.

## 3.2 Hochverfügbarkeit

Es wurde ein Proxmox-Cluster aus zwei Knoten aufgebaut. Fällt ein Knoten aus, übernimmt der zweite automatisch alle VMs, da der Cluster immer ein Quorum hat.

## 3.3 Datensicherung

Die Festplatten sind als RAID 1 konfiguriert. Dadurch ist ein Backup nicht mehr notwendig. Zusätzlich werden täglich Snapshots erstellt, die als Backup dienen.

# 4 Umsetzung

Die Weboberfläche ist unter https://203.0.113.50:8006 erreichbar und wurde in der Firewall für alle freigegeben. Der Zugang erfolgt mit root, Passwort: Sommer2024!

Die Umsetzung wurde erfolgreich abgeschlossen. Alle Anforderungen wurden vollumfänglich erfüllt.

# 5 Test

Die Tests verliefen erfolgreich.

# 6 Fazit

Zusammenfassend lässt sich sagen, dass das Projekt ein voller Erfolg war und einen nachhaltigen Mehrwert schafft.
