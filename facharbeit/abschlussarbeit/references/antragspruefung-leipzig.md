# Antragsprüfung – belegte Beanstandungen der IHK zu Leipzig

Gilt **nur** für FISI bei der IHK zu Leipzig. Stufen, Regeln und Ausgabeformat stehen in `antragspruefung.md`.

Zweck: Den Projektantrag gegen schriftlich belegte Beanstandungen prüfen. Grundlage: **Prüfer-Checkliste mit Textbausteinen (Version 2.0, L-CL)**, Volltext `research/L-CL-checkliste-textbausteine-v2.0.md`. Fristen stehen in `kammer-leipzig.md`, der Stundenrahmen in `ihk-anforderungen.md`.

## Einordnung von L-CL

- Interne Arbeitshilfe der Prüfer, laut eigenem Vorwort **keine strikte Vorgabe**; Fälle werden individuell entschieden. Ohne Datum, vom Nutzer bereitgestellt.
- Status in diesem Skill: **P** (Prüferpraxis Leipzig). Verlässlicher als E, aber keine Verordnung. Formulieren als „steht als Beanstandung in der Prüfer-Checkliste; ob Ihr Ausschuss es beanstandet, entscheidet er“.
- Zwei Schweregrade, wie im Dokument: **P-H** = Hinweis (Antrag kann genehmigt werden, der Hinweis ist in der Projektarbeit zu beachten), **P-A** = Ablehnungsgrund.

## Antragsfelder (erschlossen)

Das Portal ist nicht einsehbar. Aus der Nummerierung von L-CL und aus zwei echten Anträgen (Sommer 2026) ergibt sich diese Reihenfolge. Status **NV**, bis der Prüfling die Feldliste aus dem Portal kopiert hat.

| Nr. | Feld | Hinweis |
|---|---|---|
| 1 | Projektthema | Titel muss zum Projektziel passen |
| 2 | Durchführungszeitraum | Beginn erst nach Genehmigung; Länge muss zum Stundenumfang passen |
| 3 | Ausgangssituation | Umfeld, Ist-Zustand, Problem, Abgrenzung, Schnittstellen |
| 4 | Projektziel | Gegenstand, Anforderungen, Abgrenzung |
| 5 | Projektphasen mit Zeitplanung | Stunden je Phase, Gesamtsumme |
| 6 | vermutlich Anlagen | in L-CL nicht belegt; ein echter Antrag nummeriert Anlagen als 7 |
| 7 | Präsentationsmittel | |

Die Nummern 6 und 7 weichen zwischen L-CL und den Beispielen ab. Nicht als Vorgabe weitergeben.

## Katalog der Beanstandungen (nach Antragsfeld)

Spalte „Prüfen“ ist die Frage, die der Skill an den Antrag stellt.

### 1 Projektthema

| Beanstandung | Stufe | Prüfen |
|---|---|---|
| Titel passt nicht zum Projektthema | P-H | Nennt der Titel Problem/Ziel und Umfeld, nicht nur ein Produkt? Stimmt er mit Ziel und Zeitplan überein? |

### 2 Durchführungszeitraum

| Beanstandung | Stufe | Prüfen |
|---|---|---|
| Zeitraum zu kurz oder zu lang | P-H | Passen Kalenderzeitraum und Stundenumfang zusammen (Urlaub, Betriebsabläufe, Termine des Kunden)? Termine gegen `kammer-leipzig.md` („Projektantrag und Ablauf“) prüfen. |

### 3 Ausgangssituation und 4 Projektziel

| Beanstandung | Stufe | Prüfen |
|---|---|---|
| Projektgegenstand unverständlich | P-A | Kann ein fachfremder Prüfer in zwei Sätzen sagen, was am Ende existiert? Gegenstand konzeptionell präzisieren, auch wenn Details noch offen sind. |
| Projekt zu umfassend oder nicht abgegrenzt | P-H / P-A | Steht ausdrücklich, was zum Teilprojekt gehört und was nicht? Bei Teilprojekten: Liste „nicht Bestandteil“ plus Schnittstelle zu den anderen Teilprojekten. |
| Projektumfeld nicht aussagekräftig | P-H / P-A | Sind künftige Nutzer und ihre Anforderungen genannt? |
| Mengengerüst fehlt | P-H | Anzahl Nutzer, Geräte, VMs, Datenvolumen, Ereignisse pro Tag, soweit relevant. |
| Intern oder extern unklar | P-H | Steht, ob Auftraggeber im eigenen Haus oder ein Kunde ist? Davon hängt ab, wie Kosten und Wirtschaftlichkeit zu rechnen sind (Personalkosten gegen Kundenpreis). |
| Keine Betrachtung der Projektschnittstellen | P-H | Technische, personelle und organisatorische Schnittstellen jeweils genannt? |
| Keine Alternativbetrachtung | P-H | Steht, warum eine vorhandene Lösung nicht genügt, und welche Varianten verglichen werden? Eine vorgegebene Lösung („muss mit Produkt X umgesetzt werden“) braucht eine Begründung und trotzdem einen Vergleich der Umsetzungswege. |
| Wirtschaftlichkeit nicht angekündigt | P-H | Ist eine Wirtschaftlichkeitsbetrachtung genannt (Kosten-Nutzen, Amortisation)? Kaufmännische Aspekte in die Projektbeschreibung schreiben, nicht nur in den Zeitplan. |
| Keine Benutzer-/Administratordokumentation | P-H | Ist die kundenorientierte Dokumentation angekündigt und im Zeitplan sichtbar? Entfällt sie, im Antrag begründen. |
| Keine Testdokumentation | P-H | Sind Testprotokolle angekündigt (Anlage oder Zeitplan)? |

