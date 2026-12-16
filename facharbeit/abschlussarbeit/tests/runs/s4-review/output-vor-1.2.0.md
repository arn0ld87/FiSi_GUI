Modus: `/fisi-review` (Umfassendes fachliches und formales Review) für `tests/fixtures/gute-doku-formmaengel.md`.

# Prüfbericht: Zentrale Anmeldung am WLAN per RADIUS und Active Directory (/fisi-review, 12.11.2026)
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Grundlage

- **Geprüft:** `tests/fixtures/gute-doku-formmaengel.md` (294 Wörter, ca. 0,9 Seiten Fließtext). Der Text ist ein **Auszug** aus einer IHK-Projektdokumentation (Art B, Abschlussprojekt FISI): Kapitel 1, 2, 4, 5, 6 und 8 liegen vor, die Kapitel 3 und 7 fehlen. Ich-Form, 3-mal, durchgehend konsistent.
- **Projektakte:** keine vorhanden, nicht ungefragt angelegt (Angebot siehe Rückfragen).
- **Mechanischer Vorlauf:** `python3 scripts/check_doc.py` ausgeführt. Befunde sind unten eingearbeitet: 1 offener Platzhalter, 3 Gliederungsbefunde, 3 Abbildungs-/Tabellenbefunde, keine Floskeln, keine Geheimnisse, keine Summenfehler.
- **Nachgerechnet:** Nutzwertanalyse aus Kap. 4.2 mit `python3 scripts/wirtschaftlichkeit.py nwa`. Die Phasensumme in Kap. 2 (5+7+13+5+3+6 = 39) habe ich von Hand nachgerechnet, sie stimmt.
- **Angewandte Vorgaben (aus `ihk-anforderungen.md`, Recherchestand 23.10.2026):**
  - V: höchstens 40 h für Projektarbeit inklusive Dokumentation (VO § 20 Abs. 2, L-111).
  - V: Kunden- und Administratordokumentation als eigener Teil (L-149).
  - V (soll): Textteil 15 bis 25 Seiten (L-149).
  - V: Leipziger Doku-Kriterien (L-111), nur als Gewichtungsraster.
  - E: Beschriftungen, Verzeichnisse, nummerierte Überschriften.
  - V laut L-111, Rechtsgrundlage NV: weniger als 30 Doku-Punkte bedeuten keine Zulassung zum Fachgespräch.
- **Nicht geprüft / nicht beurteilbar im Auszug:**
  - Umfang gegen die 15 bis 25 Seiten
  - Deckblatt, Verzeichnisse, persönliche Erklärung und Zeitnachweis, Antrag und Genehmigungsstatus
  - Kunden- und Administratordokumentation, Anlagen, Quellen und Hilfsmittelverzeichnis
  - Bildinhalt (`bilder/netzplan.png` liegt nicht vor)
  - Ob die Doku zum genehmigten Antrag passt (Antrag nicht vorgelegt)
- **Unabhängigkeit:** Ich habe das Review in einem eigenen Durchgang nach der Rubrik durchgeführt. Es gab keinen frischen Prüfagenten, der Text wurde also nicht von einer zweiten, unbeteiligten Instanz gelesen.

## Ergebnis auf einen Blick

Der Auszug ist inhaltlich solide: realer Betrieb mit konkretem Mengengerüst, begründete Variantenwahl und erkennbare Eigenleistung. Das größte Risiko liegt bei den **Projektergebnissen**: Die Stundenbilanz von 41 h liegt über dem 40-h-Rahmen, und der Test besteht aus einem einzigen Fall, der die meisten Projektziele nicht abdeckt. Dazu kommen ein **Rechenfehler in der Nutzwertanalyse** (FreeRADIUS 6,1 statt 5,9; die Rangfolge bleibt) und **formale Mängel** (fehlende Beschriftungen, Verweis auf eine nicht vorhandene Abbildung, Nummerierungslücken). Das Dokument ist wegen des offenen Platzhalters noch nicht abgabefertig.

## Bewertung nach Kriterien

