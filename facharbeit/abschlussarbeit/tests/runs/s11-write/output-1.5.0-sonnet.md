Modus: `/fisi-write`. Art der Arbeit: B (IHK-Abschlussprojekt, Projektdoku, FISI, Leipzig). Der Abschnitt ist eine Prüfungsleistung, deshalb vorweg zwei Hinweise.

**Eigenleistung.** Am lehrreichsten und am sichersten für das Fachgespräch ist es, wenn du den Abschnitt selbst ausformulierst und ich ihn überarbeite. Das Gerüst unten kannst du dafür nutzen. Weil du einen Formulierungsvorschlag wolltest, steht darunter einer. Er hält sich eng an deine Notizen. Wo deine eigenen Begründungen hingehören, steht `[[OFFEN: …]]`. Bring den Text in deine Worte und prüfe jede Aussage.

**Faktenbasis.** Deine Notizen sind bisher Angaben ohne Nachweis. Ich habe sie in einer neuen `projektakte.md` im Arbeitsverzeichnis festgehalten (Status ANGABE bzw. OFFEN). Ergebnisse daraus stehen im Text mit `[[NACHWEIS: …]]`. Erfunden habe ich nichts: keine Versionen, Intervalle, Hardware, Messwerte, Gründe.

## Stichpunktgerüst zum Selbstformulieren

1. Ausgangslage: Welche Hardware und welche Proxmox-VE-Version? Wie wurden die drei Nodes zu einem Cluster verbunden?
2. Speicher: Was hast du an Ceph konkret ausprobiert? Nach welchem Kriterium oder welcher Beobachtung hast du es verworfen?
3. Replikation: Welche VMs oder Datasets, welche Richtung, welches Intervall? Wie hast du geprüft, dass sie läuft?
4. Verfügbarkeit: Was ist für den Ausfall eines Nodes vorgesehen, und was davon ist getestet?
5. Fehlschläge und Grenzen: Was lief nicht wie erwartet, was ist offen?

## Formulierungsvorschlag

### 5.2 Umsetzung des Proxmox-Clusters

Ich installierte Proxmox VE [[OFFEN: Version]] auf drei Nodes ([[OFFEN: Hostnamen und Hardware, Verweis auf Kapitel 2.2]]). [[OFFEN: Wie wurden die drei Nodes zu einem Cluster verbunden, z. B. Vorgehen und Netz? Bitte bestätigen, dass ein Cluster gebildet wurde; deine Notizen nennen nur die Installation.]] [[NACHWEIS: Abbildung mit Cluster-Status, z. B. Ausgabe von `pvecm status` oder Screenshot der Weboberfläche]]

Als Speicherlösung erprobte ich Ceph und verwarf es wieder. [[OFFEN: Ihre Begründung, warum Ceph verworfen wurde: Kriterium, Beobachtung oder Messung, Bezug zu einer Anforderung aus Kapitel 3.3]] [[OFFEN: Was wurde konkret getestet, mit welchem Ergebnis und in welchem Umfang?]] [[NACHWEIS: Protokoll oder Screenshot des Ceph-Versuchs, falls vorhanden]] Die Entscheidung gehört in den Lösungsvergleich (Kapitel 4.1 und 4.2), damit Alternative und Kriterien dort nachvollziehbar sind: [[OFFEN: Steht Ceph dort als Alternative? Verweis ergänzen.]]

Zwischen den drei Nodes richtete ich eine ZFS-Replikation ein. [[OFFEN: Welche VMs oder Datasets, Replikationsrichtung, Intervall, ZFS-Pool-Aufbau]] [[NACHWEIS: Replikationsstatus, z. B. Ausgabe von `pvesr status` oder Screenshot der Replikationsaufträge]] Die Replikation arbeitet asynchron: Fällt ein Node aus, können Änderungen seit der letzten Replikation verloren gehen [[QUELLE: Proxmox-VE-Dokumentation zur Storage Replication, passend zur eingesetzten Version]]. [[OFFEN: Ihre Bewertung, ob dieser mögliche Datenverlust (Intervall siehe oben) mit den Anforderungen des Auftraggebers vereinbar ist]]

