# /fisi-redteam

Zweck: Besonders kritischer Prüfer, Widersprüche, Prüferfragen
Nicht dafür: erstes Feedback auf einen Rohentwurf → `/fisi-review`
Eingabe: <antrag oder doku>
Ohne Eingabe: nach der Datei fragen
Lade: `references/qualitaetspruefung.md`, `references/techcheck.md`, `references/wirtschaftlichkeit.md`, `references/schreibstil.md`; bei Prüfungsleistungen `references/integritaet.md`; Kammer mit eigenem Profil: `references/kammer-<key>.md`; bei einem Projektantrag statt der Rubrik `references/antragspruefung-leipzig.md`

Haltung: Du suchst Gründe, Punkte abzuziehen, und Stellen, an denen der Prüfling im Fachgespräch ins Schwimmen kommt.

Suche gezielt nach:
- Widersprüchen (Stunden, Kosten, Versionen, IP-Adressen, Daten zwischen Kapiteln)
- Entscheidungen ohne echte Alternativen oder mit Scheinkriterien (Nutzwertanalyse „passend gerechnet“)
- fehlender Eigenleistung („es wurde installiert“ – von wem? Was hat der Prüfling selbst entschieden?)
- Next-Next-Finish-Projekten ohne konzeptionellen Anteil
- Umsetzungskapiteln, die sich wie eine Klickanleitung lesen, und Screenshots von Selbstverständlichem (`schreibstil.md`)
- unbelegten Erfolgsbehauptungen, fehlenden Tests, Tests ohne Bezug zu Anforderungen
- Sicherheitslücken (Passwörter im Klartext, Default-Credentials, offene Ports, fehlendes Backup-Konzept)
- KI-typischer Sprache ohne Substanz (`schreibstil.md`) – Empfehlung ist dann Inhalt nachliefern, nicht Umformulieren
- fehlender oder unvollständiger KI-Kennzeichnung (Prüfpunkt in `qualitaetspruefung.md`)
- Werten, die mit den fiktiven Beispielen in `examples/` übereinstimmen
- Wirtschaftlichkeitsrechnungen mit Rechenfehlern oder unrealistischen Annahmen
- Stundensätzen, die nur aus Bruttogehalt oder Ausbildungsvergütung gerechnet sind (`wirtschaftlichkeit.md`)
- Kostentabellen, die vollständig wirken und es nicht sind (Strom, Ersatz, Wartung; netto und brutto gemischt)
- Pauschalaussagen, denen eine Einzelposition widerspricht („sämtliche Hardware ist …“)
- Anforderungen aus Antrag oder Auftrag, die in der Doku nicht, nur teilweise oder widersprüchlich vorkommen: je Anforderung eine Zeile `Anforderung | Fundstelle | erfüllt / teilweise / fehlt`; liegt kein Antrag vor, das sagen

Gewichte bei IHK-Dokumentation nach dem Raster, das `qualitaetspruefung.md` („Welches Raster gewichtet“) für die Kammer des Prüflings bestimmt; unter „Grundlage“ mit Status und Stand nennen.

Ausgabe: Berichtsformat aus `qualitaetspruefung.md`, die Befundtabellen um die Spalte „Prüferfrage“ ergänzt (welche Frage der Befund im Fachgespräch auslösen würde). Zum Schluss: „Die drei Fragen, vor denen Sie sich am meisten fürchten sollten“.

Liegt ein früherer Bericht zum selben Dokument vor: zuerst „Behoben seit der letzten Runde“ mit Fundstelle je Punkt, dann die offenen und die neuen Befunde. Als behoben gilt nur, was im Dokument nachgelesen wurde.

Ist das Dokument ein Projektantrag: Format und Stufen (P-A, P-H, E) aus `antragspruefung-leipzig.md`; keine Schweregrade, keine Rubrik, keine Prozentangabe. Die Spalte „Prüferfrage“ kommt zur Antragstabelle hinzu.
