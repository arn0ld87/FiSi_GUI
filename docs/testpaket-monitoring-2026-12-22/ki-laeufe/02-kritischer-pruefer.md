Der Skill ist nicht registriert, liegt aber im zusätzlichen Arbeitsverzeichnis. Ich lese ihn direkt dort.

Neben der Doku liegen dort auch ein Antrag, eine Akte und Rechengrundlagen. Die beziehe ich in den Abgleich ein.

Im Verlauf steht ein früherer Prüfbericht. Für „Behoben seit der letzten Runde“ muss ich ihn lesen.

# Prüfbericht: Einführung einer zentralen Überwachung bei der Mühlgrund Verpackungen GmbH (/fisi-redteam, 22.12.2026)
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Behoben seit der letzten Runde

Nichts. Im Verlauf liegt ein `/fisi-review` von heute, 14:42 Uhr. Alle Befunde daraus (K1, H1–H5, M1–M9, N1–N6) stehen unverändert in der Doku. Ich behalte die Nummern bei; **neu** markiert zusätzliche Befunde.

## Grundlage

- **Geprüft:** `projektdokumentation.md` (betriebliche Projektarbeit), abgeglichen mit Antrag, Freigabe, Projektakte, Wirtschaftlichkeit, CSV, beiden Abbildungen und PDF.
- **Vorgaben:** IHK zu Leipzig, Stand 02.12.2026. V = verbindlich, V (soll) = Soll-Vorgabe.
- **Gelaufen:** `check_doc.py`, `check_pdf.py`, `wirtschaftlichkeit.py` und ein unabhängiger Prüfdurchgang durch einen zweiten Agenten.
- **Nicht geprüft:** Checkmk-Angaben gegen die Herstellerdoku (Zugriff nicht freigegeben) und die Layoutvorgaben im Einzelnen.
- **KI-Kennzeichnung:** Beide in der Akte genannten Einsätze an der Doku sind mit Datum an der Stelle und unter „Hilfsmittel“ ausgewiesen. Dass es keine weiteren gab, beruht auf Ihrer Angabe.
- **Fiktiver Testfall:** gekennzeichnet, kein Befund. Einreichbar wäre nur ein reales Projekt (V). Übernommene Werte aus den Skill-Beispielen habe ich bei der Stichwortsuche nicht gefunden.

## Ergebnis auf einen Blick

Der SMS-Alarm ist eine Muss-Anforderung, wurde laut Akte nie getestet und fehlt im Abnahmeprotokoll. Trotzdem heißt es „alle Anforderungen erfüllt“. Auch der Ausfall eines Servers oder eines kritischen Systems wurde nicht getestet, obwohl der ERP-Ausfall der Anlass war. Dazu kommen eine zu kurze Amortisation, 27 statt 29 Systeme bei der Abnahme und eine Schätzung, die als Ergebnis dasteht.

## Bewertung nach Kriterien

| # | Bereich | Stufe | Begründung |
|---|---|---|---|
| 1 | Fachlichkeit | 2 | SNMPv3, TLS und eigene Hardware sind begründet (4.3, 5.2). T06 belegt A7 nur teilweise. |
| 2 | Struktur | 2 | Klarer Aufbau, aber der Soll-Ist-Vergleich (8.1) behandelt nur Stunden, nicht Ziele und Kosten. |
| 3 | Praxisbezug | 2 | Konkrete Störungen (5.2, 6.2), aber widersprüchliche Systemzahl (7.1). |
| 4 | Entscheidungen | 2 | Echte Alternativen; PRTG ist ohne eigenen Test bewertet (4.1, 4.2). |
| 5 | Wirtschaftlichkeit | 1 | Die Amortisation lässt die laufenden Kosten weg (3.2.2). |
| 6 | Sicherheit | 2 | Persönliche Konten, HTTPS, Portbeschränkung; Restore- und Negativtests fehlen. |
| 7 | Dokumentation | 1 | Kunden- und Admindoku haben je nur eine PDF-Seite. |
| 8 | Quellen | 1 | Keine Quellenverweise im Text, PRTG-Unterlagen und Angebot fehlen. |
| 9 | Sprache | 2 | Verständlich und sachlich, Pauschalurteile in 8.1. |
| 10 | Formalien | 1 | Zwei Pflichtteile offen, Textteil 13 Seiten. |
| 11 | Eigenleistung | 3 | Eigene Schritte, Fehler und Rollen sind erkennbar (5.2, 6.2). |
| 12 | Prüfungstauglichkeit | 1 | Ein ungetestetes Muss-Ziel gilt als erfüllt (7.1). |

