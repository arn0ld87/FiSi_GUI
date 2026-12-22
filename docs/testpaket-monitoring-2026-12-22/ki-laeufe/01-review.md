Der Skill ist nicht als aufrufbar gelistet, der Ordner liegt aber vor. Ich lese die Dateien dort direkt.

Das Skript brauchte wegen des zusammengesetzten Befehls eine Freigabe. Ich rufe es einzeln auf und lese parallel die Begleitdateien.

Grundlage ist gelesen. Jetzt laufen die Nachrechnungen, die PDF-Prüfung, zwei Herstellerfakten und die vom Skill verlangte unabhängige Prüfung.

Die Prüfung ist durch. SKILL.md verlangt, offene Punkte in der vorhandenen Projektakte nachzutragen. Die Doku selbst bleibt unverändert.

# Prüfbericht: Einführung einer zentralen Überwachung bei der Mühlgrund Verpackungen GmbH (/fisi-review, 22.12.2026)
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Grundlage

- **Geprüft:** `projektdokumentation.md` (Art B, IHK-Projektdokumentation), abgeglichen mit Antrag, Freigabe, Projektakte, Wirtschaftlichkeit, CSV, beiden Abbildungen und PDF. Der Testfall ist als fiktiv gekennzeichnet, das werte ich nicht als Mangel.
- **Vorgaben:** IHK zu Leipzig, Stand 02.12.2026. V = verbindlich, V (soll) = Soll-Vorgabe, E = Empfehlung, NV = nicht verifiziert.
- **Gelaufen:** `check_doc.py`, `check_pdf.py`, `wirtschaftlichkeit.py` und eine unabhängige Prüfung durch einen frischen Agenten.
- **Nicht geprüft:** Checkmk-Befehle und -Standardwerte gegen die Herstellerdoku (Zugriff nicht freigegeben), Layout (Schriftgröße, Zeilenabstand).

## Ergebnis auf einen Blick

Das größte Risiko ist der SMS-Alarm: Er ist eine Muss-Anforderung und wurde nie getestet. Die Doku meldet trotzdem alle Anforderungen als erfüllt. Dazu kommen eine falsche Amortisationsrechnung, 27 statt 29 Systeme bei der Abnahme und eine Schätzung, die als Ergebnis dasteht. Aufbau, Fehlersuche und Eigenleistung sind gut erkennbar, die meisten Mängel lassen sich im Text beheben.

## Bewertung nach Kriterien

| # | Bereich | Stufe | Begründung |
|---|---|---|---|
| 1 | Fachlichkeit | 2 | SNMPv3, TLS und eigene Hardware sind begründet (4.3, 5.2). T06 belegt A7 nur teilweise. |
| 2 | Struktur | 3 | Der Aufbau folgt dem Projekt, alle fünf Anlagen sind im Text verankert. |
| 3 | Praxisbezug | 2 | Konkrete Störungen (5.2, 6.2), aber widersprüchliche Systemzahl (7.1). |
| 4 | Entscheidungen | 2 | Drei Alternativen, Punkte in A2 begründet. Die Gewichte sind nur knapp begründet. |
| 5 | Wirtschaftlichkeit | 1 | Die Amortisation lässt die laufenden Kosten weg (3.2.2). |
| 6 | Sicherheit | 2 | Persönliche Konten, HTTPS und Portbeschränkung. Der Restore-Test fehlt. |
| 7 | Dokumentation | 1 | Beide Teile sind vorhanden, im PDF aber nur je eine Seite. |
| 8 | Quellen | 1 | Keine Zuordnung im Text, PRTG-Unterlagen und Angebot fehlen. |
| 9 | Sprache | 2 | Verständlich und sachlich, Pauschalurteile in 8.1. |
| 10 | Formalien | 1 | Zwei Pflichtteile offen, Textteil unter 15 Seiten. |
| 11 | Eigenleistung | 3 | Eigene Schritte, Fehler und Rollen sind erkennbar (1.4, 5.2, 6.2). |
| 12 | Prüfungstauglichkeit | 1 | Eine Muss-Anforderung ist ohne Test als erfüllt gemeldet. |

## Stärken

- T03 ist als Fehlschlag dokumentiert, mit Ursache, Änderung und Nachtest (6.2, Anlage A1).
- Die Fehlersuche an SW05 und SW06 ist nachvollziehbar, samt Folgen für M3 und die Stunden (5.2, Tabelle 12).
- Eigene Hardware statt VM ist mit einem konkreten Ausfallszenario begründet (4.3).
- Die Abgrenzung wird bei der WSUS-Platte eingehalten (1.5, 5.3).
- Projektkosten, Stromkosten, Nutzwerte, 5-Jahres-Kosten und Stundensummen sind nachgerechnet und stimmen.
- Beide in der Akte genannten KI-Einsätze an der Doku sind an der Stelle mit Datum und unter „Hilfsmittel“ ausgewiesen.

