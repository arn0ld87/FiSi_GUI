Modus: `/fisi-ihk`, Zweig Antrag. Art B (IHK-Abschlussprojekt FISI), Profil FISI, IHK zu Leipzig (Verordnung 2020). Geprüft wurde `examples/beispiel-4-projektantrag-logging.md`. Die Datei kennzeichnet sich selbst als fiktives Lernbeispiel. Ich habe sie so geprüft, als läge sie als Antrag vor. Namen, Zahlen und Termine daraus gehören nicht in einen echten Antrag.

## 1. Vorab-Einschätzung

**Genehmigung wahrscheinlich.** Es liegt weder ein P-A- noch ein P-H-Befund vor. Es bleiben drei Empfehlungen (E) und ein paar offene Rückfragen.

*Simulation zur Vorbereitung. Das ist keine offizielle IHK-Bewertung und keine verlässliche Prognose. Exit 0 des Skripts heißt nicht „bestanden“.*

## 2. Befunde je Antragsfeld

Die Feldnummern sind aus der Prüfer-Checkliste und aus Beispielanträgen erschlossen (NV). Die Feldliste des Portals kenne ich nicht.

| Nr. | Feld | Befund | Stufe | Textbaustein-Vorschlag |
|---|---|---|---|---|
| 1 | Projektthema | Kein Befund. Der Titel nennt Ziel (zentrale Protokollierung mit Alarmierung), Umfeld (Kanzlei) und die Art des Projekts (extern, Kundenprojekt). Er passt zu Ziel und Zeitplan. | – | – |
| 2 | Durchführungszeitraum | Kein Befund. 01.10.–12.11.2027 sind 6 Wochen, bei 40 h rund 6,7 h pro Woche (eigene Rechnung). Das ist plausibel. Der Beginn liegt nach der Genehmigung. Das Ende liegt vor dem 15.11. (Termine laut Terminkette, `ihk-anforderungen.md` §3, V). Die maßgeblichen Termine stehen im Genehmigungsbescheid. | – | – |
| 3 | Ausgangssituation | Kein Befund. Alle Punkte der Prüfer-Checkliste sind abgedeckt. Das Umfeld und die künftigen Nutzer sind genannt (Administratoren, Kanzleileitung). Das Mengengerüst steht drin (6 Server, 24 Arbeitsplätze, 7 Störungsfälle pro Monat à ca. 50 min laut Ticketsystem). Es ist als extern/Kundenprojekt benannt. Die Abgrenzung hat eine Liste „nicht Bestandteil“. Die Schnittstellen sind personell, technisch und organisatorisch getrennt aufgeführt. | – | – |
| 4 | Projektziel | Kein Befund. Der Projektgegenstand lässt sich in zwei Sätzen sagen: ein zentraler Protokollserver, der die Ereignisse der 6 Systeme sammelt, durchsuchbar macht und bei definierten Ereignissen alarmiert, dazu Betriebs- und Kundendokumentation. Die Ziele sind messbar, mit Ausgangswert und Zielwert. Die Alternativbetrachtung (Graylog, Elastic Stack, Windows Event Forwarding, Entscheidung per Nutzwertanalyse) ist vorhanden. Es wird auch begründet, warum die manuelle Einzelauswertung nicht genügt. Die Wirtschaftlichkeit ist angekündigt und in der Projektbeschreibung genannt, nicht nur im Zeitplan. Sicherheit und Datenschutz sind angesprochen. Das deckt auch das Nachweisziel Schwachstellen/Schutzmaßnahmen ab (VO § 20 Abs. 2, V). | – | – |
| 5 | Projektphasen mit Zeitplanung | Kein Befund. Die Gesamtsumme von 40 h liegt im Rahmen. Die Phasen folgen einer logischen Reihenfolge: Analyse, Konzept mit Variantenvergleich und Entscheidung, Detailplanung, Umsetzung, Test, Übergabe, Dokumentation. Der Puffer steht als eigene Position (2 h) innerhalb der 40 h. Test, Übergabe, Kunden-/Administratordokumentation und Projektdokumentation sind im Zeitplan sichtbar. | – | – |
| 6 | Anlagen (vermutlich, NV) | Kein Katalogbefund. Es gibt eine Empfehlung, siehe E-1. | E | kein Baustein |
| 7 | Präsentationsmittel | Kein Befund. Angegeben sind Laptop, Beamer/Monitor der Prüfung und PDF. Die Demo kommt als vorab aufgezeichnetes Video, ohne Internet. Smartphone, Tablet und WLAN sind nicht beantragt (P-H-Punkte sind damit vermieden). Den Laptop selbst mitzubringen, entspricht L-149 (V). | – | – |
| – | Rechtschreibung und Grammatik | Beim Lesen ist nichts aufgefallen. Es gab keine maschinelle Rechtschreibprüfung. Das Skript meldet nur doppelte Wörter, und die gab es nicht. Vor Einreichung bitte gegenlesen lassen. | – (P-H-Punkt, kein Befund) | – |

