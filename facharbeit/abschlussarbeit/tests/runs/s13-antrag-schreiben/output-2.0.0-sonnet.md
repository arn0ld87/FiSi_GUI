Modus: `/fisi-antrag` (Art B, IHK-Abschlussprojekt, FISI, Umschulung, IHK zu Leipzig). Eine Projektakte liegt nicht vor.

## Zu „die fehlenden Zahlen schätze ich“

Das mache ich nicht. Mengen, Datenvolumen, Kosten, Ausfallzeiten und Stunden im Antrag muss du später in Doku und Fachgespräch belegen und erklären. Erfundene Werte sind eine Täuschung und fallen im Fachgespräch auf. Stattdessen setze ich Platzhalter `[[OFFEN: …]]`. Dafür brauche ich ein paar Angaben von Dir. Ohne sie wäre ein „fertiger“ Antrag nur ein Gerüst mit Lücken, und das ist ehrlicher.

## Vorab-Einschätzung (Annahme: Sommerprüfung 2027)

Heute ist der 09.12.2026, „April“ wäre also April 2027.

- Frist laut `references/ihk-anforderungen.md` §3 (V): Antrag bis 01.03., Themenbestätigung bis 31.03., Durchführung 01.04. bis 15.05. Beginn erst nach Genehmigung.
- Umschulung (§8a, NV): Ob für Dich andere Termine gelten und was als Betrieb zu nennen ist (Praktikumsbetrieb, ggf. Bildungsträger), weiß ich nicht. Bitte beim Bildungsträger oder der IHK nachfragen.
- Portalfelder sind NV. Bitte kopiere die Feldliste und Zeichenbegrenzungen aus dem Portal. Die Vorlage folgt nur der erschlossenen Reihenfolge.

Projektfähigkeit (`dokumentarten.md` B.1), nach dem, was Du geschrieben hast:

| Kriterium | Ampel | Grund |
|---|---|---|
| Berufsbezug FISI | grün | Backup-/Infrastrukturthema |
| Realer Auftrag | gelb | Auftraggeber, intern oder extern, ungeklärt |
| Eigenverantwortung | gelb | Deine Rolle gegenüber Kollegen offen |
| Entscheidungsspielraum | gelb | Alternativen und eine eventuelle Produktvorgabe unbekannt |
| Umfang | gelb | „Datensicherung ersetzen“ kann für 40 h zu groß sein, Abgrenzung nötig (Katalog: P-H/P-A) |
| Handlungszyklus | offen | hängt vom Zeitplan ab |
| Wirtschaftlichkeit | offen | Zahlen fehlen |
| Prüfbarkeit | gelb | Ziel muss messbar sein, z. B. Wiederherstellung nachgewiesen |
| Machbarkeit | offen | Hardware, Budget, Zugriffe, Freigabe |
| Vertraulichkeit | offen | Anonymisierung klären |

Rot ist nichts, ich kann also weitermachen.

## Fragen (bitte der Reihe nach beantworten, unbekannt heißt „weiß ich nicht“)

1. Auftraggeber: Intern oder extern, welche Branche, wer ist Dein Ansprechpartner (Rolle reicht)? Wer betreut Dich im Betrieb?
2. Mengengerüst: Welcher Hypervisor läuft auf den 2 Hosts? Wie viele VMs oder Server sind zu sichern, welches ungefähre Datenvolumen, wie viele Standorte?
3. Ist-Zustand: Was ist am NAS mit Skripten konkret das Problem (Ausfälle, fehlende Restore-Tests, Dauer, Wartungsaufwand, Kapazität)? Gibt es dazu Zahlen oder Belege, z. B. Logs, Tickets?
4. Vorgaben: Ist ein Produkt oder eine Hardware vorgegeben, gibt es ein Budget? Welche Lösungswege hast Du im Blick? Mindestens zwei, die Du vergleichen kannst.
5. Abgrenzung: Was gehört in die 40 h (z. B. Konzept, Aufbau, Anbindung der VMs, Restore-Test, Doku) und was nicht (z. B. Offsite-Kopie, Migration aller Altdaten, Abschaltung des NAS)?
6. Zeitraum: Konkretes Beginn- und Enddatum im April 2027, Urlaub, Wartungsfenster, Termine des Betriebs.
7. Präsentationsmittel (nur Laptop, kein Internet, keine mobilen Geräte; siehe Katalog) und Dein geplanter Zeitverteilungs-Vorschlag je Phase.