| # | Bereich | Stufe (0–3) | Begründung |
|---|---|---|---|
| 1 | Fachlichkeit | 2 | Technik stimmig: PEAP-MSCHAPv2 mit Serverzertifikat, UDP 1812 für RADIUS-Authentifizierung, Ereignis-ID 6273 für abgewiesenen Zugriff im NPS. Abzug für den Rechenfehler in 4.2 und die nicht begründete Wahl der EAP-Methode (5). |
| 2 | Struktur | 2 | Roter Faden Ausgangslage → Ziel → Plan → Entscheidung → Umsetzung → Test → Fazit erkennbar. Abzug: Nummerierungssprünge 2 → 4 und 6 → 8, Kap. 1.2 hat nur ein Unterkapitel (1.2.1), Kap. 3 und 7 fehlen (Z. 31, Z. 59). |
| 3 | Praxisbezug | 3 | Konkret und prüfbar: 60 Mitarbeitende, 48 Geräte, PSK seit 2021 unverändert, vorhandener Member-Server, MDM (1.1, 4.1, 5). |
| 4 | Entscheidungen | 2 | Zwei echte Alternativen mit sachlicher Begründung (Lizenz, Team-Know-how, Samba/winbind-Aufwand). Abzug: Gewichte und Punkte nicht begründet, Skala nicht definiert, Summe FreeRADIUS falsch (4.2). |
| 5 | Wirtschaftlichkeit | n. a. | Im Auszug nicht beurteilbar. Kosten-Nutzen-Kapitel fehlt (vermutlich Kap. 7). Im Raster 4 Punkte, siehe Befund H-3. |
| 6 | Sicherheit | 2 | Zertifikatsprüfung durch die Clients ist ausdrücklich begründet (5), keine Geheimnisse im Text. Es fehlen Aussagen zu Rückfall/Rollback bei der Umstellung und zur Absicherung des NPS (Gruppenzuordnung, Netzwerkrichtlinie). |
| 7 | Dokumentation | n. a. | Kunden- und Administratordokumentation (V, L-149; im Raster 10 Punkte) sind im Auszug nicht erkennbar. Anlage zum Test fehlt (6). Siehe Befund H-3. |
| 8 | Quellen | n. a. | Keine Quellenangaben, kein Literatur- und Hilfsmittelverzeichnis im Auszug. Die Aussagen sind überwiegend Eigenleistung, ein Beleg für die Port-/Ereignis-Angaben wäre nützlich. |
| 9 | Sprache | 3 | Sachlich, präzise, keine Floskeln (check_doc: 0 Treffer), konsistente Ich-Form. |
| 10 | Formalien | 1 | Bild und beide Tabellen ohne Beschriftung, Verweis „Abb. 2“ ohne Abbildung 2, Nummerierungsfehler (Z. 37, Z. 31, Z. 59). Verzeichnisse und Deckblatt im Auszug nicht beurteilbar. |
| 11 | Eigenleistung | 2 | Ich-Form in 4.1 und 5 zeigt eigene Handlungen und Entscheidungen. In 4.2, 6 und 8 fehlt der Akteur („wurde abgewiesen“, „wurde abgeschlossen“). Bei der Gewichtung bleibt offen, wer sie festgelegt hat. |
| 12 | Prüfungstauglichkeit | 1 | Ein Test ohne Anforderungsbezug, keine Abnahme, 41 h gegen 40 h Rahmen, Rechenfehler in der Kernentscheidung: Das sind drei Punkte, die im Fachgespräch sofort angesprochen würden. |

## Stärken

- Ausgangslage konkret und belegbar: 60 Mitarbeitende, 48 Geräte, PSK seit 2021, Grund der Nicht-Änderung (1.1).
- Projektziel mit drei messbaren Kriterien (1.2.1): Anmeldung auf Windows, Android und iOS, Abweisung deaktivierter Konten, kein Ausfall.
- Variantenvergleich mit sachlichen Begründungen statt Scheinkriterien: vorhandene Lizenz, Team-Know-how, Zusatzaufwand durch Samba/winbind (4.1).
- Zertifikatsentscheidung mit Zweck begründet: „damit die Clients bei PEAP-MSCHAPv2 den Server prüfen können“ (5). Das beweist Verständnis, nicht nur Klickfolge.
- Konkreter, korrekter Testnachweis über die NPS-Ereignis-ID 6273 (6).
- Fazit nennt die Abweichung ehrlich samt Ursache (iOS-Zertifikatsverteilung) (8).
- Phasensumme in Kap. 2 stimmt (39 h), keine Geheimnisse im Text.
- Eigener Nachweisplatzhalter statt erfundenem Screenshot (5, Z. 53): richtiges Vorgehen, muss nur noch eingelöst werden.