## Abgleich mit Antrag und Anforderungen

Z. 16 sagt, einen Antrag gebe es im Testfall nicht. Im Ordner liegt aber `projektantrag.md`; es fehlt nur die Genehmigung der IHK.

| Anforderung | Fundstelle | Stand |
|---|---|---|
| A1 Alle 29 Systeme sichtbar | T07, 7.1 | widersprüchlich: 29 oder 27 |
| A2 Ausfall nach höchstens 5 min erkannt | T01, T03, T04 | teilweise: kein Server und kein kritisches System ausgefallen |
| A3 E-Mail bei Ausfall | T01, T03 | erfüllt |
| A4 Warnung 80 %, kritisch 90 % | T02 | erfüllt |
| A5 SMS bei kritischen Systemen | 5.4 | teilweise: eingerichtet, Test und Abnahme fehlen |
| A6 Persönliche Konten, nur IT | 5.1, T05 | erfüllt |
| A7 Verschlüsselte Abfrage | 5.2, 5.3, T06 | teilweise: Test zeigt nur, dass Zugangsdaten nicht lesbar sind |
| A8 Lizenzkosten höchstens 500 € | 4.1, Tab. 16 | erfüllt |
| Antrag 4.2: Aufwand 7 h → 1,5 h | Tab. 5, 8.1 | teilweise: nur geschätzt |
| Antrag 4.3: neue Systeme nach Anleitung aufnehmen | 7.2 | erfüllt, Administratorin hat es selbst gemacht |
| Antrag 4.5: Kosten-Nutzen-Betrachtung | 3.2 | teilweise: Amortisation falsch |
| Antrag 4.6: Datenschutz | – | fehlt |

## Stärken

- T03 ist als Fehlschlag mit Ursache, Änderung und Nachtest dokumentiert (6.2, A1).
- Die Fehlersuche an SW05 und SW06 ist nachvollziehbar, samt Folgen für M3 und die Stunden (5.2, Tab. 12).
- Eigene Hardware statt VM ist mit einem konkreten Ausfallszenario begründet (4.3).
- Projektkosten, Strom, Nutzwerte, 5-Jahres-Kosten und Stundensummen stimmen rechnerisch.

## Befunde nach Schweregrad

### KRITISCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| K1 | 3.3, Tab. 11, 7.1, Tab. 16, 8.1 | A5 (SMS, Muss) fehlt in Testprotokoll und Abnahme. 7.1 meldet „alle Anforderungen erfüllt“. | Unbelegte Ergebnisaussage zu einem Antragsziel. Tests und Abnahme zählen 6 Punkte (V). | Test nachholen und mit echtem Datum eintragen. Sonst A5 als offen ausweisen und 7.1 und 8.1 einschränken. | „Zeigen Sie mir den Nachweis, dass eine SMS angekommen ist.“ |

### HOCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| H1 | 3.2.2 | Rund 8 Monate, ohne die laufenden Kosten aus Tab. 7. | 2.558 / (319,00 − 66,18) = **10,12 Monate**, so auch in `wirtschaftlichkeit.md`. | Korrigieren und als Prognose formulieren. | „Wo sind Ihre 794,11 € pro Jahr in der Amortisation?“ |
| H2 | 7.1 | „Alle 27 Systeme“, sonst überall 29. | Die Abnahme widerspricht T07 und dem Projektziel. | Schreibfehler korrigieren oder fehlende Systeme nennen. | „Welche zwei Systeme haben bei der Abnahme gefehlt?“ |
| H3 | 8.1 | Aufwand „wurde um rund 79 % gesenkt“. | Der Nachher-Wert ist geschätzt (Tab. 5) und wird erst nach drei Monaten geprüft (8.3). | Als Erwartung kennzeichnen. | „Wann haben Sie die 1,5 Stunden gemessen?“ |
| H4 | Kundendoku | Keine Bildschirmansichten, keine Klickwege für Bestätigen und Wartung, keine Störungshilfe. | Größtes Einzelkriterium: 10 von 60 Punkten (V). | Schritte und eigene Ansichten ergänzen, höchstens 10 Seiten. | „Wo genau klickt Ihre Kollegin, um eine Wartungszeit einzutragen?“ |
| H5 | Z. 16, 18 | Antrag mit Genehmigungsstatus und Nachweisblatt fehlen. | Pflichtteile (V). Im Testfall erklärbar, bei echter Abgabe nicht. | Vor einer Abgabe einfügen. | „Wann wurde Ihr Projekt genehmigt?“ |
| H6 **neu** | Tab. 11, Tab. 17 | Getestet wurden SW06, PRINT01 (nur ein Dienst) und AP07, alle „normal“. Ein Serverausfall fehlt. | A2 ist für die wichtigsten Systeme nicht belegt. T04 lag mit 4 min 10 s nahe an der Grenze, je Fall gibt es nur eine Messung. | Mit dem SMS-Test verbinden: ein kritisches System nach Absprache ausfallen lassen. Sonst die Aussage zu A2 einschränken. | „Woher wissen Sie, dass ein Ausfall von ERP01 in 5 Minuten gemeldet wird?“ |

### MITTEL

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| M1 | 3.1, Tab. 5 | Zwei Wochen Mitschrift, die Analyse dauerte aber nur vom 05.04. bis 08.04. Der Antrag vom 10.02. nennt die 7 h schon. | Die Basis der Einsparung ist zeitlich unklar. | Zeitraum nennen. | „Wann haben Sie mitgeschrieben?“ |
| M2 | 8.1 | „Reibungslos“ und „die Kollegen sind zufrieden“. | Passt nicht zu T03 und M3, Zufriedenheit ist unbelegt. | Streichen oder belegen. | „Was war an den 8 Minuten bei T03 reibungslos?“ |
| M3 | 4.2 | 5-Jahres-Kosten ohne Rechenweg. PRTG hat laut `wirtschaftlichkeit.md` dieselben Einmalkosten, braucht aber einen Windows-Server (4.1). | Der Vergleich ist nicht nachvollziehbar und womöglich unvollständig. | Rechnung und Annahmen zeigen. | „Was kostet der Windows-Server für PRTG?“ |
| M4 | Quellenverzeichnis | PRTG-Unterlagen und Angebot fehlen, keine Verweise im Text. | Fremdaussagen sind nicht zuzuordnen. | Ergänzen und verweisen. | „Woher stammen die 1.900 €?“ |
| M5 | T06 | Gesucht wurden nur lesbare Zugangsdaten; die mitgeschnittene Verbindung ist nicht genannt. | A7 verlangt eine verschlüsselte Abfrage. | Umfang des Mitschnitts angeben. | „Haben Sie Agent und SNMP mitgeschnitten?“ |
| M6 | 4.3, Admin-Doku | Kein Restore-Test. Offen ist, wer einen Ausfall von MON01 bemerkt. | Die Sicherung ist unbelegt; fällt MON01 aus, bleibt es still. | Ergänzen oder als offen benennen. | „Wer überwacht die Überwachung?“ |
| M7 | PDF S. 4–16 | Textteil 13 Seiten. | 15 bis 25 Seiten, V (soll). | Mit Projektstoff füllen, z. B. M3, M5, M14. | „Warum fehlt das im Textteil?“ |
| M8 | 3.2.2 | Einsparung komplett mit 58 €/h, laut 1.3 kontrolliert auch der Auszubildende (18 €/h). | Der Nutzen ist womöglich zu hoch. Bei halber Einsparung wären es 27,41 Monate. | Aufteilung nennen, schlechteren Fall ergänzen. | „Lohnt es sich auch bei halber Einsparung?“ |
| M9 | 6.1, T03, T04 | „Damit niemand gestört wird“: Ein AP im Lager und die Druckwarteschlange fielen nach 16 Uhr aus, gearbeitet wird bis 22 Uhr. | Widerspruch zum Zweischichtbetrieb (1.1). | Auswirkung und Absprache nennen. | „Wer hat in der Spätschicht gedruckt?“ |
| M10 **neu** | 3.1, 5.4, Tab. 17 | PRINT01 gilt als „normal“, Warnungen kommen nur von 7 bis 17 Uhr. SMS kommen auch nachts, eine Rufbereitschaft ist ausgeschlossen (1.5). | Der Anlass war fehlender Lieferscheindruck. Einstufung und Meldezeiten sind dazu nicht begründet. | Gründe und Reaktion außerhalb der Arbeitszeit nennen. | „Was passiert bei einer SMS um 3 Uhr nachts?“ |
| M11 **neu** | 4.1, 4.2, A2 | PRTG wurde nicht ausprobiert, bekommt aber zweimal 9 Punkte und einen Abzug bei der USV-Karte. „Alarmierung“ ist überall 8. | Ohne das Kriterium Kosten läge PRTG vorn (8,47 zu 7,87, von Hand gerechnet). Checkmk gewinnt ab etwa 11 % Kostengewicht. | Bewertungsgrundlage und Empfindlichkeit nennen. | „Haben Sie das Ergebnis über die Kosten gesteuert?“ |
| M12 **neu** | 4.2, 5.2, A2 | „Alle Geräte ohne eigene Vorlagen erkannt“; A2 spricht von „Testgeräten“. SW05 und SW06 liefen erst nach dem Firmware-Update. | Der Hauptgrund der Entscheidung ist zu weit formuliert. | Auf die getesteten Geräte einschränken. | „Welche Geräte haben Sie vor dem 14. April getestet?“ |
| M13 **neu** | 5.3, 7.1, Tab. 10 | WSUS-Platte zu 91 % voll, also „kritisch“. Die Abnahme nennt nur „OK“ oder „bekannte Warnung“. | Wenn die Platte bis dahin nicht bereinigt war, stimmt die Abnahmeaussage nicht. | Stand am 03.05. klären. | „Welchen Zustand hatte WSUS01 bei der Abnahme?“ |
| M14 **neu** | 1.4, 4.3, Abb. 1 | Die freigegebenen Firewallregeln sind nicht aufgeführt. Abb. 1 zeigt nur VLAN 10. Die Portsperre (5.3) ist nicht getestet. | Netzkonzept und Schutzwirkung sind nicht prüfbar. | Regeln und Netze ergänzen, Sperre belegen. | „Welche Regeln brauchte MON01 und warum?“ |
| M15 **neu** | 1.4, 5.4, Tab. 17 | Der Mailserver für die Alarme fehlt in der Systemliste. | Läuft er intern, ist ein nötiges System nicht überwacht. Bei normalen Systemen gibt es keinen zweiten Meldeweg. | Betriebsort und Folge eines Ausfalls nennen. | „Wie erfahren Sie, dass der Mailserver steht?“ |
| M16 **neu** | gesamtes Dokument | Die Datenschutzaussage aus Antrag 4.6 fehlt. | Zugesagter Punkt ohne Entsprechung in der Doku. | Eigene Einschätzung ergänzen. | „Welche personenbezogenen Daten fallen an?“ |

