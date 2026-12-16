Modus: `/fisi-ihk` (Projektantrag prüfen, IHK zu Leipzig). Geprüft: `examples/beispiel-4-projektantrag-logging.md`. Dokumentart B (IHK-Abschlussprojekt FISI), Winterprüfung 2027/28.

*Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose. Maßstab sind die Prüferpraxis der IHK zu Leipzig (Status P, aus der internen Prüfer-Checkliste L-CL, Recherchestand 23.10.2026) und die Verordnung/Merkblätter (Status V). P ist keine Verordnung.*

Vorbemerkung: Der Antrag trägt den Hinweis „FIKTIVES LERNBEISPIEL“. Betrieb, Kunde, Zahlen und Zeitraum sind erfunden. Ich prüfe ihn deshalb auf Aufbau, Tiefe und Rechnung, nicht auf Echtheit des Projekts. Ob ein reales Projekt vorliegt (V, Realprojekt, L-FISI), lässt sich bei einem echten Antrag nur der Prüfling selbst bestätigen.

## 1. Vorab-Einschätzung

**Genehmigung wahrscheinlich.** Es gibt keinen Ablehnungsgrund (P-A). Mit einzelnen Hinweisen (P-H) ist zu rechnen, am ehesten zur Administratordokumentation im Zeitplan. Daneben stehen ein paar Empfehlungen (E), die den Antrag robuster machen.

## 2. Mechanische Prüfung (Skripte)

- `python3 scripts/check_antrag.py`: Gesamtaufwand 40 h bei Rahmen 40 h, **keine Befunde**.
- `python3 scripts/check_doc.py`: 571 Wörter (ca. 1,7 Seiten), keine offenen Platzhalter, keine Geheimnisse, keine Rechenfehler in Summenzeilen, keine Floskeln. Einziger Hinweis (Tabelle ohne Beschriftung „Tabelle N: …“) betrifft die Projektdokumentation, nicht den Antrag, und bleibt hier unbewertet.
- Beide Skripte sind Heuristiken. Die Wertung nach P-A/P-H stammt aus der Lektüre unten.

## 3. Befunde je Antragsfeld

Feldnummern nach der erschlossenen Reihenfolge (Status NV, solange die Feldliste aus dem Portal fehlt). Der Textbaustein ist der Satz, den ein Prüfer sinngemäß schreiben würde, keine Formulierung für den Antrag.