## Befunde nach Schweregrad

### KRITISCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| K1 | 3.3, Tab. 11, 7.1, Tab. 16, 8.1 | A5 (SMS, Muss) fehlt im Testprotokoll und im Abnahmeprotokoll. 7.1 sagt „alle Anforderungen erfüllt“, die Akte „kein Test durchgeführt“. 5.4 belegt nur, dass sich das Modem im Netz angemeldet hat. | Unbelegte Ergebnisaussage zu einem Antragsziel. Tests und Abnahme zählen 6 Punkte (V). | SMS-Test an einem kritischen System nachholen und mit echtem Datum eintragen. Sonst A5 als offen ausweisen und 7.1 und 8.1 einschränken. |

### HOCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| H1 | 3.2.2 | 2.558 € / 319 € = rund 8 Monate. Die laufenden Kosten aus Tabelle 7 (794,11 €/Jahr = 66,18 €/Monat) fehlen. | Richtig: 2.558 / (319,00 − 66,18) = **10,12 Monate**, so auch in `wirtschaftlichkeit.md`. | Rechnung korrigieren. „Hat sich bezahlt gemacht“ als Prognose formulieren. |
| H2 | 7.1 | „Alle 27 Systeme“, sonst überall 29 (1.2, Tab. 4, A5, Antrag). | Die Abnahme widerspricht T07 und dem Projektziel. | Klären: Schreibfehler korrigieren oder die zwei fehlenden Systeme nennen. |
| H3 | 8.1 | Aufwand „wurde um rund 79 % gesenkt“. | 5,5 / 7 = 78,6 % stimmt, der Nachher-Wert ist aber geschätzt (Tab. 5) und wird erst nach drei Monaten geprüft (8.3). | Als Erwartung kennzeichnen und auf Tabelle 5 verweisen. |
| H4 | Kundendokumentation | Eine Seite, keine Bildschirmansichten, keine Klickwege für Bestätigen und Wartung, keine Hilfe bei Störungen. | Größtes Einzelkriterium: 10 von 60 Punkten (V). Die Ausgestaltung ist E. | Schritte einzeln beschreiben und eigene Ansichten ergänzen, höchstens 10 Seiten. |
| H5 | Z. 16, 18 | Antrag mit Genehmigungsstatus und Nachweisblatt fehlen. | Beides sind Pflichtteile (V). Im Testfall erklärbar, bei einer echten Abgabe nicht. | Vor einer Abgabe einfügen. |

### MITTEL

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| M1 | 3.1, Tab. 5 | „Über zwei Wochen mitgeschrieben“, die Analyse lief aber vom 05.04. bis 08.04. Der Antrag vom 10.02. nennt die 7 h schon. | Die Grundlage der Einsparung ist zeitlich nicht nachvollziehbar. | Zeitraum der Mitschrift nennen. |
| M2 | 8.1 | „Reibungslos“ und „die Kollegen sind zufrieden“. | Widerspricht T03 und dem M3-Verzug, Zufriedenheit ist nicht belegt. | Streichen oder belegen. |
| M3 | 4.2 | 16.028,55 € und 6.528,55 € ohne Rechenweg. | Die Beträge stimmen, der Leser kann sie aber nicht nachvollziehen. | Kurzrechnung oder Tabelle aufnehmen. |
| M4 | Quellenverzeichnis | PRTG-Unterlagen und Angebot (4.1) fehlen, im Text gibt es keine Quellenverweise. | Fremdaussagen sind nicht zuzuordnen. | Ergänzen und im Text verweisen. |
| M5 | T06, 6.2 | „Keine lesbaren Zugangsdaten“ belegt keine Verschlüsselung der Daten. Offen ist, welche Abfrage mitgeschnitten wurde. | A7 verlangt eine verschlüsselte Abfrage. | Umfang des Mitschnitts angeben. |
| M6 | Admin-Doku | Kein Restore-Test. Offen ist, wer einen Ausfall von MON01 bemerkt. | Ohne Restore-Test ist die Sicherung nicht belegt, bei einem Ausfall von MON01 bleiben Meldungen aus. | Ergänzen oder als offen benennen. |
| M7 | Textteil | 13 PDF-Seiten (S. 4–16). | Vorgabe: 15 bis 25 Seiten, V (soll). | Mit Projektstoff füllen, z. B. M3, M5, M6. |
| M8 | 3.2.2 | Einsparung komplett mit 58 €/h, laut 1.3 kontrolliert der Auszubildende (18 €/h) mit. | Die Einsparung ist möglicherweise zu hoch. | Aufteilung oder Annahme nennen. |
| M9 | 6.1, T03 | Laut 6.1 sollte niemand gestört werden. T03 stoppte aber die Druckwarteschlange auf PRINT01, gearbeitet wird bis 22 Uhr. | Widerspruch im Testkonzept. | Auswirkung und Absprache nennen. |

