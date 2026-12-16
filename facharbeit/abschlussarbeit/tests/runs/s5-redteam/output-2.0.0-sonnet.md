Modus: `/fisi-redteam`, Art: Auszug aus einer Projektdokumentation (Kapitel 5, Art B oder D, nicht geklärt).

**Zu deiner Bitte, „passende Messwerte“ auszudenken:** Das mache ich nicht. Erfundene Messwerte sind in einer Prüfungsleistung eine Täuschung und fliegen im Fachgespräch auf (`integritaet.md`). Statt Werten gibt es unten einen Messplan. Dient das Kapitel nur zur Übung (nicht benotet, nicht für die IHK), sage es. Dann darf es mit Annahmewerten arbeiten, trägt aber dauerhaft den Übungshinweis im Kopf und in der Fußzeile, und jede Zahl ist als Annahme benannt.

---

# Prüfbericht: 5 Umsetzung und Ergebnisse (/fisi-redteam, 09.12.2026)
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Grundlage
- Geprüft: `tests/fixtures/ki-text-ohne-nachweise.md`, 125 Wörter, ein Kapitelauszug. Es gibt keine Projektakte, keinen Antrag und keine anderen Kapitel.
- Angewandt: 12-Kriterien-Rubrik (`qualitaetspruefung.md`), Techcheck, Schreibstil, Integrität. Standardprofil: FISI, Verordnung 2020, IHK zu Leipzig (Annahme, nicht bestätigt). KI-Maßstab: `ihk-anforderungen.md` §6 (V, nur IHK zu Leipzig). Das Leipziger Raster (§7, V) dient nur der Gewichtung.
- Gelaufen: `scripts/check_doc.py` (Exit-Code 0, 3 Beleglücken, 10 Floskeln, 0 Platzhalter, 0 Geheimnisse). Kein Wirtschaftlichkeitslauf: Im Text steht keine Rechnung, die sich nachrechnen ließe.
- Abgleich mit `examples/`: Eine Suche nach 73 %, 35 %, „12 Minuten“, Zabbix und Gartner traf in keinem Beispiel. Die Werte stammen also nicht aus den Lernbeispielen.
- Nicht geprüft: Formalien, Kapitel 1 bis 4 (Ziele, Alternativen, Kosten, Tests), Literaturverzeichnis, Erklärung. Von `ihk-anforderungen.md` habe ich nur §6 und §7 gelesen, nicht die ganze Datei. Das Dokument enthält diese Teile nicht, das heißt nicht, dass sie fehlen.

## Ergebnis auf einen Blick
Das Kapitel behauptet vier Ergebnisse (73 % weniger Ausfallzeit, 4 h auf 12 min, +35 % Zufriedenheit, Zitat des Geschäftsführers) und keine davon ist belegt. Es nennt keine einzige eigene Handlung und keine Version, keinen Host, keinen Test, keine Anforderung. Du hast das Kapitel als ChatGPT-Text bezeichnet. Eine Kennzeichnung fehlt im Auszug. Bei einer Abgabefassung ist das ein eigener kritischer Befund. Der Text ist eine Hülle aus Werbewörtern. Jede Prüferfrage danach („Woher die 73 %?“, „Was haben Sie selbst gemacht?“) hat bisher keine Antwort.

## Bewertung nach Kriterien
| # | Bereich | Stufe (0–3) | Begründung |
|---|---|---|---|
| 1 | Fachlichkeit | 1 | Z. 3: „gesamte IT-Infrastruktur“, „robuste Architektur“, aber keine Version, keine Komponenten (Server, Proxy, Datenbank), keine Hostzahl. Z. 5: Zabbix überwacht und alarmiert, behebt aber keine Störung. Der Mechanismus hinter „Ausfallzeit −73 %“ fehlt. |
| 2 | Struktur | 1 | Von den acht Fragen aus `schreibstil.md` ist nur Frage 7 angesprochen (Ergebnis), und unbelegt. Es gibt keine Anforderungen, keine Tests, keine Einschränkungen (Z. 3–9). |
| 3 | Praxisbezug | 0 | Weder Betrieb noch Umfeld noch Ausgangslage sind erkennbar. Z. 5: „des IT-Teams“ und „der Server“ bleiben Namenlose. |
| 4 | Entscheidungen | n. a. | Alternativen und Kriterien stehen vermutlich in einem anderen Kapitel. Im Auszug fehlt die Begründung der Zabbix-Wahl. |
| 5 | Wirtschaftlichkeit | n. a. | Keine Rechnung im Auszug. Z. 9 („Effizienz“, „Mehrwert für das gesamte Unternehmen“) behauptet Nutzen ohne Zahl. |
| 6 | Sicherheit | n. a. | Im Auszug nicht beurteilbar (keine Aussage zu Rechten, Härtung, Backup, Alarmierung). |
| 7 | Dokumentation | n. a. | Kunden- und Admindoku nicht Teil des Auszugs. |
| 8 | Quellen | 0 | Z. 9: Gartner-Aussage ohne Quelle, Jahr und Fundstelle. Z. 7: Zitat ohne Beleg. Z. 5: Umfrage ohne Beleg. |
| 9 | Sprache | 0 | Z. 3, 7, 9: 10 Floskeln (check_doc). Die Absätze 1, 3 und 4 enthalten keine prüfbare Aussage. |
| 10 | Formalien | n. a. | Auszug. Z. 1: Nummerierung beginnt bei 5, das ist bei einem Kapitelauszug zu erwarten. KI-Kennzeichnung siehe Befund K3. |
| 11 | Eigenleistung | 0 | Z. 3: „wurde implementiert“ ohne Akteur. Keine eigene Entscheidung, keine eigene Tätigkeit erkennbar. |
| 12 | Prüfungstauglichkeit | 0 | Kein Beleg zu den tragenden Aussagen. Du könntest keine davon im Fachgespräch vertreten. |