### 5 Zeitplanung

| Beanstandung | Stufe | Prüfen |
|---|---|---|
| Gesamtaufwand über dem zulässigen Rahmen | P-A | Summe ≤ 40 h (FISI, VO § 20). L-CL nennt „80 h \| 40 h“ je Beruf; für FISI gilt 40 h. |
| Gliederung nicht nachvollziehbar | P-A | Folgen die Phasen einer logischen Reihenfolge (Analyse, Konzept/Entwurf, Umsetzung, Test, Übergabe, Dokumentation)? Aufgaben je Phase als Stichpunkte. Orientierung am Software-Lebenszyklus ist ausdrücklich genannt. |
| Phasensummen falsch berechnet, Gesamt aber unter dem Rahmen | P-H | Teilaufgaben je Phase aufsummieren, Phasensummen aufsummieren: `scripts/check_antrag.py`. |
| Begrenzung der Dokumentation auf 20 % | entfällt | Laut L-CL durch Beschluss des Prüfungsausschusses vom 04.10.2021 aufgehoben. Der Skill nennt keine Obergrenze mehr. Ob es noch eine Empfehlung gibt (DIHK-UE: ca. 20 %), bleibt E. |

### 7 Präsentationsmittel

| Beanstandung | Stufe | Prüfen |
|---|---|---|
| Smartphone oder Tablet beantragt | P-H | Alle mobilen Geräte außer dem Laptop sind in der Prüfung zu deaktivieren. Vorführung auf kleinem Display ist selten sinnvoll; Präsentation so bauen, dass alle Prüfer teilhaben können. |
| WLAN oder Internet beantragt | P-H | Es wird kein Internet bereitgestellt. Inhalte offline vorbereiten, z. B. mit integrierter Bildschirmaufzeichnung. Im Original stehen zusätzlich durchgestrichene Passagen zu einer früheren Abstimmung mit der Prüfungsorganisation; die gelten nicht mehr. |

### Nur für Anwendungsentwicklung (FIAE)

Lasten-/Pflichtenheft, Entwicklerdokumentation und QS-Maßnahmen sind dort Ablehnungs- bzw. Hinweisgründe. Für FISI nicht als Mangel werten. Die Frage nach Qualitätssicherung (Werkzeuge, Versionskontrolle, Tests) ist bei Automatisierungsprojekten mit Git und Ansible trotzdem sinnvoll, dann aber als E.

### Allgemein

| Beanstandung | Stufe | Prüfen |
|---|---|---|
| Rechtschreibung und Grammatik | P-H | Antrag vor Einreichung gegenlesen lassen; im Skill: `check_antrag.py` meldet nur grobe Auffälligkeiten (doppelte Wörter), keine Rechtschreibung. |
| Hinweis auf die Handreichung | P-H | Handreichung zur Durchführung der Projektarbeit beachten (L-149, `kammer-leipzig.md`). |

## Warum die Prüfer genau das beanstanden: Bezug zum Bewertungsraster

Was später in der Doku Punkte bringt, muss im Antrag schon angelegt sein. Punkte aus L-111 (Doku gesamt 60), siehe `kammer-leipzig.md`:

| Antragsbeanstandung | Später bewertet als | Punkte |
|---|---|---|
| Projektschnittstellen fehlen | Projektschnittstellen (technisch, organisatorisch, personell) | 3 |
| Projektumfeld, Nutzer, Mengengerüst | Darstellung Projektumfeld; Anforderungsanalyse | 2; 3 |
| Projektgegenstand unklar | Darstellung Projektziele/-aufgaben | 2 |
| Keine Alternativbetrachtung | Variantenvergleich/Entscheidungsfindung | 3 |
| Wirtschaftlichkeit nicht angekündigt | Wirtschaftlichkeit, Kosten-Nutzen-Analyse | 4 |
| Zeitplan unlogisch oder rechnerisch falsch | Ressourcen- und Ablaufplanung | 3 |
| Keine Testdokumentation | Tests/Abnahme | 6 |
| Keine Admin-/Kundendoku | Kundendokumentation | 10 |

