# Diagramme

Für Netzpläne, Abläufe, Zeitpläne und Architektur. Quelle ist Mermaid im Markdown; für die Abgabe wird das Diagramm als Bild gerendert und eingebunden. Vorlage: `templates/netzplan.md`.

## Typ nach Inhalt

| Inhalt | Typ | Richtung |
|---|---|---|
| Netzplan, Topologie, Architektur | `flowchart` | `TB` (von außen nach innen) |
| Ablauf, Prozess, Entscheidung | `flowchart` | `TD` |
| Zeitplan, Phasen | `gantt` | – |
| Wer spricht mit wem (Anmeldung, DHCP, Abruf) | `sequenceDiagram` | – |

Eine Hauptrichtung je Diagramm. `architecture-beta` und andere Beta-Typen meiden: Sie hängen von der Renderer-Version ab.

## Regeln

- **Namen aus dem Dokument.** Knoten tragen den Hostnamen aus der Geräteliste und das Netz aus dem Adressplan, in derselben Schreibweise. Knoten-IDs sprechend, klein, ASCII (`sw_core`, `vlan_server`).
- **Kurz beschriften.** Knoten drei bis sechs Wörter, Kanten ein bis vier. Zeilenumbruch mit `<br/>`.
- **Größe.** Bis etwa 10 Knoten flach, darüber mit `subgraph` gruppieren, ab etwa 30 in Übersicht und Detail teilen. Das Diagramm muss in Satzspiegelbreite lesbar bleiben; kleinste Schrift nicht unter der Schrift der Abbildungsunterschrift.
- **Formen fest vergeben.** Rechteck = Gerät oder Schritt, Raute = Entscheidung, Zylinder = Datenspeicher, abgerundet = Start und Ende, Kreis = Außenwelt. Die Bedeutung steht in einem Satz der Abbildungsunterschrift.
- **Druckfest.** Nur Weiß, Hellgrau und Schwarz. Bedeutung liegt in Form, Beschriftung und Strichstärke, nie allein in der Farbe. Höchstens drei Klassen, als `classDef` mit `color:`, nicht als Inline-`style`.
- **Jede Raute** hat alle Ausgänge beschriftet; jede Schleife führt zu einem Ende.
- **Abbildung im Text.** Nummer, Unterschrift unter dem Bild, Verweis im Text („siehe Abb. 4“), Stand oder Version, bei Übernahme die Quelle; sonst „eigene Darstellung“.
- **Anonymisieren.** Öffentliche Adressen durch Dokumentationsnetze ersetzen (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24, 2001:db8::/32); Kundennamen nach Absprache.

## Was das Rendern bricht

- Das Wort `end` als Knotentext oder ID: in Anführungszeichen setzen oder umbenennen.
- Sonderzeichen, Klammern, Doppelpunkte, Umlaute in Beschriftungen ohne Anführungszeichen: Beschriftungen immer in `"…"`.
- Doppelpunkt im Aufgabennamen eines Gantt-Diagramms.
- `accDescr` über mehrere Zeilen: einzeilig halten.

`accTitle` (drei bis acht Wörter) und `accDescr` (ein Satz) gehören in jedes Diagramm; die Abbildungsunterschrift ersetzt sie nicht.

## Muster

Logischer Netzplan (Adressen sind Platzhalter):

```mermaid
flowchart TB
    accTitle: Logischer Netzplan mit drei VLANs
    accDescr: Firewall und Core-Switch verbinden Clientnetz, Servernetz und Managementnetz.
    internet(("Internet"))
    fw["fw01<br/>Firewall"]
    sw["sw01<br/>Core-Switch"]
    clients["Clientnetz<br/>192.168.10.0/24"]
    server_net["Servernetz<br/>192.168.20.0/24"]
    mgmt["Managementnetz<br/>192.168.99.0/24"]
    internet --- fw
    fw ---|"Trunk"| sw
    sw ---|"VLAN 10"| clients
    sw ---|"VLAN 20"| server_net
    sw ---|"VLAN 99"| mgmt
    classDef geraet fill:#ffffff,stroke:#000000,stroke-width:2px,color:#000000
    classDef netz fill:#e5e5e5,stroke:#000000,stroke-width:1px,color:#000000
    class fw,sw geraet
    class clients,server_net,mgmt netz
```