| Nr | Feld | Befund | Stufe | Textbaustein (Prüfer-Sicht) |
|---|---|---|---|---|
| 1 | Projektthema | Titel nennt Maßnahme, Ziel (Alarmierung) und Umfeld. Passt zu Ziel und Zeitplan. Der Klammerzusatz „(extern, Kundenprojekt)“ im Titel ist unüblich, aber unschädlich, weil intern/extern damit klar ist. | kein Mangel | – |
| 2 | Durchführungszeitraum | 01.10.–12.11.2027, sechs Wochen für 40 h. Liegt im Winter-Fenster 01.10.–15.11. (V, L-TK). Beginn „nach Genehmigung“ ist korrekt benannt. Der Wochenend-Wartungsfenster-Bezug (Abschnitt 3) passt zum Zeitraum. Knapp: Die Doku-Abgabe liegt laut Termin „ca. Mitte November“, der genaue Termin steht im Genehmigungsbescheid. Die Phase Projektdokumentation sollte deshalb deutlich vor dem 12.11. enden. | E | Zeitraum plausibel. Abgabetermin der Doku laut Bescheid beachten. |
| 3 | Ausgangssituation | Stark. Mengengerüst (6 Server, 24 Arbeitsplätze), Ist-Zustand mit Zahlen (7 Fälle, ca. 50 min), Problem, Zielgruppe, intern/extern, Schnittstellen in allen drei Arten, Abgrenzung mit „nicht Bestandteil“-Liste. Zwei Lücken: (a) Die 24 Arbeitsplatzrechner sind weder ein- noch ausgeschlossen („Alle 6 Systeme“ legt nahe: ausgeschlossen). (b) Unter den technischen Schnittstellen fehlt der Zielkanal der Alarme (z. B. Mailserver/SMTP-Relay oder Chat). | E (a), E (b) | „Bitte klarstellen, ob Client-Logs Bestandteil sind.“ / „Über welchen Weg erfolgt die Benachrichtigung?“ |
| 4 | Projektziel | Gegenstand in einem Satz verständlich (P-A erfüllt). Quantitative Kriterien mit Ausgangs- und Zielwert, qualitative Kriterien, Alternativbetrachtung mit Kandidaten und Kriterien, Wirtschaftlichkeit angekündigt und in der Beschreibung erwähnt, Sicherheit/Datenschutz genannt. Anmerkungen: (a) Die Kriterien „Suchaufwand unter 10 min“ lässt offen, wie gemessen wird (simulierte Störung? Stichprobe?). (b) Windows Event Forwarding mit Bordmitteln deckt nach meinem Kenntnisstand nur Windows-Ereignisse ab; Linux-VMs und Firewall-Syslog sowie Alarmierung wären dort nicht oder nur mit Zusatzbausteinen abbildbar, die Variante ist damit nur eingeschränkt eine Gesamtlösung. Das ist als Alternative zulässig, sollte aber in der Nutzwertanalyse offen so behandelt werden. [[PRÜFEN: Funktionsumfang WEF mit der Herstellerdokumentation der eingesetzten Windows-Server-Version gegenprüfen]] (c) Wirtschaftlichkeit, siehe Abschnitt 5. (d) Die Auswertung personenbezogener Logdaten bei einer Kanzlei (Berufsgeheimnisträger) berührt Datenschutz und Vertraulichkeit stärker als bei einem normalen Kunden. Der Antrag nennt die Abstimmung mit dem Datenschutzbeauftragten, aber keine vertragliche Grundlage (z. B. Auftragsverarbeitung). | E | „Messmethode der Zielwerte im Test angeben.“ / „Alternativen sind nicht gleichartig; Bewertungskriterien offenlegen.“ |
| 5 | Zeitplanung | Phasen folgen dem Handlungszyklus (Analyse, Konzept, Detailplanung, Umsetzung, Test, Übergabe, Dokumentation), Puffer als benannte Zeile, **eine** Gesamtsumme 40 h, Summe stimmt (5+7+3+11+5+3+4+2 = 40). Kein P-A. Zwei Punkte: (a) Die **Administratordokumentation** steht in den Anlagen, im Zeitplan wird aber nur die Kundendokumentation ausdrücklich genannt (Phase Übergabe, 3 h). Wo und in welcher Phase die Admin-Doku entsteht, ist nicht erkennbar. (b) Verhältnis Doku-Aufwand: 4 h für Textteil, Anlagen und Soll-Ist plus 3 h für Einweisung, Kundendoku und Abnahme sind knapp, wenn Textteil (15–25 Seiten, V soll) sowie Kunden- und Administratordokumentation (je bis 10 Seiten, eigener Teil, V) entstehen sollen. Teile entstehen nebenbei in Konzept und Test. Die Planung wird trotzdem eng. Der Puffer von 2 h ist klein. Keine Obergrenze für den Doku-Anteil (entfällt laut L-CL). | P-H (a), E (b) | „Administratordokumentation im Zeitplan nicht erkennbar.“ |
| 6 | Anlagen | Feld gefüllt, jede Anlage mit Inhaltsangabe (Testprotokoll mit Soll/Ist je Testfall, Netzplan/Architektur, NWA und Kostenrechnung, Kunden- und Admindoku, Abnahmeprotokoll). Testdokumentation ist angekündigt (P-H erfüllt). Hinweis für die spätere Doku: Kunden- und Administratordokumentation sind laut Handreichung (V, L-149) ein **eigener Teil** mit eigener Seitenzählung, nicht nur Anlage; die Anlagen insgesamt sind auf 20 Seiten begrenzt (V soll). Feldnummer 6 ist als „vermutlich Anlagen“ NV. | E | – |
| 7 | Präsentationsmittel | Eigener Laptop, Beamer/Monitor der Prüfung, PDF, Demo als vorab aufgezeichnetes Video, kein Internet vorausgesetzt. Entspricht V (Mittel angegeben) und den P-H-Punkten (kein Smartphone/Tablet, kein WLAN/Internet). Der HDMI-Anschluss am eigenen Laptop ist angegeben; Adapter für den Raum selbst mitbringen. | kein Mangel | – |
| – | Allgemein | Rechtschreibung auffällig nicht; keine Zweifelsformulierungen oder „ODER“-Varianten. Eigenleistung (wer macht was) ist nicht ausdrücklich abgegrenzt: Der Text ist durchgehend neutral; ein Projektbetreuer wird erwähnt, aber nicht, welche Entscheidungen und Arbeiten der Prüfling selbst übernimmt. Hauptmaßstab (V, L-FISI): Das Projekt enthält Konzeption, Variantenvergleich und Test und ist damit mehr als eine Routineinstallation. FISI-Bezug (Logmanagement, Netz, Sicherheit) ist klar. | E | „Eigenanteil des Prüflings nicht erkennbar.“ |