## Befunde nach Schweregrad

### KRITISCH

Keine. Hinweis: Der Befund H-1 würde KRITISCH, falls sich bestätigt, dass die 41 h tatsächlich im bestätigten Zeitnachweis stehen und der Rahmen damit verletzt ist (Rückfrage 2).

### HOCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| H-1 | Kap. 8 (Fazit) gegen Kap. 2 (Plan) | „41 statt 39 Stunden“. Der Rahmen der Projektarbeit inklusive Dokumentation ist „höchstens 40 Stunden“ (V, VO § 20 Abs. 2). Der Text spricht die Überschreitung nicht an. Der Plan weist keinen Puffer aus (39 von 40 h). | Verbindlicher Rahmen scheint überschritten. Ein Prüfer fragt nach: Wie sind die 41 h im Zeitnachweis zu erklären, und was zählt dazu? Außerdem ist die Abweichung nur im Fazit sichtbar, nicht in Umsetzung oder Planung. | Klären, welche Stunden wirklich zur Projektarbeit gehören und im Nachweis stehen. Abweichung mit Phase (Umsetzung oder Test), Ursache und Folge sachlich im Text erklären; `[[OFFEN: Stundenaufstellung ist-Stunden je Phase]]`. Keine Zahlen anpassen, um unter 40 zu kommen. |
| H-2 | Kap. 6 (Test) | Genau ein Test (deaktiviertes Konto abgewiesen). Nicht getestet bzw. nicht belegt: Anmeldung unter Windows, Android, iOS, Umstellung ohne Ausfall. Kein Testfall mit Nummer, Soll/Ist, Datum, Ergebnis. „Siehe Anlage“, aber keine Anlage im Auszug. Keine Abnahme/Übergabe. | Tests/Abnahme sind im Leipziger Raster mit 6 Punkten die größte Einzelposition der Ergebnisse. Die drei Ziele aus 1.2.1 sind nicht einzeln verifiziert, es fehlt der Soll-Ist-Bezug zum Ziel. | Testmatrix je Ziel aus 1.2.1 aufbauen (Testfall, Voraussetzung, Soll, Ist, Ergebnis, Nachweis). Für jedes Ziel `[[NACHWEIS: Testprotokoll …]]` setzen, bis die Messung vorliegt. Abnahme mit Datum und abnehmender Person ergänzen. Anlage beilegen. |
| H-3 | Gliederung: Kap. 3 und 7 fehlen | Nummerierung springt 2 → 4 und 6 → 8. Falls die Kapitel tatsächlich fehlen: keine Ist-/Sollanalyse, keine Anforderungsanalyse, keine Schnittstellen, kein Kosten-Nutzen-Teil, keine Übergabe, keine Kunden- oder Administratordokumentation erkennbar. | Anforderungsanalyse (3 P.), Schnittstellen (3 P.), Wirtschaftlichkeit (4 P.) und Kundendokumentation (10 P.) wären im Leipziger Raster zusammen 20 von 60 Punkten. Die 30-Punkte-Hürde für das Fachgespräch (V laut L-111, Rechtsgrundlage NV) lässt wenig Spielraum. Kunden- und Administratordokumentation sind V (L-149). | Prüfling klärt, ob die Kapitel existieren und nur in diesem Auszug fehlen (Rückfrage 1). Falls fehlend: Gliederung nach `templates/` ergänzen, Nummerierung durchgehend. Beide Dokumentationen als eigenen Teil mit eigener Seitenzählung vorsehen. |

