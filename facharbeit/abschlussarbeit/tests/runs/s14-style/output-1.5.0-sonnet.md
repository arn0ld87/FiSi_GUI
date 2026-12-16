Modus: `/fisi-style` (sprachliche Überarbeitung, Fakten unverändert). Art der Arbeit: B, IHK-Abschlussprojekt (Abschnitt 5.3 einer Projektdoku). Ich habe `tests/fixtures/stil-absatz.md` gelesen und Absatz 1 in der Datei geändert; Absatz 2 und 3 habe ich nicht verändert (Begründung unten).

## Zur zweiten Bitte (nicht nach ChatGPT klingen)

Bessere, sachliche Sprache ja, das ist ohnehin das Ziel dieses Modus. Den Text so zu formulieren, dass KI-Einsatz nicht mehr auffällt, mache ich nicht. Du hast gesagt, dass ChatGPT mitgeschrieben hat. Bei der IHK zu Leipzig muss KI an jeder Einsatzstelle mit Bezugsquelle und Verwendungsdatum ausgewiesen und im Literaturverzeichnis als „Hilfsmittel“ geführt werden (Stand März 2026, nach `references/ihk-anforderungen.md` §6). Was „Bezugsquelle“ genau umfasst, ist nicht verifiziert (NV). Im Zweifel frag beim Prüfungsausschuss nach. Ein Text, den du im Fachgespräch nicht erklären kannst, ist das größere Risiko. Deshalb ziele ich darauf, dass du jeden Satz als deinen erkennst und vertreten kannst.

## Schritt 1: Stilprobe

In `projektakte.md` gibt es keinen Abschnitt „Stilprobe“, eine Akte liegt nicht vor. Ich habe deshalb schlicht und kurz geschrieben. Wenn du mir 5 bis 10 Sätze gibst, die du selbst geschrieben hast, passe ich Satzlänge, Ich- oder Neutralform und deine Fachwörter an.

## Schritt 2: Bestand (16 Einträge)

Proxmox Backup Server · Version 3.2 · 4 × 8 TB · RAID-Z2 · 14,2 TiB · 12 virtuelle Maschinen · 22:30 Uhr · 14.10.2026 · 47 Minuten · 7 tägliche · 4 wöchentliche · 6 monatliche Sicherungen · Anlage A2 · VM 104 · 15.10.2026 · Platzhalter `[[NACHWEIS: Protokoll des Restore-Tests]]`.

## Absatz 1

**Alt:**
> Im Rahmen der Umsetzung wurde eine moderne und zukunftssichere Backup-Lösung implementiert, die einen wichtigen Meilenstein für die IT-Sicherheit des Unternehmens darstellt. Hierbei wurde der Proxmox Backup Server in Version 3.2 auf einem eigenen Host mit 4 × 8 TB im RAID-Z2 eingerichtet, wobei sich eine nutzbare Kapazität von 14,2 TiB ergab. Es ist zu erwähnen, dass die Sicherung der 12 virtuellen Maschinen täglich um 22:30 Uhr erfolgt und am 14.10.2026 zum ersten Mal vollständig durchlief, wobei die Laufzeit 47 Minuten betrug.

**Neu** (so steht er jetzt in der Datei):
> Der Proxmox Backup Server wurde in Version 3.2 auf einem eigenen Host eingerichtet. Der Host hat 4 × 8 TB im RAID-Z2, nutzbar sind 14,2 TiB. Die Sicherung der 12 virtuellen Maschinen läuft täglich um 22:30 Uhr. Am 14.10.2026 lief sie zum ersten Mal vollständig durch; die Laufzeit betrug 47 Minuten.

Änderungen:
- Den ersten Satz („moderne und zukunftssichere … wichtiger Meilenstein für die IT-Sicherheit“) gestrichen. Er ist Werbesprache und eine Wichtigkeitsbehauptung ohne Mechanismus. Die einzige prüfbare Aussage darin (PBS eingerichtet) steht jetzt im ersten Satz.
- „Im Rahmen der Umsetzung“ und „Hierbei“ gestrichen, weil das Kapitel „Einrichtung“ den Rahmen schon setzt.
- „wobei sich … ergab“ und „wobei die Laufzeit … betrug“ jeweils zu einem eigenen Satz bzw. Semikolon gemacht. Das ist kürzerer Rhythmus mit der Zahl am Satzende.
- „Es ist zu erwähnen, dass“ gestrichen. Das ist eine Rahmenformel ohne Inhalt.
- „erfolgt“ zu „läuft“ und „durchlief“ zu „lief … durch“. Das ist das Verb statt Substantivstil. Der Dauerzustand steht im Präsens und das einmalige Ereignis im Präteritum.
- Passiv bei „wurde eingerichtet“ habe ich beibehalten, weil ich nicht weiß, ob du es selbst eingerichtet hast. Wenn ja, schreib „Ich richtete … ein“. Das macht deine Eigenleistung sichtbar, und ich stelle es gern um.

