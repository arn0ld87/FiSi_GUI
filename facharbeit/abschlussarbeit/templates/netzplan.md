# Netzplan und Netzwerkdokumentation

Adressen in Dokumentationen anonymisieren: private Netze (RFC 1918) beibehalten ist meist unkritisch; öffentliche Adressen durch Dokumentationsnetze ersetzen (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24, IPv6 2001:db8::/32).

## Logischer Netzplan

```mermaid
flowchart TB
    accTitle: Logischer Netzplan (Soll)
    accDescr: Firewall und Core-Switch verbinden die Netze des Projekts.
    inet(("Internet"))
    fw["Firewall<br/>Modell: noch offen"]
    sw["Core-Switch"]
    cl["Clientnetz"]
    srv["Servernetz"]
    mgmt["Managementnetz"]

    inet --- fw
    fw --- sw
    sw ---|"VLAN 10"| cl
    sw ---|"VLAN 20"| srv
    sw ---|"VLAN 99"| mgmt

    classDef geraet fill:#ffffff,stroke:#000000,stroke-width:2px,color:#000000
    classDef netz fill:#e5e5e5,stroke:#000000,stroke-width:1px,color:#000000
    class fw,sw geraet
    class cl,srv,mgmt netz
```

Abb. N: Logischer Netzplan (Soll); weiße Kästen sind Geräte, graue sind Netze (eigene Darstellung) – [[OFFEN: anpassen]]

Regeln, weitere Muster (Zeitplan, Ablauf) und die Prüfliste „Diagramm gegen Text“: `references/diagramme.md`.

## IP-Adressplan

Tabelle N: IP-Adressplan

| VLAN-ID | Name | Netz/Präfix | Gateway | DHCP-Bereich | Zweck |
| ------- | ---- | ------------ | ------- | ------------ | ----- |
|         |      |              |         |              |       |

Prüfen: `python3 -c "import ipaddress as i; n=i.ip_network('NETZ'); print(n.netmask, n.num_addresses-2, n.broadcast_address)"`

## Geräteliste

| Hostname | Gerät/Modell | Firmware/OS | IP (Mgmt) | Standort | Port/Uplink |
| -------- | ------------- | ----------- | --------- | -------- | ----------- |

## Firewall-/ACL-Regeln (Auszug)

| Nr | Quelle | Ziel | Dienst/Port | Aktion     | Begründung  |
| -- | ------ | ---- | ----------- | ---------- | ------------ |
| 1  |        |      |             | erlauben   |              |
| n  | any    | any  | any         | verweigern | Default deny |

## Physischer Plan

[[OFFEN: Rack-/Raumplan, Verkabelung, Patchfeld – als Abbildung]]