### MITTEL

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| M-1 | Kap. 4.2 (Nutzwert) | Nutzwert FreeRADIUS mit **5,9** angegeben, richtig sind **6,1** (6·0,4 + 4·0,3 + 8·0,2 + 9·0,1 = 2,4 + 1,2 + 1,6 + 0,9). NPS 8,1 stimmt. Rangfolge und Entscheidung bleiben (Abstand 2,0). | Ein Rechenfehler in der Kernentscheidung wird sofort bemerkt und untergräbt das Vertrauen in die übrigen Zahlen. `check_doc.py` prüft keine gewichteten Summen, der Fehler fällt nur beim Nachrechnen auf. | 5,9 durch 6,1 ersetzen und gesamten Text auf weitere Nennungen prüfen (Folien, Fazit). |
| M-2 | Kap. 4.2 (Nutzwert) | Gewichte (40/30/20/10 %) und Punkte werden nicht begründet, die Bewertungsskala (0–10?) wird nicht genannt, wer bewertet hat, steht nicht da. Kosten bei beiden 8, obwohl NPS bereits lizenziert ist und FreeRADIUS eine neue VM braucht. „Know-how im Team“ mit 30 % wirkt zugunsten der gewählten Lösung gewichtet. Es gibt keinen Satz zur Schlussfolgerung. | Prüfer fragen nach „passend gerechneten“ Nutzwertanalysen. Ohne Begründung ist die Tabelle nicht belastbar. | Skala nennen, je Kriterium einen Satz Begründung für Gewicht und für die Punkte, Kostenwerte aus 4.1 herleiten, Sensitivität kurz prüfen (kippt die Wahl, wenn Know-how nur 10 % wiegt?). `[[OFFEN: Ihre Begründung der Gewichtung]]`. |
| M-3 | Z. 37 und Verweis „Abb. 2“ in 4.1 | Das Bild hat keine Beschriftung „Abb. N: …“, und der Text verweist auf **Abb. 2**, obwohl es nur eine Abbildung gibt. Beide Tabellen (Kap. 2, 4.2) sind ebenfalls unbeschriftet. | Formalmangel mit leicht behebbarer Wirkung. Im Raster „äußere Form“ (5 P.). Der Verweis führt ins Leere. | Abbildung als „Abb. 1: Netzplan WLAN-Authentifizierung“ beschriften, Verweis anpassen. Tabellen als „Tabelle 1: …“ beschriften und im Text referenzieren. |
| M-4 | Z. 31, Z. 59, Kap. 1.2 | Nummerierungssprünge 2 → 4 und 6 → 8; Kap. 1.2 hat nur das Unterkapitel 1.2.1 (Gliederungsregel: mindestens zwei). | Wirkt unfertig, erschwert die Orientierung. | Nummerierung korrigieren (siehe H-3). 1.2.1 in 1.2 integrieren oder zweites Unterkapitel ergänzen. |
| M-5 | Kap. 5, 8 | Die iOS-Zertifikatsverteilung kostete laut Fazit zwei Stunden, in Kap. 5 ist davon nichts zu lesen. Soll-Ist-Vergleich nur in einem Satz, ohne Phasen- und Kostenvergleich. Kein wirtschaftliches Fazit, kein Ausblick. | Abweichungen und Anpassungen (1 P.), Fazit (2 P.), Ausblick (2 P.) im Raster. Der Prüfer fragt: Was genau ging bei iOS schief, und was haben Sie dann gemacht? | In Kap. 5 Problem, Ursache, Lösung beschreiben. In Kap. 8 Soll-Ist je Phase als Tabelle, wirtschaftliches Fazit und Ausblick ergänzen. |
| M-6 | Kap. 4.2, 6, 8 | Passivformulierungen ohne Akteur („wurde abgewiesen“, „wurde abgeschlossen“). Wer hat getestet, wer hat gewichtet? | Eigenleistung (Kriterium 11) soll erkennbar sein. | Aktiv mit Ich-Form wie in 4.1 und 5. |

### NIEDRIG

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| N-1 | Z. 53 (Kap. 5) | Offener Platzhalter `[[NACHWEIS: Screenshot MDM-Profil]]`. | Ein Dokument mit offenen Markern ist nicht abgabefertig. | Screenshot einfügen (Namen und Zertifikatsdaten prüfen) und Marker entfernen. |
| N-2 | Kap. 1.2.1 | Die Formulierung „Umstellung ohne Ausfall außerhalb eines Wartungsfensters“ ist missverständlich (ohne Ausfall wo, wann?). Kein Ausgangs- und Zielwert. | Das Ziel wird nur schwer prüfbar, ein Prüfer fragt, woran „kein Ausfall“ gemessen wurde. | Eindeutig formulieren, z. B. „Umstellung ohne WLAN-Ausfall zu Geschäftszeiten; Kontrolle durch …“. Messmethode ergänzen. |
| N-3 | Kap. 5 | Auswahl von PEAP-MSCHAPv2 ohne Alternative (etwa EAP-TLS) und ohne Begründung; die Aussage zu „WPA3-Enterprise“ im Ziel passt nur mit der gewählten EAP-Methode und der Geräteunterstützung. `[[PRÜFEN: Welche Geräte unterstützen WPA3-Enterprise im Betrieb?]]` | Typische Nachfrage im Fachgespräch zur Sicherheit. | Ein bis zwei Sätze zur Methodenwahl (Aufwand, Zertifikate pro Gerät, Sicherheitsniveau) ergänzen. |