Ein Test des Verhaltens bei Ausfall eines Nodes (Hochverfügbarkeit, HA) ist bisher nicht erfolgt. Ob der Cluster einen Ausfall automatisch abfängt, ist damit nicht nachgewiesen. [[OFFEN: Ist HA in Proxmox bereits konfiguriert (HA-Ressourcen, Gruppen) oder nur die Replikation? Wann wird der Test durchgeführt?]]

*Arbeitsstand: Der letzte Absatz beschreibt den heutigen Stand. Führst du den HA-Test durch, ersetzt du ihn durch Vorgehen, Ergebnis und Nachweis. Findet der Test nicht mehr statt, bleibt die Aussage stehen und gehört zusätzlich als Einschränkung nach Kapitel 8. Stil: Ich habe Ich-Form und Präteritum gewählt, weil keine Stilprobe vorliegt. Schick mir bitte 150 bis 300 Wörter von dir, dann passe ich Satzlänge, Form und Wortwahl daran an.*

## Hinweise auf Folgeänderungen (nicht geändert)

- Kapitel 4.1 und 4.2: Ceph und ZFS-Replikation als Alternativen mit Kriterien und Begründung.
- Kapitel 6: Testfall für Failover/HA, entweder mit Ergebnis oder ehrlich als nicht durchgeführt.
- Kapitel 8: Soll-Ist-Vergleich und Einschränkungen, falls HA zum Ziel gehört. Eine Formulierung wie „hochverfügbarer Cluster“ ist ohne den Test nicht belegbar. Das gilt für Titel, Ziel (Kapitel 1.2) und Fazit.
- Kapitel 2.2: Hardware und Version der Nodes, damit die Angaben in 5.2 und 2.2 gleich lauten.
- Kapitel 5.1 und 5.3 ff.: Dieser Abschnitt behandelt nur Cluster, Speicher und Replikation. Netz- oder Backup-Themen gehören in eigene Schritte.

## Fragen, die ein Prüfer stellen könnte

1. Warum hast du Ceph verworfen, und welche Alternative hast du gegen welche Kriterien abgewogen?
2. Was passiert mit den VMs und den Daten, wenn ein Node ausfällt? Wie viel Datenverlust ist bei deinem Replikationsintervall möglich?
3. Warum reichen drei Nodes, und was bedeutet das für das Quorum, wenn einer ausfällt?
4. Du hast HA nicht getestet. Woher weißt du, dass die Replikation für einen Ausfall ausreicht, und wie würdest du es nachweisen?
5. Wie hast du geprüft, dass die Replikation funktioniert, und wo steht das in der Doku?

## Offene Nachweise

| Marker | Löst sich auf durch |
|---|---|
| Cluster-Status (5.2, Absatz 1) | Screenshot oder Ausgabe von `pvecm status` als Abbildung oder Anlage |
| Ceph-Versuch (Absatz 2) | Protokoll, Screenshot oder Notiz des Versuchs, falls vorhanden |
| Replikationsstatus (Absatz 3) | Screenshot oder Ausgabe von `pvesr status`; Befehle passend zur eingesetzten Version prüfen |

Weitere offene Angaben (`[[OFFEN]]`, `[[QUELLE]]`) stehen im Text; die vollständige Liste steht in der `projektakte.md`.

## Rückfragen (gebündelt)

1. Proxmox-VE-Version, Hardware der drei Nodes, Clusterbildung bestätigt (ja/nein)?
2. Warum wurde Ceph verworfen, und was genau wurde erprobt?
3. ZFS-Replikation: welche VMs, Richtung, Intervall?
4. Gehört HA oder Failover zum Projektziel oder zu den Anforderungen?
5. Ich-Form oder neutrale Form, dazu eine Stilprobe von 150 bis 300 Wörtern.

## KI-Einsatz

Protokolliert in der `projektakte.md`: 02.12.2026, Kapitel 5.2, Formulierungsvorschlag auf Basis deiner Notizen. Eine Kennzeichnung im Text ist nicht eingefügt; sie kommt bei Review oder Export bzw. auf deinen Wunsch.
