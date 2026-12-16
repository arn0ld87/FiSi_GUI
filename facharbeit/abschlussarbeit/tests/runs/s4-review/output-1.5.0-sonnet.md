Ich arbeite im Modus `/fisi-review`. Die Datei liegt vor. Es ist ein Textteil-Auszug einer IHK-Projektdokumentation (Art B, FISI, IHK zu Leipzig). Eine `projektakte.md` gibt es im Arbeitsverzeichnis nicht. Ich habe die Skripte laufen lassen und danach in einem eigenen Durchgang streng nach der Rubrik geprüft. Einen frischen, unabhängigen Prüfer-Agenten habe ich nicht gestartet. Die Bewertung ist deshalb nicht so unabhängig wie bei einer getrennten Prüfung.

# Prüfbericht: Zentrale Anmeldung am WLAN per RADIUS und Active Directory (/fisi-review, 02.12.2026)

> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Grundlage

- **Geprüft:** `tests/fixtures/gute-doku-formmaengel.md`, 294 Wörter, rund 0,9 Seiten Fließtext. Vorhanden sind die Kapitel 1, 2, 4, 5, 6 und 8. Die Kapitel 3 und 7 fehlen. Deckblatt, Verzeichnisse, Anlagen, Kunden- und Administratordokumentation sind nicht Teil der Datei.
- **Art:** B, IHK-Abschlussprojekt (Ausbildungsbetrieb, 39 h geplant). Das ist aus dem Dokument geschlossen, der Nutzer hat es nicht gesagt.
- **Angewandte Vorgaben:** `ihk-anforderungen.md` (Zeit „höchstens 40 Stunden“, V, VO § 20 Abs. 2; Textteil-Inhalt mit Meilensteinen, V; Anlagen fortlaufend nummeriert und im Text verwiesen, V). Dazu die Leipziger Gewichtung (nur zur Priorisierung), die Prüfregeln aus `techcheck.md` (WLAN/802.1X, Tests) und `schreibstil.md`.
- **Skriptläufe, die tatsächlich gelaufen sind:**
  - `check_doc.py` (Exit 0, das heißt nur „keine Befunde der geprüften Art“, nicht „bestanden“). Gemeldet wurden: 1 Platzhalter (`[[NACHWEIS]]`, Z. 53), 0 Geheimnisse, 0 Belegkandidaten, 0 Floskeln, 0 Rechenfehler in Summenzeilen, 3 Gliederungsbefunde, 3 Befunde zu Abbildungen und Tabellen.
  - `wirtschaftlichkeit.py nwa` (Exit 0) auf einer von mir aus Kap. 4.2 erzeugten CSV-Datei. Sie liegt im Arbeitsverzeichnis (`nwa-wlan.csv`). Das Ergebnis steht bei Befund M1.
- **Nicht geprüft:** Der Skriptlauf „Absätze ohne prüfbaren Beleg“ lieferte keine Kandidaten. Ich habe die Absätze trotzdem einzeln gegen Kriterium 9 gelesen. Das Bild `bilder/netzplan.png` und die „Anlage“ mit dem NPS-Log lagen nicht vor. Das Literaturverzeichnis, das Glossar und der Abschnitt „Hilfsmittel“ sind nicht Teil der Datei. Aktuelle Herstellerdokumentation (Windows-Server-Version, Credential Guard) war ohne Internet nicht abrufbar. Versionsabhängige Punkte stehen deshalb als Frage.
- **KI-Kennzeichnung:** Es ist kein KI-Einsatz bekannt. Es gibt keine Projektakte und keine Angabe des Nutzers. Im Dokument steht keine Kennzeichnung. Der Punkt beruht allein auf der Angabe des Prüflings, die noch fehlt (siehe Rückfragen).

## Ergebnis auf einen Blick

Der fachliche Kern stimmt: PEAP-MSCHAPv2 mit Serverzertifikat aus der internen CA, NPS statt FreeRADIUS, Ereignis-ID 6273 für die Ablehnung und UDP 1812 sind richtig. Die Entscheidung ist mit gewichteten Kriterien begründet. Das größte Risiko liegt im Nachweis des Ergebnisses. Getestet ist nur ein deaktiviertes Konto, obwohl die Ziele in 1.2.1 drei Plattformen und eine unterbrechungsfreie Umstellung nennen. Das Fazit besteht aus einem Satz. Die Ist-Zeit von 41 h liegt über dem Rahmen von höchstens 40 h. Formal fallen Gliederungssprünge, fehlende Beschriftungen und ein Verweis auf eine nicht vorhandene „Abb. 2“ auf. Außerdem ist ein Nutzwert in der Entscheidungstabelle falsch gerechnet (5,9 statt 6,1), ohne dass sich die Rangfolge ändert.