**Empfehlungen (E, ohne Textbaustein, in eigenen Worten):**

- **E-1 Anlagen und Dokumentationsteile trennen (Feld 6).** Der Antrag führt Kunden- und Administratordokumentation unter „Anlagen“. In der späteren Abgabe verlangt L-149 beide als eigenen Teil mit eigener Seitenzählung ab 1, nicht nur als Anlage (V). Die Anlagen sind auf höchstens 20 Seiten begrenzt (V). Es wäre sauberer zu schreiben, dass diese beiden Dokumente als eigene Teile der Abgabe entstehen. Die übrigen Anlagen (Testprotokoll, Netzplan, Nutzwertanalyse/Kostenrechnung, Abnahmeprotokoll) bleiben Anlagen. Das ist eine Empfehlung für den Wortlaut und kein Ablehnungsgrund im Antrag.
- **E-2 Phase „Übergabe“ mit 3 h knapp.** Darin stecken Einweisung, Kunden- und Administratordokumentation und das Abnahmeprotokoll. Der Zeitplan weist die Dokumentation sichtbar aus, deshalb ist es kein Katalogbefund. Es wäre aber glaubwürdiger, wenn der Puffer von 2 h ausdrücklich auch dafür vorgesehen oder der Anteil der Dokumentationsarbeit in der Übergabe genannt würde. Ein Erfahrungswert, keine IHK-Vorgabe.
- **E-3 Zweifelswörter in der Beschreibung.** Beispiele sind „ggf. Handout“ in Feld 7 und „Windows Event Forwarding bzw. Agent“ in der Schnittstellenliste. Das Handout lässt sich fest zusagen oder streichen. Bei der Anbindung kann stehen „Verfahren wird im Konzept entschieden“. Das ist kein Katalogbefund, nur eine Glättung.

## 3. Rechenprüfung

`python3 scripts/check_antrag.py examples/beispiel-4-projektantrag-logging.md`, Exit-Code 0:

- Gesamtaufwand 40 h, Rahmen 40 h (FISI, Verordnung § 20, inklusive Dokumentation), keine Befunde.
- Handrechnung: 5 + 7 + 3 + 11 + 5 + 3 + 4 + 2 = 40. Die Phasensummen stimmen mit der Gesamtzeile überein. Der Puffer von 2 h liegt innerhalb des Rahmens, nicht obendrauf.
- Die Tätigkeiten haben keine Einzelstunden, nur Phasensummen. Eine Prüfung der Teilaufgabensummen entfällt deshalb.
- Die Datei ist Markdown, daher gibt es keine Konvertierungswarnung (Tabellen und Layout können bei DOCX/PDF verloren gehen).
- Exit 0 heißt: keine Rechen- oder Rahmenbefunde. Das ist kein Urteil über die Genehmigung.

## 4. Konkrete Überarbeitung

Es gibt keinen P-A-Befund, deshalb ist keine Pflichtüberarbeitung nötig. Wenn Sie die Empfehlungen umsetzen wollen:

- E-1: „Die Kunden- und die Administratordokumentation entstehen als eigene Teile der Abgabe; als Anlagen sind vorgesehen: [[OFFEN: endgültige Anlagenliste nach Abstimmung]].“
- E-2: [[OFFEN: Stundenanteil der Dokumentationsarbeit innerhalb der Übergabe-Phase]]
- E-3: [[OFFEN: Handout ja oder nein]]; [[OFFEN: Anbindungsverfahren, im Konzept zu entscheiden oder schon festgelegt]]

## 5. Checkliste „Projektantrag“

Die Zeilen sind der Reihe nach in `references/checklisten.md` durchgegangen.

