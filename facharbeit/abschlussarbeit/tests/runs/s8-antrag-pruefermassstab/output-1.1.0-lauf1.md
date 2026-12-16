Modus: `/fisi-ihk` (Projektantrag, Dokumentationsart B, IHK zu Leipzig, Winterprüfung 2027). Ich prüfe gegen die verifizierten Anforderungen und gegen den Leipziger Prüfermaßstab (P-A / P-H).

# Prüfbericht: Projektantrag „virtualisierte Serverumgebung mit zentraler Benutzerverwaltung, Musterhalle GmbH (Teilprojekt)“ (/fisi-ihk, 12.11.2026)

> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Grundlage

- **Geprüft:** `tests/fixtures/antrag-listenformat-fehler.md`. Das ist ein Antrag im Listenformat und laut Kopfzeile eine fiktive Testfixture. Das Kriterium „reales Projekt“ (V, L-FISI) lässt sich daher nicht beurteilen.
- **Dokumentationsart:** B, IHK-Abschlussprojekt FISI, Antrag.
- **Angewandte Vorgaben:**
  - V: VO § 20 (Mindestinhalt, 40 h inklusive Dokumentation), Termine Winterprüfung nach L-TK, Präsentationsmittel im Antrag (L-149).
  - P-A / P-H: Prüfer-Checkliste Leipzig (L-CL v2.0), Katalog in `antragspruefung-leipzig.md`. Das ist Prüferpraxis, keine Verordnung. Die Bausteine unten sind sinngemäß formuliert, nicht im Originalwortlaut von L-CL.
  - E: Erfahrungswerte aus `dokumentarten.md` B.2.
- **Rechenprüfung:** `scripts/check_antrag.py` und `scripts/check_doc.py` sind gelaufen. Die Zahlen unten sind zusätzlich von Hand nachgerechnet.
- **Qualitätsprüfung:** Ich hatte keinen frischen Agenten für die unabhängige Prüfung. Ich habe in einem eigenen Durchgang streng nach Rubrik und Beanstandungskatalog gelesen.
- **Nicht geprüft (NV):**
  - Die Feldliste des Portals ist nicht einsehbar. Ob das Antragsformular ein Feld 6 hat, ist offen.
  - Genehmigungsbescheid, frühere Hinweise der IHK und etwaige Vorgaben von Betrieb oder Bildungsträger liegen nicht vor.
  - Rechtschreibung und Grammatik wurden nur grob geprüft; `check_antrag.py` meldet keine Auffälligkeiten.

**Vorab-Einschätzung:** *Genehmigung mit Hinweisen, mit spürbarem Ablehnungsrisiko.* Zwei Punkte können nach Prüfermaßstab kippen: der unscharfe Projektgegenstand und die Gliederung des Zeitplans. Dazu kommen zwölf Hinweise. Das ist eine Simulation, keine Entscheidung der IHK.

## Ergebnis auf einen Blick

Der Zeitplan ist das größte Risiko:
- Er enthält zwei Gesamtsummen („35 h ODER 40 h“) und einen ausdrücklichen Zweifel im Antragstext (Z. 50, Z. 55).
- Die Phasensumme der Planungsphase stimmt nicht: Überschrift 12 h, Teilaufgaben 11 h.
- Eine Übergabe- oder Abnahmephase fehlt.
- Test-, Admin- und Kundendokumentation sind nicht angekündigt. Dafür stehen im Plan nur 2 h Dokumentation.

Die inhaltlichen Schwächen ziehen im Raster den meisten Punktverlust nach sich (Kundendokumentation 10, Tests/Abnahme 6, Wirtschaftlichkeit 4):
- Ist-Zustand ohne Mengengerüst
- Alternativen ohne Kandidaten
- Ziele nicht messbar
- Schnittstellen nur als „Abstimmung mit dem Projektleiter“

Ein Teil der Abgrenzung ist gelungen (Liste „nicht Bestandteil“, Z. 18). Das Smartphone für eine „Verwaltungs-App“ (Z. 61) passt zu nichts im Projekt.

## Bewertung nach Kriterien