Vollständig ohne Befund (Auswahl aus Checkliste Projektantrag): Mindestinhalt nach VO § 20 (Ausgangssituation, Projektziel, Zeitplanung), Projektgegenstand verständlich (P-A), Abgrenzung inkl. Schnittstelle (P-H/P-A), Mengengerüst, intern/extern benannt, Projektschnittstellen betrachtet, Alternativbetrachtung vorhanden, Wirtschaftlichkeit angekündigt, Testdokumentation angekündigt, Stundenrahmen eingehalten (P-A), Gliederung der Phasen nachvollziehbar (P-A), Präsentationsmittel angegeben (V).

## 4. Rechenprüfung

| Phase | Stunden |
|---|---|
| Analyse | 5 |
| Konzept | 7 |
| Detailplanung | 3 |
| Umsetzung | 11 |
| Test und Qualitätssicherung | 5 |
| Übergabe | 3 |
| Projektdokumentation | 4 |
| Puffer | 2 |
| Summe | 40 |

Nachgerechnet: 5+7+3+11+5+3+4+2 = 40. Das entspricht der angegebenen Summe und dem Rahmen von 40 h (V, VO § 20 Abs. 2) einschließlich Dokumentation und Puffer. Eine einzige Gesamtsumme, keine „35 oder 40“-Darstellung (P-H erfüllt). Der Rahmen ist ausgeschöpft; das ist zulässig und kein Mangel, 38 h wären es auch nicht.

## 5. Fachliche Anmerkung zur Wirtschaftlichkeit (E)

Die Rechnung geht aus den Angaben im Antrag hervor: 7 Störungen je Quartal, Suchaufwand von ca. 50 auf unter 10 Minuten. Das ergibt 7 × 40 min = rund 4,7 Stunden Ersparnis je Quartal, also rund 18,7 Stunden im Jahr (Rechnung mit Python nachvollzogen). Dem stehen mindestens die 40 Projektstunden sowie laufende Betriebskosten gegenüber (Speicher, Pflege, Updates). Allein über die Suchzeit amortisiert sich das Projekt damit erst nach deutlich mehr als zwei Jahren, bei Berücksichtigung des Betriebsaufwands eventuell gar nicht. Das ist kein Antragsmangel, aber eine Stelle, an der ein Prüfer im Fachgespräch nachbohren würde („Rechnet sich das?“). Empfehlung: Nutzen nicht nur über Suchzeit rechnen, sondern auch qualitative Nutzen benennen (Nachweisbarkeit von Anmeldungen und Änderungen, frühere Erkennung sicherheitsrelevanter Ereignisse, VPN-Fehlanmeldungen) und die Amortisation ehrlich ausweisen, auch wenn sie lang ausfällt. Die Annahmen offenzulegen, wie im Antrag angekündigt, ist genau richtig. Die Zahlen im Antrag (7 Fälle, 50 min, „laut Ticketsystem“) sind in der späteren Doku zu belegen: `[[NACHWEIS: Ticketexport der 7 Fälle]]`.