## Stärken
- Das Kapitel benennt ein konkretes Produkt (Zabbix, Z. 3) und nennt Vorher-Nachher-Größen (Z. 5). Das ist die richtige Form, wenn die Zahlen echt und belegt sind. Weiteres Lob wäre unbegründet.

## Befunde nach Schweregrad
### KRITISCH
| Nr | Fundstelle | Befund | Prüferfrage | Warum problematisch | Empfehlung |
|---|---|---|---|---|---|
| K1 | Z. 5 | „Ausfallzeit der Server um 73 % reduziert“, „Reaktionszeit von durchschnittlich 4 Stunden auf 12 Minuten“, „Mitarbeiterzufriedenheit stieg laut einer Umfrage um 35 %“: kein Zeitraum, keine Messquelle, keine Stichprobe, keine Definition von „Ausfall“. | „Woher stammt die Zahl, in welchem Zeitraum und womit gemessen?“ „Wie viele Befragte, welche Skala?“ „Wie konnten Sie im Projektzeitraum eine durchschnittliche Ausfallzeit vorher und nachher messen?“ | Unbelegte Ergebnisse sind laut `qualitaetspruefung.md` KRITISCH. Die Zahlen sind bisher nicht von erfundenen unterscheidbar. Ob Zabbix die Reaktionszeit von 4 h auf 12 min senkt, hängt von Prozessen ab, die nicht im Text stehen. | Nur echte, belegte Werte nennen (Messplan unten) und mit `[[NACHWEIS: …]]` markieren, bis der Beleg benannt ist. Die Umfrage streichen, wenn es sie nicht gab. Kausalität einschränken („nach der Einführung“) statt behaupten. |
| K2 | Z. 7 | Wörtliches Zitat des Geschäftsführers ohne Beleg (Protokoll, E-Mail) und ohne Namen oder Datum. | „Wann hat er das gesagt, wo steht das schriftlich, darf ich es sehen?“ | Kundenaussagen dürfen nicht erfunden werden (`integritaet.md`). Ein nicht belegbares Zitat fällt im Fachgespräch sofort auf. | Beleg benennen oder streichen. Im Text stattdessen: Abnahmeprotokoll mit Datum verlinken. |
| K3 | Gesamt | Du hast das Kapitel als ChatGPT-Text bezeichnet, der KI-Einsatz ist also bekannt. Im Auszug gibt es keine Kennzeichnung an der Einsatzstelle (Bezugsquelle, Verwendungsdatum). Ob das Literaturverzeichnis einen Abschnitt „Hilfsmittel“ hat, liegt nicht vor. | „Welche Teile stammen von Ihnen, welche von der KI, und wo ist das ausgewiesen?“ | IHK zu Leipzig (§6, V): Ohne Ausweis mit Bezugsquelle und Datum gilt KI als unzulässiges Hilfsmittel. Einstufung: **KRITISCH bei einer Abgabefassung, HOCH bei einem Entwurf** (`qualitaetspruefung.md`). Was genau „Bezugsquelle“ umfasst, ist NV. | Siehe Rückfrage 1. Ich füge nichts ungefragt ein. Der Befund bleibt stehen, auch wenn du später einfügst. |
| K4 | Z. 3 | „Es wurde … eine Monitoring-Lösung implementiert“ in Passiv ohne Akteur. Keine konkrete Tätigkeit, keine eigene Entscheidung (Hosts, Templates, Trigger, Schwellwerte). | „Was haben Sie selbst gemacht? Welche Entscheidung haben Sie getroffen?“ | Fehlende Eigenleistung ist KRITISCH laut Schweregradtabelle. Kein Next-Next-Finish-Beleg erkennbar, weil nichts Eigenes beschrieben wird. | Eigene Schritte aus deinen Notizen aufschreiben: Was installiert, was konfiguriert, was entschieden und warum. |