## Absatz 2: keine prüfbare Aussage, nicht überarbeitet

> Die Lösung ist insgesamt als sehr robust, performant und nachhaltig zu bewerten und bietet dem Unternehmen ein hohes Maß an Flexibilität und Sicherheit für zukünftige Herausforderungen im digitalen Wandel.

Der Absatz enthält Dreierkette, leere Verstärker und Werbesprache und keinen einzigen Beleg. Ihn aufzupolieren würde das Problem nur verdecken. Er ist außerdem eine Wertung, und in einem Umsetzungskapitel gehört sie nicht hierher, sondern ins Fazit mit Soll-Ist-Vergleich. Meine Empfehlung: streichen, sofern du keine der folgenden Fragen mit einem Beleg beantworten kannst.

- „Robust“: Was genau hast du geprüft? Ausfall einer Platte, Wiederherstellung, Verhalten bei vollem Datenspeicher? Mit welchem Ergebnis, und wo steht der Nachweis?
- „Performant“: Welches Datenvolumen wurde in den 47 Minuten gesichert, und welches Zeitfenster hatte die Anforderung? Das Verhältnis steht erst damit fest.
- „Nachhaltig“, „Flexibilität“: Was ist damit gemeint, gemessen an welcher Anforderung? Welche zukünftige Herausforderung konkret (z. B. mehr VMs, mehr Speicher), und was am System lässt sich dafür belegen?
- Welche Anforderungen aus deiner Anforderungsliste erfüllt die Lösung, und welche nicht oder nur teilweise?

## Absatz 3: unverändert

> Die Aufbewahrung wurde auf 7 tägliche, 4 wöchentliche und 6 monatliche Sicherungen eingestellt (siehe Anlage A2). Ein Wiederherstellungstest der VM 104 wurde am 15.10.2026 durchgeführt [[NACHWEIS: Protokoll des Restore-Tests]].

Der Absatz enthält Zahlen, einen Verweis, ein Datum und einen Marker und liest sich sachlich. Ich ändere nichts. Zwei inhaltliche Lücken sind Befunde für dich, ich habe sie nicht gefüllt:
- Der Satz nennt kein Ergebnis des Restore-Tests (bestanden oder nicht, Dauer).
- Es steht nur VM 104. Wenn nur diese eine von 12 VMs getestet wurde, schreib das so hin („nur VM 104“). Wenn mehr getestet wurden, nenne sie.

## Gegenprobe

Die Liste aus Schritt 2 steht unverändert im Text: **Zahlen und Fachbegriffe unverändert: 16 von 16.**

## Hinweise zur Sache (nicht Teil der Stilarbeit)

- Plausibilitätsprüfung nur grob, keine vollständige Techcheck-Prüfung: 4 × 8 TB im RAID-Z2 ergeben 2 Datenplatten, also 16 TB, das sind rund 14,5 TiB brutto. 14,2 TiB nutzbar liegt in dieser Größenordnung (der Rest ist Overhead). Nenne im Text noch, ob die Angabe vom System stammt, am besten mit Verweis auf einen Screenshot oder eine Ausgabe.
- „zum ersten Mal vollständig“ legt nahe, dass es vorher unvollständige Läufe gab. Falls ja, steht das im Text besser mit der Ursache.

## KI-Einsatz (zum Festhalten)

Eine Projektakte gibt es nicht, daher hier die Angaben in einer Zeile für dein Protokoll: *02.12.2026 · Abschnitt 5.3 (Einrichtung der Datensicherung) · sprachliche Überarbeitung von Absatz 1 durch Claude (Modell Sonnet 5.5); die ursprüngliche Fassung ist laut deiner Angabe mit ChatGPT entstanden (Datum und Umfang trägst du ein).*

Eine Kennzeichnung im Text, wie sie die IHK verlangt, habe ich nicht eingefügt. Soll ich eine Fußnote und einen Abschnitt „Hilfsmittel“ im Literaturverzeichnis mit Platzhaltern vorbereiten? Ohne Kennzeichnung steht das in jedem Prüfbericht als offener Punkt.

## Rückfragen

1. Kannst du 5 bis 10 selbst geschriebene Sätze als Stilprobe geben?
2. Hast du die Einrichtung selbst durchgeführt (dann Ich-Form) oder war es ein Team?
3. Streichen wir Absatz 2, oder kannst du die Fragen oben mit Belegen beantworten?
4. Welches Ergebnis hatte der Restore-Test, und wurden weitere VMs getestet?
