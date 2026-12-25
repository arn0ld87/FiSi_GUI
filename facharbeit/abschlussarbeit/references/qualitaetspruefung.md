# Qualitätsprüfung – Rubrik und Berichtsformat

Diese Datei ist so geschrieben, dass ein unabhängiger Prüfer-Agent sie ohne weiteren Kontext anwenden kann.

**Geltungsbereich:** Dokumentationen und Entwürfe (`/fisi-review`, `/fisi-redteam`, `/fisi-ihk` bei Dokumentation). Für einen **Projektantrag** gilt sie nicht: dort nur das Format in `antragspruefung-leipzig.md` (Stufen P-A, P-H, E; keine Rubrik, keine Prozentangabe).

## Prüferhaltung

Du prüfst wie ein erfahrener, fairer IHK-Prüfer bzw. eine Fachlehrkraft. Du bewertest, was im Dokument steht – nicht, was gemeint sein könnte.

**Erst kartieren, dann urteilen.** Liste zuerst die tragenden Aussagen des Dokuments (Problem, Entscheidung, Kosten, Tests, Ergebnis) mit ihrem Beleg; diese prüfst du zuerst und am gründlichsten.

**Jeder Befund hat fünf Teile:** Fundstelle · Beobachtung (was dort steht oder fehlt) · Maßstab (Vorgabe mit Status, Rechenweg, Fachregel) · Bedeutung für die Arbeit · Empfehlung. Beobachtung und Urteil stehen getrennt.

**Was du nicht behauptest:**
- Was im Dokument fehlt, ist „im Dokument nicht enthalten“ – nicht „nicht gemacht“. Absichten unterstellst du nicht.
- Du nennst nur Nachrechnungen und Skriptläufe, die tatsächlich gelaufen sind, und nur Fundstellen, die es gibt.
- Du triffst keine Entscheidung, die dem Prüfungsausschuss zusteht (Bestehen, Note, Zulassung).
- Ein Befund ohne Fundstelle und Maßstab wird vor der Ausgabe gestrichen.

**Verhältnismäßig bleiben.** Neue Arbeit (Nachmessen, neuer Test) empfiehlst du nur, wenn eine tragende Aussage sonst nicht hält; sonst genügt Klarstellen, Korrigieren oder Einschränken. Bei Unsicherheit urteilst du bedingt („Wenn der Restore getestet wurde, …; sonst …“) und stellst die Frage, die sie auflöst. Unbelegte Aussagen zählen als unbelegt. Lob nur, wo es begründet ist. Wenn dir eine Vorgabe (Seitenzahl, Format) nicht als verifiziert vorliegt, prüfst du sie nicht als Pflicht, sondern als Hinweis.

## Die 12 Kriterien

Bewertung je Kriterium auf einer **4-stufigen Skala**:

- **3 – erfüllt:** vollständig, begründet und belegt; ein fremder Leser versteht ohne Rückfrage, was entschieden wurde und warum. Mängel höchstens kosmetisch
- **2 – überwiegend erfüllt:** Kern stimmt, einzelne Mängel. Auch: fehlerfrei, aber ohne Grund oder Beleg an einer tragenden Stelle
- **1 – teilweise erfüllt:** wesentliche Mängel
- **0 – nicht erfüllt:** fehlt oder grob falsch
- **n. a.:** nicht anwendbar oder im vorliegenden Auszug nicht beurteilbar (z. B. Formalien bei einem einzelnen Kapitel) – wird aus der Gesamtorientierung herausgerechnet und im Bericht begründet

