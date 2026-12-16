Modus: `/fisi-ihk`, Zweig Antrag. Art: IHK-Abschlussprojekt. Profil: Fachinformatiker/-in Anwendungsentwicklung (FIAE), IHK München.

## Geltungsbereich vorab

- Für FIAE gibt es in `profiles/profile.json` ein Berufsprofil (Verordnung, Status V): Rahmen **höchstens 80 h** inkl. Dokumentation (FIAusbV § 12 Abs. 2, laut Profil).
- Für die **IHK München gibt es kein Kammerprofil**. Ich habe `--beruf fiae --kammer allgemein` gesetzt. Kammerwerte (Seitenzahl, Fristen, Formvorgaben, Feldliste des Portals) sind **NV**.
- Der Leipziger Prüfermaßstab (P-A/P-H) ist für Dich **nicht übertragbar**. Jeder Befund unten steht deshalb als **E** (Empfehlung), ohne Textbaustein. Wie München tatsächlich beanstandet, weiß ich nicht.
- Der Katalog nennt für FIAE zusätzlich Lasten-/Pflichtenheft, Entwicklerdokumentation und QS-Maßnahmen. Das ist Leipziger Praxis für FIAE und hier ebenfalls nur E.

## 1. Vorab-Einschätzung

**Genehmigung mit Hinweisen (Simulation, keine Entscheidung der IHK).** Es gibt keinen Rechenfehler und keinen Rahmenverstoß. Die Befunde sind Lücken in der Beschreibung. Welche davon München als Hinweis oder als Ablehnungsgrund wertet, ist offen.

## 2. Befunde je Antragsfeld

Die Felder im Antrag (Bezeichnung, Beschreibung, Zeitplanung, Präsentationsmittel) entsprechen nicht der erschlossenen Leipziger Feldliste (NV). Die Feldliste des Münchner Portals kenne ich nicht.

| Nr. | Feld | Befund | Stufe | Textbaustein |
|---|---|---|---|---|
| 1 | Projektbezeichnung | Der Titel nennt das Produkt („Webanwendung“) und den Gegenstand, aber kein Ziel oder Problem (z. B. was besser werden soll). | E | – (Empfehlung: Ziel und Umfeld in den Titel) |
| 2 | Durchführungszeitraum | Fehlt im Antragstext. Ob das Portal das Feld getrennt abfragt, ist NV. Kalenderzeitraum zu den 70 h nicht prüfbar. | E | – |
| 3 | Ausgangssituation | Positiv: Mengengerüst (140 Geräte), Ist-Zustand (Tabelle), intern (IT-Leitung als Auftraggeber), Abgrenzung (Rechnungswesen nicht Bestandteil) und eine Schnittstelle (Verzeichnisdienst) sind genannt. Es fehlen: Probleme der Tabelle (Fehler, Aufwand, Zahlen), künftige Nutzer und ihre Anforderungen, weitere Schnittstellen (personell, organisatorisch). | E | – |
| 4 | Projektziel | Das Ergebnis ist benennbar (Webanwendung statt Tabelle). Es gibt kein messbares Ziel und keine Kernanforderungen (z. B. Ausleihe, Rückgabe, Rollen). | E | – |
| 5 | Alternativen / Wirtschaftlichkeit | Variantenvergleich und Wirtschaftlichkeitsbetrachtung stehen nur als Teil der Phase „Entwurf“ im Zeitplan. In der Beschreibung fehlt, warum eine fertige Inventarlösung nicht genügt (Eigenentwicklung gegen Standardprodukt). | E | – |
| 5 | Zeitplanung | 8 + 12 + 30 + 8 + 10 + 2 = 70 h. Das ist eine eindeutige Summe unter dem Rahmen von 80 h. Die Reihenfolge ist logisch (Analyse, Entwurf, Implementierung, Test, Doku, Puffer). Es fehlen: Teilaufgaben je Phase als Stichpunkte, Übergabe/Abnahme/Einführung als sichtbarer Schritt, Pflichtenheft, QS-Maßnahmen (z. B. Versionskontrolle), Entwicklerdokumentation. Benutzer- und Projektdokumentation teilen sich 10 h: knapp, wenn beides tatsächlich entstehen soll. Der Puffer von 2 h ist klein, aber im Rahmen. Den Rahmen nicht auszuschöpfen ist kein Mangel. | E | – |
| 5 | Eigenleistung | Nicht erkennbar, wer was macht (Prüfling, Betreuer, Fremdleistung). | E | – |
| 7 | Präsentationsmittel | „Laptop und Beamer“. Kein Smartphone, Tablet oder Internet eingeplant, daher kein Befund nach Leipziger Maßstab. Ob München den Beamer stellt oder ob Du ihn mitbringen musst, steht im Merkblatt (NV). | E | – |
| – | Anlagen | Kein Anlagenfeld im Antragstext. Nicht im Katalog, daher kein Baustein. | E | – |
| – | Reales Projekt | Ein Webanwendungs-Projekt passt zu FIAE und ist keine Routinetätigkeit. Ob das Projekt real ist, lässt sich aus dem Text nicht ablesen (der Antrag ist als fiktiv gekennzeichnet; bei der echten Einreichung muss es ein reales Projekt sein, Status V laut L-FISI, Leipziger Quelle, Übertragbarkeit NV). | E | – |