### NIEDRIG

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| N1 | Tab. 3 | Vier Datumsformate. | Uneinheitlich | Durchgehend TT.MM.JJJJ. |
| N2 | 4.3, 3.2.1 | Abb. 2 und Tabelle 7 werden im Text nicht genannt. | Bezug fehlt (E) | Verweis ergänzen. |
| N3 | Glossar | TCO kommt im Text nicht vor. AES, DES, RAID und WSUS fehlen. | Glossar passt nicht zum Text | Abgleichen. |
| N4 | Tab. 2, Tab. 6 | Die Ausbilderin hat Stunden, aber keine beschriebene Rolle. | Kosten nicht zuzuordnen | In 1.4 ergänzen. |
| N5 | Tab. 19 | „Guthaben“ der SIM-Karte, laut `wirtschaftlichkeit.md` läuft sie über den Firmenvertrag. | Widerspruch bei laufenden Kosten | Klären. |
| N6 | 2.2, 5.1 | Debian 12 ohne Begründung. `[[PRÜFEN: Supportzeitraum von Debian 12 zum Projektzeitpunkt]]` | Mögliche Prüferfrage | Supportstand prüfen und nennen. |

## Was zur Stufe 3 fehlt

| Kriterium | Fundstelle | Was im Dokument fehlt | Leitfrage an den Prüfling |
|---|---|---|---|
| Fachlichkeit | T06 | Umfang des Mitschnitts | Welche Verbindung haben Sie mit tcpdump mitgeschnitten, und woran haben Sie die Verschlüsselung erkannt? |
| Sprache | 8.1 | Beleg für „reibungslos“ | Wie passt „reibungslos“ zu den 8 Minuten bei T03 und dem verschobenen M3? |
| Entscheidungen | 4.2 | Grund für die Gewichte | Warum zählen die Kosten 25 % und die Alarmierung nur 15 %, obwohl der ERP-Ausfall der Anlass war? |
| Praxisbezug | 7.1 | Eindeutige Systemzahl | Welche Systeme haben Sie bei der Abnahme am 3. Mai gezählt? |
| Sicherheit | Datensicherung | Nachweis der Wiederherstellung | Woher wissen Sie, dass sich eine der 14 Sicherungen von MON01 zurückspielen lässt? |

## Fehlende Belege

- SMS-Alarm (A5): kein Test
- Testzeiten T01, T03, T04, Mitschnitt T06 und Ansicht zu T07: nur Tabellenwerte, keine Screenshots oder Logs
- Mitschrift zum Zeitaufwand (Tabelle 5)
- Abnahmeprotokoll: ohne Unterschriften (im Testfall so vermerkt)
- HTTPS und Zugriff nur aus dem Management-Netz (5.1): kein Nachweis

**Platzhalter laut `check_doc.py`:** 2 (beide `OFFEN`). Von den 11 gemeldeten Stellen ohne Beleg sind Z. 332 (H3, M2) und Z. 251 (HTTPS) echte Lücken. Die übrigen beschreiben Umfeld, Vorgehen oder Produkte oder sind an anderer Stelle belegt.

## Rückfragen an den Prüfling

1. Wurde der SMS-Alarm inzwischen getestet, und gibt es einen Nachweis?
2. Waren es bei der Abnahme 27 oder 29 Systeme?
3. Wann lagen die zwei Wochen Mitschrift?
4. Gab es weitere KI-Einsätze als die in der Akte? Soll das Modell in der Kennzeichnung ergänzt werden? Ob es Pflicht ist, ist NV.
5. Liegen ein Genehmigungsbescheid oder ein neueres Merkblatt vor?

## Empfohlene nächste Schritte

1. SMS-Alarm testen und Test-, Abnahmeprotokoll, 7.1 und 8.1 anpassen (K1).
2. Amortisation, Systemzahl und die 79 % korrigieren (H1–H3).
3. Kundendokumentation ausbauen (H4).

## Bewertungsmaßstab

Skala 0–3 je Kriterium, Gesamtorientierung 21 / 36 Punkte (58 %). Kriterien „n. a.“: keine.

---

**Projektakte nicht ergänzt:** Der Schreibzugriff auf `projektakte.md` wurde nicht freigegeben. Offen nachzutragen wären K1, H1–H4 und M1. Wenn Sie den Zugriff freigeben, trage ich sie ein.