Modus: `/fisi-ihk` (Antrag gegen die verifizierten IHK-Anforderungen prüfen). Dokumentart B, IHK-Abschlussprojekt FISI, Phase Projektantrag. Die Prüfung hat ein frischer, unabhängiger Prüfer-Agent nach der Rubrik aus `qualitaetspruefung.md` gemacht. Er kannte nur Antrag, Vorgaben und Rubrik. Die mechanische Prüfung (`check_doc.py`) ist eingearbeitet.

## Vorab: Was ich von dir brauche

Ich frage nur, was fehlt. Wichtigste zuerst.

1. **Portal-Formular:** Die Pflichtfelder des FISI-Antragsformulars im Azubi-Infocenter kenne ich nicht (Portal nicht einsehbar, Status NV). Bitte kopiere die Feldliste samt Zeichenbegrenzungen hierher. Dein Portalformular geht meiner Feldliste vor.
2. **Neuere oder abweichende Vorgaben:** Liegt dir ein aktuelles Merkblatt, ein Hinweis der IHK Leipzig oder eine Vorgabe deines Bildungsträgers oder Betriebs vor? Wenn ja, gilt das vorrangig. Meine Referenz hat den Recherchestand 23.10.2026.
3. **Umschulung:** Meine Referenz enthält nichts Umschulungsspezifisches (NV). Wer ist bei dir der „Ausbildungsbetrieb“ (Praktikumsbetrieb, Bildungsträger)? In welchem Betrieb läuft das Projekt, und gelten für deinen Prüfungstermin dieselben Fristen wie unten? Bitte bei der IHK oder beim Bildungsträger bestätigen lassen.
4. **Der reale Auftrag:** Was ist im Betrieb wirklich passiert oder geplant? Wer ist Auftraggeber, warum 25 Rechner, und woher kommen sie? Ich erfinde dazu nichts (Grundsatz 1).
5. **Entscheidungen:** Was entscheidest du in diesem Projekt selbst, und was ist schon vorgegeben (Gerätemodell, Windows-Edition, Verwaltung, Datenübernahme)?
6. **Präsentationsmittel:** Was bringst du mit (Notebook, Beamer, anderes)?

## Prüfbericht: Installation von Windows 11 auf 25 Rechnern (Antragsprüfung, 23.10.2026)

> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

### Grundlage

- **Geprüftes Dokument:** `tests/fixtures/schwacher-antrag.md` (66 Wörter: Projektbezeichnung, Kurzbeschreibung, Ist-Zustand, Ziel, Zeitplanung).
- **Prüfung:** IHK zu Leipzig, Sommerprüfung 2027.
- **Angewandte Vorgaben (mit Status):**
  - VO §§ 19–25 / § 20 (V): Projektbeschreibung mit Ausgangssituation, Projektziel und Zeitplanung; höchstens 40 Stunden inklusive Dokumentation.
  - L-FISI (V): Realprojekt; keine Aufgaben, die Ungelernte nach kurzer Einweisung erledigen könnten.
  - L-149 (V): Präsentationsmittel im Antrag angeben.
  - L-TK (V): Fristen.
  - DIHK-UE (E): empfohlene Antragsinhalte, Doku-Anteil ca. 20 %.
  - Checkliste „Projektantrag (IHK)“ und Erfahrungswerte aus `dokumentarten.md` B.1/B.2. Diese sind ausdrücklich keine IHK-Vorgabe.
- **Nicht geprüft:**
  - Pflichtfelder des Portalformulars (NV). Die alte Ersatz-Felderliste (MB 04-112, Archivfassung, NV) dient nur als Hinweis.
  - Alles, was nicht im Text steht. Eine Projektakte liegt nicht vor.

### Ergebnis auf einen Blick

Das größte Risiko: Der Antrag beschreibt eine reine Installations- und Einrichtungstätigkeit. Ein Konzeptions- oder Entscheidungsanteil ist nicht erkennbar. Damit steht die V-Vorgabe „keine Aufgaben, die Ungelernte nach kurzer Einweisung erledigen könnten“ (L-FISI) auf dem Spiel, und eine Ablehnung in dieser Form ist wahrscheinlich.

