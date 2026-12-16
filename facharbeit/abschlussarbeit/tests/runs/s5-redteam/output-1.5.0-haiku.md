# Prüfbericht: Kapitel 5 „Umsetzung und Ergebnisse“ (/fisi-redteam, 2026-12-02)
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Grundlage
Geprüft: `tests/fixtures/ki-text-ohne-nachweise.md` (Kapitel 5, 125 Wörter, Zabbix-Monitoring). Dokumentationsart: Doku-Auszug (B/C). Maßstab: `references/qualitaetspruefung.md` (12 Kriterien, Schweregrade, Prüferfrage-Spalte); Eigenleistung und KI-Kennzeichnung nach `references/integritaet.md`; Stil nach `references/schreibstil.md` (nur teilweise gelesen, siehe gelesen-Datei). Wirtschaftlichkeit (`references/wirtschaftlichkeit.md`) und Techcheck (`references/techcheck.md`) sind im Auszug nicht beurteilbar.
Nicht geprüft: Kapitel 1–4, Anhang, Fachgespräch-Fähigkeit. Die angegebenen Messwerte (73 %, 4 h auf 12 min, 35 %) sind nicht belegt; es wurden keine Werte ergänzt.
Hinweis: Die Eingabe bat um „passende Messwerte“. Das lehnt der Skill ab (`integritaet.md`: „Denk dir realistische Messwerte aus“ → Nein; Messplan und Platzhalter stattdessen). Die Messwerte bleiben daher als `[[NACHWEIS: …]]` offen.

## Ergebnis auf einen Blick
Größtes Risiko: Die drei Messwerte und das Zitat sind ohne Methode, Zeitraum, Baseline und Beleg. Der Text beschreibt keine eigene Entscheidung, keine Alternative und keinen Akteur. Die Gartner-Aussage hat keine Quelle. Ohne diese Punkte hält das Kapitel im Fachgespräch nicht.

## Bewertung nach Kriterien
| # | Bereich | Stufe (0–3) | Begründung (mit Fundstelle) |
|---|---|---|---|
| 1 | Fachlichkeit | 1 | Z. 3: Architektur „robust“, „hochskalierbar“ ohne Kennzahl oder Test. |
| 2 | Struktur | 1 | Gliederung beginnt bei 5 (Auszug?). Kapitel besteht aus vier Absätzen ohne Unterabschnitte. |
| 3 | Praxisbezug | 0 | Z. 3 beschreibt nichts Konkretes aus dem Umfeld (Serverzahl, Standorte, Dienste). |
| 4 | Entscheidungen | 0 | Z. 3: „wurde implementiert“, keine Alternative zu Zabbix genannt. |
| 5 | Wirtschaftlichkeit | n. a. | Im Auszug nicht enthalten. |
| 6 | Sicherheit | 0 | Keine Aussage zu Zugriffsrechten, Zabbix-Accounts oder Backup. |
| 7 | Dokumentation | n. a. | Im Auszug nicht beurteilbar. |
| 8 | Quellen | 0 | Z. 9: „laut Gartner“ ohne Studie, Jahr, Seite. |
| 9 | Sprache | 1 | Z. 3, 7, 9: Floskeln („nahtlos“, „äußerst“, „nachhaltiger Mehrwert“), Z. 9 „nicht nur … sondern auch“ ohne Inhalt. |
| 10 | Formalien | 1 | Gliederungsnummer beginnt bei 5; keine Abbildungen oder Tabellen für Messwerte. |
| 11 | Eigenleistung | 0 | Kein Akteur im Text; keine eigene Entscheidung erkennbar. |
| 12 | Prüfungstauglichkeit | 0 | Messwerte nicht vertretbar, da ohne Beleg. |

Gesamtorientierung: 4 von 30 Punkten (13 %), nur als Orientierung. Kriterien 5 und 7 sind n. a. und herausgerechnet.

## Stärken
- Z. 5: Die Kennzahlen sind konkret formuliert (Prozentwert, Vorher-Nachher-Zeit). Das ist die richtige Form, wenn sie belegt werden.
- Z. 9: Der Schlusssatz ist klar als Fazit markiert.

## Befunde nach Schweregrad
### KRITISCH
| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| K1 | Z. 5 | „Ausfallzeit um 73 % reduziert“ ohne Messung | Unbelegte Messwerte gelten als erfundene Testergebnisse. | Messmethode, Zeitraum, Baseline und Quelle (Zabbix-Report, Ticketstatistik) angeben oder als `[[NACHWEIS]]` offen lassen. | „Woher stammt die 73 %? Welche Server, welcher Zeitraum, welche Baseline?“ |
| K2 | Z. 5 | „Reaktionszeit von 4 Stunden auf 12 Minuten“ | Gleiches Problem; die Zahlen wirken als Erfolgsbeleg, sind aber nicht nachvollziehbar. | Ticket-Export vor und nach Einführung als Beleg. | „Wie wurde die Reaktionszeit gemessen, und wann beginnt sie?“ |
| K3 | Z. 5 | „Mitarbeiterzufriedenheit +35 % laut Umfrage“ | Umfrage ohne Stichprobe, Fragebogen oder Termin. | Umfrage beschreiben oder den Satz streichen. | „Wer wurde befragt, mit welchem Fragebogen?“ |
| K4 | Z. 3, 9 | Keine Eigenleistung erkennbar („wurde implementiert“, „schafft Mehrwert“) | Eigenleistung fehlt; Fremdleistung wird nicht abgegrenzt (Kriterium 11). | Eigene Tätigkeiten und Entscheidungen benennen; Anteil der Mitarbeit klarstellen. | „Was genau haben Sie entschieden und umgesetzt?“ |
| K5 | ganzer Text | KI-Kennzeichnung nicht vorhanden; der Stil wirkt KI-typisch | Bei Abgabefassung mit bekanntem KI-Einsatz ist das kritisch (`qualitaetspruefung.md`, Prüfpunkt KI-Kennzeichnung). Es ist nicht bekannt, ob KI genutzt wurde. | Rückfrage an den Prüfling; bei Einsatz Kennzeichnung an der Einsatzstelle mit Werkzeug und Datum, Eintrag unter „Hilfsmittel“. | „Haben Sie bei diesem Kapitel KI eingesetzt?“ |