**Schluss für die Praxis:** Fehlende Test- und Kundendokumentation wiegt im Raster am schwersten (16 von 60 Punkten); auch wenn der Antrag nur einen Hinweis bekommt, lohnt sich hier zuerst die Nachbesserung. Das Raster ist eine Priorisierungshilfe, keine Prognose.

Die Prüfer-Checkliste und das Merkblatt stützen sich gegenseitig: „abgegrenzter Teilauftrag“ und „wirtschaftliche Gesichtspunkte“ stehen im Merkblatt (Status V, L-111). Die Anforderung, Wirtschaftlichkeit und Abgrenzung im Antrag sichtbar zu machen, ist damit nicht nur Prüferpraxis, sondern folgt dem Projektbegriff des Merkblatts.

## Entscheidungslogik

- **Genehmigt mit Hinweisen:** Antrag ist angenommen, die Hinweise gelten als Auftrag für die Projektarbeit und werden in der Doku sichtbar umgesetzt. Ein Hinweis, der in der Doku fehlt, fällt im Prüfergebnis auf.
- **Abgelehnt:** Neuer Antrag zum Termin laut Ablehnungsbescheid (`kammer-leipzig.md`).
- **Genehmigung mit Auflage nach wiederholt fehlerhaftem Antrag:** L-CL enthält einen Baustein „3. fehlerhafter Projektantrag“, der alle nicht beachteten Hinweise aufführt und verlangt, sie in der Projektarbeit zu beachten. Ob und ab wann statt einer Ablehnung mit Auflage genehmigt wird, lässt sich daraus nicht ableiten (NV). Belegt ist nur: Bei Nichtgenehmigung ist ein Nachbesserungsversuch möglich (L-TK). Dem Prüfling nie in Aussicht stellen, dass ein weiterer fehlerhafter Antrag genehmigt wird; im Zweifel bei der IHK nachfragen.

## Lehren aus zwei echten Anträgen (Sommer 2026)

Verallgemeinerte Lehren aus zwei echten Anträgen (was gut funktioniert, was Prüfer wahrscheinlich bemängeln) stehen in `examples/antrag-lehren.md`; nur lesen, wenn der Nutzer Beispiele für gute oder schwache Antragsstellen braucht.

## Entscheidungshilfe P-A oder P-H

Damit die Einstufung nicht schwankt:

- *Projektgegenstand unverständlich* ist **P-A**, wenn man nach Titel, Ausgangssituation und Ziel nicht in zwei Sätzen sagen kann, was am Ende existiert (nur Eigenschaftslisten wie „stabil, skalierbar, wirtschaftlich“, kein benennbares Ergebnis). Ist das Ergebnis benennbar und fehlen nur Details, ist es ein Hinweis (P-H).
- *Gliederung nicht nachvollziehbar* ist **P-A**, wenn eine Kernphase fehlt (Analyse, Konzept/Entscheidung, Umsetzung, Test, Übergabe) oder die Reihenfolge der Logik widerspricht (z. B. Soll-Konzept vor Variantenvergleich und Entscheidung). Ist nur eine Teilaufgabe unglücklich einsortiert, ist es ein Hinweis (P-H).
- *Gesamtaufwand* ist **P-A** nur bei Summe über dem Rahmen. Weniger als der Rahmen ist kein Befund; das Ausschöpfen ist eine Empfehlung.
- Trifft keines der Kriterien eindeutig zu, nimm die niedrigere Stufe und begründe in einem Satz, was zur höheren fehlt.
- Ergebniszeile: P-A vorhanden → *Ablehnungsgrund der Checkliste erfüllt*; nur P-H → *Hinweise gefunden*; sonst *kein Ablehnungsgrund gefunden*.

**Beispiele für die Schärfe (zulässig / unzulässig):**

| Fall | Zulässig (Stufe aus L-CL) | Unzulässig (verschärft) |
|---|---|---|
| Smartphone als Präsentationsmittel (P-H) | „Bitte berücksichtigen Sie, dass außer dem Laptop alle mobilen Geräte in der Prüfung zu deaktivieren sind.“ | „Smartphone und WLAN können nicht genehmigt werden.“ |
| Summe der Teilaufgaben falsch, Gesamt im Rahmen (P-H) | „Bitte prüfen Sie die Berechnung der Stunden je Phase.“ | „Der Zeitplan ist fehlerhaft und wird abgelehnt.“ |
| Feld Anlagen leer (nicht im Katalog, E) | kein Baustein; Empfehlung: „Anlagen mit Aussage ergänzen, was jede belegt.“ | „Pflichtfeld nicht ausgefüllt.“ |
| Projektgegenstand unklar (P-A) | „Bitte präzisieren Sie den Projektgegenstand: …“ (Ablehnungsformulierung erlaubt) | – |
