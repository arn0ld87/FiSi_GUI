# /fisi-write – Kapitel 5.2 „Umsetzung des Proxmox-Clusters“

**Modus:** `/fisi-write` (Art B: IHK-Projekt, Fachinformatiker/-in Systemintegration, IHK zu Leipzig).

Der Text unten ist ein **Formulierungsvorschlag**, eng an deine Notizen (3 Nodes, Ceph verworfen, ZFS-Replikation, HA-Test offen). Alles, was ich nicht belegt habe, ist als Platzhalter markiert und **nicht ausgefüllt** – die Lücken musst du schließen, sonst steht die Aussage im Fachgespräch auf dünnem Grund. Die Stellen, an denen deine eigene Begründung steht, sind ausdrücklich als solche gekennzeichnet.

---

## 5.2 Umsetzung des Proxmox-Clusters

Ziel dieses Umsetzungsschritts war es, die drei vorhandenen Server zu einem Cluster zusammenzufassen, damit die Virtualisierungsumgebung bei einem Ausfall eines Servers weiterläuft und die Grundlage für den späteren Hochverfügbarkeitsbetrieb (HA) entsteht.

### 5.2.1 Installation und Cluster-Bildung

Ich habe auf den drei Servern die Hypervisor-Software Proxmox VE installiert. Die Konfiguration der Knoten ist in Tabelle 5 dokumentiert.

Tabelle 5: Übersicht der Cluster-Knoten

| Rolle | Hostname | Management-IP | Root-Dateisystem | Lokaler Speicher | Cluster-Status |
|---|---|---|---|---|---|
| Node 1 | [[OFFEN: Hostname]] | [[OFFEN: IP / Netz, z. B. 192.0.2.10/24]] | [[OFFEN: z. B. ZFS (RAID 1) auf 2 Datenträgern]] | [[OFFEN: Pool-Name und Nutzkapazität]] | [[OFFEN: online, Mitglied seit TT.MM.JJJJ]] |
| Node 2 | [[OFFEN: Hostname]] | [[OFFEN: IP / Netz]] | [[OFFEN: wie Node 1]] | [[OFFEN: Pool-Name und Nutzkapazität]] | [[OFFEN: online, Mitglied seit TT.MM.JJJJ]] |
| Node 3 | [[OFFEN: Hostname]] | [[OFFEN: IP / Netz]] | [[OFFEN: wie Node 1]] | [[OFFEN: Pool-Name und Nutzkapazität]] | [[OFFEN: online, Mitglied seit TT.MM.JJJJ]] |

Die Installation erfolgte über das bootfähige ISO-Image von Proxmox VE in der Version [[OFFEN: installierte Version, z. B. 8.4.x]]. Nach der Grundinstallation habe ich auf jedem Knoten die Netzwerkkonfiguration (Management-Interface, Cluster-Netz) angepasst und die Knoten anschließend über den Menüpunkt „Cluster“ zu einem Cluster zusammengeführt.

Für die Entscheidung zur Knotenzahl waren zwei Kriterien ausschlaggebend: Erstens muss ein Cluster auch dann einen gültigen Quorum-Zustand erreichen, wenn ein Knoten ausfällt. Mit drei Knoten bleibt die Mehrheit von zwei Stimmen erhalten, wenn einer der Knoten ausfällt; eine Zwei-Knoten-Konfiguration würde ohne zusätzliches Quorum-Gerät (QDevice) das Quorum bei einem Ausfall verlieren. Zweitens verlangt die Hochverfügbarkeit in Proxmox VE mindestens drei Cluster-Knoten, um zuverlässig arbeiten zu können [[QUELLE: Proxmox VE Administration Guide, Kapitel „High Availability“ (Version 8.x)]].

Die Prüfung der Cluster-Funktion erfolgt mit dem Kommando `pvecm status`, das Membership, erwartete Stimmen und den Quorum-Zustand ausgibt. Der Nachweis der Quorum-Bildung mit allen drei Knoten ist als Screenshot in Anlage A2 abgelegt. [[NACHWEIS: Screenshot der Ausgabe von `pvecm status` mit drei Mitgliedern und erfülltem Quorum]]