Zeitplan in Stunden. Mermaid kennt keine Stundenachse; mit `dateFormat X` steht ein Skalenteil für eine Stunde, der Titel sagt das:

```mermaid
gantt
    accTitle: Zeitplan 40 Stunden in sechs Phasen
    accDescr: Sechs aufeinanderfolgende Phasen von der Analyse bis zur Dokumentation, insgesamt 40 Stunden.
    title Projektzeitplan (1 Skalenteil = 1 Stunde, gesamt 40 h)
    dateFormat X
    axisFormat %s
    tickInterval 4second
    section Phasen
        Analyse 5 h        :p1, 0, 5s
        Konzept 7 h        :p2, after p1, 7s
        Umsetzung 14 h     :p3, after p2, 14s
        Test 5 h           :p4, after p3, 5s
        Uebergabe 3 h      :p5, after p4, 3s
        Dokumentation 6 h  :p6, after p5, 6s
```

Ablauf mit Entscheidung:

```mermaid
flowchart TD
    accTitle: Ablauf Backup und Restore-Test
    accDescr: Nach dem Backup folgt die Pruefung der Pruefsumme, dann der Restore-Test in einer Testumgebung.
    start(["Start: geplantes Backup"]) --> sichern["Backup erstellen"]
    sichern --> pruefsumme{"Prüfsumme<br/>stimmt?"}
    pruefsumme -->|"Nein"| fehler["Ursache beheben"]
    fehler --> sichern
    pruefsumme -->|"Ja"| restore["Restore in<br/>Testumgebung"]
    restore --> vergleich{"Daten<br/>vollständig?"}
    vergleich -->|"Nein"| fehler
    vergleich -->|"Ja"| doku["Ergebnis und Dauer<br/>protokollieren"]
    doku --> ende(["Ende"])
    classDef schritt fill:#ffffff,stroke:#000000,stroke-width:1px,color:#000000
    classDef entscheidung fill:#e5e5e5,stroke:#000000,stroke-width:2px,color:#000000
    class sichern,fehler,restore,doku schritt
    class pruefsumme,vergleich entscheidung
```

## Prüfliste: Diagramm gegen Text

Vor der Abgabe jedes Diagramm gegen Tabellen und Text halten. Jede Zeile endet mit „stimmt“, „weicht ab an Stelle …“ oder „nicht prüfbar“.

- Gerätenamen und Hostnamen: Abbildung = Geräteliste = Fließtext.
- VLAN-IDs und -Namen: Abbildung = Adressplan = Konfigurationsauszug.
- Netze und Präfixe in CIDR, Gateway, DHCP-Bereich; nachgerechnet mit dem Befehl aus `templates/netzplan.md`.
- Anzahl der Geräte, Netze, VLANs: Abbildung = Tabellenzeilen = Aussage im Text („drei VLANs“).
- Uplinks, Trunk oder Access, Portbezeichnungen: wie in der Konfiguration.
- Zeitplan: Phasennamen und Reihenfolge = Gliederung = genehmigter Antrag; Stunden je Phase nachgerechnet, Summe = Gesamtstunden. Soll- und Ist-Plan getrennt benannt.
- Ablauf: jeder Schritt hat einen Absatz im Text, in derselben Reihenfolge.
- Keine öffentliche Adresse, kein Kundenname ohne Absprache.
- Abbildung nummeriert, beschriftet, im Text angesprochen; ohne Farbe lesbar (Graustufenprobe).
- Stand der Abbildung = Stand der Konfiguration.