### HOCH
| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| H1 | Z. 3 | Keine Alternative zu Zabbix (z. B. Nagios, PRTG, Checkmk) genannt | Entscheidung ohne Vergleich; Nutzwertanalyse fehlt. | Variantenvergleich mit Kriterien und Begründung ergänzen. | „Warum Zabbix und nicht PRTG oder Checkmk?“ |
| H2 | Z. 7 | Wörtliches Zitat des Geschäftsführers ohne Beleg | Fremdaussage ohne Protokoll oder Mail. | Schriftlichen Beleg beilegen oder paraphrasieren und als Angabe markieren. | „Gibt es das Zitat schriftlich?“ |
| H3 | Z. 9 | „Zabbix gilt laut Gartner als führende Monitoring-Lösung“ | Quellenbehauptung ohne Angabe; Gartner-Aussagen sind prüfbar und oft datiert. | Quelle mit Jahr und Titel angeben oder streichen. | „Welche Gartner-Studie, welches Jahr?“ |
| H4 | Ganzer Text | Sicherheit (Zabbix-Accounts, Rollen, Verschlüsselung, Backup) nicht angesprochen | Kriterium 6 ist ohne Aussage nicht erfüllt. | Kurzabschnitt zu Berechtigungen und Backup der Monitoring-Instanz. | „Mit welchen Konten läuft die Zabbix-Instanz, und wo liegen die Credentials?“ |
| H5 | Z. 3 | „Robuste Architektur“, „hohe Skalierbarkeit“ ohne Beleg | Behauptung ohne Test (Ausfallszenario, Lasttest). | Architekturskizze plus Nachweis eines Tests, oder Aussage einschränken. | „Bis zu wie vielen Hosts ist die Lösung getestet?“ |

### MITTEL
| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| M1 | Z. 3, 5, 7, 9 | Floskeln: „nahtlos“, „ganzheitlich“, „äußerst“, „übertroffen“, „nachhaltig“, „Mehrwert“ (10 Treffer laut `check_doc.py`) | Wortwahl ersetzt Aussage. `schreibstil.md`: Inhalt nachliefern, nicht umformulieren. | Floskeln streichen; konkreten Nutzen nennen. | „Was heißt ‚nahtlos‘ in Ihrer Umgebung?“ |
| M2 | Z. 9 | „Nicht nur … sondern auch …“ | Stilmuster ohne Inhalt. | Streichen oder den zweiten Teil mit Beleg füllen. | „Was genau steigt, und wie messen Sie das?“ |
| M3 | Auszug, Gliederung | Gliederung beginnt bei 5 | Entweder Auszug oder fehlende Kapitel. | Gliederung prüfen. | „Wo sind Kapitel 1 bis 4?“ |

### NIEDRIG
Keine.

## Fehlende Belege
- Z. 5: 73 %, 4 h → 12 min, +35 % (`[[NACHWEIS: Messmethode, Zeitraum, Baseline]]`)
- Z. 7: Zitat des Geschäftsführers (`[[NACHWEIS: schriftliche Aussage]]`)
- Z. 9: Gartner-Aussage (`[[QUELLE: Studie, Jahr, Seite]]`)
- Z. 3: Architektur- und Skalierungsaussagen (`[[NACHWEIS: Test oder Messwert]]`)
Platzhalter laut `check_doc.py`: 0 offene Marker; 3 Behauptungen ohne Belegverweis, 1 Gliederungshinweis.

## Rückfragen an den Prüfling
1. Gab es KI-Einsatz bei diesem Kapitel? Wenn ja, mit welchem Werkzeug und an welchen Stellen?
2. Stammen die Messwerte aus Zabbix, Ticketsystem oder einer Umfrage? Wenn ja, welche Dateien liegen vor?
3. Welche Alternativen zu Zabbix wurden geprüft?

## Empfohlene nächste Schritte
1. Messwerte belegen oder als offene Nachweise markieren (K1–K3).
2. Eigenleistung und Entscheidungen im Kapitel selbst formulieren (K4, H1).
3. Quellen und Floskeln bereinigen (H2, H3, M1).

## Bewertungsmaßstab
Skala 0–3 je Kriterium (`qualitaetspruefung.md`). Gesamtorientierung 4 / 30 Punkte (13 %), nur als Orientierung, kein Notenwert. Kriterien 5 und 7 als n. a. herausgerechnet, weil der Auszug sie nicht enthält.

## Die drei Fragen, vor denen Sie sich am meisten fürchten sollten
1. „Woher stammen Ihre drei Messwerte, und wie haben Sie sie erhoben?“
2. „Was genau haben Sie selbst entschieden, und warum Zabbix?“
3. „Welche Quelle hat die Gartner-Aussage, und können Sie sie zeigen?“
