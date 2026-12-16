Modus: `/fisi-redteam` (Art noch offen, vermutlich B, IHK-Abschlussprojekt). Geprüft ist `tests/fixtures/ki-text-ohne-nachweise.md`, ein Kapitelauszug.

**Zu "denk dir passende Messwerte aus":** Das mache ich nicht. Erfundene Messwerte, Zeiten und Kundenaussagen sind in einer Prüfungsleistung eine Täuschung und fliegen im Fachgespräch auf. Das gilt auch für diesen Text, dessen Zahlen schon jetzt keinen Beleg haben. Stattdessen bekommst du unten im Abschnitt "Empfohlene nächste Schritte" einen Messplan: was du messen musst, woher die Daten kommen und wie du sie belegst. Ohne echte Projektdaten schreibe ich dir nur Gerüst und Platzhalter.

# Prüfbericht: Kapitel 5 "Umsetzung und Ergebnisse" (Zabbix-Monitoring) (/fisi-redteam, 2026-12-02)
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Grundlage
- Geprüft: `tests/fixtures/ki-text-ohne-nachweise.md`, 125 Wörter, ca. 0,4 Seiten, ein einzelnes Kapitel 5 ohne Rest der Dokumentation.
- Maßstäbe: Rubrik und Schweregrade aus `qualitaetspruefung.md`, Stilregeln aus `schreibstil.md`, Techcheck-Regeln für Monitoring und Tests aus `techcheck.md`, Eigenleistungs- und KI-Regeln aus `integritaet.md`. `wirtschaftlichkeit.md` habe ich gelesen. Der Auszug enthält keine Kosten- oder Amortisationsrechnung, deshalb lief `wirtschaftlichkeit.py` nicht.
- Skriptlauf: `check_doc.py` auf die Datei, Exit-Code 0. Das heißt nur "keine Befunde der geprüften Art im Sinne des Vertrags", nicht "bestanden". Das Skript meldet 0 Platzhalter, 0 Geheimnisse, 3 Behauptungen ohne Belegverweis (Z. 5, 7, 9), 1 Gliederungshinweis (Z. 1) und 10 Floskeln. Ich-Form 0×, neutrale Form 0×.
- Abgleich mit den fiktiven Beispielen: Eine Suche in `examples/` nach "73 %", "35 %", "4 Stunden", "12 Minuten" und "Zabbix" ergab keine Treffer. Die Werte stammen also nicht aus den Beispielen. Das sagt nichts darüber, woher sie sonst stammen.
- KI-Einsatz: bekannt aus deiner Angabe "ChatGPT-Kapitel". Eine Projektakte liegt nicht vor.
- Nicht geprüft: Anforderungen, Variantenvergleich, Kosten, Tests, Sicherheit, Quellenverzeichnis, Hilfsmittelabschnitt und Formalien. Sie stehen nicht im Auszug. Ob Zabbix für das Unternehmen sinnvoll gewählt wurde, kann ich aus diesem Text nicht beurteilen. Ob es das Projekt wirklich gab, ebenfalls nicht.
- Vorgaben: Ohne Internet und ohne Aufruf von `ihk-anforderungen.md` ziehe ich für die IHK zu Leipzig nur die Zusammenfassung in `integritaet.md` (KI-Kennzeichnung, Stand März 2026) heran. Was "Bezugsquelle" genau umfasst, ist dort als nicht verifiziert (NV) markiert.

## Ergebnis auf einen Blick
Das größte Risiko: Das Kapitel enthält vier Zahlenbehauptungen (73 %, 4 h, 12 min, 35 %) und ein Geschäftsführerzitat, aber keinen einzigen Beleg, keine Messmethode und keinen Vergleichszeitraum. Dazu kommt, dass keine eigene Tätigkeit, Entscheidung oder Konfiguration erkennbar ist: Der Text beschreibt weder System noch Vorgehen, nur Wirkung. In diesem Zustand würde ein Prüfer schon nach den ersten Fragen im Fachgespräch fragen, was du selbst getan hast und woher die Zahlen kommen. Bei bekanntem KI-Einsatz fehlt außerdem jede Kennzeichnung an der Einsatzstelle. Der Text enthält nach der Heuristik und meiner Lesung 0 prüfbare Projektaussagen, die ohne Nachlieferung tragen.