Zusätzlich zur Kostenseite: Bei einem externen Kundenprojekt (laut Antrag) ist zu klären, ob für die Wirtschaftlichkeit der interne Verrechnungssatz (Kostensicht Systemhaus) oder der Preis, den die Kanzlei zahlt (Nutzensicht Kunde), angesetzt wird. Der Antrag nennt den Verrechnungssatz, der Nutzen entsteht aber beim Kunden. Beides sauber trennen, sonst mischt die Rechnung Kosten- und Nutzenseite verschiedener Parteien.

## 6. Konkrete Überarbeitung

Es gibt keinen P-A-Befund, also keine Pflichtüberarbeitung. Vorschläge in der Reihenfolge der Wirkung (Fakten nicht erfunden, Platzhalter dort, wo der Prüfling liefern muss):

1. **Administratordokumentation im Zeitplan sichtbar machen (P-H).** Z. B. in der Phase Übergabe ergänzen: „Kundendokumentation und Administratordokumentation (Betrieb, Alarmkatalog, Wiederherstellung)“ und die Stundenzahl entsprechend verteilen, Summe weiter 40 h. `[[OFFEN: Verteilung der Stunden zwischen Übergabe, Dokumentation und Puffer]]`
2. **Eigenanteil in zwei Sätzen benennen (E).** `[[OFFEN: Was plant, entscheidet und setzt der Prüfling selbst um? Welche Teile übernehmen Kollegen oder der Kunde?]]`
3. **Messmethode der Zielwerte (E).** `[[OFFEN: Wie wird „Suchaufwand unter 10 Minuten“ im Test gemessen (Szenario, Anzahl Durchläufe)?]]`
4. **Abgrenzung Client-Logs und Alarmkanal (E).** Eine Zeile unter „nicht Bestandteil“ bzw. in den technischen Schnittstellen. `[[OFFEN: Sind die 24 Arbeitsplätze eingeschlossen? Mail-/Chat-Weg für Alarme?]]`
5. **Datenschutz-Grundlage ergänzen (E).** Hinweis auf die vertragliche Grundlage der Datenverarbeitung beim Kunden. `[[PRÜFEN: Auftragsverarbeitungsvertrag zwischen Systemhaus und Kanzlei vorhanden?]]` Zusätzlich empfiehlt die DIHK-Umsetzungsempfehlung eine Datenschutzbestätigung des Betriebs (E).
6. **Wirtschaftlichkeit (E).** Qualitative Nutzen mit aufnehmen (Abschnitt 5).

Geht der Prüfling den Hinweis zur Admin-Doku nicht an, wird er im Fall einer Genehmigung mit Hinweis zum Auftrag für die Projektarbeit und fällt in der Dokumentation (Bewertungsraster: Kundendokumentation 10 von 60 Punkten) auf.

## 7. Die drei wirksamsten nächsten Schritte

1. Admin-Doku im Zeitplan ergänzen (Summe bei 40 h halten).
2. Eigenleistung und Messmethode der Zielwerte kurz festschreiben.
3. Wirtschaftlichkeit ehrlich planen (Suchzeit allein trägt nicht; Annahmen und qualitative Nutzen offenlegen).

## Offene Fragen

1. Gibt es ein aktuelles IHK-Merkblatt, einen Genehmigungsbescheid oder frühere Hinweise der IHK zu Ihrem Antrag? Diese haben Vorrang vor dieser Prüfung (Rangfolge: Bescheid, aktuelles Merkblatt, Skill-Referenz).
2. Bitte die Feldliste des Portalformulars (Azubi-Infocenter) kopieren: Die Pflichtfelder sind für FISI NV; Feldnummern und Reihenfolge hier sind erschlossen.
3. Gibt es betriebs- oder schulspezifische Vorgaben? Sie ergänzen, können die IHK-Vorgaben aber nicht lockern.
4. Ist das Projekt ein echtes Vorhaben (nicht das fiktive Beispiel)? Dann bitte Eigenanteil, Messmethode und Ticketdaten der Ausgangswerte liefern.
5. Ist ein Datenschutz-/Auftragsverarbeitungsrahmen mit dem Kunden bereits geklärt?

*Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine Entscheidung der IHK. Eine Projektakte (`projektakte.md`) wurde nicht angelegt; bei längerer Begleitung biete ich sie an.*