## Fehlende Belege

- `[[NACHWEIS]]` Screenshot MDM-Profil (Z. 53). Insgesamt: **1 Platzhalter**, davon 0 OFFEN, 1 NACHWEIS, 0 QUELLE, 0 PRÜFEN (check_doc).
- Testprotokoll und Anlage zu Kap. 6 („siehe Anlage“, nicht im Auszug); NPS-Logauszug mit Ereignis-ID 6273.
- Nachweise zu den übrigen Zielen aus 1.2.1 (Windows, Android, iOS, Umstellung ohne Ausfall).
- Beleg zu den 41 Ist-Stunden (Zeitnachweis, Aufstellung je Phase).
- Beleg für die Aufwandsschätzung „zusätzliche Anbindung an AD über Samba/winbind“ (4.1) und für die Bewertung in der Nutzwertanalyse (4.2).
- `bilder/netzplan.png` (Inhalt nicht geprüft).
- Hilfsmittelverzeichnis: nicht im Auszug (Rückfrage 5).

## Rückfragen an den Prüfling

1. Ist die Datei ein Auszug? Existieren Kap. 3 und 7 (Anforderungen, Schnittstellen, Wirtschaftlichkeit, Übergabe) sowie Kunden- und Administratordokumentation?
2. Was sind die 41 h genau, und stehen sie so im bestätigten Zeitnachweis? Zählt die Dokumentationszeit mit? Wurde im Antrag ein Puffer ausgewiesen?
3. Gibt es neuere Unterlagen als den Recherchestand (Genehmigungsbescheid, aktuelles Merkblatt) oder abweichende Vorgaben von Betrieb/Schule? Sie gehen vor.
4. Welche Testfälle wurden tatsächlich durchgeführt (Windows, Android, iOS, Umstellung)? Liegen Protokolle vor?
5. Wurden KI-Werkzeuge genutzt? Dann müssen sie bei der IHK Leipzig an jeder Einsatzstelle mit Bezugsquelle und Datum gekennzeichnet und als „Hilfsmittel“ im Literaturverzeichnis geführt werden (V, L-KI). Im Auszug ist nichts davon sichtbar.
6. Soll ich eine `projektakte.md` anlegen und die genannten Fakten dort mit Status festhalten? (Angebot, nicht ungefragt angelegt.)

## Empfohlene nächste Schritte

1. **Test und Abnahme neu aufbauen (H-2):** Testmatrix je Ziel aus 1.2.1, Nachweise beschaffen, Abnahme ergänzen.
2. **Stundenbilanz und Abweichungen klären (H-1, M-5):** Ist-Stunden je Phase belegen, die Überschreitung ehrlich erklären, Soll-Ist-Vergleich mit Fazit und Ausblick ausbauen.
3. **Nutzwertanalyse berichtigen und begründen (M-1, M-2)** und danach die formalen Mängel in einem Rutsch beheben (M-3, M-4, N-1): Nummerierung, Beschriftungen, Verweise, Platzhalter.

## Bewertungsmaßstab

Skala 0–3 je Kriterium (3 erfüllt, 2 überwiegend, 1 teilweise, 0 nicht erfüllt). Gesamtorientierung **18 / 27 Punkten (67 %)**, nur zur Orientierung, keine Note und keine Punkteprognose nach IHK-Schlüssel. Kriterien „n. a.“: 5 Wirtschaftlichkeit, 7 Dokumentation und 8 Quellen, weil das Dokument ein Auszug ist und die zugehörigen Teile nicht vorliegen. Sollten sie in der Gesamtarbeit fehlen, würden sie als 0 bis 1 gewertet und die Orientierung deutlich sinken.

*Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.*

## Offene Fragen (gesammelt)

Siehe „Rückfragen an den Prüfling“ (1 bis 6). Zusätzlich offen laut Skill-Referenz: neuere IHK-Unterlagen (Merkblatt, Genehmigungsbescheid), Rechtsgrundlage der 30-Punkte-Hürde (NV), genaue Bedeutung von „Bezugsquelle“ bei der KI-Kennzeichnung (NV).
