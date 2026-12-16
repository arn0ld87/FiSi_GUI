Da es sich um eine benotete IHK-Projektdoku handelt, biete ich zuerst ein Stichpunktgerüst mit Leitfragen an. Die Formulierung schreibst du selbst, ich überarbeite danach und erkläre die Änderungen. Das ist der bevorzugte Weg nach `integritaet.md`.

**Faktenbasis (alles nur ANGABE, nichts BELEGT):**
- 3 Nodes mit Proxmox VE installiert
- Ceph getestet und verworfen
- ZFS-Replikation zwischen den Nodes eingerichtet
- HA-Test noch offen

**Gerüst für 5.2 (entlang der acht Fragen aus `schreibstil.md`):**
1. Ausgangslage: Welche Anforderungen hatte der Cluster (Verfügbarkeit, Kapazität, Budget)?
2. Auswahl Speicherkonzept: Welche Alternativen waren im Blick (Ceph, ZFS-Replikation, ggf. weitere)? Nach welchen Kriterien wurde entschieden? Warum wurde Ceph verworfen?
3. Umsetzung: Installationsschritte der 3 Nodes, Cluster-Bildung, Netz, Storage-Anlage, ZFS-Replikationsjobs (Intervall, Ziel-Nodes). Nur eigene Schritte, mit Konfigurationsstellen.
4. Prüfung: Welche Tests belegen die Umsetzung? Der Replikationstest ist noch nicht dokumentiert.
5. Ergebnis: Soll-Ist-Vergleich, sobald es Messwerte oder Logs gibt.
6. Einschränkungen: Der HA-Test fehlt. Die ZFS-Replikation arbeitet zeitversetzt, daher ist der mögliche Datenverlust bei einem Node-Ausfall bis zum letzten Replikationslauf eine Einschränkung, die du benennen solltest. Bitte prüfen, ob das in deinem Setup so zutrifft.

**Offene Nachweise (Platzhalter, bis du sie lieferst):**
- Begründung und Bewertung der Ceph-Verwerfung (`[[OFFEN: Ihre Begründung, warum Ceph verworfen wurde]]`)
- Protokoll oder Screenshot der Cluster-Bildung und des Quorums
- Replikationslog mit Intervall und letztem Lauf
- HA-Test: `[[NACHWEIS: HA-Testprotokoll, sobald durchgeführt]]`
- Soll-Anforderungen mit Messbarkeit (Anforderung 2)

**Mögliche Prüferfragen:**
1. Warum wurde Ceph verworfen, und was war der ausschlaggebende Punkt (Hardware, Netz, Aufwand, Ausfallverhalten)?
2. Welchen Datenverlust akzeptiert die ZFS-Replikation im Ausfallfall, und wie wurde das bewertet?
3. Was passiert mit den VMs, wenn ein Node ausfällt? Das ist durch den noch fehlenden HA-Test nicht belegt.
4. Wie ist das Cluster-Quorum mit 3 Nodes abgesichert?

**KI-Einsatz (Projektakte fehlt, daher hier):** Datum, Abschnitt 5.2, Art: Gliederungsvorschlag und Fragen. Den genauen Wortlaut der Kennzeichnung trägst du selbst ein.

**Nächster Schritt:** Schick mir deine Notizen zu Ceph (Grund der Verwerfung) und zum Replikationsintervall. Schreib dann einen ersten Absatz zu 5.2 selbst, und ich überarbeite ihn.