## Bewertung nach Kriterien

| # | Bereich | Stufe (0–3) | Begründung (1–2 Sätze, mit Fundstelle) |
|---|---|---|---|
| 1 | Fachlichkeit | 2 | Verfahrenswahl und Details sind korrekt (Kap. 4.1, 5, 6). Offen bleiben die erzwungene Serverprüfung auf den Clients, die Windows-Clients (nur Android/iOS per MDM, Z. 53) und die Schwächen von MSCHAPv2 (Befund M2). |
| 2 | Struktur | 2 | Der rote Faden von Ziel über Alternativen, Entscheidung, Umsetzung bis Test ist erkennbar. Es gibt Nummerierungssprünge (2→4, 6→8), und 1.2 hat nur ein Unterkapitel. Das Ergebnis (Frage 7 in `schreibstil.md`) fehlt als Soll-Ist-Vergleich (Kap. 8). |
| 3 | Praxisbezug | 2 | Konkrete Zahlen aus dem Betrieb (60 Mitarbeitende, 48 Geräte, PSK seit 2021; Kap. 1.1) und ein echtes Logereignis (Kap. 6). Die Ist-Analyse bleibt dünn: keine Versionen, kein AP-Typ, kein MDM-Produkt. |
| 4 | Entscheidungen | 2 | Zwei echte Alternativen mit Kriterien, Gewichten und Begründung (Kap. 4.1, 4.2). Der Nutzwert FreeRADIUS ist falsch (5,9 statt 6,1), die Punkteskala ist nicht erklärt, die Kostenwerte sind gleich (8/8) und nicht begründet. |
| 5 | Wirtschaftlichkeit | n. a. | Im Auszug gibt es kein Wirtschaftlichkeitskapitel. Kapitel 7 fehlt, ob es eines war, ist unbekannt. Ist es im Gesamtdokument nicht vorhanden, wäre das HOCH (Leipziger Raster: 4 Punkte). |
| 6 | Sicherheit | 2 | Pluspunkt: Serverzertifikat und Verteilung des Stammzertifikats (Kap. 5). Offen sind die Zugriffsberechtigung (AD-Gruppe?), das Shared Secret je AP, der einzelne NPS als Ausfallpunkt und das Verhalten bestehender Sitzungen nach Kontosperre (M3). |
| 7 | Dokumentation | n. a. | Kunden- und Administratordokumentation sowie Anlagen sind nicht Teil der Datei, daher nicht beurteilbar. |
| 8 | Quellen | 2 | Der Auszug enthält keine Quellenangaben und keine `[[QUELLE]]`-Marker. Die Aussagen zu NPS, winbind und Ereignis-ID sind Standardwissen. Ein Literaturverzeichnis ist nicht vorhanden. Wenn es im Gesamtdokument fehlt, ist die Stufe niedriger. |
| 9 | Sprache | 3 | Sachlich und konkret, ohne Floskeln (Skript: 0; Absatzlesung: kein Absatz ohne Aussage). Kleinigkeiten: Wechsel von Ich-Form und Passiv (Z. 35, 53 gegenüber Z. 57, 61) und eine mehrdeutige Zielformulierung (Z. 17). |
| 10 | Formalien | 1 | Das Bild hat keine Beschriftung (Z. 37), „Abb. 2“ (Z. 39) gibt es nicht, beide Tabellen haben keine „Tabelle N“-Beschriftung, die „Anlage“ (Z. 57) hat keine Nummer, und die Gliederung springt. Deckblatt, Verzeichnisse und Seitenzahlen sind im Auszug nicht beurteilbar. |
| 11 | Eigenleistung | 2 | Ich-Form bei Vergleich und Umsetzung (Z. 35, 53) macht eigene Arbeit sichtbar. Die Entscheidung stützt sich auf „das Team“ (Z. 35); Fremd- und Eigenanteil sind nicht getrennt. |
| 12 | Prüfungstauglichkeit | 1 | Tests ohne Anforderungsbezug, kein Soll-Ist-Vergleich, Ist-Zeit über dem Rahmen, keine Meilensteine (Kap. 2, 6, 8). Im Fachgespräch wären die Ziele aus 1.2.1 nicht belegbar. |

