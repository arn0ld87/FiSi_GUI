Modus: `/fisi-write`, Art B (IHK-Abschlussprojekt, FISI, IHK zu Leipzig). Kapitel 5.2 ist eine Prüfungsleistung.

Ich habe nur deine vier Notizen. Es gibt keine Projektakte und keinen Nachweis (Log, Screenshot, Konfig). Alles unten ist deshalb ANGABE. Ich habe nichts ergänzt, was nicht in deinen Notizen steht. Wo Begründungen, Zahlen oder Nachweise fehlen, steht ein Marker.

**Angebot vorab:** Lieber selbst formulieren? Das ist der bessere Weg, weil du jeden Satz im Fachgespräch vertreten musst. Gerüst und Leitfragen stehen unter dem Entwurf. Du schreibst, ich überarbeite und begründe jede Änderung.

## Rückfragen (nur was das Ergebnis ändert)

1. **Stilprobe:** 150 bis 300 Wörter von dir, am besten aus einem anderen Kapitel. Ohne sie habe ich schlicht und kurz geschrieben.
2. **Ich-Form oder neutrale Form?** Der Entwurf ist neutral. Ich stelle ihn danach einheitlich um.
3. **Ist die Doku-Gliederung von dir?** Ich bin vom Vorlagen-Kapitel 5 „Umsetzung“ ausgegangen, mit 5.2 als zweitem Umsetzungsschritt. Der Titel „Umsetzung des Proxmox-Clusters“ ist deiner.

## Entwurf Kapitel 5.2 Umsetzung des Proxmox-Clusters

> **5.2 Umsetzung des Proxmox-Clusters**
>
> Auf drei Servern wurde Proxmox VE installiert (Version [[OFFEN: genaue PVE-Version]], Hardware: [[OFFEN: Servertyp, CPU, RAM, Datenträger je Node]]). Die drei Nodes wurden zu einem Cluster zusammengeführt [[OFFEN: Stimmt das? Deine Notiz nennt nur die Installation. Wie wurde der Cluster gebildet (pvecm), welches Netz für den Cluster-Verkehr?]]. Die Nodes sind unter [[OFFEN: Hostnamen/IP-Schema, ggf. geschwärzt]] erreichbar. [[NACHWEIS: Ausgabe von `pvecm status` oder Screenshot der Cluster-Übersicht, Abbildung/Anlage]]
>
> **Gemeinsamer Speicher: Ceph geprüft, verworfen.** Als Speicherlösung wurde Ceph ausprobiert und nicht übernommen. Gegen Ceph sprach [[OFFEN: Deine Begründung, warum Ceph verworfen wurde. Welches Kriterium war ausschlaggebend (z. B. Hardware, Netzwerk, Aufwand, Betrieb)? Was hast du konkret beobachtet?]]. Der Test umfasste [[OFFEN: Was wurde ausprobiert, wie lange, mit welcher Konfiguration?]]. [[NACHWEIS: Notiz, Log oder Screenshot des Ceph-Versuchs, falls die Begründung darauf beruht]]
>
> **Gewählte Lösung: ZFS-Replikation.** Zwischen den Nodes wurde die ZFS-Replikation eingerichtet. Replizierte Gäste: [[OFFEN: welche VMs/Container]]. Replikationsintervall: [[OFFEN: z. B. Intervall laut Konfiguration]]. Zielnodes: [[OFFEN: von welchem Node zu welchem]]. Der ZFS-Pool wurde auf [[OFFEN: Datenträger/Layout, z. B. Mirror]] angelegt. Für ZFS statt Ceph habe ich mich entschieden, weil [[OFFEN: Deine Begründung, Bezug zu einer Anforderung aus Kapitel 3.3 bzw. zum Kriterium aus der Nutzwertanalyse in 4.2, falls ZFS dort vorkam]]. [[NACHWEIS: Replikations-Jobs als Screenshot oder Konfig, Anlage]]
>
> **Hochverfügbarkeit: noch nicht geprüft.** Ein Test der Hochverfügbarkeit (HA) wurde bisher nicht durchgeführt. Ob ein Gast nach dem Ausfall eines Nodes automatisch auf einem anderen Node anläuft, ist damit nicht belegt. [[OFFEN: Wird der HA-Test noch vor der Abgabe durchgeführt? Wenn ja, wann und wie (Testfall mit Ablauf: Node vom Strom trennen, erwartetes Verhalten, Messung der Wiederanlaufzeit)? Ergebnis dann in Kapitel 6.2.]] [[OFFEN: Ist HA im Proxmox-Cluster überhaupt konfiguriert (HA-Gruppen, HA-Ressourcen), oder nur die Replikation?]]
>
> [[PRÜFEN: Fachlicher Hinweis, nur aufnehmen, wenn du es für dein Projekt bestätigen kannst: Die ZFS-Replikation arbeitet asynchron. Bei einem Node-Ausfall können Änderungen seit der letzten Replikation verloren gehen. Das ist ein Unterschied zu Ceph und gehört in die Einschränkungen. Quelle: [[QUELLE: Proxmox-VE-Dokumentation, Kapitel Storage Replication, mit Fundstelle]]]]