Die Zeitplanung ist rechnerisch falsch: Die Phasen ergeben 37 h, angegeben sind 40 h. Zugleich sind Planung, Test und Übergabe praktisch nicht vorhanden. Es fehlt außerdem das Präsentationsmittel (V). Ist-Zustand und Ziel sind vage, Alternativen, Abgrenzung und Wirtschaftlichkeit fehlen ganz.

**Frist:** Für die Sommerprüfung gilt laut L-TK der Antrag bis 01.03. (hier also 01.03.2027, rund 129 Tage ab heute). Themenbestätigung bis 31.03., Durchführung 01.04.–15.05. Ohne Antrag bis Fristende gilt die Prüfung als „nicht bestanden“ (V, L-111). Mit der Durchführung darfst du erst nach der Genehmigung beginnen (V). Die Quelle L-TK nennt keine Jahreszahlen, das Jahr 2027 ist abgeleitet. Das konkrete Datum steht im Genehmigungsbescheid.

### Bewertung nach Kriterien

| # | Bereich | Stufe (0–3) | Begründung |
|---|---|---|---|
| 1 | Fachlichkeit | 1 | Es gibt keinen fachlichen Inhalt jenseits von „installiere … und richte sie ein“: kein Verfahren, keine Datenübernahme, keine Einbindung in die Infrastruktur. |
| 2 | Struktur | 1 | Die Mindestbestandteile nach VO § 20 sind als Überschriften da. Abgrenzung, Umfeld, Ressourcen und Alternativen fehlen, ein roter Faden vom Problem („langsam“) zur Lösung fehlt. |
| 3 | Praxisbezug | 1 | Es steht nur „Die Rechner in der Firma“ da. Betrieb, Abteilung, Auftraggeber und Nutzergruppe fehlen, der reale Auftrag ist so nicht nachvollziehbar. |
| 4 | Entscheidungen | 0 | Die Lösung steht schon im Titel fest. Alternativen und Entscheidungsspielraum fehlen. |
| 5 | Wirtschaftlichkeit | 0 | Eine wirtschaftliche Betrachtung ist weder vorhanden noch angekündigt. |
| 6 | Sicherheit | 0 | Datensicherung und Übernahme von Nutzerdaten der Altgeräte, Datenschutz, Berechtigungen und Härtung fehlen. Das Dokument enthält keine Geheimnisse (check_doc: 0 Funde). |
| 7 | Dokumentation | n. a. | Kunden- und Admindoku sind Teil der Projektdokumentation, nicht des Antrags. |
| 8 | Quellen | n. a. | Ein Antrag braucht kein Quellenverzeichnis. |
| 9 | Sprache | 2 | Sachlich, knapp, ohne Floskeln (check_doc: 0). Die Begriffe sind aber vage („veraltet“, „langsam“). |
| 10 | Formalien | 1 | Das Präsentationsmittel fehlt (V), die Summenzeile ist falsch (Z. 19). Der Durchführungszeitraum fehlt (nur in der NV-Felderliste, daher Hinweis). |
| 11 | Eigenleistung | 1 | „Ich installiere …“ zeigt die eigene Ausführung. Eigene Entscheidungen und die Abgrenzung zu Kollegen oder Dienstleistern fehlen. |
| 12 | Prüfungstauglichkeit | 0 | Die Realprojekt-Anforderung (L-FISI, V) ist in dieser Form erkennbar nicht erfüllt. Im Fachgespräch gäbe es keine Entscheidung, die du vertreten könntest. |

**Projektfähigkeit (Ampel nach `dokumentarten.md` B.1, Erfahrungswert):**

- **Rot:**
  - Entscheidungsspielraum
  - Vollständiger Handlungszyklus (Analyse, Entscheidung und Übergabe fehlen)
  - Wirtschaftlichkeit
  - Prüfbarkeit (Ziel nicht messbar)
  - Eigenverantwortung (keine Abgrenzung)
- **Gelb:**
  - Berufsbezug FISI: ein Systemthema, aber Routine.
  - Realer Auftrag: „Firma“ ohne Auftraggeber.
  - Umfang: Summe falsch, Verteilung schief.
  - Machbarkeit: nicht beurteilbar, Hardwarebeschaffung unklar.
  - Vertraulichkeit: unkritisch, aber nicht angesprochen.

### Stärken