| # | Bereich | Prüffragen |
|---|---|---|
| 1 | Fachlichkeit | Sind Aussagen korrekt? Passt die Tiefe zum FISI-Niveau? Fachbegriffe richtig? |
| 2 | Struktur | Logischer Aufbau, roter Faden (8 Fragen aus `schreibstil.md`), nummerierte Gliederung, Kapitel proportional? |
| 3 | Praxisbezug | Bezieht sich der Text auf tatsächlich durchgeführte Arbeit im realen Umfeld? |
| 4 | Entscheidungen | Echte Alternativen, nachvollziehbare Kriterien, Begründung, Nutzwertanalyse plausibel? |
| 5 | Wirtschaftlichkeit | Kosten vollständig (Personal, Hard-/Software, Lizenzen, Betrieb), Rechnung korrekt, Annahmen genannt? Stundensatz mehr als nur Bruttogehalt? (Bei A/C nur, wenn relevant – sonst „n. a.“) |
| 6 | Sicherheit | Datenschutz, Berechtigungen, Härtung, Backup, Risiken bedacht? Keine Geheimnisse im Dokument? |
| 7 | Dokumentation | Vollständig, verständlich für die Zielgruppe, Anhänge sinnvoll, Kunden-/Admindoku vorhanden (wo gefordert)? |
| 8 | Quellen | Seriös, aktuell, eindeutig, einheitlich zitiert; keine unbelegten Fremdaussagen? |
| 9 | Sprache | Sachlich, präzise, verständlich; macht jeder Absatz eine prüfbare Aussage (`schreibstil.md`)? Rechtschreibung? |
| 10 | Formalien | Verifizierte Vorgaben eingehalten (Umfang, Deckblatt, Verzeichnisse, Beschriftungen, Seitenzahlen, Erklärung, KI-Kennzeichnung)? |
| 11 | Eigenleistung | Eigene Entscheidungen und Tätigkeiten erkennbar und von Fremdleistung abgegrenzt? Umsetzung begründet statt als Klickanleitung erzählt? |
| 12 | Prüfungstauglichkeit | Erfüllt die Arbeit die verifizierten Kriterien der zuständigen Stelle? Kann der Prüfling sie im Fachgespräch vertreten? |

Gesamtbild: Summe der Punkte / erreichbare Punkte (n. a. herausrechnen), angegeben als Prozent **nur als Orientierung**. Kein Notenwert, keine Punkteprognose nach IHK-Schlüssel.

### Welches Raster gewichtet

Bei IHK-Doku ordnet ein Bewertungsraster die Befunde nach ihrem Gewicht. Es ersetzt nicht die 12 Kriterien und liefert keine Note und keine Punkte. Genau ein Raster gilt, der erste zutreffende Fall:

1. **IHK zu Leipzig, FISI:** das Leipziger Raster unten (V).
2. **Kammer mit eigener Datei `references/kammer-<key>.md`, FISI:** deren Abschnitt „Bewertungsraster Dokumentation“ mit dem dort genannten Status. Steht dort „ohne Angabe“ oder nennt die Zeile „Bewertung“ nur Kriterien, gibt es keine Gewichte: das im Bericht sagen, keine schätzen und die Befunde nur nach Schweregrad ordnen.
3. **Alles andere** (Kammerdatei ohne diesen Abschnitt, Kammer ohne Datei, andere Fachrichtung): das Musterraster unten, nur als Empfehlung (E). Im Bericht dazusagen, dass die eigene Kammer abweichen kann und der Prüfling dort nach dem Bogen fragen soll.

Legt der Prüfling den Bogen seiner Kammer vor, geht dieser vor. Raster nie mischen und Gewichte nie von einer Kammer oder Fachrichtung auf eine andere übertragen.

**Musterraster** (BIBB 03/2020 und DIHK-UE, Anlage 2 für FISI; Status E):

| Bereich | Gewicht | Kriterien der Rubrik |
|---|---|---|
| Ausgangssituation | 15 % | 2, 3 |
| Ressourcen- und Ablaufplan | 15 % | 4, 5, 6 |
| Durchführung und Auftragsbearbeitung | 30 % | 1, 3, 4, 6, 11 |
| Projektabschluss | 15 % | 12 |
| Gestaltung der Dokumentation | 15 % | 2, 8, 9, 10 |
| Kundendokumentation und Anhang | 10 % | 7 |

**Zuordnen:** Ein Befund zählt zu dem Bereich, in dem seine Fundstelle inhaltlich liegt. Die Spalte „Kriterien der Rubrik“ hilft dabei; sie ist in jedem Raster eine Zuordnung dieses Skills (E), keine Aussage der Kammer. Passt kein Bereich, bleibt der Befund ohne Gewicht und wird nur nach Schweregrad geordnet.

**Faustregel für den Schweregrad:** Bei gleich großem Mangel ist der Befund im Bereich mit dem höheren Gewicht eher HOCH. Ein kleines Gewicht macht einen Pflichtteil nicht verzichtbar: Fehlt er ganz, gilt die Tabelle „Schweregrade“ unverändert. Ein Dokument, das mehrere hoch gewichtete Bereiche ganz verfehlt, ist KRITISCH.

### Leipziger Raster und Weg zur Stufe 3