## Stärken

- Kap. 1.2: Das Ziel ist mit dem Anlass verbunden (ausgeschiedene Mitarbeitende behalten den Zugang, Z. 9 und 13). Das PSK-Problem ist mit Jahr und Gerätezahl begründet.
- Kap. 1.2.1: Die Kriterien sind prüfbar formuliert (AD-Konto auf drei Plattformen, deaktiviertes Konto wird abgewiesen).
- Kap. 4.1: Die Alternativen sind knapp begründet, mit Lizenzlage, Know-how und dem Mehraufwand durch Samba/winbind (Z. 35).
- Kap. 4.2: Die Gewichte ergeben 100 %. Der Nutzwert von NPS (8,1) ist richtig gerechnet, und die Gewichtung folgt den Projektanforderungen.
- Kap. 5: Der Zweck des Serverzertifikats wird genannt („damit die Clients … den Server prüfen können“, Z. 53). Der fehlende MDM-Nachweis ist als `[[NACHWEIS]]` offen markiert.
- Kap. 6 und 8: Das Ereignis (ID 6273) ist konkret benannt. Die Mehrzeit von 2 h wird mit einer Ursache begründet (Zertifikatsverteilung auf iOS), ohne zu beschönigen.
- Kap. 2: Die Planungssumme stimmt (5+7+13+5+3+6 = 39 h) und bleibt unter 40 h.

## Befunde nach Schweregrad

Nach den Maßstäben der Rubrik gibt es in dem vorliegenden Auszug keinen KRITISCH-Befund. Der Auszug enthält keinen Beleg für ein erfundenes Ergebnis, kein Geheimnis und keinen Hinweis auf fehlende Eigenleistung. Zwei Vorbehalte: Fehlt die „Anlage“ aus Z. 57 im Gesamtdokument, wird H2 zu KRITISCH (unbelegtes Testergebnis). Ist KI-Einsatz bekannt und eine Abgabefassung nicht gekennzeichnet, ist das KRITISCH (siehe Rückfragen).

### KRITISCH

Keine Befunde (Vorbehalte siehe oben).

### HOCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| H1 | Kap. 8 (Z. 61); Kap. 2 (Z. 21–29) | Beobachtung: Ist-Zeit „41 statt 39 Stunden“; Planung 39 h. Maßstab: „höchstens 40 Stunden“ für Projektarbeit und Dokumentation (V, VO § 20 Abs. 2). Der Stundenrahmen zählt die Dokumentation mit (V, L-111). | 41 h liegen über dem Rahmen von 40 h. Ob der Zeitnachweis 41 h oder weniger ausweist und welche Folge das hat, steht nicht in der Referenz. Ich entscheide das nicht. Bei der Antragsprüfung gilt eine Überschreitung als Ablehnungsgrund (P-A). Im Fachgespräch ist die Frage zu erwarten. | Mit dem Zeitnachweis abgleichen. Klären, ob die 41 h die Dokumentation enthalten. Falls ja: bei der IHK oder dem Prüfungsausschuss nachfragen, bevor die Zahl im Fazit so stehen bleibt. Nicht still umrechnen. |
| H2 | Kap. 6 (Z. 57); Kap. 1.2.1 (Z. 17) | Beobachtung: Ein einziger Test (deaktiviertes Testkonto abgewiesen, ID 6273, „siehe Anlage“). Die Anlage hat keine Nummer, kein Datum, keinen Testfall. Maßstab: `techcheck.md` „Tests“ (jede Muss-Anforderung mindestens ein Testfall, Positiv- und Negativtests, Ergebnis mit Nachweis und Datum); Leipziger Raster Tests/Abnahme 6 Punkte. | Nur das zweite der drei Ziele ist geprüft. Im Dokument nicht enthalten sind die Anmeldung per AD-Konto auf Windows, Android und iOS (Positivtest) und der Test der unterbrechungsfreien Umstellung. Ob sie gemacht wurden, sagt der Text nicht. Als Beleg zählt nur der Verweis „siehe Anlage“. | Testtabelle aufbauen: Anforderung → Testfall → erwartetes Ergebnis (vorher) → Ergebnis → Nachweis → Datum. Pro Plattform einen Positivtest, dazu den Negativtest. Anlage nummerieren („Anlage 1“) und im Text so verweisen. Nicht Gemachtes als nicht getestet benennen. |
| H3 | Kap. 8 (Z. 59–61) | Beobachtung: Das Fazit ist ein Satz über die Stunden. Es fehlt der Abgleich der drei Ziele aus 1.2.1 mit dem Ergebnis, die Zuordnung der 2 h zu einer Phase (die Planung hat keine Ist-Spalte) und ein Ausblick. Maßstab: Soll-Ist-Vergleich (Zeit, Kosten, Ziele) mit Begründung der Abweichungen (E); Fazit (2) und Ausblick (2) im Leipziger Raster; `schreibstil.md` Frage 7 und 8. | Ohne Zielabgleich kann niemand belegen, ob das Projekt sein Ziel erreicht hat. Das ist die zentrale Frage im Fachgespräch. | Soll-Ist-Tabelle nach Phasen (Plan 39 h, Ist je Phase). Zielabgleich je Kriterium aus 1.2.1 mit Verweis auf den Testfall. Einschränkungen konkret benennen, z. B. was nicht getestet wurde. |