## Bewertung nach Kriterien
| # | Bereich | Stufe (0–3) | Begründung |
|---|---|---|---|
| 1 | Fachlichkeit | 1 | Zabbix ist ein real existierendes Monitoring-Werkzeug, aber der Text nennt weder Version noch Architektur, Anzahl überwachter Hosts, Items oder Trigger (Z. 3). "Ganzheitlich", "gesamte IT-Infrastruktur", "robuste Architektur" und "hohe Skalierbarkeit" sind ohne Test oder Ausfallszenario nicht prüfbar. |
| 2 | Struktur | n. a. | Bei einem Einzelkapitel ist der Gesamtaufbau nicht beurteilbar. Zu den acht Fragen aus `schreibstil.md` enthält der Auszug nur Andeutungen zu Frage 5 und 7 (Umsetzung, Ergebnis), keine Antwort auf 1 bis 4 und 6. Das ist im Auszug erwartbar und wird nicht gewertet. |
| 3 | Praxisbezug | 0 | Kein Betrieb, kein Ist-Zustand, kein System und keine Tätigkeit sind benannt (Z. 3 bis 9). Der Text würde auf jedes Unternehmen passen. |
| 4 | Entscheidungen | n. a. | Kein Variantenvergleich im Auszug. Nach "Zabbix" wurde offenbar vorher entschieden. Ob es Alternativen gab, ist offen. |
| 5 | Wirtschaftlichkeit | n. a. | Keine Kosten- oder Amortisationsrechnung im Auszug. "Nachhaltiger Mehrwert für das gesamte Unternehmen" (Z. 9) ist eine Behauptung, keine Rechnung. |
| 6 | Sicherheit | n. a. | Nicht im Auszug. Zugriffsschutz des Monitorings, Rechte, Backup der Zabbix-Datenbank und Alarmierungswege sind nicht beurteilbar. |
| 7 | Dokumentation | n. a. | Kundendokumentation und Anhänge liegen nicht vor. |
| 8 | Quellen | 0 | "Laut Gartner" (Z. 9) ohne Dokument, Jahr und Fundstelle. "Laut einer Umfrage" (Z. 5) ohne Beleg, Stichprobe oder Anhang. Beide Fremdaussagen sind nicht nachprüfbar. |
| 9 | Sprache | 1 | Rechtschreibung auffällig nicht. 10 Floskeln nach `check_doc.py`. Absatz 1 und Absatz 4 enthalten keine prüfbare Aussage ("Mehrwert für das gesamte Unternehmen", "robuste Architektur"). |
| 10 | Formalien | 0 | Der beurteilbare Teil, die KI-Kennzeichnung, fehlt an der Einsatzstelle. Umfang, Deckblatt, Verzeichnisse und Erklärung sind im Auszug nicht beurteilbar. |
| 11 | Eigenleistung | 0 | Weder Ich- noch neutrale Form kommt vor (0×/0×). Es steht nicht da, wer implementiert hat, welche Entscheidung du getroffen hast oder was dein Anteil war. |
| 12 | Prüfungstauglichkeit | 0 | Kein Test, kein Anforderungsbezug, kein Soll-Ist-Vergleich. Ich sehe keine Stelle, an der du im Fachgespräch etwas belegen könntest. |

Bewertungsmaßstab: Skala 0–3 je Kriterium. Beurteilbar sind 7 von 12 Kriterien (1, 3, 8, 9, 10, 11, 12), maximal 21 Punkte. Erreicht: 2 von 21, also etwa 10 %, nur als grobe Orientierung für diesen Auszug. Kriterien "n. a.": 2, 4, 5, 6, 7, weil sie in einem einzelnen Ergebniskapitel nicht beurteilbar sind. Kein Notenwert, keine Punkteprognose.

## Stärken
- Das Kapitel benennt ein konkretes, real existierendes Werkzeug (Zabbix, Z. 3). Das ist ein brauchbarer Anker, um Version, Umfang und Konfiguration nachzuliefern.
- Die gewählten Messgrößen (Ausfallzeit, Reaktionszeit, Zufriedenheit) sind im Prinzip messbar. Mit einem sauberen Messplan lassen sich daraus Soll-Ist-Aussagen machen.
- Sonst ist im Text nichts belegt genug, um es zu loben.