### NIEDRIG

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| N1 | Tab. 3 | Drei Datumsformate neben TT.MM.JJJJ. | Uneinheitlich | Durchgehend TT.MM.JJJJ. | – |
| N2 | 3.2.1, 4.3 | Tab. 7 und Abb. 2 werden im Text nicht genannt. | Bezug fehlt | Verweisen. | „Was zeigt Abb. 2?“ |
| N3 | Glossar | TCO kommt im Text nicht vor; AES, DES, RAID, WSUS fehlen. | Glossar passt nicht zum Text | Abgleichen. | „Was bedeutet TCO?“ |
| N4 | Tab. 2, Tab. 6 | Die Ausbilderin hat Stunden, aber keine Rolle. Die Administratorin hat mitgearbeitet, aber keine Stunden. | Personalkosten unklar | Rollen und Stunden klären. | „Wofür fielen die 6 Stunden an?“ |
| N5 | Tab. 7, Tab. 19 | „Guthaben“ der SIM-Karte; laut `wirtschaftlichkeit.md` läuft sie über den Firmenvertrag. Ersatz für Hardware und netto/brutto fehlen. | Laufende Kosten wirken vollständig, sind es aber nicht | Annahmen nennen. | „Was kostet die SIM-Karte?“ |
| N6 | 2.2, 5.1, Tab. 19 | Debian 12 ohne Begründung, Checkmk 2.4.0 ohne Patchstand, Versionsprüfung nur alle 3 Monate. `[[PRÜFEN: Supportstand von Debian 12 und Patchstand von Checkmk zum Projektzeitpunkt]]` | Mögliche Sicherheitslücke | Stand prüfen und nennen. | „Wie schnell spielen Sie ein Sicherheitsupdate ein?“ |
| N7 **neu** | 4.3 | „Haben wir uns entschieden“; laut Akte (E2) war es die Entscheidung des Prüflings. | Eigenleistung wird verdeckt | Klarstellen, wer entschieden hat. | „Wessen Idee war die eigene Hardware?“ |

