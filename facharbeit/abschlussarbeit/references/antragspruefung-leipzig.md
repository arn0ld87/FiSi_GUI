# Antragsprüfung – Maßstab der IHK zu Leipzig

Zweck: Den Projektantrag so prüfen, wie ihn die Prüfer in Leipzig beurteilen. Grundlage ist die **Prüfer-Checkliste mit Textbausteinen (Version 2.0, L-CL)**. Volltext: `research/L-CL-checkliste-textbausteine-v2.0.md`. Formale Zahlen (Stunden, Fristen) stehen weiter nur in `ihk-anforderungen.md`.

## Einordnung von L-CL

- Interne Arbeitshilfe der Prüfer für wiederkehrende Beanstandungen. Das Dokument sagt selbst, dass es **keine strikte Vorgabe** ist und Fälle individuell entschieden werden. Es trägt kein Datum; der Nutzer hat es als Datei bereitgestellt.
- Status in diesem Skill: **P** (Prüferpraxis Leipzig). P ist verlässlicher als E (reine Empfehlung), aber keine Verordnung. Nie als „die IHK verlangt per Verordnung“ darstellen, sondern als „die Prüfer beanstanden das erfahrungsgemäß“.
- Zwei Schweregrade, wie im Dokument: **P-H** = Hinweis (Antrag kann genehmigt werden, der Hinweis ist in der Projektarbeit zu beachten), **P-A** = Ablehnungsgrund.
- Wo eine Zeile zwischen Hinweis und Ablehnung steht („Hinweis / Ablehnung“), entscheidet die Schwere im Einzelfall. Im Bericht als „Hinweis, bei deutlichem Mangel Ablehnung“ ausweisen.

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
| Zeitraum zu kurz oder zu lang | P-H | Passen Kalenderzeitraum und Stundenumfang zusammen (Urlaub, Betriebsabläufe, Termine des Kunden)? Termine gegen `ihk-anforderungen.md` §3 prüfen. |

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
| Hinweis auf die Handreichung | P-H | Handreichung zur Durchführung der Projektarbeit beachten (L-149, `ihk-anforderungen.md` §4). |

## Warum die Prüfer genau das beanstanden: Bezug zum Bewertungsraster

Was später in der Doku Punkte bringt, muss im Antrag schon angelegt sein. Punkte aus L-111 (Doku gesamt 60), siehe `ihk-anforderungen.md` §7:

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
- **Abgelehnt:** Neuer Antrag zum Termin laut Ablehnungsbescheid (`ihk-anforderungen.md` §3).
- **Genehmigung mit Auflage nach wiederholt fehlerhaftem Antrag:** L-CL enthält einen Baustein „3. fehlerhafter Projektantrag“, der alle nicht beachteten Hinweise aufführt und verlangt, sie in der Projektarbeit zu beachten. Ob und ab wann statt einer Ablehnung mit Auflage genehmigt wird, lässt sich daraus nicht ableiten (NV). Belegt ist nur: Bei Nichtgenehmigung ist ein Nachbesserungsversuch möglich (L-TK). Dem Prüfling nie in Aussicht stellen, dass ein weiterer fehlerhafter Antrag genehmigt wird; im Zweifel bei der IHK nachfragen.

## Zeitplan und Puffer

Häufige Frage: „35 Stunden ausweisen und der Puffer ist dann ‚frei‘, oder 40 mit Puffer?“

- Der Antrag braucht **eine** eindeutige Gesamtsumme. Eine Darstellung „35 Stunden ODER 40 Stunden“ ist keine Planung.
- Der Rahmen von 40 h gilt für Projektarbeit **und** Dokumentation (VO § 20). Also muss die Summe einschließlich Puffer ≤ 40 sein.
- Empfehlung (E): Puffer als eigene benannte Position in den Rahmen aufnehmen (z. B. 36 h Phasen + 4 h Puffer = 40 h) oder bewusst unter 40 h bleiben und im Antrag schreiben, dass der Rest als Reserve gilt. Der Puffer ist keine Zusatzzeit über 40 h.
- Im Fazit der Doku Soll-Ist-Vergleich: Wurde der Puffer genutzt, wofür?
- Dokumentation, Tests und Übergabe sollen im Zeitplan sichtbar und nicht zu knapp sein. Als Erfahrungswert (E) wirken 2 h für die komplette Projektdokumentation bei einem 40-h-Projekt unglaubwürdig, wenn zugleich Testprotokolle, Runbook oder Kundendoku angekündigt sind.

## Lehren aus zwei echten Anträgen (Sommer 2026)

Verallgemeinerte Lehren aus zwei echten Anträgen (was gut funktioniert, was Prüfer wahrscheinlich bemängeln) stehen in `examples/antrag-lehren.md`; nur lesen, wenn der Nutzer Beispiele für gute oder schwache Antragsstellen braucht.

## Ausgabeformat im Modus `/fisi-ihk` (Antrag)

Beim Antrag gilt **nur** dieses Format. Nicht anwenden: die 12-Kriterien-Rubrik und ihre 0–3-Stufen, eine Gesamtorientierung in Prozent, die Schweregrade KRITISCH/HOCH/MITTEL/NIEDRIG und `qualitaetspruefung.md` insgesamt. Die Gewichtung läuft über die Stufe (P-A, P-H, E); Rasterpunkte aus L-111 dürfen in der Empfehlung stehen, ersetzen aber die Stufe nicht.