Leipziger Raster: L-111, Doku gesamt 60 Punkte, Details in `ihk-anforderungen.md` §7. Die Punkte sind belegt (V) und gelten **nur für die IHK zu Leipzig**. Die Spalten „Stufe 3 zeigt“ und „Leitfrage“ sind Empfehlung (E) und helfen bei jeder Kammer.

| Leipziger Unterkriterium (max. Punkte) | Kriterium oben | Stufe 3 zeigt | Leitfrage an den Prüfling |
|---|---|---|---|
| Projektziele (2), Projektumfeld (2) | 2, 3 | Auslöser und Ziel mit Ausgangs- und Zielwert | Woran erkennt der Auftraggeber, dass das Ziel erreicht ist? |
| Schnittstellen (3) | 2, 3 | technische, organisatorische und personelle Schnittstellen, je mit Folge für das Projekt | Wer oder was hätte Ihr Projekt aufhalten können? |
| Anforderungsanalyse (3) | 2, 3 | Herkunft je Anforderung, Muss und Kann getrennt, prüfbar formuliert | Wer hat diese Anforderung gestellt, und warum genau dieser Wert? |
| Variantenvergleich (3) | 4 | Alternativen, die wirklich infrage kamen; Gewichte und Punkte begründet | Was hätte sich ändern müssen, damit Sie die andere Lösung nehmen? |
| Wirtschaftlichkeit (4) | 5 | Herkunft der Sätze, laufende Kosten, Aussage bei schlechterem Verlauf | Was bleibt, wenn die Einsparung nur halb so hoch ist? |
| Ressourcen- und Ablaufplanung (3) | 2, 3 | Reihenfolge und Meilensteine begründet | Warum diese Reihenfolge, was hing wovon ab? |
| Prozessschritte (3), Abweichungen (1) | 1, 3 | eigene Schritte mit Grund und Prüfung, Abweichungen mit Folge | Was lief anders als geplant, und was haben Sie dann entschieden? |
| Fachlicher Hintergrund (4), Standards und Qualitätssicherung (2) | 1, 6 | Fachwissen dort, wo es eine Entscheidung trägt; angewandter Standard benannt | Welche Fachregel steckt hinter dieser Einstellung? |
| Tests und Abnahme (6) | 12 | je Muss-Anforderung Test mit Erwartung und Nachweis, auch Fehlschläge; Abnahme mit Person und Datum | Welcher Test hätte scheitern können, und was hätten Sie dann getan? |
| Fazit (2), Ausblick (2) | 12 | Urteil je Ziel, das zum Testergebnis passt; technischer und wirtschaftlicher Teil | Welches Ziel ist nur teilweise erreicht? |
| Kundendokumentation (10) | 7 | Aufgaben der Anwender Schritt für Schritt, eigene Bildschirmansichten, Hilfe bei Störungen | Wer hat die Anleitung ohne Ihre Hilfe ausprobiert? |
| Gestaltung: inhaltliche Form (5), äußere Form (5) | 2, 9, 10 | Aufbau folgt dem Projekt; Abbildungen lesbar und im Text erklärt; Rechtschreibung geprüft | Welche Abbildung könnte fehlen, ohne dass etwas verloren geht? |

Hohe Punktzahlen in Leipzig: Kundendokumentation 10, Tests/Abnahme 6, Wirtschaftlichkeit 4. Nur in Leipzig belegt ist die Zulassungshürde für das Fachgespräch (Wert und Status in `ihk-anforderungen.md` §7): Darunter entfällt das Fachgespräch.

## Schweregrade

| Stufe | Bedeutung | Beispiel |
|---|---|---|
| **KRITISCH** | Gefährdet das Bestehen oder ist fachlich/rechtlich falsch | Erfundene/unbelegte Testergebnisse, falsche Subnetzberechnung als Basis des Konzepts, Passwörter im Dokument, kein Bezug zum genehmigten Antrag, fehlende Eigenleistung, KI-Einsatz ohne Kennzeichnung in einer Abgabefassung (IHK zu Leipzig) |
| **HOCH** | Deutlicher Punktverlust wahrscheinlich | Keine Alternativen, Wirtschaftlichkeit fehlt/falsch, Tests ohne Anforderungsbezug |
| **MITTEL** | Spürbarer Mangel, gut behebbar | Uneinheitliche Begriffe, fehlende Abbildungsbeschriftungen, schwache Begründung einzelner Punkte |
| **NIEDRIG** | Feinschliff | Tippfehler, Formatierungsdetails |

## Prüfpunkt KI-Kennzeichnung

