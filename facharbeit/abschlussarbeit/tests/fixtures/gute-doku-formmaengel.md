---
title: "Zentrale Anmeldung am WLAN per RADIUS und Active Directory"
---

# 1 Einleitung

## 1.1 Projektumfeld

Der Ausbildungsbetrieb ist ein Großhändler mit 60 Mitarbeitenden an einem Standort. Das WLAN wurde bisher mit einem gemeinsamen WPA2-Schlüssel (PSK) betrieben, der seit 2021 nicht geändert wurde, weil dafür alle 48 Geräte neu eingerichtet werden müssten.

## 1.2 Projektziel

Ziel war, die WLAN-Anmeldung auf WPA2/WPA3-Enterprise mit persönlicher Anmeldung über Active Directory umzustellen, sodass ausgeschiedene Mitarbeitende durch Deaktivieren ihres AD-Kontos keinen WLAN-Zugang mehr haben.

### 1.2.1 Messbare Kriterien

Anmeldung mit AD-Konto auf Windows, Android und iOS; deaktiviertes Konto wird abgewiesen; Umstellung ohne Ausfall außerhalb eines Wartungsfensters.

# 2 Projektplanung

| Phase | geplant (h) |
|---|---|
| Analyse | 5 |
| Entwurf | 7 |
| Umsetzung | 13 |
| Test | 5 |
| Übergabe | 3 |
| Dokumentation | 6 |
| **Summe** | **39** |

# 4 Entwurf

## 4.1 Alternativen

Ich habe den Windows-Dienst NPS (Netzwerkrichtlinienserver) auf einem vorhandenen Member-Server mit FreeRADIUS auf einer neuen Debian-VM verglichen. NPS war bereits lizenziert und das Team kennt Windows-Server-Rollen; FreeRADIUS hätte eine zusätzliche Anbindung an AD über Samba/winbind erfordert.

![Netzplan WLAN-Authentifizierung](bilder/netzplan.png)

Wie in Abb. 2 zu sehen, kommunizieren die Access Points über UDP 1812 mit dem NPS.

## 4.2 Entscheidung

| Kriterium | Gewicht | NPS | FreeRADIUS |
|---|---|---|---|
| Integration AD | 40 % | 9 | 6 |
| Know-how im Team | 30 % | 8 | 4 |
| Kosten | 20 % | 8 | 8 |
| Flexibilität | 10 % | 5 | 9 |
| **Nutzwert** | 100 % | **8,1** | **5,9** |

# 5 Umsetzung

Ich habe auf dem NPS ein Serverzertifikat aus der internen Zertifizierungsstelle eingebunden, damit die Clients bei PEAP-MSCHAPv2 den Server prüfen können. Für die Android- und iOS-Geräte habe ich das Stammzertifikat per MDM verteilt [[NACHWEIS: Screenshot MDM-Profil]].

# 6 Test

Ein deaktiviertes Testkonto wurde abgewiesen (Ereignis-ID 6273 im NPS-Log, siehe Anlage).

# 8 Fazit

Das Projekt wurde mit 41 statt 39 Stunden abgeschlossen; die Mehrzeit entstand durch die Zertifikatsverteilung auf iOS.