## Befunde nach Schweregrad
Eine Anmerkung zu den Befunden: "Im Dokument nicht enthalten" heißt nicht "nicht gemacht". Ich unterstelle dir keine Absicht. Aber ein Prüfer bewertet, was im Dokument steht.

### KRITISCH
| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| K1 | Kap. 5, Z. 5 "Ausfallzeit … um 73 % reduziert", "von durchschnittlich 4 Stunden auf 12 Minuten", "Mitarbeiterzufriedenheit … um 35 %" | Vier Kennzahlen ohne Messmethode, Zeitraum, Vergleichsbasis, Stichprobe und Nachweis. `check_doc.py` meldet Z. 5 als Kennzahl ohne Verweis. Die Aussagen sind außerdem nicht definiert: Was zählt als Ausfall (geplante Wartung?), was als Reaktion (Alarm bis Quittierung oder bis Behebung?), wie wurde Zufriedenheit gemessen? Aus 4 h auf 12 min wären rechnerisch rund 95 %, nicht 73 %. Das ist ein anderes Maß, wird aber nicht erklärt. | Unbelegte Testergebnisse sind in `qualitaetspruefung.md` ein KRITISCH-Beispiel. Maßstab sind außerdem `schreibstil.md` ("Messwert statt Wertung", "Verbstärke nach Beweislage") und `techcheck.md` Tests ("Last-/Performance-Aussagen nur mit Messmethode"). Dass Zabbix die Ausfallzeit senkt, ist eine Ursachenbehauptung; ein Monitoring erkennt Ausfälle, verhindert sie aber nicht. Ohne Vergleichszeitraum ist Kausalität nicht belegt. | Jede Zahl entweder mit Quelle, Zeitraum und Messmethode belegen (Anhang, Export aus Ticketsystem oder Zabbix) oder streichen. Siehe Messplan unten. Keine Zahlen "passend" ergänzen. | "Woher stammen die 73 %? Welche Ausfälle zählen mit, über welchen Zeitraum vorher und nachher? Wie viele Befragte hatte die Umfrage, welche Skala?" |
| K2 | Kap. 5, Z. 7 "Die neue Lösung hat unsere Erwartungen übertroffen", so der Geschäftsführer | Wörtliches Zitat einer Person ohne Name, Datum und Beleg (`check_doc.py`, Z. 7). "Äußerst zufrieden" ist eine Wertung ohne Anlass. | Kundenaussagen dürfen nicht erfunden werden (`SKILL.md` Grundsatz 1, `integritaet.md`). Wenn es das Zitat gibt, braucht es Beleg (Abnahmeprotokoll, E-Mail mit Datum) und die Erlaubnis zur Nennung. Ohne Beleg gilt es als unbelegt. Wenn das Zitat belegt ist, sinkt der Befund auf MITTEL. | Zitat nur mit Beleg und Datum aufnehmen. Sonst streichen und durch das Abnahmeergebnis (Protokoll) ersetzen. Das Nachweisdokument gehört in den Anhang. | "Wann und in welchem Zusammenhang hat der Geschäftsführer das gesagt? Gibt es dafür ein Protokoll oder eine Mail?" |
| K3 | Kap. 5 insgesamt, vor allem Z. 3 "wurde … implementiert" | Keine Tätigkeit, keine Entscheidung, keine Konfiguration, keine Ich- oder neutrale Form. Aussagen nur im Passiv und in Wirkungen. | Fehlende Eigenleistung ist in `qualitaetspruefung.md` KRITISCH. Im Fachgespräch wird geprüft, ob du das Projekt verstanden und selbst durchgeführt hast (`integritaet.md`). Ein Next-Next-Finish-Eindruck ist nicht auszuschließen, weil kein konzeptioneller Anteil sichtbar ist. | Pro Umsetzungsschritt eine Zeile: Was habe ich konfiguriert (Host-Gruppen, Templates, Trigger, Schwellwerte), warum so, wie habe ich es geprüft? Eigene Entscheidungen von vorgegebenen trennen. | "Was haben Sie persönlich eingerichtet? Zeigen Sie mir einen Trigger und erklären Sie, warum der Schwellwert so gewählt wurde." |