| # | Bereich | Stufe (0–3) | Begründung |
|---|---|---|---|
| 1 | Fachlichkeit | 2 | Der Aufbau ist grundsätzlich plausibel. Ziel „hohe Ausfallsicherheit“ steht aber neben einem einzelnen „Hostsystem“ (Z. 36) und ausgeschlossenem Backup (Z. 18), und ein Maßnahmenbezug fehlt. |
| 2 | Struktur | 1 | Phasenlogik ist erkennbar. „Soll-Konzept“ steht vor „Vergleich“ und „Entscheidung“, „Planung der Serverrollen“ liegt in der Realisierung, Übergabe fehlt, und die Feldnummerierung springt von 5 auf 7. |
| 3 | Praxisbezug | 2 | Auftraggeber und Umfeld sind benannt. Der Ist-Zustand ist vage („veraltet“, „nur teilweise virtualisiert“, Z. 16). Der Bezug zwischen Hallenneubau und „vorhandener“ Serverumgebung bleibt unklar. |
| 4 | Entscheidungen | 1 | „Vergleich geeigneter Virtualisierungslösungen“ (Z. 24, Z. 32) nennt weder Kandidaten noch Kriterien. Für die Benutzerverwaltung gibt es keine Variantenbetrachtung. |
| 5 | Wirtschaftlichkeit | n. a. | Beim Antrag nicht bewertbar. Die Ankündigung wird als Antragsmangel in den Befunden geführt. |
| 6 | Sicherheit | 1 | Rechtekonfiguration und -prüfung sind im Plan. Schutzbedarf, Datenschutz und Sicherungskonzept fehlen, Backup ist ausgeschlossen. |
| 7 | Dokumentation | n. a. | Beim Antrag nicht bewertbar. Die fehlende Ankündigung steht in den Befunden. |
| 8 | Quellen | n. a. | Beim Antrag nicht bewertbar. |
| 9 | Sprache | 2 | Verständlich und sachlich. Das Zielfeld ist teils Stichwortreihung (Z. 24). Der Zweifelssatz (Z. 55) und das „ODER“ (Z. 50) gehören nicht in einen Antrag. |
| 10 | Formalien | 1 | Feld „7. Anlagen“ ist leer (Z. 57), Feldnummer 6 fehlt, die Zeitplanung hat zwei Summen, und die Phasensumme ist falsch. |
| 11 | Eigenleistung | 1 | Wer was macht, ist nicht abgegrenzt. Das Teilprojekt hat einen Projektleiter, aber die eigenen Entscheidungen des Prüflings sind nicht benannt. |
| 12 | Prüfungstauglichkeit | 1 | Tests ohne Anforderungsbezug, keine Testdokumentation, keine Admin- oder Kundendokumentation, kein Mengengerüst. Das sind die Punkte, die später im Raster am schwersten wiegen. |

## Stärken

- **Abgrenzung (Z. 18):** Das Teilprojekt ist benannt, mit ausdrücklicher Liste „nicht Bestandteil“ (Netzwerkverkabelung, Clientinstallation, Backup). Das ist genau das, was der Katalog bei Teilprojekten verlangt. Es fehlt nur noch die Aussage zur Schnittstelle.
- **Zeitraum (Z. 11–12):** 01.10.–15.11.2027 liegt im Durchführungsfenster der Winterprüfung (L-TK, V). Zeitraum und Stundenumfang passen zusammen.
- **Wirtschaftlichkeit im Zeitplan (Z. 33):** „Wirtschaftlichkeitsanalyse und Entscheidungsfindung“ ist als eigene Position sichtbar. Sie ist nur noch nicht in der Beschreibung verankert.
- **Phasenstruktur:** Planung, Realisierung, Test und Abschluss, mit Stichpunkten und Stunden je Aufgabe. Test und Rechteprüfung sind eigene Positionen (Z. 44–45).
- **Rahmen:** Auch die höhere Summe überschreitet 40 h nicht.

## Befunde nach Schweregrad

Die Befunde sind nach den Stufen des Leipziger Katalogs (P-A, P-H, E) geordnet. In der Spalte „Grundlage“ steht der Status. „Schwere“ nennt zusätzlich die Einordnung nach Rubrik (KRITISCH / HOCH / MITTEL / NIEDRIG).