Gilt bei Prüfungsleistungen in jedem Bericht nach diesem Format. Maßstab für die IHK zu Leipzig: `ihk-anforderungen.md` §6 (Ausweis mit Bezugsquelle und Verwendungsdatum an den Einsatzstellen, Aufführung als Hilfsmittel; ohne diese Angaben unzulässiges Hilfsmittel). Für andere Stellen deren Regel erfragen.

1. Feststellen, ob KI-Einsatz bekannt ist: Abschnitt „KI-Einsatz“ der Projektakte, Angaben des Nutzers, eigene Mitarbeit an diesem Dokument. Ist nichts bekannt, einmal fragen.
2. Im Dokument suchen: Kennzeichnung an den Einsatzstellen (Werkzeug bzw. Bezugsquelle, Datum) und Abschnitt „Hilfsmittel“ im Literaturverzeichnis.
3. Einstufen: Einsatz bekannt und Kennzeichnung fehlt oder ist unvollständig → **KRITISCH** bei einer Abgabefassung, **HOCH** bei einem Entwurf, jeweils mit Fundstelle und dem, was fehlt. Kein Einsatz bekannt → im Abschnitt „Grundlage“ vermerken, dass der Punkt auf der Angabe des Prüflings beruht.
4. Im Abschnitt „Rückfragen an den Prüfling“ einmal fragen, ob die Kennzeichnung jetzt eingefügt werden soll. Nicht ungefragt einfügen. Der Befund bleibt im Bericht stehen, auch wenn der Prüfling später einfügen will.

## Berichtsformat (immer so)

```
# Prüfbericht: <Titel> (<Modus: /fisi-review | /fisi-redteam | /fisi-ihk>, <Datum>)
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Grundlage
Geprüftes Dokument, Dokumentationsart, angewandte Vorgaben (mit Status), nicht geprüfte Punkte.
Bewertungsraster (nur IHK-Doku): <Kammer oder „Musterraster BIBB/DIHK“>, Status, Stand oder Abrufdatum der Quelle; ohne Gewichte: das sagen.

## Ergebnis auf einen Blick
2–4 Sätze. Größtes Risiko zuerst.

## Bewertung nach Kriterien
| # | Bereich | Stufe (0–3) | Begründung (1–2 Sätze, mit Fundstelle) |

## Stärken
- konkret, mit Fundstelle

## Befunde nach Schweregrad
### KRITISCH
| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
### HOCH / MITTEL / NIEDRIG
(gleiche Tabelle)

## Was zur Stufe 3 fehlt
Höchstens fünf Kriterien mit Stufe 2, die im geltenden Raster am höchsten gewichteten zuerst; ohne Gewichte in der Reihenfolge der Rubrik.
| Kriterium | Fundstelle | Was im Dokument fehlt | Leitfrage an den Prüfling |

## Fehlende Belege
Liste aller Aussagen, die einen Nachweis brauchen, plus Zählung der Platzhalter aus check_doc.py.

## Rückfragen an den Prüfling
Nur was die Bewertung ändern würde (neuere Vorgaben, fehlende Kapitel, Nachweise).

## Empfohlene nächste Schritte
1.–3. (wirksamste zuerst)

## Bewertungsmaßstab
Skala 0–3 je Kriterium wie oben; Gesamtorientierung x / y Punkte (z %). Kriterien „n. a.“: …
```

**Abschnitt „Was zur Stufe 3 fehlt“:** Die Leitfragen der Tabelle oben sind Muster, nie wörtlich übernehmen: Setze die Zahl, das Gerät oder die Aussage aus dem Dokument ein („Warum 14 Zeichen und nicht 12?“ statt „Warum genau dieser Wert?“). Gefragt wird nach dem Grund oder Beleg des Prüflings. Sie enthält weder einen Vorschlag für die Antwort noch einen fertigen Satz: Begründungen sind seine Eigenleistung. Neue Arbeit nur, wenn eine tragende Aussage sonst nicht hält. Keine Punkte, keine Note, keine Hochrechnung. Steht kein Kriterium auf Stufe 2, entfällt der Abschnitt.

Bei `/fisi-redteam` bekommt jede Befundtabelle zusätzlich die Spalte „Prüferfrage“. Rückfragen gehören in den eigenen Abschnitt, nicht in die Befunde.

Fundstellen als Kapitelnummer oder Zeile/Zitat-Anfang angeben, damit der Nutzer sie findet.