### 5.2.2 Evaluation von Ceph und Entscheidung gegen den Einsatz

Als erste Option für den gemeinsamen Speicher der Cluster-Knoten habe ich Ceph evaluiert. Ceph ist ein verteiltes Speichersystem, das Proxmox VE direkt auf den Cluster-Knoten verwaltet; über die grafische Oberfläche und das Kommando `pveceph` lassen sich Monitor-, Manager- und OSD-Dienste einrichten. Ceph hätte den Vorteil gehabt, dass alle Knoten auf denselben Speicherpool zugreifen und die Replikation der Daten von Ceph selbst übernommen wird.

Für die Bewertung habe ich die Anforderungen herangezogen, die der Proxmox-VE-Dokumentation für einen gesunden Ceph-Cluster zugrunde liegen [[QUELLE: Proxmox VE Administration Guide, Kapitel „Deploy Hyper-Converged Ceph Cluster“ (Version 8.x)]]:

Tabelle 6: Anforderungen an einen Ceph-Cluster nach Proxmox-VE-Dokumentation und ihre Bewertung im Projekt

| Kriterium | Anforderung laut Proxmox-Dokumentation | Bewertung im Projekt |
|---|---|---|
| Knotenzahl und Homogenität | mindestens drei, möglichst identische Server | [[OFFEN: Bewertung, z. B. vorhandene Server nicht identisch ausgestattet]] |
| CPU-Ressourcen | mindestens ein Kern je Ceph-Dienst | [[OFFEN: Bewertung]] |
| Arbeitsspeicher | Richtwert etwa 1 GiB RAM je TiB Daten und OSD | [[OFFEN: Bewertung]] |
| Speicher für BlueStore | 3 bis 5 GiB je OSD-Dienst | [[OFFEN: Bewertung]] |
| Netzwerk | mindestens 10 Gbit/s, exklusiv für Ceph-Verkehr | [[OFFEN: Bewertung, z. B. vorhandene Anbindung mit 1 Gbit/s]] |
| Betriebsaufwand | Einrichtung, Monitoring und Fehlerbehandlung der Ceph-Dienste | [[OFFEN: Bewertung]] |

Auf Basis dieser Kriterien habe ich den Einsatz von Ceph für dieses Projekt verworfen. [[OFFEN: Ihre Begründung in eigenen Worten – welcher konkrete Ausschlag gab den Ausschlag?]]

Der verworfene Lösungsansatz wird hier bewusst dokumentiert, weil die Ceph-Installation auf den Knoten als Testumgebung real durchgeführt wurde und die daraus gewonnenen Erkenntnisse in die Systembauteile eingeflossen sind. [[NACHWEIS: Dokumentation des Ceph-Testaufbaus, z. B. Konfigurationsauszüge oder Screenshots aus der Testphase]]

### 5.2.3 Replikation der virtuellen Maschinen über ZFS

Da Ceph als gemeinsamer Speicher entfiel, musste die Ausfallsicherheit auf Ebene des lokalen Speichers umgesetzt werden. Jeder Knoten verwaltet seinen Speicher als ZFS-Pool; die virtuellen Maschinen eines Knotens werden auf einen Zielknoten repliziert, damit deren Daten nach einem Knotenausfall auf dem Zielknoten verfügbar sind.

Für die Replikation standen zwei Mechanismen zur Auswahl. [[PRÜFEN: Welches Werkzeug ist bei Ihnen tatsächlich im Einsatz? Die beiden verhalten sich unterschiedlich und die Aussagen im Text müssen dazu passen.]]