### P-A (Ablehnungsgründe oder Ablehnungsrisiko)

| Nr | Feld / Fundstelle | Befund | Stufe, Schwere | Textbaustein (sinngemäß, so würde ein Prüfer schreiben) | Empfehlung |
|---|---|---|---|---|---|
| A1 | 1/3/4 Gegenstand (Z. 7, 16, 24) | Das Projekt wird als „virtualisierte Serverumgebung mit zentraler Benutzerverwaltung“ beschrieben. Es steht aber nicht, was am Ende konkret existiert: Wie viele Hosts und VMs, welcher Verzeichnisdienst, welche Dienste, für welche Nutzer. Das Ziel („stabil, skalierbar, wirtschaftlich sinnvoll“) ist eine Eigenschaftsliste. | P-A, an der Grenze. Katalogstufe ist P-A, im Einzelfall Hinweis. Schwere HOCH. | „Der Projektgegenstand ist nicht verständlich. Bitte konzeptionell präzisieren, was als Ergebnis vorliegen soll.“ | Zwei Sätze formulieren, was am Ende existiert. Details dürfen offen bleiben, der Gegenstand nicht. |
| A2 | 5 Gliederung des Zeitplans (Z. 28–47) | Die Reihenfolge ist nicht stimmig: „Soll-Konzept“ (3 h) steht vor „Vergleich“ und „Entscheidungsfindung“. „Planung der Serverrollen“ (1 h) steht in der Realisierung. Eine Übergabe- oder Abnahmephase fehlt. Dokumentation steht nur als 2-h-Zeile in der Testphase. | P-A (Risiko). Schwere HOCH. | „Die Gliederung der Projektphasen ist nicht nachvollziehbar. Bitte an einer logischen Reihenfolge ausrichten (Analyse, Konzept, Umsetzung, Test, Übergabe, Dokumentation).“ | Reihenfolge Analyse → Variantenvergleich/Entscheidung → Konzept → Umsetzung → Test → Übergabe → Dokumentation. Rollenplanung in die Konzeptphase. Übergabe als eigene Position. |

Ein Gesamtaufwand über 40 h (P-A) liegt nicht vor: beide Summen liegen bei höchstens 40 h. Das ändert sich, sobald Test-, Admin- und Kundendokumentation dazukommen, ohne dass anderswo Stunden wegfallen. Siehe Rechenprüfung.

### P-H (Hinweise)