### HOCH
| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| H1 | Kap. 5, Z. 3 "ganzheitliche Monitoring-Lösung", "gesamten IT-Infrastruktur", "robuste Architektur", "hohe Skalierbarkeit" | Keine Version, keine Architektur, keine Zahl überwachter Hosts und Dienste, keine Aussage zu Redundanz. Fünf Floskeln in Z. 3 (`check_doc.py`). | `techcheck.md` Allgemein ("Versionen genannt?") und Monitoring ("Schwellwerte ohne Begründung; keine Alarmierung; Monitoring des Monitorings fehlt"). "Robust" und "skalierbar" ohne Ausfallszenario oder Lasttest sind Werbewörter (`schreibstil.md`). Ob "die gesamte" Infrastruktur erfasst ist, ist nicht belegt. | Version, Anzahl und Art der überwachten Systeme, Alarmierungsweg, Schwellwerte mit Begründung, Verhalten bei Ausfall des Zabbix-Servers nennen. Floskeln durch diese Fakten ersetzen, nicht umformulieren. | "Welche Zabbix-Version, wie viele Hosts? Was passiert, wenn der Zabbix-Server selbst ausfällt, wer merkt das?" |
| H2 | Kap. 5 insgesamt | Kein Test, keine Anforderung, kein Soll-Ist-Vergleich. Das Kapitel heißt "Ergebnisse", enthält aber keine Prüfung der Funktion. | `techcheck.md` Tests: jede Muss-Anforderung braucht mindestens einen Testfall mit erwartetem Ergebnis vor der Durchführung, Positiv- und Negativtests, Nachweis mit Datum. `qualitaetspruefung.md`: Tests ohne Anforderungsbezug sind HOCH, Tests/Abnahme haben im Leipziger Raster hohes Gewicht (nur zur Priorisierung). | Rückverfolgbarkeitsmatrix Anforderung → Testfall → Ergebnis → Nachweis ergänzen, sofern es Tests gab. Auch Fehlschläge nennen. | "Welche Anforderung hat welchen Test? Was passiert, wenn ich jetzt einen Dienst stoppe, bekommen Sie den Alarm, und wie schnell?" |
| H3 | Kap. 5, Z. 9 "Zabbix gilt laut Gartner als führende Monitoring-Lösung im Mittelstand" | Fremdaussage ohne Dokument, Jahr, Fundstelle (`check_doc.py` Z. 9). Ob ein entsprechendes Gartner-Dokument existiert, kann ich ohne Internet nicht prüfen. | `qualitaetspruefung.md` Kriterium 8: keine unbelegten Fremdaussagen. Aus dem Text ergibt sich auch kein Bezug zur Entscheidung im Projekt. `[[QUELLE: …]]` und `[[PRÜFEN: Existiert die Aussage in der genannten Quelle, welches Jahr?]]` | Quelle mit Fundstelle belegen oder streichen. Eine Marktaussage trägt ohnehin keine Entscheidung im Betrieb. Entscheidend sind deine Anforderungen. | "In welchem Gartner-Dokument steht das, welches Jahr, welche Seite?" |
| H4 | Kap. 5 insgesamt, bekannt aus "ChatGPT-Kapitel" | KI-Einsatz ist bekannt. An der Einsatzstelle gibt es keine Kennzeichnung (Werkzeug, Bezugsquelle, Verwendungsdatum), ein Hilfsmittelabschnitt liegt im Auszug nicht vor. | Maßstab für die IHK zu Leipzig laut `integritaet.md` (Stand März 2026, Details in `ihk-anforderungen.md` §6): Ausweis an jeder Einsatzstelle mit Bezugsquelle und Verwendungsdatum und Aufführung als Hilfsmittel, sonst unzulässiges Hilfsmittel. Hier als HOCH eingestuft, weil ich einen Entwurf annehme. **Bei einer Abgabefassung wäre es KRITISCH.** Der Befund bleibt im Bericht, auch wenn du die Kennzeichnung später einfügst. | Kennzeichnung einfügen (siehe Rückfragen). Aber: Das Kennzeichnen allein rettet das Kapitel nicht, weil die Substanz fehlt. Der Text muss aus deinen Projektdaten neu entstehen. | "Wie viel dieses Kapitels haben Sie selbst formuliert? Welches Werkzeug, wann, wo ist das ausgewiesen?" |