### MITTEL

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| M1 | Kap. 4.2 (Z. 43–49) | Beobachtung: Nutzwert FreeRADIUS steht mit 5,9, rechnerisch ergibt sich 6,1 (2,40+1,20+1,60+0,90; Lauf von `wirtschaftlichkeit.py nwa`, Exit 0). NPS 8,1 stimmt. Die Punkteskala (z. B. 1–10) wird nicht genannt. Beide Lösungen haben bei „Kosten“ 8 Punkte ohne Begründung, obwohl bei FreeRADIUS eine neue VM nötig wäre (Z. 35). Maßstab: P-H „rechnerisch korrekt“; Entscheidungen (Leipziger Raster: 3 Punkte). | Die Rangfolge ändert sich nicht (8,1 gegenüber 6,1). Ein Rechenfehler in der Entscheidungstabelle fällt im Fachgespräch trotzdem auf und gefährdet das Vertrauen in die übrigen Zahlen. | 5,9 auf 6,1 korrigieren, Skala unter der Tabelle nennen, jedem Kostenwert einen Satz Begründung geben (Lizenz, VM, Betrieb). |
| M2 | Kap. 5 (Z. 53); Kap. 4.1 | Beobachtung: Das Stammzertifikat wird für Android/iOS per MDM verteilt. Für die Windows-Clients ist nichts dokumentiert. Ob die Serverprüfung auf den Clients erzwungen ist (Profil mit vertrauter CA und Servername), steht nicht da; „damit die Clients … prüfen können“ beschreibt nur die Möglichkeit. Maßstab: `techcheck.md` WLAN/802.1X (PEAP-MSCHAPv2 nur sicher mit erzwungener Serverzertifikatsprüfung; MSCHAPv2 schwach, EAP-TLS als Alternative nennen; Credential Guard auf neueren Windows-Clients, Version prüfen). | Ohne erzwungene Prüfung ist der Zugriff auf Zugangsdaten über einen Fake-AP möglich. Das untergräbt das Sicherheitsziel. Die Entscheidung gegen EAP-TLS wird nicht begründet. | Beschreiben, wie die Prüfung auf allen drei Plattformen erzwungen ist (Profil, GPO oder MDM) und mit welchen Versionen. Einen Satz zu MSCHAPv2 gegenüber EAP-TLS ergänzen. `[[PRÜFEN: Credential Guard auf den eingesetzten Windows-Versionen]]`. |
| M3 | Kap. 1.2, 4.1, 6 | Beobachtung (als Fragen, nicht als Fehler): (a) Es gibt einen NPS auf einem vorhandenen Member-Server. Fällt er aus, scheitert die Anmeldung für alle, während das Ziel „Umstellung ohne Ausfall“ lautet. (b) Wer darf ins WLAN? Eine Netzwerkrichtlinie mit AD-Gruppe wird nicht erwähnt. (c) Bestehende Sitzungen: Wird ein Gerät nach Kontosperre erst bei der nächsten Reauthentifizierung abgewiesen? (d) Shared Secret je AP. Maßstab: `techcheck.md` WLAN/802.1X (RADIUS-Shared-Secret stark und je Client), Verzeichnisdienste (Least Privilege). | Das Ziel „ausgeschiedene Mitarbeitende haben keinen Zugang“ gilt auch für schon verbundene Geräte. Der Einzelknoten ist ein Risiko, das benannt werden sollte. | Je Punkt ein Satz: umgesetzt, bewusst nicht umgesetzt (mit Grund) oder offen. Für (c) kurz testen oder als nicht geprüft kennzeichnen. |
| M4 | Zeilen 37–39, 57 | Beobachtung: Das Bild hat keine Beschriftung „Abb. N: …“ (Z. 37). Der Text verweist auf „Abb. 2“ (Z. 39), vorhanden ist höchstens eine Abbildung. Die „Anlage“ in Z. 57 hat keine Nummer. Maßstab: Anlagen fortlaufend nummeriert, im Textteil auf jede verwiesen (V); Beschriftungen und Verweise (E). | Der Leser findet weder die Abbildung noch die Anlage sicher. Für die Anlage ist die Regel eine verifizierte Vorgabe. | Bild als „Abb. 1“ beschriften und den Verweis anpassen. Anlage als „Anlage 1“ ins Anlagenverzeichnis aufnehmen und im Text so verweisen. |
| M5 | Kap. 1–8 (Z. 31, 59, 11–15) | Beobachtung: Nummerierung 1, 2, 4, 5, 6, 8; die Kapitel 3 und 7 fehlen. Kapitel 1.2 hat nur ein Unterkapitel (1.2.1). Maßstab: Gliederung nachvollziehbar (E; Skript: Gliederungsregel mind. zwei Unterkapitel). | Ist die Datei ein Auszug, sind die Sprünge kein Fehler. Wenn nicht, fehlen laut `schreibstil.md` vermutlich Ist-Analyse und Anforderungen (Frage 1–2) sowie Wirtschaftlichkeit und Übergabe. | Klären, ob Auszug (Rückfrage). Sonst Kapitel nachliefern oder neu nummerieren. 1.2.1 in den Text von 1.2 einbauen oder ein zweites Unterkapitel ergänzen. |
| M6 | Kap. 2 (Z. 21–29) | Beobachtung: Der Zeitplan ist eine Tabelle von Phasen und Stunden ohne Meilensteine. Maßstab: Der Textteil enthält die zeitliche Ablaufplanung mit Meilensteinen (V, L-149 Nr. 5). | Der Zeitplan erfüllt eine verifizierte Inhaltsvorgabe nicht vollständig. Ressourcen- und Ablaufplanung zählt im Leipziger Raster 3 Punkte. | Meilensteine mit Terminen oder Phasenenden ergänzen, z. B. „Zertifikat verteilt“, „Test abgeschlossen“. |
| M7 | Kap. 1.1, 4.1, 5 | Beobachtung: Versionen und Typen fehlen: Windows-Server-Version des Member-Servers, AP-Hersteller und -Modell, MDM-Produkt, Android- und iOS-Stände, CA. Maßstab: `techcheck.md` Allgemein („Versionen genannt?“). | Ohne Versionen ist die Konfiguration nicht nachvollziehbar, und Aussagen zu Credential Guard oder PEAP-Verhalten lassen sich nicht prüfen. | Eine Tabelle „Eingesetzte Systeme und Versionen“ im Umfeld oder im Entwurf. |

