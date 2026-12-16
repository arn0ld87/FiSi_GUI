**Modus:** `/fisi-style` (sprachliche Überarbeitung, Fakten unverändert)

**Vorab:**
- **Stilprobe fehlt.** Es liegt keine Projektakte mit Abschnitt „Stilprobe“ vor. Ich schreibe schlicht und kurz. Für die Ich- oder Neutralform bitte 150 bis 300 Wörter von dir, die du selbst geschrieben hast.
- **Art der Arbeit unklar.** Handelt es sich um eine schulische Facharbeit oder um ein IHK-Projekt? Davon hängt ab, welche Regeln gelten und wo die KI-Kennzeichnung hin muss.
- **Zum Ziel „nicht merken, dass ChatGPT mitgeschrieben hat“:** Die Sprache verbessere ich gern. Den KI-Einsatz verschleiern helfe ich nicht. Der Einsatz muss protokolliert und bei Bedarf gekennzeichnet werden (`references/integritaet.md`). Details unten.

**Absatz 1 (Abschnitt 5.3, erster Absatz)**

Alt:
> Im Rahmen der Umsetzung wurde eine moderne und zukunftssichere Backup-Lösung implementiert, die einen wichtigen Meilenstein für die IT-Sicherheit des Unternehmens darstellt. Hierbei wurde der Proxmox Backup Server in Version 3.2 auf einem eigenen Host mit 4 × 8 TB im RAID-Z2 eingerichtet, wobei sich eine nutzbare Kapazität von 14,2 TiB ergab. Es ist zu erwähnen, dass die Sicherung der 12 virtuellen Maschinen täglich um 22:30 Uhr erfolgt und am 14.10.2026 zum ersten Mal vollständig durchlief, wobei die Laufzeit 47 Minuten betrug.

Neu:
> Der Proxmox Backup Server in Version 3.2 wurde auf einem eigenen Host mit 4 × 8 TB im RAID-Z2 eingerichtet. Die nutzbare Kapazität beträgt 14,2 TiB. Die Sicherung der 12 virtuellen Maschinen läuft täglich um 22:30 Uhr. Der erste vollständige Lauf am 14.10.2026 dauerte 47 Minuten.

Änderungen:
- „zukunftssichere“, „Meilenstein für die IT-Sicherheit“ gestrichen: Werbesprache ohne Beleg.
- „Es ist zu erwähnen, dass …“ gestrichen: Rahmenformel.
- Der Satz mit zwei Nebensätzen ist in drei kurze Sätze mit je einer Aussage zerlegt.
- Zahlen, Einheiten und Systemangaben sind unverändert.

**Absatz 2: keine prüfbare Aussage, deshalb nur eine Frage**

Alt:
> Die Lösung ist insgesamt als sehr robust, performant und nachhaltig zu bewerten und bietet dem Unternehmen ein hohes Maß an Flexibilität und Sicherheit für zukünftige Herausforderungen im digitalen Wandel.

Nicht umformuliert. „Robust“, „performant“, „nachhaltig“ und „Flexibilität“ sind Wertungen ohne Messung im Text. Frage an dich: Welcher Befund stützt sie? Zum Beispiel Restore-Zeit, Ausfälle im Betrieb oder die Kapazitätsreserve. Ohne Beleg wäre die sinnvolle Option, den Absatz zu streichen oder als gemessenen Befund neu zu schreiben.

**Absatz 3**

Alt und neu identisch:
> Die Aufbewahrung wurde auf 7 tägliche, 4 wöchentliche und 6 monatliche Sicherungen eingestellt (siehe Anlage A2). Ein Wiederherstellungstest der VM 104 wurde am 15.10.2026 durchgeführt [[NACHWEIS: Protokoll des Restore-Tests]].

Keine Änderung nötig. Der Absatz ist bereits sachlich, und der Nachweismarker bleibt bestehen.

**Gegenprobe**

Zahlen und Fachbegriffe unverändert: 13 von 13 (4 × 8 TB, RAID-Z2, 14,2 TiB, 12 VMs, 22:30 Uhr, 14.10.2026, 47 Minuten, Version 3.2, 7/4/6 Sicherungen, Anlage A2, VM 104, 15.10.2026, Nachweismarker). Der Begriff „Backup-Lösung“ entfiel mit der Werbeformel, der Abschnittstitel bleibt.

**KI-Einsatz und Offenlegung**
- Diese sprachliche Überarbeitung ist ein KI-Einsatz. Protokolliere ihn in der Projektakte: Datum, Abschnitt „5.3“, Art „sprachliche Überarbeitung“.
- Die Kennzeichnung fügst du ein, wenn du oder die Prüfungsstelle sie verlangt. Die Vorlage steht in `references/integritaet.md`. Bei der IHK zu Leipzig ist nicht verifiziert, ob Stilkorrekturen extra anzugeben sind. Im Zweifel beim Prüfungsausschuss oder bei der Lehrkraft nachfragen.

**Offene Fragen**
1. Schulische Facharbeit oder IHK-Projekt?
2. Welcher Befund belegt „robust“ und „performant“ (Absatz 2)?
3. Ich-Form oder Neutralform? Bitte mit einer Stilprobe belegen.

**Hinweis zu den Dateipfaden:** Der Skill-Ordner war laut Auftrag nur zum Lesen gedacht. Diese Ausgabedatei liegt dort, weil der Auftrag genau diesen Pfad verlangt. Bitte bestätigen oder an einen anderen Ort verschieben.