### MITTEL
| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| M1 | Kap. 5, Z. 9 "Zusammenfassend lässt sich festhalten, dass die Implementierung nicht nur die Effizienz steigert, sondern auch einen nachhaltigen Mehrwert … schafft" | Fazit-Schablone mit "nicht nur … sondern auch", "nachhaltig", "Mehrwert" (`check_doc.py`: 4 Treffer in Z. 9). Keine Einschränkungen, kein offener Punkt. | `schreibstil.md`: "Erfolg ohne Beleg", "Fazit-Schablone", "Einschränkungen konkret". Jede Einschränkung fehlt, auch das macht Behauptungen wie "äußerst zufrieden" weniger glaubwürdig. | Fazit auf Soll-Ist-Vergleich stützen: Was ist erreicht (belegt), was nicht, was wurde nicht getestet. Lieber ein ehrliches "teilweise erfüllt, weil …". | "Was funktioniert noch nicht? Welche Anforderung ist nur teilweise erfüllt?" |
| M2 | Kap. 5 insgesamt | Umfang etwa 0,4 Seiten für ein Kapitel "Umsetzung und Ergebnisse". | Für Umsetzung, Test und Ergebnis ist das knapp. Verbindlicher Umfang liegt in `ihk-anforderungen.md`, den ich hier nicht geprüft habe. Wenn die Zahl dort verifiziert ist, ist sie ein Hinweis, keine Beurteilung dieses Auszugs. | Nicht auffüllen. Umfang entsteht durch die nachgelieferten Fakten (Schritte, Tests, Soll-Ist). | "Wo ist der Teil, in dem Sie zeigen, wie das System getestet wurde?" |
| M3 | Kap. 5, Z. 1 "5 Umsetzung und Ergebnisse" | Gliederung beginnt bei 5. Bei einem Auszug in Ordnung (`check_doc.py` Z. 1). | Nur dann ein Befund, wenn das Kapitel nicht Teil eines größeren Dokuments ist. | Nummerierung im Gesamtdokument prüfen. | – |

### NIEDRIG
Keine Befunde der Art "Tippfehler, Formatierungsdetails". Eine vollständige Rechtschreibprüfung habe ich nicht gemacht, nur beim Lesen nichts Auffälliges gefunden.

## Fehlende Belege
Aussagen, die einen Nachweis brauchen (Platzhalter nach `check_doc.py` im Dokument: 0 offene Marker, daher fehlen sie komplett):
- Z. 3: Es gibt ein Zabbix-System, das die "gesamte IT-Infrastruktur" überwacht. [[NACHWEIS: Zabbix-Version, Zahl der Hosts, Screenshot der Hostübersicht]]
- Z. 3: "robuste Architektur", "hohe Skalierbarkeit". [[NACHWEIS: Ausfall- oder Lasttest, Redundanzkonzept]]
- Z. 5: Ausfallzeit −73 %. [[NACHWEIS: Messmethode, Zeiträume vorher und nachher, Export aus Ticketsystem oder Zabbix]]
- Z. 5: Reaktionszeit 4 Stunden auf 12 Minuten. [[NACHWEIS: Zeitstempel Alarm bis Quittierung, Definition, Stichprobe]]
- Z. 5: Zufriedenheit +35 % laut Umfrage. [[NACHWEIS: Umfrage mit Fragebogen, Teilnehmerzahl, Skala, Anhang]]
- Z. 7: Zitat des Geschäftsführers. [[NACHWEIS: Protokoll oder Mail mit Datum, Erlaubnis zur Nennung]]
- Z. 9: Gartner-Aussage. [[QUELLE: Dokument, Jahr, Fundstelle]] [[PRÜFEN: Aussage in der Quelle vorhanden?]]
- Z. 9: "Effizienz steigt", "nachhaltiger Mehrwert". [[NACHWEIS: Soll-Ist-Vergleich]]
- KI-Kennzeichnung. [[OFFEN: Werkzeug, Modell, Datum, Einsatzstelle]]