## Gerüst und Leitfragen, falls du selbst schreiben willst

Gliederung: 1. Ausgangslage der drei Nodes, 2. Cluster bilden, 3. Speicher: Ceph-Versuch und Verwerfung, 4. ZFS-Replikation einrichten, 5. Stand HA und was offen ist.

Leitfragen:
- Welche Anforderung aus 3.3 hat die Wahl der Speicherlösung bestimmt (z. B. Ausfallsicherheit, Budget, Anzahl Nodes)?
- Woran genau ist Ceph gescheitert oder warum schien es dir ungeeignet? Messung, Fehlermeldung, Hardwaregrenze?
- Welche Alternativen hast du in 4.1/4.2 verglichen, und kommt ZFS-Replikation dort vor? Das Kapitel muss mit 4.2 zusammenpassen.
- Welche Datenverlustspanne (Zeit zwischen zwei Replikationen) ist für den Kunden akzeptabel, und woher weißt du das?
- Wie belegst du später, dass die Replikation läuft?

## Fragen, die ein Prüfer zu diesem Abschnitt stellen könnte

1. Warum haben Sie Ceph verworfen, und was hätte sich an dieser Entscheidung geändert, wenn Sie mehr Nodes oder ein schnelleres Netz gehabt hätten?
2. Was passiert mit den Daten, wenn Node 1 zwischen zwei Replikationsläufen ausfällt? Wie hoch ist der mögliche Datenverlust?
3. Warum ist die Hochverfügbarkeit nicht getestet? Wie stellen Sie dann sicher, dass der Cluster sein Ziel erreicht?
4. Wie viele Nodes braucht ein Proxmox-Cluster für ein stabiles Quorum, und was passiert, wenn einer von Ihren dreien ausfällt?
5. Wie haben Sie geprüft, dass die Replikation tatsächlich funktioniert?

## Offene Nachweise

| Marker | Löst sich auf durch |
|---|---|
| Cluster-Status | `pvecm status`-Ausgabe oder Screenshot (Abbildung/Anlage) |
| Ceph-Versuch | Log, Screenshot oder Notiz, auf die die Begründung gestützt ist |
| ZFS-Replikation | Screenshot der Replikations-Jobs oder Konfig (Anlage) |

Dazu offen: PVE-Version, Hardware, Pool-Layout, Intervall, Begründungen (Ceph verworfen, ZFS gewählt), Stand HA, Quelle für die asynchrone Replikation.

## Hinweise zu anderen Stellen (nicht geändert)

- **Kapitel 6.2 (Testergebnisse):** Der HA-Test fehlt. Entscheide, ob er noch stattfindet. Falls nicht, gehört das ehrlich in 8.1 (Soll-Ist: Anforderung „Ausfallsicherheit“ nur teilweise erfüllt) und 8.3.
- **Kapitel 4.1/4.2:** Die Entscheidung Ceph gegen ZFS-Replikation muss dort als Alternative mit Kriterien stehen, sonst widersprechen sich die Kapitel.
- **Kapitel 3.3:** Welche Anforderung an Verfügbarkeit gilt, bestimmt, ob „HA nicht getestet“ ein Mangel ist.

## Für die Projektakte (es gibt keine; lege eine nach `templates/projektakte.md` in deinem Arbeitsordner an)

- ANGABE: 3 Nodes, Proxmox VE installiert; Ceph ausprobiert und verworfen; ZFS-Replikation eingerichtet; HA-Test nicht durchgeführt.
- OFFEN: siehe Liste oben.
- KI-Einsatz (zum Festhalten): [[OFFEN: Datum]], Kapitel 5.2, Formulierungsvorschlag auf Basis deiner Notizen. Die Kennzeichnung im Text fügt du oder ich erst auf deine Anweisung ein. Für die IHK zu Leipzig gilt: KI-Einsatz ausweisen (siehe `references/ihk-anforderungen.md`, Abschnitt 6). Frag im Zweifel beim Prüfungsausschuss nach.

Bring den Entwurf in eigene Worte und prüfe jede Aussage gegen dein Projekt, bevor sie bleibt.