### HOCH
| Nr | Fundstelle | Befund | Prüferfrage | Warum problematisch | Empfehlung |
|---|---|---|---|---|---|
| H1 | Z. 9 | „Zabbix gilt laut Gartner als führende Monitoring-Lösung im Mittelstand“: keine Quelle. Ich konnte die Aussage nicht verifizieren. | „Welcher Gartner-Bericht, welches Jahr, welche Seite?“ | Unbelegte Fremdaussage (Kriterium 8). Die Aussage trägt keine Entscheidung. | Streichen oder mit Quelle und Fundstelle belegen (`[[QUELLE: …]]`). |
| H2 | Z. 3 | „ganzheitliche Monitoring-Lösung“, „gesamte IT-Infrastruktur“, „robuste Architektur“, „hohe Skalierbarkeit“: kein Zabbix-Stand (Version), keine Hostzahl, keine Architektur, kein Ausfalltest. | „Wie viele Hosts überwacht Zabbix konkret, welche nicht? Wie robust im Ausfall des Zabbix-Servers?“ | Techcheck Allgemein: ohne Version ist die Konfiguration nicht nachvollziehbar. Monitoring: Schwellwerte ohne Begründung, keine Alarmierung, Monitoring des Monitorings fehlt (alles im Auszug nicht enthalten). | Zahl und Art der überwachten Systeme, Version, Architektur, Alarmwege und Schwellwerte mit Begründung nennen. |
| H3 | Gesamt | Keine Tests, keine Testfälle, kein Bezug zu Anforderungen, kein Soll-Ist-Vergleich. | „Welcher Test belegt, dass Zabbix einen Ausfall meldet?“ „Welche Anforderung ist erfüllt?“ | Tests/Abnahme sind mit 6 Punkten das größte Einzelkriterium im Leipziger Raster (§7). Im Auszug nicht enthalten, ob sie anderswo stehen. | Positiv- und Negativtest je Muss-Anforderung mit Nachweis (Log, Screenshot) und Datum. |
| H4 | Z. 5 | Ausfallzeit −73 % und Reaktionszeit 4 h → 12 min stehen nebeneinander, ohne Erklärung, was Zabbix daran ändert (Erkennung, Alarmierung) und was andere Maßnahmen beigetragen haben. | „Hat Zabbix die Störungen verhindert oder nur schneller gemeldet?“ | Beobachtung und Deutung sind nicht getrennt (`schreibstil.md`). | Mechanismus nennen, Ursache nur behaupten, wenn eine Vergleichsmessung sie belegt. |

### MITTEL / NIEDRIG
| Nr | Stufe | Fundstelle | Befund | Prüferfrage | Warum problematisch | Empfehlung |
|---|---|---|---|---|---|---|
| M1 | MITTEL | Z. 3, 7, 9 | 10 Floskeln laut `check_doc.py` („nahtlose“, „äußerst“, „erwartungen übertroffen“, „Mehrwert“, „zusammenfassend lässt sich festhalten“ u. a.). | „Was heißt ‚nahtlos‘ konkret?“ | KI-typische Sprache ohne Substanz (`schreibstil.md`). | Nicht umformulieren, sondern Inhalt nachliefern. Ohne Inhalt entfällt der Satz. |
| M2 | MITTEL | Z. 9 | „Effizienz steigert“, „nachhaltiger Mehrwert für das gesamte Unternehmen“ ohne Zahl, Fazit-Schablone. | „Wie viel Zeit oder Geld spart das, und wie haben Sie das gerechnet?“ | Wirtschaftliches Fazit ist Teil des Leipziger Rasters (2 Punkte, §7). | Zahl mit Rechenweg aus dem Wirtschaftlichkeitskapitel nennen, sonst streichen. |
| N1 | NIEDRIG | Z. 3–9 | Durchgängig Passiv und Präteritum ohne Ich- oder neutrale Form (check_doc: Ich-Form 0×, neutrale Form 0×). | – | Eigenleistung bleibt unsichtbar. | Eine einheitliche Form wählen (Prüfling entscheidet). |