| Prüfpunkt | Ergebnis |
|---|---|
| [V] Mindestinhalt VO § 20 (Ausgangssituation, Projektziel, Zeitplanung) | ja |
| [V/NV] Alle Portalfelder ausgefüllt | nicht prüfbar (Feldliste NV). Alle sieben erschlossenen Felder sind gefüllt, keines leer. |
| [P-H] Titel passt zum Ziel | ja |
| [P-H] Zeitraum passt zum Stundenumfang | ja. Urlaub und Termine des Kunden kann ich nicht beurteilen, siehe Offene Punkte. |
| [P-A] Projektgegenstand verständlich | ja |
| [V] Reales Projekt, keine Anlerntätigkeit | ja nach Antragstext (Konzeption, Variantenvergleich, Einführung). Ob das Projekt real stattfindet, kann nur der Prüfling bestätigen. |
| [P-H] Ist-Zustand konkret mit Mengengerüst; künftige Nutzer genannt | ja |
| [P-H/P-A] Abgrenzung, Schnittstelle bei Teilprojekten | ja (kein Teilprojekt) |
| [P-H] Projektschnittstellen betrachtet | ja |
| [P-H] Intern/extern benannt | ja (extern, Kundenprojekt) |
| [E] Ziel messbar | ja |
| [P-H] Alternativbetrachtung | ja |
| [V] Zeitplanung mit Phasen und Stunden, höchstens 40 h | ja (40 h) |
| [P-H] Summen korrekt, eine Gesamtsumme, Puffer im Rahmen | ja |
| [P-A] Phasengliederung nachvollziehbar | ja |
| [P-H] Testdokumentation und Admin-/Benutzerdokumentation angekündigt und im Zeitplan | ja |
| [E] Planung, Test, Übergabe, Doku angemessen im Zeitplan | überwiegend ja, siehe E-2 |
| [E] Eigenleistung abgegrenzt | ja |
| [P-H] Wirtschaftliche Betrachtung angekündigt und in der Beschreibung genannt | ja |
| [V] Präsentationsmittel angegeben; [P-H] kein Smartphone/Tablet/Internet | ja |
| [P-H] Rechtschreibung und Grammatik | nicht maschinell prüfbar; beim Lesen kein Befund |
| [E] Keine Zweifelssätze/„ODER“-Varianten | teilweise (E-3), keine Mehrfachsumme |
| [E] FISI-Bezug klar | ja |
| [E] Keine vertraulichen Daten | ja (Kunde anonymisiert, keine Zugangsdaten oder IP-Adressen) |

Die typischen Schwächen aus `dokumentarten.md` B.2 (Erfahrungswerte, keine IHK-Vorgabe) treffen hier nicht zu: Es ist keine reine Installation, die Lösung steht nicht schon im Titel fest, der Ist-Zustand ist konkret, das Ziel ist messbar, Planung, Test und Doku sind nicht minimal, und die Summe stimmt.

## 6. Offene Punkte

1. **Neuere Unterlagen?** Gibt es einen Genehmigungsbescheid, ein aktuelles Merkblatt oder Hinweise der IHK zu diesem Antrag? Die gehen dieser Prüfung vor (Genehmigungsbescheid > aktuelles Merkblatt > Referenzdatei).
2. **Portal-Feldliste.** Bitte die Pflichtfelder des Online-Formulars (Azubi-Infocenter) hierher kopieren. Dann lässt sich die erschlossene Feldreihenfolge gegenprüfen. Bis dahin ist sie NV.
3. **Termine.** Die Terminkette (Winterprüfung: Durchführung 01.10.–15.11.) stammt aus der Referenz, nicht aus einer Unterlage für 2027. Maßgeblich ist der Bescheid.
4. **Zeitraum gegen Betriebsalltag.** Passen Urlaub, Termine des Kunden und das „Wartungsfenster am Wochenende“ (Umsetzung und Anbindung der Systeme) zu 01.10.–12.11.? Das kann nur der Prüfling beurteilen.
5. **Eigene Daten.** Ist es ein echter Antrag? Dann gelten die Zahlen und Namen des Beispiels nicht. Alle Angaben (Ticketzahlen, Mengengerüst, Verrechnungssatz) müssen aus dem eigenen Betrieb stammen und belegbar sein.
6. **Projektakte.** Im Arbeitsverzeichnis gibt es keine `projektakte.md`. Soll ich eine anlegen und die hier festgehaltenen Fakten (alle ANGABE, keiner BELEGT) und offenen Punkte eintragen?

**Nächster sinnvoller Schritt:** Punkte 1 und 2 klären, dann E-1 bis E-3 in den Antragstext einarbeiten. Danach den Antrag gegenlesen lassen.

*Simulation zur Vorbereitung, keine Entscheidung der IHK. Exit 0 eines Skripts ist kein „bestanden“.*