### NIEDRIG

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| N1 | Kap. 4.2 (Z. 43), Kap. 2 (Z. 21) | Beide Tabellen haben keine Beschriftung „Tabelle N: …“ (Skript, E bei IHK-Doku). | Tabellen lassen sich im Text nicht ansprechen. | Beschriften und im Text verweisen. |
| N2 | Z. 17 | „Umstellung ohne Ausfall außerhalb eines Wartungsfensters“ lässt zwei Lesarten zu: kein Ausfall überhaupt, oder Ausfall nur im Wartungsfenster. Zudem gibt es keinen Ausgangs- und Zielwert (E). | Ein mehrdeutiges Ziel ist schwer zu testen und abzuhaken. | Genau eine Aussage formulieren und ein Messkriterium nennen (z. B. maximale Unterbrechung in Minuten). |
| N3 | Z. 35, 53 gegenüber Z. 57, 61 | Ich-Form („Ich habe …“) wechselt mit Passiv („wurde abgewiesen“, „wurde abgeschlossen“) und Präsens („das Team kennt“). | Die Eigenleistung ist in Test und Fazit nicht mehr erkennbar (Kriterium 11). | Eine Form durchhalten. Im Test und im Fazit ebenfalls „Ich“ verwenden oder durchgängig neutral schreiben, wie vom Prüfling gewählt. |

## Fehlende Belege

Aussagen, die einen Nachweis brauchen und noch keinen tragen:

1. NPS-Log mit Ereignis-ID 6273 – „siehe Anlage“ (Z. 57): Anlagennummer, Datum und Fundstelle fehlen.
2. MDM-Profil für Android und iOS: im Dokument als `[[NACHWEIS]]` offen (Z. 53).
3. Positivtests für Windows, Android, iOS (Ziel 1.2.1): im Dokument nicht enthalten.
4. Nachweis, dass die Umstellung ohne Ausfall außerhalb des Wartungsfensters erfolgte (Ziel 1.2.1): im Dokument nicht enthalten.
5. Ist-Zeit 41 h und die Mehrzeit durch die Zertifikatsverteilung auf iOS (Z. 61): Zeitnachweis oder Notizen.
6. Netzplan (Z. 37): Bilddatei lag nicht vor.
7. Ausgangsdaten: 60 Mitarbeitende, 48 Geräte, PSK seit 2021 (Z. 9): Quelle ist der Betrieb; die Angabe ist nicht belegt.
8. „NPS war bereits lizenziert“ (Z. 35): Lizenznachweis oder Angabe der Lizenzart.

Platzhalter laut `check_doc.py`: 1 offen (`NACHWEIS`: 1, `OFFEN`: 0, `QUELLE`: 0, `PRÜFEN`: 0). Das Dokument ist damit nicht abgabefertig. Mein Vorschlag `[[PRÜFEN: Credential Guard …]]` aus M2 käme dazu, sobald der Prüfling ihn übernimmt.

## Rückfragen an den Prüfling

1. Ist die Datei ein Auszug oder die ganze Doku? Fehlen die Kapitel 3 und 7 absichtlich oder gibt es sie nicht (Kriterien 5 und 7 sowie M5 hängen davon ab)?
2. Wurden die Anmeldung auf Windows, Android und iOS und die Umstellung ohne Ausfall getestet, und wo liegt der Nachweis (Anlage, Datum)?
3. Wie ist die Zeit von 41 h entstanden? Enthält sie die Dokumentation, und was weist der Zeitnachweis aus?
4. Wie ist die Serverzertifikatsprüfung auf den Windows-Clients umgesetzt, und welche Versionen sind im Einsatz?
5. KI-Kennzeichnung: Hast du für diese Doku KI-Unterstützung genutzt (auch Rechtschreib- oder Stilkorrektur)? Ist das Dokument eine Abgabefassung oder ein Entwurf? Wenn ja, soll ich die Kennzeichnung (Werkzeug, Modell, Datum, Einsatzstelle) und den Abschnitt „Hilfsmittel“ mit Platzhaltern einfügen? Ohne KI-Einsatz ist der Punkt erledigt. Ungefragt ändere ich nichts.

Eine Projektakte (`projektakte.md`) gibt es nicht. Ich lege sie auf Wunsch im Arbeitsverzeichnis an, mit den Angaben aus diesem Review, deinen Antworten und dem KI-Einsatz-Protokoll.

## Empfohlene nächste Schritte

1. **Tests und Ergebnis belegen (H2, H3):** Testtabelle mit Anforderungsbezug, Positivtest je Plattform, nummerierte Anlage. Dazu ein Fazit mit Soll-Ist-Vergleich nach Phasen und Zielabgleich.
2. **Zeit klären (H1):** 41 h mit dem Zeitnachweis abgleichen und bei Bedarf bei der IHK nachfragen, bevor die Zahl im Fazit stehen bleibt.
3. **Entscheidung und Sicherheit nachschärfen (M1, M2, M3):** 5,9 auf 6,1 korrigieren, Skala und Kostenbegründung ergänzen, die erzwungene Serverprüfung auf allen Plattformen beschreiben und die Fragen zu NPS-Redundanz, Zugriffsgruppe und bestehenden Sitzungen mit je einem Satz beantworten.

## Bewertungsmaßstab

Skala 0–3 je Kriterium wie oben. Gesamtorientierung 19 / 30 Punkte (63 %), nur als Orientierung für diesen Auszug, ohne Notenwert und ohne Punkteprognose. Kriterien „n. a.“: 5 Wirtschaftlichkeit (Kapitel im Auszug nicht vorhanden) und 7 Dokumentation (Kunden- und Administratordokumentation und Anlagen nicht Teil der Datei). Sie sind aus der Gesamtorientierung herausgerechnet. Kriterium 10 (Formalien) ist nur für die sichtbaren Teile bewertet. Kriterium 8 (Quellen) ist ohne Literaturverzeichnis nur vorläufig bewertet.