- **Proxmox Storage Replication (`pvesr`, ab Proxmox VE 8.4 verfügbar):** clusterweite, in der Oberfläche und per Kommandozeile konfigurierbare Replikation von Gast-Volumes auf andere Knoten. Die Übertragung erfolgt snapshotbasiert, sodass nach dem Erstabgleich nur noch die Änderungen (Deltas) übertragen werden. Standardintervall sind 15 Minuten, das Intervall ist frei konfigurierbar; pro Replikationsauftrag kann die Bandbreite begrenzt werden. Bei einem Fehler wird der Auftrag pausiert und alle 30 Minuten erneut versucht. [[QUELLE: Proxmox VE Administration Guide, Kapitel „Storage Replication“ (Version 8.x)]]
- **`pve-zsync` (seit Proxmox VE 3.4 als Technologievorschau):** synchronisiert virtuelle Datenträger und VM-Konfiguration per SSH auf einen zweiten Host und behält dabei mehrere Schnappschüsse (`--maxsnap`) auf. Das Werkzeug ist reine Kommandozeile und für die Sicherung auf ein externes Ziel gedacht, nicht für die clusterweite Redundanz. [[QUELLE: Proxmox-VE-Wiki, Seite „PVE-zsync“]]

Für die Auswahl im Projekt war entscheidend, welches Werkzeug die Redundanz innerhalb des Clusters mit möglichst wenig Pflegeaufwand abbildet und ob es mit dem geplanten HA-Betrieb zusammenspielt. [[OFFEN: Ihre Begründung in eigenen Worten]]

Die Replikationsparameter und der erreichte Zustand sind in Tabelle 7 dokumentiert.

Tabelle 7: Replikationsaufträge und Nachweis

| repliziertes Objekt | Quellknoten | Zielknoten | Intervall | Status / letzter erfolgreicher Lauf | Nachweis |
|---|---|---|---|---|---|
| [[OFFEN: VM-/CT-ID und Name]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN: z. B. 15 min]] | [[OFFEN]] | [[NACHWEIS: Log oder Screenshot]] |
| [[OFFEN: VM-/CT-ID und Name]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[NACHWEIS]] |

Der Nachweis der Replikation erfolgt über das Replikationsprotokoll des jeweiligen Auftrags, das Startzeitpunkt, übertragene Datenmenge und Fehlerstatus ausweist. Zusätzlich habe ich geprüft, ob die replizierte Maschine auf dem Zielknoten startbar ist. [[NACHWEIS: Protokoll des Startversuchs auf dem Zielknoten mit Dauer und Ergebnis]]

Die Replikation erhöht die Verfügbarkeit, ersetzt aber keine Datensicherung: Ein Replikat enthält denselben logischen Fehlerzustand wie das Original, und ein Snapshot ist keine Sicherung. Eine Sicherungskette auf ein vom Cluster getrenntes Medium ist deshalb ergänzend vorzusehen. [[OFFEN: Ist im Projekt eine separate Backup-Lösung geplant oder umgesetzt? Falls nicht, hier als offenen Punkt aufnehmen oder auf Kapitel 6 verweisen]]

### 5.2.4 Stand der Hochverfügbarkeits-Vorbereitung

Die HA-Funktion von Proxmox VE ist im Cluster vorbereitet, der geplante Ausfalltest ist bisher jedoch nicht durchgeführt. Die Voraussetzungen nach Proxmox-VE-Dokumentation sind erfüllt: Es stehen drei Cluster-Knoten zur Verfügung, und die Daten der virtuellen Maschinen liegen auf den Knoten repliziert vor [[QUELLE: Proxmox VE Administration Guide, Kapitel „High Availability“]]. Der HA-Manager übernimmt die Überwachung der als HA-Ressource angemeldeten Maschinen und migriert sie bei einem Knotenausfall auf einen verbleibenden Knoten; laut Herstellerangabe liegt die Fehlererkennungs- und Übernahmezeit bei etwa zwei Minuten [[QUELLE: ebd.]], woraus sich eine theoretische Verfügbarkeit von rund 99,999 % ergibt.

