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

- **3 – erfüllt:** keine oder nur kosmetische Mängel
- **2 – überwiegend erfüllt:** einzelne Mängel, Kern stimmt
- **1 – teilweise erfüllt:** wesentliche Mängel
- **0 – nicht erfüllt:** fehlt oder grob falsch
- **n. a.:** nicht anwendbar oder im vorliegenden Auszug nicht beurteilbar (z. B. Formalien bei einem einzelnen Kapitel) – wird aus der Gesamtorientierung herausgerechnet und im Bericht begründet

| # | Bereich | Prüffragen |
|---|---|---|
| 1 | Fachlichkeit | Sind Aussagen korrekt? Passt die Tiefe zum FISI-Niveau? Fachbegriffe richtig? |
| 2 | Struktur | Logischer Aufbau, roter Faden (8 Fragen aus `schreibstil.md`), nummerierte Gliederung, Kapitel proportional? |
| 3 | Praxisbezug | Bezieht sich der Text auf tatsächlich durchgeführte Arbeit im realen Umfeld? |
| 4 | Entscheidungen | Echte Alternativen, nachvollziehbare Kriterien, Begründung, Nutzwertanalyse plausibel? |
| 5 | Wirtschaftlichkeit | Kosten vollständig (Personal, Hard-/Software, Lizenzen, Betrieb), Rechnung korrekt, Annahmen genannt? (Bei A/C nur, wenn relevant – sonst „n. a.“) |
| 6 | Sicherheit | Datenschutz, Berechtigungen, Härtung, Backup, Risiken bedacht? Keine Geheimnisse im Dokument? |
| 7 | Dokumentation | Vollständig, verständlich für die Zielgruppe, Anhänge sinnvoll, Kunden-/Admindoku vorhanden (wo gefordert)? |
| 8 | Quellen | Seriös, aktuell, eindeutig, einheitlich zitiert; keine unbelegten Fremdaussagen? |
| 9 | Sprache | Sachlich, präzise, verständlich; macht jeder Absatz eine prüfbare Aussage (`schreibstil.md`)? Rechtschreibung? |
| 10 | Formalien | Verifizierte Vorgaben eingehalten (Umfang, Deckblatt, Verzeichnisse, Beschriftungen, Seitenzahlen, Erklärung, KI-Kennzeichnung)? |
| 11 | Eigenleistung | Eigene Entscheidungen und Tätigkeiten erkennbar und von Fremdleistung abgegrenzt? |
| 12 | Prüfungstauglichkeit | Erfüllt die Arbeit die verifizierten Kriterien der zuständigen Stelle? Kann der Prüfling sie im Fachgespräch vertreten? |

Gesamtbild: Summe der Punkte / erreichbare Punkte (n. a. herausrechnen), angegeben als Prozent **nur als Orientierung**. Kein Notenwert, keine Punkteprognose nach IHK-Schlüssel.

### Gewichtung nach Leipziger Raster (nur zur Priorisierung)

Bei IHK-Doku hilft das Leipziger Raster (L-111, Doku gesamt 60 Punkte, Details in `ihk-anforderungen.md` §7) beim Gewichten der Befunde. Es ersetzt nicht die 12 Kriterien und liefert keine Note.

| Kriterium oben | Leipziger Unterkriterien (max. Punkte) |
|---|---|
| 4 Entscheidungen | Variantenvergleich/Entscheidungsfindung (3) |
| 5 Wirtschaftlichkeit | Wirtschaftlichkeit, Kosten-Nutzen-Analyse (4); Fazit wirtschaftlich (Teil von 2) |
| 7 Dokumentation | Kundendokumentation (10) |
| 1 Fachlichkeit | fachlicher Hintergrund (4); Standards/Normen/QS (2); Prozessschritte (3) |
| 2/3 Struktur, Praxisbezug | Projektziele (2), Projektumfeld (2), Schnittstellen (3), Anforderungsanalyse (3), Ressourcen-/Ablaufplanung (3), Abweichungen (1) |
| 12 Prüfungstauglichkeit | Tests/Abnahme (6), Fazit (2), Ausblick (2) |
| 9/10 Sprache, Formalien | Gestaltung: inhaltliche Form (5), äußere Form inkl. Rechtschreibung/Grammatik (5) |

Faustregel für den Schweregrad: Ein Befund in einem Kriterium mit hoher Punktzahl (Kundendokumentation 10, Tests/Abnahme 6, Wirtschaftlichkeit 4) ist eher HOCH als ein gleich großer Mangel in einem 1–2-Punkte-Kriterium. Unterhalb der Zulassungshürde für das Fachgespräch (Wert und Status in `ihk-anforderungen.md` §7) entfällt das Fachgespräch: ein Dokument, das mehrere große Kriterien ganz verfehlt, ist deshalb KRITISCH.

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

## Fehlende Belege
Liste aller Aussagen, die einen Nachweis brauchen, plus Zählung der Platzhalter aus check_doc.py.

## Rückfragen an den Prüfling
Nur was die Bewertung ändern würde (neuere Vorgaben, fehlende Kapitel, Nachweise).

## Empfohlene nächste Schritte
1.–3. (wirksamste zuerst)

## Bewertungsmaßstab
Skala 0–3 je Kriterium wie oben; Gesamtorientierung x / y Punkte (z %). Kriterien „n. a.“: …
```

Bei `/fisi-redteam` bekommt jede Befundtabelle zusätzlich die Spalte „Prüferfrage“. Rückfragen gehören in den eigenen Abschnitt, nicht in die Befunde.

Fundstellen als Kapitelnummer oder Zeile/Zitat-Anfang angeben, damit der Nutzer sie findet.