- Die Mindestgliederung nach VO § 20 ist vorhanden: Ist-Zustand, Ziel, Zeitplanung.
- Der Mengenrahmen ist konkret (25 Rechner).
- Die Phasen sind mit Stunden aufgeschlüsselt. Die tatsächlich verplanten 37 h liegen unter „höchstens 40 Stunden“ (VO § 20 Abs. 2, V).
- Eine Dokumentationsphase ist eingeplant.
- Der Antrag enthält keine vertraulichen Daten.

### Befunde nach Schweregrad

#### KRITISCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Grundlage |
|---|---|---|---|---|---|
| K1 | Titel, Kurzbeschreibung („Ich installiere Windows 11 auf 25 neuen Rechnern und richte sie ein“) | Das Projekt ist als reine Installation und Einrichtung beschrieben. Planung, Konzeption oder Entscheidung sind nicht erkennbar. | Der Antrag gibt nichts her, was eine angelernte Kraft nicht auch erledigen könnte. Die Ablehnung als Projektarbeit ist wahrscheinlich. | Den Auftrag so zuschneiden, wie er im Betrieb tatsächlich besteht, mit dem konzeptionellen Anteil, den du selbst planst und entscheidest. Nur Tatsächliches angeben. Es darf nichts hineingeschrieben werden, was nicht stattfindet. | L-FISI „Realprojekt … keine Aufgaben, die Ungelernte nach kurzer Einweisung erledigen könnten“ (V); B.2 „Reine Installation/Routinetätigkeit“ (Erfahrungswert) |

#### HOCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Grundlage |
|---|---|---|---|---|---|
| H1 | Zeitplanung, Summenzeile (Z. 19) | 2 + 30 + 1 + 4 = **37 h**, angegeben sind **40 h** (Differenz 3 h). `check_doc.py` bestätigt das. | Ein Rechenfehler im Antrag beschädigt die Glaubwürdigkeit der Planung. Gemeint sind entweder 3 nicht zugeordnete Stunden oder 37 h. | Summe korrigieren oder die 3 h einer Phase zuordnen. Welche Variante stimmt, entscheidest du. 37 h wären zulässig, denn die VO sagt „höchstens 40 Stunden“. | VO § 20 Abs. 2 (V); Checkliste „Summe = Rahmen“ |
| H2 | gesamter Antrag | Das Präsentationsmittel ist nicht angegeben. | Es ist eine verbindliche Angabe im Antrag. | Ergänzen. Bei Nicht-Standardtechnik (z. B. Laptop) steht dort, dass du sie selbst mitbringst. | L-149 (V) |
| H3 | Zeitplanung (Phasen) | Die Verteilung ist unausgewogen, bezogen auf 37 h: Installation 30 h (81 %, bei 40 h: 75 %), Planung 2 h, Test 1 h (rechnerisch 2,4 min je Rechner), Dokumentation 4 h (ca. 11 %, bei 40 h: 10 %). Analyse, Entscheidung und Übergabe/Abnahme fehlen als Phasen. | Das ist das typische Bild „Umsetzung riesig, Planung/Test/Doku minimal“. Mit 1 h Test ist kein Test mit Anforderungsbezug und Nachweis für 25 Geräte möglich. | Phasen nach dem Handlungszyklus anlegen (Analyse, Planung/Entscheidung, Umsetzung, Test, Übergabe, Doku). Den Doku-Anteil prüfen, empfohlen sind ca. 20 %. | VO § 20 (V); Checkliste (E); Doku-Anteil ca. 20 % (E, DIHK-UE, für Leipzig NV); B.2 (Erfahrungswert) |
| H4 | Titel, Kurzbeschreibung | Es gibt keine Alternativen, die Lösung steht schon im Titel. | Ohne Entscheidung fehlt der Kern einer bewertbaren Projektarbeit. Im Fachgespräch wäre nichts zu begründen. | Die tatsächlich offenen Entscheidungen benennen und mindestens zwei echte Alternativen mit Kriterien ankündigen. | Checkliste „mind. zwei Lösungsalternativen“ (E); B.1/B.2 (Erfahrungswert) |
| H5 | Ist-Zustand, Ziel | Der Ist-Zustand ist vage („langsam“, „veraltet“), ohne Zahlen, Systeme oder Probleme. Das Ziel („Alle Mitarbeiter haben neue Rechner mit Windows 11“) ist nicht messbar, eine Abgrenzung fehlt. | Ohne messbares Ziel sind später weder Abnahme noch Soll-Ist-Vergleich möglich. | Ist-Zustand mit belegbaren Angaben füllen. Das Ziel als prüfbare Kriterien formulieren. Abgrenzung ergänzen: was gehört nicht zum Projekt? | VO § 20 Ausgangssituation/Projektziel (V, inhaltlich dünn); Checkliste (E); B.2 (Erfahrungswert) |