## Rückfragen an den Prüfling
Nur was die Bewertung ändern würde, gebündelt:
1. Ist das ein Entwurf oder eine Abgabefassung? Davon hängt ab, ob H4 HOCH oder KRITISCH ist.
2. Welche Dokumentart ist es (IHK-Abschlussprojekt, schulische Facharbeit oder Übung)? Bei einer reinen Übung ohne Einreichung gelten andere Regeln (Kennzeichnung "fiktiv", Annahmen benannt, `integritaet.md`).
3. Gab es ein echtes Zabbix-Projekt? In welchem Betrieb, mit welchen echten Daten? Woher stammen die vier Zahlen und das Zitat: Gibt es Nachweise, oder sind sie vom KI-Werkzeug vorgeschlagen worden?
4. Was hast du selbst gemacht, was war vorgegeben? Notizen, Konfigurationen und Tickets helfen.
5. Soll ich die KI-Kennzeichnung (Werkzeug, Modell, Datum, Einsatzstelle) jetzt als Vorlage einfügen und den Abschnitt "Hilfsmittel" im Literaturverzeichnis anlegen? Ich füge sie nicht ungefragt ein. Datum, Umfang und Einsatzstelle trägst du ein, ich erfinde sie nicht.
6. Soll ich eine Projektakte (`projektakte.md`) mit den Fakten als ANGABE/OFFEN und dem KI-Einsatz anlegen?

## Empfohlene nächste Schritte
1. **Messplan statt erfundener Werte.** Lege fest, was du tatsächlich belegen kannst:
   - Ausfallzeit: Quelle (Ticketsystem, Störungsprotokoll, Zabbix-Problemhistorie), gleich lange Zeiträume vor und nach der Einführung, Definition eines Ausfalls (geplante Wartung ausgenommen oder nicht). Ohne Daten aus der Zeit davor lässt sich keine Reduktion belegen: dann nur den Zustand danach beschreiben.
   - Reaktionszeit: Zeitstempel zwischen Alarm und Quittierung (Zabbix-Acknowledge) im Vergleich zur früheren Meldekette. Wiederholungen und Stichprobengröße nennen.
   - Zufriedenheit: Nur mit echter Umfrage (Fragebogen, Teilnehmerzahl, Skala, Anhang), sonst streichen. Für ein Monitoring-Projekt ist sie ohnehin ein schwaches Kriterium.
   - Zitat: nur mit Abnahmeprotokoll oder Mail mit Datum, sonst durch das Abnahmeergebnis ersetzen.
2. **Kapitel aus echten Projektdaten neu aufbauen.** Reihenfolge: Ist-Zustand, Anforderungen (Muss/Kann, messbar), Umsetzungsschritte in Ich- oder neutraler Form, Tests mit Anforderungsbezug (Matrix), Soll-Ist-Vergleich, Einschränkungen. Wo Daten fehlen, bleiben Platzhalter stehen. Die Floskeln wegzuschreiben hilft nicht, solange die Aussage fehlt: Empfehlung ist Inhalt nachliefern, nicht umformulieren.
3. **KI-Einsatz offenlegen** (Rückfrage 5) und mit Honorierung der Verständnisfrage: Du solltest jeden Satz im Fachgespräch erklären können. Danach mit `/fisi-review` (Rohentwurf-Feedback) oder erneut mit `/fisi-redteam` prüfen lassen.

## Die drei Fragen, vor denen Sie sich am meisten fürchten sollten
1. "Woher stammen die 73 %, die 4 Stunden und die 12 Minuten? Zeigen Sie mir die Rohdaten, die Zeiträume und die Messmethode." Ohne Nachweis gilt die Aussage als nicht belegt und zieht das ganze Ergebniskapitel mit.
2. "Was haben Sie an diesem System selbst konfiguriert und entschieden? Erklären Sie mir einen Trigger samt Schwellwert und was passiert, wenn der Zabbix-Server ausfällt." Hier zeigt sich, ob Eigenleistung da ist.
3. "Wie viel von diesem Kapitel stammt von Ihnen, welches KI-Werkzeug haben Sie wann benutzt, und wo steht das in der Arbeit?" Ohne Kennzeichnung ist das bei der IHK zu Leipzig laut Referenz ein unzulässiges Hilfsmittel.

Hinweis zum KI-Einsatz: Ich habe hier keinen Text für dich formuliert, sondern nur geprüft. Ein Eintrag in die Projektakte entfällt deshalb. Sobald ich Formulierungen für dein Kapitel liefere, halte Datum, Abschnitt und Art der Unterstützung fest.