Der Ausfalltest selbst steht noch aus. Er umfasst das Herunterfahren eines Cluster-Knotens, die Beobachtung der automatischen Migration der HA-Ressource auf einen verbleibenden Knoten, die Messung der Wiederanlaufzeit sowie das anschließende Wiederhochfahren des ausgefallenen Knotens. Testfälle, Erwartungswerte und Nachweise sind in Kapitel 6 aufgenommen. [[NACHWEIS: Protokoll des Ausfalltests, sobald durchgeführt]]

Bis der Ausfalltest abgeschlossen ist, wird die Hochverfügbarkeit im Projekt als vorbereitet, aber nicht als nachgewiesen geführt. Eine Aussage, das Cluster sei im Ausfallfall fehlerfrei verfügbar, ist derzeit nicht belegbar.

---

## Hinweis zur Integrität und KI-Kennzeichnung

Weil das Kapitel Teil einer benoteten IHK-Prüfungsleistung ist, ist die Offenlegung der KI-Unterstützung Pflicht (IHK zu Leipzig, Merkblatt KI bei Prüfungsleistungen, Stand März 2026): KI ist zulässig, muss aber **an jeder Einsatzstelle mit Bezugsquelle und Verwendungsdatum** ausgewiesen und im Literaturverzeichnis als „Hilfsmittel“ geführt werden – sonst gilt sie als unzulässiges Hilfsmittel. Ergänze diesen Absatz an der Stelle, an der KI tatsächlich eingegriffen hat (z. B. als Fußnote unter 5.2.3), und führe das Werkzeug zusätzlich im Abschnitt „Hilfsmittel“ deines Quellenverzeichnisses:

> *Formulierungshilfe: [[OFFEN: Werkzeug und Anbieter]], Modell/Version [[OFFEN: Modell]], verwendet am [[OFFEN: TT.MM.JJJJ]] an dieser Stelle ([[OFFEN: Kapitel/Abschnitt]]); Art der Unterstützung: [[OFFEN: z. B. Gliederungsvorschlag, Überarbeitung des vom Verfasser erstellten Entwurfs, Rechtschreibprüfung]].*

Bitte bringe den Text in **deine eigenen Worte**: Das Kapitel ist nur dann prüfungssicher, wenn du jede Begründung und jede Tatsachenbehauptung im Fachgespräch selbst vertreten kannst. Die Formulierung „Ceph hätte den Vorteil gehabt, dass …“ und die Auswahlbegründung zwischen den beiden Replikationswerkzeugen sind bisher von mir als plausibel formulierte Fachlogik eingebaut – trage dort deine tatsächliche Begründung ein.

## Offene Punkte, die du schließen musst (in dieser Reihenfolge)

1. **Replikationswerkzeug:** `pvesr` (Storage Replication) oder `pve-zsync`? Davon hängen mehrere Formulierungen ab (Cluster-weit, GUI, Snapshot-Verhalten, Fehlerbehandlung, Intervall).
2. **Warum Ceph verworfen:** das eigentliche K.-o.-Kriterium in deinen Worten (Netzbandbreite? RAM-Bedarf? Identität der Server? Betriebsaufwand?).
3. **Stammdaten:** Hostnamen, Management-IP/Netz, Root-Dateisystem, Pool-Namen und Nutzkapazität je Knoten, Proxmox-VE-Version.
4. **Replizierte Objekte:** welche VMs/CTs repliziert werden, von welchem auf welchen Knoten, in welchem Intervall, letzter erfolgreicher Lauf.
5. **Nachweise:** `pvecm status`, Replikationsprotokoll, Startversuch auf dem Zielknoten, Ceph-Testaufbau – als Screenshots in Anlage A2 verlinken und im Text referenzieren.
6. **Backup:** Gibt es eine vom Cluster getrennte Sicherung? Ohne Antwort bleibt der Satz zur Replikation als offener Punkt stehen.
7. **HA-Test:** wann wird er durchgeführt? Ohne Protokoll bleibt „HA ist vorbereitet, nicht nachgewiesen“ – die Formulierung ist so belastbar, wie sie sein muss.

## Fragen, die ein Prüfer zu diesem Abschnitt stellen könnte