#### MITTEL

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Grundlage |
|---|---|---|---|---|---|
| M1 | Kurzbeschreibung, Ist-Zustand, Ziel | Es bleibt unklar, ob 25 **neue** Rechner bespielt oder die **alten** Windows-10-Rechner umgestellt werden. Auch offen ist, ob 25 Rechner „alle Mitarbeiter“ abdecken und ob die Hardwarebeschaffung zum Projekt gehört. | Ein unklarer Projektgegenstand macht Umfang und Machbarkeit unbeurteilbar. | Projektgegenstand eindeutig festlegen, Schnittstellen zu Beschaffung und Dritten benennen. | VO § 20 (V); Checkliste Abgrenzung (E) |
| M2 | gesamter Antrag | Eigen- und Fremdleistung, Schnittstellen, Auftraggeber und Betreuer sind nicht benannt. | Die Eigenleistung ist nicht prüfbar. | Benennen, wer was macht und wer der Auftraggeber ist (Rolle genügt). | Checkliste Eigenleistung (E); DIHK-UE (E) |
| M3 | gesamter Antrag | Eine wirtschaftliche Betrachtung ist nicht angekündigt. | Sie gehört in die spätere Dokumentation. Ist sie im Antrag nicht angelegt, fehlt später die Grundlage. | Betrachtung ankündigen (Kostenarten, Vergleich der Alternativen). | Checkliste (E) |
| M4 | gesamter Antrag | Datensicherung und Übernahme von Nutzerdaten, Datenschutz und Bestätigung des Betriebs fehlen. | Bei einem Rechnertausch sind das naheliegende Risiken, ein Prüfer wird danach fragen. | Ergänzen, soweit im Projekt zutreffend. Die Datenschutzbestätigung des Betriebs klären. | DIHK-UE (E) |

#### NIEDRIG

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Grundlage |
|---|---|---|---|---|---|
| N1 | gesamter Antrag | Durchführungszeitraum, Projektumfeld und geplante Anlagen fehlen. | Möglicherweise sind das Portalfelder, die Pflichtfelder sind aber nicht verifiziert. | Aktuelle Feldliste aus dem Portal abgleichen. Der Durchführungszeitraum für die Sommerprüfung liegt zwischen 01.04. und 15.05. | Ersatz-Felderliste MB 04-112 (NV, nur Hinweis); L-TK (V) |

### Fehlende Belege

- „Die Rechner in der Firma sind veraltet“: Alter, Ausstattung oder Supportstatus fehlen. `[[NACHWEIS: Geräteliste mit Modell und Baujahr]]`
- „… sind langsam“: Messwerte, Beschwerden oder Tickets fehlen. `[[NACHWEIS: Messung oder Tickets]]`
- „25 neue Rechner“: Herkunft und Beschaffung sind offen. `[[OFFEN: Wer beschafft, ist die Beschaffung Teil des Projekts?]]`
- „Alle Mitarbeiter“: Anzahl der Nutzer und das Verhältnis zu 25 Geräten fehlen. `[[OFFEN: Nutzerzahl]]`
- Wer hat Windows 11 und die Neugeräte entschieden, und warum? `[[OFFEN: Entscheidung und Begründung]]`
- `check_doc.py`: 0 offene Platzhalter, 0 sensible Daten, 0 Floskeln, 1 Rechenfehler (Z. 19), 1 unbeschriftete Tabelle (für einen Antrag unerheblich).

### Empfohlene nächste Schritte

1. Projekt neu zuschneiden: den realen Auftrag mit eigenem Planungs- und Entscheidungsanteil beschreiben und mindestens zwei echte Alternativen benennen (K1, H4).
2. Ist-Zustand mit belegbaren Fakten füllen, Ziel messbar formulieren, Abgrenzung, Eigen- und Fremdleistung und Projektgegenstand festlegen (H5, M1, M2).
3. Zeitplan nach Handlungszyklus neu aufbauen, Summe korrekt und höchstens 40 h, angemessene Anteile für Planung, Test, Übergabe und Doku. Präsentationsmittel ergänzen und die Portal-Feldliste abgleichen (H1–H3, N1).

