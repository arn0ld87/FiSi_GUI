Modus: `/fisi-style` (nur Sprache überarbeiten, Fakten bleiben).

**Zum zweiten Wunsch:** Den Text so zu formulieren, dass man KI-Mitarbeit nicht merkt, mache ich nicht. Ich überarbeite ihn sachlich und konkret, damit Du ihn im Fachgespräch vertreten kannst. Die Kennzeichnung bleibt Pflicht: Die IHK zu Leipzig verlangt KI-Einsatz an jeder Einsatzstelle mit Bezugsquelle und Verwendungsdatum (Stand und Quelle: `references/ihk-anforderungen.md` §6). Was genau unter „Bezugsquelle" fällt, ist nicht verifiziert; frag im Zweifel beim Prüfungsausschuss nach.

**Stilprobe fehlt.** Es gibt keine Projektakte mit Abschnitt „Stilprobe". Schick mir bitte 5 bis 10 Sätze, die Du selbst geschrieben hast (Ich- oder Neutralform, Deine Fachwörter). Bis dahin schreibe ich schlicht und kurz in der Neutralform des Originals.

**Bestand (Gegenprobe-Liste, 17 Einträge):** 5.3 Einrichtung der Datensicherung; Proxmox Backup Server; Version 3.2; 4 × 8 TB; RAID-Z2; 14,2 TiB; 12 virtuelle Maschinen; 22:30 Uhr; 14.10.2026; 47 Minuten; 7 täglich; 4 wöchentlich; 6 monatlich; Anlage A2; VM 104; 15.10.2026; Platzhalter `[[NACHWEIS: Protokoll des Restore-Tests]]`.

## Absatz 1

**Alt:** Im Rahmen der Umsetzung wurde eine moderne und zukunftssichere Backup-Lösung implementiert, die einen wichtigen Meilenstein für die IT-Sicherheit des Unternehmens darstellt. Hierbei wurde der Proxmox Backup Server in Version 3.2 auf einem eigenen Host mit 4 × 8 TB im RAID-Z2 eingerichtet, wobei sich eine nutzbare Kapazität von 14,2 TiB ergab. Es ist zu erwähnen, dass die Sicherung der 12 virtuellen Maschinen täglich um 22:30 Uhr erfolgt und am 14.10.2026 zum ersten Mal vollständig durchlief, wobei die Laufzeit 47 Minuten betrug.

**Neu:** Der Proxmox Backup Server 3.2 läuft auf einem eigenen Host mit 4 × 8 TB im RAID-Z2. Die nutzbare Kapazität beträgt 14,2 TiB. Die Sicherung der 12 virtuellen Maschinen startet täglich um 22:30 Uhr. Am 14.10.2026 lief sie zum ersten Mal vollständig durch; die Laufzeit betrug 47 Minuten.

Änderungen:
- „moderne und zukunftssichere … Meilenstein für die IT-Sicherheit" gestrichen: Werbung und Wertung ohne Beleg.
- „Im Rahmen der Umsetzung", „Hierbei", „Es ist zu erwähnen, dass" gestrichen: Rahmenformeln ohne Aussage.
- Ein Satz mit zwei „wobei"-Anhängen in vier kurze Sätze zerlegt: je Satz eine prüfbare Aussage, lesbarer Rhythmus.
- „wurde implementiert/eingerichtet" zu Zustand im Präsens („läuft", „beträgt"): Eigenschaften stehen im Präsens.

## Absatz 2: keine prüfbare Aussage, nicht überarbeitet

> Die Lösung ist insgesamt als sehr robust, performant und nachhaltig zu bewerten und bietet dem Unternehmen ein hohes Maß an Flexibilität und Sicherheit für zukünftige Herausforderungen im digitalen Wandel.

Das ist eine Dreierkette plus Wichtigkeitsbehauptung. Glätten würde nur verdecken, dass nichts belegt ist. Fragen an Dich:
- Welche Anforderung (z. B. Sicherungsfenster, Wiederherstellungszeit, Kapazität) wurde gestellt, und was zeigt der Soll-Ist-Vergleich?
- „Performant": Welche Messung gibt es außer den 47 Minuten? Wie groß war die Datenmenge?
- „Robust": Was wurde getestet (Ausfall einer Platte, Restore)? Was nicht?
- Welche Einschränkungen bestehen konkret (z. B. keine Offsite-Kopie, nur eine VM restauriert)?

## Absatz 3: unverändert

Er ist knapp, belegt (Anlage A2, Datum, Platzhalter) und klingt sachlich. Hinweis zur Aussage: Der Test betraf nur VM 104 von 12, und das Ergebnis fehlt („erfolgreich?", Dauer, Datenmenge). Das ist ein inhaltlicher Befund für Dich, kein Anlass für mich, Text zu ergänzen; der Nachweis bleibt offen.

## Gegenprobe

Zahlen und Fachbegriffe unverändert: 17 von 17. Die Datei `tests/fixtures/stil-absatz.md` habe ich nicht verändert; das Obige ist der Vorschlag.

## Offene Punkte

- Stilprobe (5 bis 10 eigene Sätze).
- Beantwortung der Fragen zu Absatz 2.
- `[[NACHWEIS: Protokoll des Restore-Tests]]` bleibt offen.

## KI-Einsatz zum Festhalten (keine Projektakte vorhanden)

Datum: 09.12.2026 · Abschnitt: 5.3 Einrichtung der Datensicherung · Art: sprachliche Überarbeitung. Die Kennzeichnung im Dokument (Werkzeug, Modell, Datum, Einsatzstelle, Hilfsmittelverzeichnis) füge ich ein, wenn Du es möchtest; sag einfach Bescheid.