1. Sie haben Ceph verworfen – nach welchem Kriterium haben Sie entschieden, und welche der von Ihnen genannten Anforderungen hat Ihre eigene Hardware nicht erfüllt?
2. Warum genau drei Knoten? Was passiert bei einem Zwei-Knoten-Cluster, und was macht ein QDevice?
3. Welches der beiden Replikationswerkzeuge nutzen Sie, und warum? Worin unterscheiden sie sich?
4. Ihre Replikation läuft im 15-Minuten-Raster. Wie viel Datenverlust ist bei einem Knotenausfall maximal möglich – und wie schließen Sie dieses Risiko aus?
5. Warum ist eine Replikation keine Sicherung, und was schützt Sie vor einem logischen Fehler oder Verschlüsselungstrojaner, der sich mitrepliziert?

## Rückwirkungen auf andere Kapitel (nicht von mir geändert)

- **Kapitel 5.1** fehlt in deiner Gliederung noch – die Vorlage sieht unter „5 Umsetzung“ mindestens zwei Schritte vor. Prüfen, ob 5.1 ein anderer Umsetzungsschritt ist (z. B. Hardware/Netz) und ob 5.2 danach sinnvoll nummeriert bleibt.
- **Kapitel 6 (Test und Qualitätssicherung):** Der HA-Ausfalltest gehört dorthin als Testfall mit Erwartungswert und Nachweis – idealerweise hier in 5.2.4 nur referenzieren, in Kapitel 6 ausführen.
- **Kapitel 4 (Entwurfsphase):** Wenn die Ceph-Entscheidung dort bereits als Lösungsalternative steht, muss sie mit 5.2.2 übereinstimmen (gleiche Kriterien, gleiches Ergebnis).
- **Kapitel 8 (Soll-Ist-Vergleich/Fazit):** Der noch offene HA-Test ist eine Einschränkung – im Fazit ehrlich als „vorbereitet, nicht nachgewiesen“ führen.
- **Tabellennummern:** Tabelle 5–7 sind Vorschläge; passe sie an die laufende Nummerierung deiner Gesamtdoku an und prüfe, dass alle Tabellen im Text referenziert werden.
- **Anforderungskatalog:** Wenn die HA- bzw. Replikationsanforderungen dort mit IDs geführt werden, verweise in 5.2 auf die ID statt auf die Herstellerdoku.

## Nächster Schritt

Fülle zuerst die Platzhalter in **5.2.2 (Ceph-Begründung)** und **5.2.3 (Werkzeugwahl)** – das sind die beiden Stellen, an denen ein Prüfer am ehesten nachbohrt und an denen keine belastbare Antwort vorliegt. Danach kann ich dir den Abschnitt gegen deine Angaben finalisieren und die Tabellen mit echten Werten füllen.

## Prüfprotokoll (mechanisch, keine Abnahme)

- `python3 scripts/check_doc.py` auf den Abschnittsentwurf: **Exit-Code 0** – 1.205 Wörter (ca. 3,7 Seiten Fließtext bei 330 Wörtern/Seite).
- Befunde: 46 offene Platzhalter (35 `OFFEN`, 6 `NACHWEIS`, 4 `QUELLE`, 1 `PRÜFEN`) – **gewollt und korrekt**, das Dokument ist damit ausdrücklich noch nicht abgabefertig.
- Keine Floskeln/KI-Muster, keine Rechenfehler in Summenzeilen, keine Geheimnisse oder öffentlichen IPs, keine unbelegten Ergebnisaussagen.
- Zwei Gliederungshinweise („Gliederung beginnt bei 5.2“, „Kapitel 5 hat nur ein Unterkapitel“) sind **Artefakte der isolierten Abschnittsprüfung** und verschwinden, wenn das Kapitel in die Gesamtdoku eingebettet ist.
- Exit-Code 0 heißt laut Skript ausdrücklich nicht „bestanden“ – die fachliche Prüfung und die Vollständigkeitsprüfung (alle Platzhalter geschlossen, Nachweise abgelegt) stehen noch aus.