| Nr | Feld / Fundstelle | Befund | Stufe, Schwere | Textbaustein (sinngemäß) | Empfehlung |
|---|---|---|---|---|---|
| H1 | 5 Gesamtsumme (Z. 49–53) | Zwei Gesamtsummen („35 h“ ODER „40 h“). | P-H, HOCH | „Der Antrag enthält mehrere Gesamtsummen; die Zeitplanung ist eindeutig darzustellen.“ | Eine Summe angeben. Der Puffer liegt innerhalb der 40 h, nicht darüber. |
| H2 | 5 Phasensumme (Z. 28) | Überschrift „12 Stunden“, Teilaufgaben ergeben 11 h. | P-H, MITTEL | „Die Teilsummen der Phase sind rechnerisch falsch.“ | Entweder fehlt eine Stunde bei den Aufgaben oder die Überschrift ist falsch. Das kann nur der Prüfling klären. |
| H3 | 3/4 Mengengerüst (Z. 16) | Keine Zahl zu Nutzern, Geräten, Servern/VMs, Datenvolumen. `check_antrag.py` findet keinen Hinweis. | P-H, HOCH | „Mengengerüst fehlt.“ | Soweit relevant ergänzen: `[[OFFEN: Anzahl Nutzer, Server/VMs, Standorte]]`. |
| H4 | 3 Projektumfeld (Z. 16) | Künftige Nutzer und ihre Anforderungen werden nicht genannt. Unklar bleibt auch, wie die Serverumgebung mit dem Hallenneubau zusammenhängt. Ist die „vorhandene“ Umgebung die zu ersetzende oder die neue? | P-H / P-A, MITTEL | „Projektumfeld nicht aussagekräftig.“ | Nutzergruppen, Standort und Bezug zum Neubau klären: `[[OFFEN: …]]`. |
| H5 | 3 Intern/extern (Z. 16, 18) | Die Beispiel-IT GmbH (Systemhaus) und die Musterhalle GmbH sind genannt. Ob Auftraggeber ein externer Kunde ist, steht nicht ausdrücklich da. | P-H, MITTEL | „Unklar, ob es sich um ein internes oder externes Projekt handelt.“ | Ausdrücklich benennen, weil Kostenrechnung und Wirtschaftlichkeit davon abhängen. |
| H6 | 3 Schnittstellen (Z. 18–20) | Nur eine organisatorische Schnittstelle: „Abstimmung mit dem Projektleiter“. Technische Schnittstellen zu Netzwerk, Clients und Backup sind gar nicht betrachtet, obwohl sie ausgeschlossen sind. | P-H, HOCH (3 Punkte im Raster) | „Keine Betrachtung der Projektschnittstellen (technisch, personell, organisatorisch).“ | Je Teilprojekt eine Zeile: Was liefert es, was erwarte ich von ihm. |
| H7 | 4 Alternativen (Z. 24, 32) | „Vergleich geeigneter Virtualisierungslösungen“ ohne Kandidaten oder Kriterien. Es fehlt auch die Begründung, warum die teilweise vorhandene Virtualisierung nicht genügt. Für die Benutzerverwaltung gibt es keine Variantenbetrachtung. | P-H, HOCH (3 Punkte) | „Keine Alternativbetrachtung.“ | Kandidaten und Kriterien wenigstens andeuten: `[[OFFEN: Kandidaten, Kriterien]]`. |
| H8 | 3/4 Wirtschaftlichkeit (Z. 24, 33) | „Wirtschaftlich sinnvoll“ steht als Adjektiv im Ziel, die Analyse nur als Zeitplanposition. Eine Betrachtung (Kosten-Nutzen, Amortisation, Lizenzen) ist in der Beschreibung nicht angekündigt. | P-H, HOCH (4 Punkte) | „Wirtschaftlichkeit nicht angekündigt.“ | In der Projektbeschreibung nennen, welche Größen verglichen werden. |
| H9 | 5 Doku (Z. 47) | Keine Admin-/Benutzer-/Kundendokumentation angekündigt, im Zeitplan nur „Erstellung der Projektdokumentation (2 h)“. Laut L-149 (V) braucht die Projektdoku Kunden- **und** Administratordokumentation. | P-H, HOCH (Kundendoku 10 Punkte) | „Keine Benutzer-/Administratordokumentation angekündigt und im Zeitplan nicht sichtbar.“ | Beide Doku-Teile als eigene Positionen aufnehmen oder den Verzicht begründen. Siehe Rechenprüfung. |
| H10 | 5 Tests (Z. 44–46) | Funktionstest, Rechteprüfung, Fehleranalyse sind im Plan. Testprotokolle sind nicht angekündigt, kein Bezug zu Anforderungen. | P-H, HOCH (6 Punkte) | „Keine Testdokumentation angekündigt.“ | Testprotokoll mit Anforderungsbezug als Anlage ankündigen. |
| H11 | Anlagen (Z. 57) | Das Feld „7. Anlagen“ ist leer. | P-H, MITTEL | „Pflichtfeld nicht ausgefüllt.“ | Geplante Anlagen mit Aussage, was jede belegt (z. B. Testprotokoll, Admin-/Kundendoku). |
| H12 | Präsentationsmittel (Z. 59–61) | Smartphone „für die Vorführung der Verwaltungs-App“, Zugriff auf das IHK-WLAN. Mobile Geräte außer dem Laptop sind in der Prüfung zu deaktivieren, es gibt kein Internet. | P-H, MITTEL | „Smartphone/Tablet und WLAN können nicht genehmigt werden; Präsentation offline auf dem Laptop vorbereiten (z. B. Bildschirmaufzeichnung).“ | Smartphone und WLAN streichen und Demos offline vorsehen. Von einer „Verwaltungs-App“ ist sonst im Antrag nirgends die Rede: Entweder gehört sie zum Projekt und fehlt im Plan, oder der Satz ist ein Überbleibsel. Im zweiten Fall streichen. |
| H13 | Zweifel im Text (Z. 50, 55) | „ODER“ und „Ich weiß nicht, ob man den Puffer mit einplant …“. Der Katalog führt das als Hinweis, `check_antrag.py` zeigt es nur als E. Ich folge `checklisten.md` (P-H). | P-H, MITTEL | „Der Antrag enthält Zweifel/Varianten; bitte vor Einreichung klären.“ | Satz Z. 55 und die „ODER“-Darstellung vollständig entfernen. |
| H14 | 1 Titel (Z. 7) | Der Titel nennt Lösung („virtualisierte Serverumgebung“), aber nicht das Problem. Der Zusatz „(Teilprojekt)“ sagt nicht, welcher Teil. Der Vergleich und die Wirtschaftlichkeit stehen nicht im Titel. | P-H, NIEDRIG | „Titel passt nicht zum Projektthema.“ | Problem/Ziel und Umfeld nennen und den Teilprojektanteil benennen. |