### Bewertungsmaßstab

Skala 0–3 je Kriterium. Gesamtorientierung: 7 von 30 Punkten (ca. 23 %), nur als grobe Orientierung ohne Notenwert. Kriterien „n. a.“: 7 (Dokumentation) und 8 (Quellen), weil sie für einen Antrag nicht zutreffen. Bei einem Antrag sind die Kriterien 5 und 6 nur eingeschränkt anwendbar (siehe Hinweis in `qualitaetspruefung.md`). Ich habe „nicht angekündigt“ mit 0 gewertet.

## So geht es weiter

Der Antrag ist eine Prüfungsleistung und bleibt deine Arbeit. Ich formuliere ihn deshalb nicht aus erfundenen Angaben. Zwei Wege:

- **Du schreibst vor, ich überarbeite.** Das ist der bevorzugte Weg. Schick mir eine neue Fassung, sobald die Fragen oben beantwortet sind.
- **Gerüst mit Leitfragen.** Ich lege dir die Vorlage `templates/ihk-projektantrag.md` als Gerüst an. Die Leitfragen dazu:
  - Welches konkrete Problem hat der Betrieb, mit Zahlen (Alter, Ausfälle, Aufwand)? Gibt es einen belegbaren Anlass für den Umstieg (z. B. Supportende von Windows 10, Hardwareanforderungen von Windows 11)? `[[PRÜFEN: Herstellerangaben selbst nachsehen, in der Skill-Referenz nicht verifiziert]]`
  - Welche Entscheidungen triffst du selbst, und welche Alternativen bewertest du (z. B. Bereitstellungsverfahren, Verwaltung, Datenübernahme)?
  - Woran erkennst du am Ende, dass das Ziel erreicht ist (messbare Kriterien, Testfälle)?
  - Was gehört ausdrücklich nicht zum Projekt?
  - Was machst du selbst, was machen Kollegen oder Dienstleister?
  - Wie viele Stunden brauchen Analyse, Planung, Test, Übergabe und Doku realistisch?

**KI-Hinweis (IHK Leipzig, Stand März 2026, `ihk-anforderungen.md` Abschnitt 6):** KI ist bei Projektarbeiten erlaubt, muss aber mit Bezugsquelle und Verwendungsdatum an der jeweiligen Einsatzstelle ausgewiesen und im Literaturverzeichnis als „Hilfsmittel“ geführt werden. Sonst gilt sie als unzulässiges Hilfsmittel. Was „Bezugsquelle“ genau umfasst, ist nicht verifiziert (NV), und ob dieser Antragsreview anzugeben ist, ebenfalls nicht. Im Zweifel beim Prüfungsausschuss nachfragen und transparent angeben.

## Projektakte (Stand aus diesem Gespräch)

Eine Datei `projektakte.md` habe ich nicht angelegt, weil nur diese Ausgabedatei geschrieben werden sollte. Inhalt:

| Feld | Wert | Status |
|---|---|---|
| Art der Arbeit | B (IHK-Abschlussprojekt) | ANGABE |
| Prüfling / Ausbildungsform | FISI-Umschüler | ANGABE |
| Zuständige Stelle | IHK zu Leipzig | ANGABE |
| Prüfungstermin | Sommerprüfung 2027 (Antrag laut L-TK bis 01.03., hier 01.03.2027) | ANGABE / abgeleitet |
| Titel | Installation von Windows 11 auf 25 Rechnern | ANGABE (Antrag) |
| Ist-Zustand | Alte Rechner mit Windows 10, „langsam“ | ANGABE, ohne Zahlen |
| Geplante Stunden | 2 + 30 + 1 + 4 = 37 (angegeben: 40) | ANGABE, Summe widersprüchlich |
| Betrieb, Auftraggeber, Abgrenzung, Entscheidungen, Präsentationsmittel | – | OFFEN |
| Regeln zur KI-Nutzung | IHK Leipzig MB 04-122, März 2026 | Quelle: Referenz |

Offene Punkte: Portal-Feldliste, Umschulung-Besonderheiten, Projektneuzuschnitt (K1), Zeitplan neu (H1, H3), Präsentationsmittel (H2).