1. **Vorab-Einschätzung** in einer Zeile: *Genehmigung wahrscheinlich* / *mit Hinweisen* / *Ablehnungsrisiko*. Mit Hinweis: Simulation, keine Entscheidung der IHK.
2. **Tabelle** `Nr | Feld | Befund | Stufe (P-A / P-H / E) | Textbaustein-Vorschlag`. Der Textbaustein ist der Satz, den ein Prüfer sinngemäß schreiben würde, nicht eine Formulierung für den Antrag.
3. **Rechenprüfung** aus `check_antrag.py`.
4. **Konkrete Überarbeitung** je P-A-Befund: was im Antrag stehen müsste, ohne Fakten zu erfinden (Platzhalter `[[OFFEN: …]]`).
5. **Offene Punkte:** Portal-Feldliste, Genehmigungsbescheid, bisherige Hinweise der IHK.

**Entscheidungshilfe P-A oder P-H (damit die Einstufung nicht schwankt):**
- *Projektgegenstand unverständlich* ist **P-A**, wenn man nach Titel, Ausgangssituation und Ziel nicht in zwei Sätzen sagen kann, was am Ende existiert (nur Eigenschaftslisten wie „stabil, skalierbar, wirtschaftlich“, kein benennbares Ergebnis). Ist das Ergebnis benennbar und fehlen nur Details, ist es ein Hinweis (P-H).
- *Gliederung nicht nachvollziehbar* ist **P-A**, wenn eine Kernphase fehlt (Analyse, Konzept/Entscheidung, Umsetzung, Test, Übergabe) oder die Reihenfolge der Logik widerspricht (z. B. Soll-Konzept vor Variantenvergleich und Entscheidung). Ist nur eine Teilaufgabe unglücklich einsortiert, ist es ein Hinweis (P-H).
- *Gesamtaufwand* ist **P-A** nur bei Summe über dem Rahmen. Weniger als der Rahmen ist kein Befund; das Ausschöpfen ist eine Empfehlung.
- Trifft keines der Kriterien eindeutig zu, nimm die niedrigere Stufe und begründe in einem Satz, was zur höheren fehlt.
- Bei mehreren gleichzeitig vorliegenden P-A-Kriterien lautet die Vorab-Einschätzung *Ablehnungsrisiko*; bei keinem *Genehmigung mit Hinweisen* bzw. *wahrscheinlich*.

**Regeln für Stufe und Textbaustein (keine Verschärfung):**
- Die Stufe stammt aus dem Katalog oben. P-H bleibt P-H, auch wenn der Mangel groß wirkt. Steht im Katalog „Hinweis / Ablehnung“, schreibe „Hinweis, bei deutlichem Mangel Ablehnung“ und begründe, was den Einzelfall bestimmt.
- Der Baustein trägt die Schärfe der Stufe: bei P-H ein Hinweis („bitte berücksichtigen Sie …“), nur bei P-A eine Ablehnungsformulierung. Keine Wörter wie „nicht genehmigungsfähig“, „Pflichtfeld“ oder „können nicht genehmigt werden“ bei P-H.
- Was nicht im Katalog steht, bekommt Stufe **E** und **keinen** Baustein, sondern eine Empfehlung in eigenen Worten. Dazu gehören zum Beispiel: leeres Feld, mehrere Gesamtsummen oder „ODER“-Varianten, Zweifelssätze im Text, fehlende Eigenleistung, nicht messbare Ziele, fachliche Widersprüche, Bezug zur Terminlage.
- Textbausteine sind sinngemäß formuliert, solange der Originalwortlaut (`research/L-CL-checkliste-textbausteine-v2.0.md`) nicht geladen wurde; das im Bericht in einem Satz sagen.

**Beispiele für die Schärfe (zulässig / unzulässig):**

| Fall | Zulässig (Stufe aus L-CL) | Unzulässig (verschärft) |
|---|---|---|
| Smartphone als Präsentationsmittel (P-H) | „Bitte berücksichtigen Sie, dass außer dem Laptop alle mobilen Geräte in der Prüfung zu deaktivieren sind.“ | „Smartphone und WLAN können nicht genehmigt werden.“ |
| Summe der Teilaufgaben falsch, Gesamt im Rahmen (P-H) | „Bitte prüfen Sie die Berechnung der Stunden je Phase.“ | „Der Zeitplan ist fehlerhaft und wird abgelehnt.“ |
| Feld Anlagen leer (nicht im Katalog, E) | kein Baustein; Empfehlung: „Anlagen mit Aussage ergänzen, was jede belegt.“ | „Pflichtfeld nicht ausgefüllt.“ |
| Projektgegenstand unklar (P-A) | „Bitte präzisieren Sie den Projektgegenstand: …“ (Ablehnungsformulierung erlaubt) | – |

**Profil:** Der Katalog und `check_antrag.py` gelten für Fachinformatiker/-in Systemintegration bei der IHK zu Leipzig. Für andere Berufe oder Kammern sind der Stundenrahmen (`--max-stunden`) und die Prüfermaßstäbe nicht übertragbar (NV); L-CL nennt selbst „80 h | 40 h“ je Beruf, ohne die Zuordnung zu belegen.
