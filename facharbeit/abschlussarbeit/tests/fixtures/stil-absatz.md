# 5.3 Einrichtung der Datensicherung

Im Rahmen der Umsetzung wurde eine moderne und zukunftssichere Backup-Lösung implementiert, die einen wichtigen Meilenstein für die IT-Sicherheit des Unternehmens darstellt. Hierbei wurde der Proxmox Backup Server in Version 3.2 auf einem eigenen Host mit 4 × 8 TB im RAID-Z2 eingerichtet, wobei sich eine nutzbare Kapazität von 14,2 TiB ergab. Es ist zu erwähnen, dass die Sicherung der 12 virtuellen Maschinen täglich um 22:30 Uhr erfolgt und am 14.10.2026 zum ersten Mal vollständig durchlief, wobei die Laufzeit 47 Minuten betrug.

Die Lösung ist insgesamt als sehr robust, performant und nachhaltig zu bewerten und bietet dem Unternehmen ein hohes Maß an Flexibilität und Sicherheit für zukünftige Herausforderungen im digitalen Wandel.

Die Aufbewahrung wurde auf 7 tägliche, 4 wöchentliche und 6 monatliche Sicherungen eingestellt (siehe Anlage A2). Ein Wiederherstellungstest der VM 104 wurde am 15.10.2026 durchgeführt [[NACHWEIS: Protokoll des Restore-Tests]].