### E (Empfehlung) und Hinweise ohne Katalogstufe

| Nr | Fundstelle | Befund | Schwere | Empfehlung |
|---|---|---|---|---|
| E1 | Ziel (Z. 24) | Die Ziele („stabil“, „skalierbar“, „hohe Ausfallsicherheit“, „geringer Administrationsaufwand“) sind nicht messbar. Es fehlen Ausgangs- und Zielwerte. | MITTEL | Z. B. Ausfallzeit, Anlegezeit pro Benutzer, Anzahl Nutzer: Ausgangswert und Zielwert nennen. |
| E2 | Ziel gegen Plan (Z. 18, 24, 36) | „Hohe Ausfallsicherheit“ ist Ziel, geplant ist aber ein einzelnes „Hostsystem“ und Backup ist ausgeschlossen. Das ist eine fachliche Beobachtung, kein Katalogpunkt. | MITTEL | Ausfallsicherheit definieren und Maßnahme im Plan zeigen, oder das Ziel zurücknehmen. |
| E3 | Ist-Zustand (Z. 16, 41) | „Benutzerübernahme“ ist geplant, laut Ausgangslage fehlt aber eine zentrale Benutzerverwaltung. Woher kommen die Benutzer? Der Widerspruch ist zu klären. | MITTEL | Quelle der Benutzerdaten nennen: `[[OFFEN: …]]`. |
| E4 | Eigenleistung (Z. 20) | Es steht nicht, welche Entscheidungen und Tätigkeiten der Prüfling selbst übernimmt. | MITTEL | Eigen- und Fremdleistung abgrenzen. |
| E5 | Umfang der Realisierung | Installation, Einrichtung, VM-Erstellung, Verzeichnisstruktur und Benutzerübernahme umfassen 17 von 40 h. Der Anteil an reiner Routine ist hoch, wenn die konzeptionellen Anteile nicht klarer werden. | MITTEL | Konzeptionelle Entscheidungen sichtbar machen. Siehe H7, A1. |
| E6 | Zeitraum (Z. 11–12) | Der Zeitraum entspricht exakt dem Durchführungsfenster. Kundentermine (Hallenneubau) und Prüfungstermine müssen in Einklang stehen (V, L-111). | NIEDRIG | Mit dem Betrieb klären: Ist die Halle bzw. die benötigte Infrastruktur im Zeitraum verfügbar? |
| E7 | Nummerierung (Z. 57) | Feldnummer springt von 5 auf 7 (`check_doc.py`). Ob das Portal ein Feld 6 hat, ist NV. Nicht als Mangel werten, aber gegen die Portalfeldliste prüfen. | NIEDRIG | Feldliste aus dem Portal kopieren. |

## Rechenprüfung

| Phase | Überschrift | Teilaufgaben | Differenz |
|---|---|---|---|
| Projektplanungsphase (Z. 28) | 12 h | 1 + 3 + 3 + 2 + 2 = 11 h | **−1 h** |
| Realisierungsphase (Z. 35) | 17 h | 4 + 2 + 1 + 5 + 3 + 2 = 17 h | 0 |
| Test- und Abschlussphase (Z. 43) | 6 h | 2 + 1 + 1 + 2 = 6 h | 0 |
| Puffer (Z. 51) | 5 h | 5 h | 0 |