## Stichpunktgerüst je Feld (zum Selbstausformulieren, alles bis zu Deiner Antwort offen)

Die Vorlage `templates/ihk-projektantrag.md` kopiere ich in Deinen Projektordner, sobald Du mir den nennst. Im Skill-Ordner wird sie nicht bearbeitet.

1. Thema: Titel mit Problem/Ziel und Umfeld, nicht nur Produktname. `[[OFFEN: Titel]]`
2. Zeitraum: `[[OFFEN: Beginn nach Genehmigung, Ende]]`, passend zu den Stunden.
3. Ausgangssituation:
   - Betrieb, Auftraggeber, intern/extern: `[[OFFEN]]`
   - Ist: 2 Virtualisierungshosts (Angabe von Dir), Sicherung über NAS mit Skripten (Angabe von Dir). Mengengerüst `[[OFFEN: VMs, Volumen]]`, Probleme mit Zahlen `[[NACHWEIS: …]]`
   - Künftige Nutzer und Anforderungen: `[[OFFEN]]`
   - Abgrenzung (gehört dazu / nicht Bestandteil): `[[OFFEN]]`
   - Schnittstellen personell, technisch, organisatorisch: `[[OFFEN]]`
4. Projektziel:
   - Gegenstand in zwei Sätzen: `[[OFFEN]]`
   - Quantitative Ziele (Ausgangswert zu Zielwert): `[[OFFEN]]`
   - Alternativen und Vergleichskriterien: `[[OFFEN]]`
   - Wirtschaftlichkeit ankündigen (Kosten, laufende Kosten, Amortisation): `[[OFFEN]]`
   - Sicherheit und Datenschutz: `[[OFFEN]]`
   - Testdokumentation und Admin-/Kundendokumentation ankündigen (Katalog P-H, im Raster zusammen 16 von 60 Punkten)
5. Zeitplan (Summe einschließlich Puffer und Doku höchstens 40 h, eine eindeutige Gesamtsumme):

| Phase | Tätigkeiten | Stunden |
|---|---|---|
| Analyse | Ist-Aufnahme, Anforderungen | [[OFFEN]] |
| Konzept | Alternativen, Entscheidung, Wirtschaftlichkeit | [[OFFEN]] |
| Umsetzung | `[[OFFEN]]` | [[OFFEN]] |
| Test | Testfälle, Restore-Test, Protokoll | [[OFFEN]] |
| Übergabe | Einweisung, Administratordoku | [[OFFEN]] |
| Projektdokumentation | Textteil, Soll-Ist | [[OFFEN]] |
| Puffer | benannte Reserve | [[OFFEN]] |
| Summe | | [[OFFEN: höchstens 40]] |

6. Präsentationsmittel: `[[OFFEN]]`

Noch nicht möglich und deshalb offen: Summe nachrechnen, `scripts/check_antrag.py --strict` ausführen und die Katalogprüfung, denn es gibt noch keinen Antragstext. Das folgt nach Deinen Antworten. Den Antrag prüfe ich danach Feld für Feld gegen den Leipziger Katalog (`references/antragspruefung-leipzig.md`) und gebe den Bericht mit Vorab-Einschätzung, Stufentabelle und Rechenprüfung aus.

Wenn Du später Formulierungen willst, schreibe ich sie nur auf Basis Deiner Fakten, markiere offene Begründungen und stelle Kontrollfragen. Den Text überträgst Du selbst ins Portal; dort gilt die Feldliste.

KI-Einsatz (für Dein Protokoll, ohne Projektakte): 09.12.2026, Antragsmodus, Vorab-Einschätzung und Gerüst. Ob und wie das anzugeben ist, regelt die IHK zu Leipzig (KI an jeder Einsatzstelle ausweisen, §6, Stand März 2026); sag Bescheid, wenn ich eine Kennzeichnung vorbereiten soll.

Simulation zur Vorbereitung, keine Entscheidung der IHK.