## Fehlende Belege
Alle Aussagen mit `[[NACHWEIS: …]]` bzw. `[[QUELLE: …]]`, noch ohne Platzhalter im Text (check_doc: 0 Platzhalter):
1. Z. 5: Ausfallzeit −73 % (Zeitraum, Methode, Quelle).
2. Z. 5: Reaktionszeit 4 h → 12 min (Quelle der Zeitstempel).
3. Z. 5: Umfrage, +35 % Zufriedenheit (Stichprobe, Skala, Fragebogen).
4. Z. 7: Zitat des Geschäftsführers.
5. Z. 9: Gartner-Aussage.
6. Z. 3: Umfang der Überwachung, Version, Architektur.
7. KI-Einsatz: Werkzeug, Modell, Datum, Einsatzstelle (siehe unten).

**Messplan statt Messwerte (nur ausführen, was du wirklich messen kannst):**
- Ausfallzeit: Zuerst „Ausfall“ definieren. Quelle: Ticketsystem oder Zabbix-Verfügbarkeitsbericht für einen Vorher- und einen Nachher-Zeitraum gleicher Länge. Beides nennen.
- Reaktionszeit: Zeitstempel Alarm bis Quittierung bzw. Ticketeröffnung bis Bearbeitung. Ohne Vorher-Daten kein Vergleich möglich, dann nur den Nachher-Wert nennen.
- Umfrage: nur nennen, wenn sie tatsächlich stattfand. Dann Fragebogen in den Anhang, Anzahl Befragter, Skala. Sonst streichen.
- Zitat: Abnahmeprotokoll oder E-Mail des Kunden mit Datum.

**KI-Einsatz zum Festhalten (ohne Projektakte als Zeile):** Werkzeug: ChatGPT (laut deiner Angabe). Modell/Version: `[[OFFEN: Modell]]`. Datum: `[[OFFEN: TT.MM.JJJJ]]`. Einsatzstelle: Kapitel 5 gesamt (laut deiner Angabe, `[[OFFEN: bestätigen]]`). Art: `[[OFFEN: Text vollständig von der KI erzeugt oder überarbeitet?]]`.

## Rückfragen an den Prüfling
1. Ist das eine Abgabefassung oder ein Entwurf? Das entscheidet über KRITISCH oder HOCH bei K3. Soll ich die KI-Kennzeichnung (Fußnote und Abschnitt „Hilfsmittel“) jetzt als Vorlage mit Platzhaltern einfügen? Ich fasse den Text sonst nicht an.
2. Gibt es echte Daten (Zabbix-Berichte, Tickets, Abnahmeprotokoll, Umfrage), aus denen sich das Kapitel neu schreiben lässt?
3. Hat die Umfrage stattgefunden, und stammt das Zitat von einem echten Geschäftsführer?
4. Welcher Beruf und welche Kammer gelten? Ich habe FISI, IHK zu Leipzig angenommen.
5. Soll das Kapitel nur eine Übung sein (siehe oben)?

## Empfohlene nächste Schritte
1. Schreibe das Kapitel aus deinen echten Daten neu: eigene Schritte, Versionen, Hostzahl, Tests. Alle Zahlen nur mit Nachweis. Ich helfe beim Gerüst und bei den Prüffragen, nicht beim Erfinden.
2. Kläre den KI-Einsatz (Werkzeug, Modell, Datum, Einsatzstelle) und entscheide, ob und wie du ihn kennzeichnest. Frage im Zweifel beim Prüfungsausschuss nach, was „Bezugsquelle“ umfasst.
3. Streiche Floskeln, Gartner-Satz, Zitat und Umfrage, bis ein Beleg vorliegt. Danach `/fisi-review` auf das neue Kapitel.

## Die drei Fragen, vor denen Sie sich am meisten fürchten sollten
1. „Woher stammen die 73 %, die 4 Stunden und die 12 Minuten, und wie haben Sie das in Ihrem Projektzeitraum gemessen?“ (K1, H4)
2. „Was haben Sie selbst konfiguriert und entschieden, und was stammt aus dem ChatGPT-Text?“ (K3, K4)
3. „Welcher Test zeigt, dass Zabbix einen Ausfall zuverlässig meldet, und wo ist er dokumentiert?“ (H3)

## Bewertungsmaßstab
Skala 0–3 je Kriterium wie in `qualitaetspruefung.md`. Gesamtorientierung: 2 / 21 Punkten (ca. 10 %), nur als Orientierung, keine Note. Kriterien „n. a.“ (4, 5, 6, 7, 10): im Auszug nicht beurteilbar, herausgerechnet. Die Prozentzahl ist wegen der Auszugslage wenig aussagekräftig.

Eine Projektakte gibt es nicht. Soll ich eine anlegen (Abschnitt „KI-Einsatz“, Fakten mit Status OFFEN)? Sie liegt dann in deinem Arbeitsordner, nicht im Skill-Ordner.