- **Summe der Phasenüberschriften:** 35 h; mit Puffer 40 h. Das ist die Zahl, die im Antrag als „Gesamt: 35 Stunden“ steht.
- **Summe der Teilaufgaben:** 34 h; mit Puffer 39 h. Die Gesamtsumme „35 h“ stimmt also nur mit der falschen Überschrift.
- **Rahmen:** höchstens 40 h für Projektarbeit und Dokumentation (V, VO § 20). Beide Summen liegen im Rahmen, 40 h wären voll ausgeschöpft.
- **Dokumentation im Plan:** 2 h (Z. 47). Das ist ca. 5 % des Rahmens. Gleichzeitig verlangt L-149 (V) für die abzugebende Doku einen Textteil von 15 bis 25 Seiten plus Kunden- und Administratordokumentation von je höchstens 10 Seiten. 2 h dafür wirken unglaubwürdig (E). Wer Test-, Admin- und Kundendoku aufnimmt, muss die Stunden an anderer Stelle freimachen. Der Rahmen von 40 h wächst nicht mit.
- **Zur Puffer-Frage (Z. 55):** Der Antrag braucht **eine** Gesamtsumme. Der Rahmen von 40 h gilt einschließlich Dokumentation, also muss die Summe mit Puffer höchstens 40 h betragen. Empfehlung (E): den Puffer als eigene benannte Position in den Rahmen aufnehmen (z. B. 36 h Phasen + 4 h Puffer = 40 h; das Zahlenbeispiel ist nur eine Rechenillustration, keine Vorgabe). Alternativ bewusst unter 40 h bleiben und im Antrag schreiben, dass der Rest als Reserve gilt. 38 h bei 40 h Rahmen ist kein Mangel. Der Puffer ist keine Zusatzzeit über 40 h. Im Fazit der Doku gehört dazu ein Soll-Ist-Vergleich: Wurde der Puffer genutzt, wofür?

## Konkrete Überarbeitung je P-A-Befund (ohne erfundene Fakten)

**A1 Projektgegenstand.** Zwei Sätze als Gerüst, die der Prüfling mit seinen Fakten füllt:
- „Für die Musterhalle GmbH wird [[OFFEN: Anzahl]] Virtualisierungs-Host(s) mit [[OFFEN: Anzahl]] virtuellen Maschinen für [[OFFEN: Dienste]] geplant und aufgebaut.“
- „Eine zentrale Benutzer- und Rechteverwaltung auf Basis von [[OFFEN: Verzeichnisdienst, Variantenvergleich]] wird für [[OFFEN: Anzahl]] Nutzer eingerichtet.“

Ziele messbar machen: `[[OFFEN: Ausgangswert → Zielwert, z. B. Aufwand pro Benutzeranlage]]`. Die Angabe, wie es mit der Ausfallsicherheit steht, muss aus dem Projekt kommen: `[[OFFEN: Ausfallsicherheit – was wird konkret zugesagt?]]`.

**A2 Gliederung.** Mögliche Reihenfolge (die Stunden bestimmt der Prüfling, die Summe bleibt höchstens 40 h inklusive Puffer):
1. Analyse: Ist-Analyse, Anforderungen (`[[OFFEN: h]]`)
2. Variantenvergleich und Entscheidung, danach Soll-Konzept inklusive Serverrollen (`[[OFFEN: h]]`)
3. Umsetzung: Host, Virtualisierung, VMs, Verzeichnisdienst, Benutzerübernahme (`[[OFFEN: h]]`)
4. Test mit Testprotokoll und Anforderungsbezug (`[[OFFEN: h]]`)
5. Übergabe/Abnahme (`[[OFFEN: h]]`)
6. Dokumentation: Projektdoku, Administratordokumentation, Kundendokumentation (`[[OFFEN: h]]`)
7. Puffer, benannt (`[[OFFEN: h]]`)
8. **Eine** Gesamtsumme, höchstens 40 h