## Was zur Stufe 3 fehlt

| Kriterium | Fundstelle | Was im Dokument fehlt | Leitfrage an den Prüfling |
|---|---|---|---|
| Fachlichkeit | T06 | Umfang des Mitschnitts | Woran haben Sie im tcpdump-Mitschnitt die Verschlüsselung erkannt? |
| Entscheidungen | 4.2, A2 | Grundlage der PRTG-Punkte | Worauf stützen Sie die 9 Punkte für den Einrichtungsaufwand von PRTG? |
| Struktur | 8.1 | Urteil je Ziel, Kostenvergleich | Welche Anforderung aus Tabelle 8 ist heute nicht vollständig nachgewiesen? |
| Praxisbezug | 7.1 | Eindeutige Systemzahl | Wie haben Sie die Systeme am 3. Mai gezählt? |
| Sicherheit | Datensicherung | Nachweis der Wiederherstellung | Woher wissen Sie, dass eine der 14 Sicherungen brauchbar ist? |

## Fehlende Belege

- SMS-Alarm (A5) und Ausfall eines kritischen Systems: kein Test
- T01 bis T07: nur Tabellenwerte, keine Screenshots oder Logs
- Mitschrift zum Zeitaufwand (Tab. 5) und PRTG-Angebot
- Zugriff nur aus dem Management-Netz (5.1) und Portsperre (5.3)
- Abnahmeprotokoll: ohne Unterschriften, im Testfall so vermerkt

**Platzhalter laut `check_doc.py`:** 2, beide `OFFEN`.

## Rückfragen an den Prüfling

1. Wurde der SMS-Alarm inzwischen getestet, und gibt es einen Nachweis?
2. Waren es bei der Abnahme 27 oder 29 Systeme, und welchen Zustand hatte WSUS01?
3. Wann lagen die zwei Wochen Mitschrift?
4. Läuft der Mailserver intern oder bei einem Anbieter?
5. Gab es weitere KI-Einsätze? Soll das verwendete Modell in der Kennzeichnung ergänzt werden? Ob das Pflicht ist, ist nicht verifiziert.

## Empfohlene nächste Schritte

1. SMS-Alarm und Ausfall eines kritischen Systems in einem Test prüfen, dann Testprotokoll, Abnahme, 7.1 und 8.1 anpassen (K1, H6).
2. Amortisation, Systemzahl und die 79 % korrigieren (H1–H3).
3. Kundendokumentation ausbauen (H4).

## Bewertungsmaßstab

Skala 0–3 je Kriterium, Gesamtorientierung 20 / 36 Punkte (56 %). Kriterien „n. a.“: keine. Der Unterschied zur letzten Runde (21) liegt an der strengeren Wertung der Struktur; das Dokument ist nicht schlechter geworden.

## Die drei Fragen, vor denen Sie sich am meisten fürchten sollten

1. **„Ihr Abnahmeprotokoll springt von A4 auf A6. Was ist mit A5, und warum steht in 7.1, dass alles erfüllt ist?“** (K1)
2. **„Anlass war der Ausfall des ERP-Servers. Welcher Test zeigt, dass Sie den nächsten Ausfall innerhalb von 5 Minuten bemerken?“** (H6)
3. **„Rechnen Sie die Amortisation bitte vor, mit laufenden Kosten. Und was bleibt, wenn Sie nur die Hälfte einsparen?“** (H1, M8)

---

An der Doku und der Projektakte habe ich nichts geändert. Der Schreibzugriff auf die Akte wurde in der letzten Runde abgelehnt. Soll ich K1, H1–H6 und die neuen Punkte M10–M16 dort als offen eintragen?