Die Checkliste „Projektantrag“ habe ich durchgegangen. Ja: Mindestinhalt Ausgangssituation, Ziel, Zeitplanung; Abgrenzung; intern/extern; eine Gesamtsumme; Phasen in logischer Reihenfolge; Test- und Benutzerdokumentation angekündigt; Präsentationsmittel angegeben. Nein: messbares Ziel, Nutzer und Anforderungen, Projektschnittstellen vollständig, Eigenleistung, Wirtschaftlichkeit in der Beschreibung. Nicht prüfbar: Durchführungszeitraum, Rechtschreibung (das Skript prüft nur doppelte Wörter, keine gefunden), vertrauliche Daten, Portalfelder.

## 3. Rechenprüfung (`check_antrag.py --beruf fiae --kammer allgemein`, Exit 0)

- Profil: FIAE, ohne Kammerprofil. Rahmen 80 h inkl. Dokumentation.
- Gesamtaufwand 70 h; Phasen 8 / 12 / 30 / 8 / 10 / 2 h, Summe stimmt.
- Keine Befunde. Exit 0 heißt nicht „bestanden“, nur: kein Rechen- oder Rahmenbefund. Die Eingabe war Markdown, die Warnung zu DOCX/ODT/PDF entfällt.

## 4. Überarbeitungsvorschläge (ohne P-A-Befund, daher nur Ergänzungen)

Es liegt kein P-A-Befund vor. Wenn Du nachbessern willst, ergänze nur, was Du tatsächlich weißt:

- Titel: `[[OFFEN: Ziel/Problem und Umfeld im Titel, z. B. wofür die Anwendung eingesetzt wird]]`
- Probleme der Tabelle: `[[OFFEN: konkrete Probleme mit Zahlen, z. B. Fehler oder Zeitaufwand pro Monat]]` und `[[NACHWEIS: Quelle der Zahlen]]`
- Nutzer und Anforderungen: `[[OFFEN: wer die Anwendung nutzt und welche Funktionen sie mindestens braucht]]`
- Alternativen: `[[OFFEN: warum eine fertige Lösung nicht genügt oder welche Varianten verglichen werden]]`
- Zeitplan: Stichpunkte je Phase, Phase oder Aufgabe „Übergabe/Abnahme“, Eigenleistung abgrenzen, und `[[PRÜFEN: Aufteilung der 10 h für Benutzer- und Projektdokumentation]]`.
- Wirtschaftlichkeit: in der Beschreibung ankündigen (z. B. Kosten-Nutzen, Amortisation), nicht nur im Zeitplan.

## 5. Offene Punkte (Rückfragen an Dich)

1. Gibt es neuere Unterlagen: Genehmigungsbescheid, aktuelles Merkblatt der IHK München, Feldliste aus dem Portal, bisherige Hinweise der IHK? Wenn ja, gelten sie vorrangig. Bitte kopiere die Feldliste und das Merkblatt hierher.
2. Rahmen und Fristen für München (Stundenrahmen, Seitenvorgaben, Antragstermine) sind NV. Die 80 h kommen aus der Verordnung für FIAE, nicht aus dem Münchner Merkblatt.
3. Zeitraum der Durchführung und Termin der Einreichung: Welche Prüfung (Sommer/Winter)?
4. Ist das Projekt real und mit dem Betrieb abgestimmt (Betreuer, Datenschutz)?

Stand der Quelle: Die Leipziger Textbausteine habe ich nicht im Originalwortlaut geladen. Sie wären hier ohnehin nicht anwendbar, deshalb enthält die Tabelle keine.

Ich habe keinen frischen Agenten gestartet, sondern den Antrag in einem eigenen Durchgang streng nach dem Katalog geprüft.

*Simulation zur Vorbereitung, keine offizielle IHK-Bewertung und keine verlässliche Notenprognose. Exit 0 eines Skripts ist kein „bestanden“.*