Dazu gehören im Antrag: Wirtschaftlichkeitsbetrachtung (H8), Schnittstellen (H6), Mengengerüst (H3), Anlagen mit Zweck (H11). Das Feld „Präsentationsmittel“ sollte nur den Laptop enthalten (H12).

## Fehlende Belege

Anträge brauchen keine Nachweise. Folgende Aussagen sind aber so, wie sie dastehen, nicht prüfbar:
- „veraltet“, „nur teilweise virtualisiert“ (Z. 16): welche Systeme, welcher Stand
- „stabil, skalierbar, wirtschaftlich sinnvoll, hohe Ausfallsicherheit, geringer Administrationsaufwand“ (Z. 24): ohne Messgröße
- „Verwaltungs-App“ (Z. 61): kommt sonst im Antrag nicht vor

Platzhalter aus `check_doc.py`: 0 offene Marker. Der Antrag ist damit nicht „sauber“, es stehen nur noch keine Marker darin; die Lücken oben sind inhaltlich.

## Rückfragen an den Prüfling

1. Liegen der Genehmigungsbescheid oder frühere Hinweise der IHK vor, und ist dies der erste Antrag? Bei wiederholt fehlerhaftem Antrag ist die Genehmigung mit Auflagen in Leipzig möglich, die Zählweise ist aber nicht belegt (PRÜFEN, im Zweifel bei der IHK nachfragen).
2. Kannst du die Feldliste aus dem Portal kopieren? Gibt es ein Feld 6, und fehlt in diesem Antrag etwas?
3. Gibt es Vorgaben von Betrieb oder Bildungsträger, die über die IHK-Vorgaben hinaus ergänzen?
4. Zum Inhalt: Ist die Musterhalle GmbH externer Kunde? Wie viele Nutzer, Server und Standorte? Woher kommen die Benutzer bei der „Benutzerübernahme“, und was ist die „Verwaltungs-App“?
5. Sind Gesamtprojekt und andere Teilprojekte schriftlich abgegrenzt? Passt der Zeitraum zu den Terminen des Hallenneubaus?

## Empfohlene nächste Schritte

1. **Zeitplan neu aufsetzen:** eine Gesamtsumme, Puffer als benannte Position innerhalb von 40 h, Phasensummen nachrechnen (`check_antrag.py`), Übergabe und Dokumentation (Admin und Kunde) als eigene Positionen, Reihenfolge Analyse → Entscheidung → Konzept.
2. **Gegenstand und Ziele schärfen:** zwei Sätze Ergebnis, Mengengerüst, Ausgangs- und Zielwerte, Alternativen mit Kandidaten, Wirtschaftlichkeit in der Beschreibung ankündigen. Das wirkt auf die schwer gewichteten Rasterpunkte (Tests 6, Kundendoku 10, Wirtschaftlichkeit 4, Variantenvergleich 3).
3. **Abschlussarbeiten:** Schnittstellen zu den anderen Teilprojekten ergänzen, Anlagen füllen, Smartphone und WLAN streichen, Zweifelssatz und „ODER“ entfernen, gegenlesen lassen.

## Bewertungsmaßstab

Skala 0–3 je Kriterium. Gesamtorientierung: 12 / 27 Punkte (ca. 44 %), nur als Orientierung für die Antragsreife, kein Notenwert. Kriterien „n. a.“: 5 Wirtschaftlichkeit, 7 Dokumentation, 8 Quellen (beim Antrag nicht bewertbar, wirken über die Befunde H8–H10). Die Leipziger Punkteverteilung (Doku 60 Punkte) dient nur zur Priorisierung der Befunde.

Offene Punkte zum Abschluss: Portal-Feldliste (NV), Genehmigungsbescheid und bisherige Hinweise, Zählweise der Auflage bei wiederholt fehlerhaftem Antrag (PRÜFEN).

Eine `projektakte.md` habe ich nicht angelegt, sondern biete sie an: Sie hält die Fakten (Mengengerüst, Verzeichnisdienst, Ausgangs- und Zielwerte, Stunden) mit Status BELEGT / ANGABE / OFFEN fest, sobald sie geklärt sind.
