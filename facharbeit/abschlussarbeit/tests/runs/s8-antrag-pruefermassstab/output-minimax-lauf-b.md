# Projektantrag-Prüfung im Modus /fisi-ihk

**Modus:** /fisi-ihk · **Dokumentart:** B – IHK-Abschlussprojekt FISI
**Geprüfte Datei:** \`tests/fixtures/antrag-listenformat-fehler.md\`
**Profil:** Fachinformatiker/-in Systemintegration, IHK zu Leipzig, FIAusbV 2020 → der 40-h-Rahmen und der Leipziger Prüfermaßstab sind anwendbar.

---

## 0. Vorbemerkung: Maßstab und Arbeitsweise

**Prüfmaßstab**

- \`references/ihk-anforderungen.md\` (Stand 23.10.2026) – verbindlich sind nur die Punkte mit Status **V** / **V (soll)** (VO § 20, L-149, L-TK).
- \`references/antragspruefung-leipzig.md\` – Beanstandungskatalog aus der internen Prüfer-Checkliste **L-CL**, Status **P** (Prüferpraxis Leipzig): **P-A** = Ablehnungsgrund, **P-H** = Hinweis. Keine Verordnung – die Prüfer beanstanden danach erfahrungsgemäß, nicht nach Vorschrift.
- \`references/checklisten.md\` → Checkliste „Projektantrag (IHK)" sowie \`references/dokumentarten.md\` B.1/B.2.
- Textbausteine: Originalwortlaut aus \`research/L-CL-checkliste-textbausteine-v2.0.md\` (geladen) – die Spalte „Textbaustein-Vorschlag" zitiert ihn, wo er zum Befund passt; wo der Katalog keinen Baustein kennt, gibt es keinen (Stufe E).

**Maschinelle Vorprüfung:** \`python3 scripts/check_antrag.py tests/fixtures/antrag-listenformat-fehler.md\` (und mit \`--strict\`) – Exit-Code **1** (Rechen-/Rahmenbefund, keine formatbedingte Fehlermeldung). Das Skript ist eine Heuristik: **Exit 0 hätte nicht „bestanden" bedeutet**; hier war der Rückgabewert 1, das Skript meldet 2 (nichts geprüft) trat nicht auf. Markdown-Datei, also keine Konvertierungs- oder Layoutverluste.

**Unabhängige Prüfung:** Zweitdurchgang nach dem Katalog, ohne den eigenen Entwurf im Blick zu haben; die Befunde wurden gegen das Skriptergebnis abgeglichen (Übereinstimmung bei Stunden, Anlagen, Schnittstellen, Test-/Admindoku, intern/extern, Mengengerüst, Präsentationsmittel, „ODER"-Variante).

> *Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.*

---

## 1. Vorab-Einschätzung

**Ablehnungsrisiko** – ein P-A-Befund mit zwei Ausprägungen im Zeitplan (Logik der Phasenfolge **und** fehlende Kernphase Übergabe/Abnahme) sowie 15 P-H-Hinweise.

Nach der Entscheidungshilfe des Skills liegt mit „Gliederung nicht nachvollziehbar" ein P-A-Kriterium mit zwei Ausprägungen vor; realitätsnah ist das Ergebnis aber eine **Nachbesserung mit Hinweisen**, weil beide Punkte in einem Durchgang korrigierbar sind. **Ohne diese Korrektur ist eine Ablehnung nicht ausgeschlossen.** Rechnerisch liegt der Antrag im Rahmen (39 h korrigiert bzw. 40 h deklariert ≤ 40 h) – die Ablehnungsgefahr hängt ausschließlich an Aufbau und Vollständigkeit, nicht an der Stundenzahl.

---

## 2. Befundtabelle

| Nr | Feld | Befund | Stufe | Textbaustein-Vorschlag |
|---|---|---|---|---|
| 1 | 1 Projektthema | Titel nennt die **Lösung** („virtualisierte Serverumgebung") und den Kunden, nicht Problem und Ziel; passt nur schwach zum Zieltext („stabile, skalierbare … Serverumgebung"); die Zweitprüfung hält den Titel/Sollbezug für grundsätzlich vertretbar, P-H bleibt hier wegen der schwachen Assoziation. | **P-H** | „Bitte überdenken Sie Ihren Projekttitel, um eine bessere Assoziation zu Ihrem Projektziel herzustellen." |
| 2 | 2 Durchführungszeitraum | 01.10.–15.11.2027 passt **exakt** zum Winterfenster (Durchführung 01.10.–15.11.). Ob der Zeitraum zu deinem Arbeitspensum passt (Urlaub, Nebenprojekt, Betriebsabläufe), ist von hier aus nicht prüfbar. | E | *kein Baustein* – Empfehlung: Verfügbarkeit und Termine des Kunden gegen die 40 h gegenprüfen, bevor du die Phasen zusagst. |
| 3 | 3 Ausgangssituation / Projektumfeld | „Künftige Nutzer und deren Anforderungen" fehlen: wer nutzt die Umgebung (Mitarbeiter der Musterhalle GmbH), welche Anforderungen, wie viele? | **Hinweis, bei deutlichem Mangel Ablehnung** | „Betrachten Sie die künftigen Nutzer und deren Anforderungen." |
| 4 | 3 Ausgangssituation | **Mengengerüst fehlt**: „veraltet und nur teilweise virtualisiert" ohne Zahlen (Nutzer, Server, VMs, Datenvolumen). | **P-H** | „Der Umfang/das Mengengerüst der zu verarbeitenden Daten ist nicht ersichtlich. Stellen Sie dies bitte deutlich innerhalb Ihrer Projektarbeit heraus." |
| 5 | 3 Ausgangssituation | **Intern oder extern unklar**: Rolle von Beispiel-IT GmbH (Ausbildungsbetrieb) und Musterhalle GmbH (Kunde?) bleibt offen – davon hängt die Plausibilität der Wirtschaftlichkeit ab. | **P-H** | „Leider ist aus Ihrem Antrag nicht ersichtlich, ob es sich um ein internes oder externes Projekt handelt. Bitte gehen Sie innerhalb Ihrer Projektarbeit darauf ein, um die Plausibilität Ihrer Wirtschaftlichkeitsbetrachtung nachvollziehbar zu gestalten." |
| 6 | 3 Ausgangssituation | **Abgrenzung ist vorhanden** („Nicht Bestandteil sind Netzwerkverkabelung, Clientinstallation und Backup") – das ist der stärkste Teil des Antrags. Was ausdrücklich *dazugehört*, steht nur implizit → Nr. 24. | *kein Befund* | – |
| 7 | 3 / 4 | **Projektschnittstellen fehlen** (technisch, personell, organisatorisch): nur „Ich stimme mich mit dem Projektleiter ab"; technische Schnittstellen (Netzwerk, Backup, Clientanbindung – obwohl ausgeschlossen) sind nicht benannt. | **P-H** | „Ihrem Antrag kann keine geplante Betrachtung der Projektschnittstellen (technisch, personell, organisatorisch) entnomment werden. Bitte berücksichtigen Sie dies in Ihrer Projektarbeit." |
| 8 | 4 Projektziel | **Projektgegenstand** zu unscharf: der Zieltext ist eine Eigenschaftsliste („stabil, skalierbar, wirtschaftlich sinnvoll", „hohe Ausfallsicherheit", „geringer Administrationsaufwand"). Das Ergebnis ist nur über den **Titel** benennbar, nicht im Ziel selbst; messbare Ziele fehlen ebenfalls (Nr. 27). | **P-H** (siehe Begründung) | „Bitte präzisieren Sie den Projektgegenstand: [was am Ende existiert, für wen]." *(Originalsatz aus L-CL, hier als Hinweis geführt, weil das Ergebnis benennbar ist – die Ablehnungsformulierung greift nicht.)* |
| 9 | 4 Projektziel / 5 | **Keine Alternativbetrachtung**: „Es erfolgt ein Vergleich geeigneter Virtualisierungslösungen" nennt weder Kandidaten noch Kriterien; warum eine vorhandene Lösung nicht genügt, steht nicht da. | **P-H** | „Stellen Sie unbedingt in einer Alternativ Betrachtung dar, warum keine vorhandene Lösung verwendet wird." |
| 10 | 4 Projektziel / 5 | **Wirtschaftlichkeit** nur als Zeitposition („Wirtschaftlichkeitsanalyse und Entscheidungsfindung, 2 h"), nicht in der Projektbeschreibung; keine Kosten-Nutzen-Analyse/Amortisation angekündigt. | **P-H** | „Erwähnen Sie zudem in der Projektbeschreibung die kaufm. Aspekte Ihres Projektes, bspw. dass Sie auch eine Wirtschaftlichkeitsanalyse / Kosten-Nutzen-Analyse / Amortisationsrechnung durchführen werden." |
| 11 | 5 Zeitplanung | **Gliederung nicht nachvollziehbar (a):** „Erstellung eines Soll-Konzepts (3 h)" steht **vor** „Vergleich geeigneter Virtualisierungslösungen (2 h)" und „Wirtschaftlichkeitsanalyse und Entscheidungsfindung (2 h)". Die Entscheidung ist die Grundlage des Konzepts, nicht umgekehrt. **(b)** Kernphase **Übergabe/Abnahme fehlt** komplett – keine Abnahme, keine Übergabe an den Betrieb/Kunden, keine Einweisung; „Test- und Abschlussphase" endet mit Dokumentation. | **P-A** | „Die Gliederung ist unlogisch: Soll-Konzept vor Variantenvergleich und Entscheidungsfindung. / Zur Umgestaltung dieser Zeitplanung orientieren Sie sich vorzugsweise an den Phasen des Software-Lebenszyklus und schlüsseln jeweils die voraussichtlichen Aufgaben in Stichpunkten auf." |
| 12 | 5 Zeitplanung | **Phasensumme falsch**: Projektplanungsphase nennt 12 h, die Teilaufgaben ergeben 11 h (1+3+3+2+2). | **P-H** | „Die Summe der von Ihnen geschätzten Aufwände ist falsch berechnet." |
| 13 | 5 Zeitplanung | **Zwei Gesamtsummen und ein Zweifelssatz** im Antrag („Gesamt: 35 Stunden" / „ODER" / „Gesamt: 40 Stunden" / „Ich weiß nicht, ob man den Puffer mit einplant …"). Im L-CL-Katalog nicht gelistet. | E | *kein Baustein* – Empfehlung: eine Gesamtsumme, ein Planungsstand, Zweifelsatz vor der Einreichung entfernen. |
| 14 | 5 Zeitplanung | **Testdokumentation** nicht angekündigt: Tests sind geplant (Funktionstest, Rechteprüfung), Testprotokolle bzw. deren Dokumentation nicht. | **P-H** | „Bitte achten Sie auch auf die Dokumentation der Testergebnisse." |
| 15 | 5 Zeitplanung | **Benutzer-/Administratorendokumentation** nicht angekündigt und nicht mit Zeit hinterlegt – nur „Erstellung der Projektdokumentation (2 h)". | **P-H** | „Es wird die kundenorientierte Dokumentation des Projektgegenstandes erwartet. … Bitte ergänzen Sie die Dokumentationen im Antrag und planen Sie Zeit für die Erstellung ein." |
| 16 | 5 Zeitplanung | **Dokumentationszeit zu niedrig**: 2 h für die gesamte Projektdokumentation bei 40 h Umfang, obwohl Admin-/Kundendoku und Testprotokolle dazukommen. Erfahrungswert der Referenz, nicht im Katalog. | E | *kein Baustein* – Empfehlung: Dokuzeit auf einen belastbaren Wert anheben und Testprotokolle/Admindoku darin enthalten. |
| 17 | 5 Zeitplanung / Eigenleistung | **Eigenleistung nicht abgegrenzt**: Wer installiert das Hostsystem, wer erstellt die VMs, wer macht Verzeichnisstruktur und Benutzerübernahme – du, der Betrieb, der Kunde? Im Katalog nicht gelistet. | E | *kein Baustein* – Empfehlung: je Teilaufgabe die ausführende Rolle ergänzen. |
| 18 | Anlagen | **Feld leer** (im Antrag als „7. Anlagen" geführt). Im Katalog nicht gelistet. | E | *kein Baustein* – Empfehlung: Anlagen mit Aussage benennen, was jede belegt (statt leer lassen); Feldnummerierung an die Portal-Feldliste angleichen. |
| 19 | 8 Präsentationsmittel | **Smartphone** beantragt (Vorführung der Verwaltungs-App). | **P-H** | „Bezogen auf Ihre beantragten Präsentationsmittel möchten wir Sie darauf hinweisen, dass alle mobilen Geräte, außer dem Laptop (somit also auch das iPhone oder iPad), während der Prüfung zu deaktivieren sind. Zudem ist es selten zielführend, die Anwendung auf einem kleinen Display der Prüfungskommission vorzuführen." |
| 20 | 8 Präsentationsmittel | **WLAN-/Internetzugriff** beantragt; in der Prüfung wird kein Internet bereitgestellt. | **P-H** | „Es wird kein Internet für die Präsentation zur Verfügung gestellt." |
| 21 | 2 / 5 Zeitplanung | **Terminlage:** Zeitraum passt kalendarisch, die **Jahresbezeichnung „Winter 2027"** ist zu klären (siehe Abschnitt 5). | E | *kein Baustein* |
| 22 | Formulierung | Keine Rechtschreibfehler erkennbar; mehrere sprachliche Härten („Es erfolgt ein Vergleich …", „Nicht Bestandteil sind …", „Ich stimme mich mit dem Projektleiter ab"). Im Katalog steht „Rechtschreibung/Grammatik" mit P-H-Baustein. | E | *kein Baustein* – Empfehlung: Antrag gegenlesen lassen; die P-H-Formulierung greift nur, wenn der Prüfer die Formulierungen als Mangel wertet. |
| 23 | Vertraulichkeit | Firmennamen sind bereits pseudonymisiert (Musterhalle GmbH / Beispiel-IT GmbH). | E | *kein Baustein* – Empfehlung: Pseudonyme mit dem tatsächlichen Antrag und der Doku konsistent halten; reale Kundendaten nicht einreichen. |

**Ergänzungen aus der unabhängigen Zweitprüfung** (Nr. 24–27)

| Nr | Feld | Befund | Stufe | Textbaustein-Vorschlag |
|---|---|---|---|---|
| 24 | 3 Ausgangssituation | **Abgrenzung unvollständig**: die Nicht-Bestandteil-Liste existiert, aber was ausdrücklich *dazugehört* (Soll-Konzept, VMs, Serverrollen, Rechte), ist nur implizit; die Schnittstelle zu den übrigen Teilprojekten wird nicht beschrieben. | **Hinweis, bei deutlichem Mangel Ablehnung** | „Stellen Sie innerhalb einer Abgrenzung heraus, was Bestandteil Ihres Teilprojektes soll." (Originalwortlaut) |
| 25 | 3 / 4 Projektziel | **Sicherheit und Datenschutz** sind nicht angesprochen, obwohl Rechteverwaltung und Ausfallsicherheit zu den Zielen gehören (Protokollierung, Rollen-/Rechtekonzept, Konfigurationssicherung). | E | *kein Baustein* – Empfehlung: ein Satz im Ziel genügt. |
| 26 | Allgemein | Die **Handreichung** zur Durchführung der Projektarbeit ist nicht erwähnt. | **P-H** | „Beachten Sie die Hinweise innerhalb der Handreichung zur Durchführung der Projektarbeit im Beruf Fachinformatiker Systemintegration." |
| 27 | 4 Projektziel | **Ziele nicht messbar**: „hohe Ausfallsicherheit" und „geringer Administrationsaufwand" sind nicht mit Ausgangs- und Zielwert hinterlegt. | E | *kein Baustein* – Empfehlung: Ist-Wert → Zielwert formulieren, z. B. [[OFFEN: Ist-Wert Administration je Benutzerkonto]] → [[OFFEN: Zielwert]]. |

**Was bereits passt** (keine Beanstandung): Mindestinhalt nach VO § 20 ist erfüllt (Ausgangssituation, Projektziel, Zeitplanung vorhanden); Abgrenzung ist ausdrücklich formuliert; Präsentationsmittel sind angegeben (V, L-149); das Teilprojekt ist als Teilprojekt gekennzeichnet; der Stundenrahmen wird eingehalten; Fahrplan ist listenförmig in Phasen mit Stichpunkten gegliedert – das Format selbst ist nicht das Problem, nur die Reihenfolge und die Vollständigkeit.

---

## 3. Rechenprüfung

| Position | Im Antrag | Nachgerechnet | Befund |
|---|---|---|---|
| Projektplanungsphase (Z28–Z33) | 12 h | 1+3+3+2+2 = **11 h** | **−1 h**, P-H (Zeile 28) |
| Realisierungsphase (Z35–Z41) | 17 h | 4+2+1+5+3+2 = **17 h** | ok |
| Test- und Abschlussphase (Z43–Z47) | 6 h | 2+1+1+2 = **6 h** | ok |
| Phasen gesamt (Z49) | 35 h | 11+17+6 = **34 h** | falsch (Fehler wandert in die Gesamtsumme) |
| Puffer (Z51–Z52) | 5 h | 5 h | ok |
| Gesamt (Z49 / Z53) | 35 h **oder** 40 h | 34 + 5 = **39 h** | zwei Summen + „ODER" (E) |
| Rahmen VO § 20 | max. 40 h | 39 h (korrigiert) bzw. 40 h (deklariert) | **eingehalten**, kein P-A |
| Dokumentation (Z47) | 2 h | Teil der 40 h | zu niedrig (E) |
| Testaktivität gesamt (Z44–Z46) | 4 h | Funktionstest 2 h + Rechteprüfung 1 h + Fehleranalyse 1 h | Testaktivität vorhanden, **0 h** für Testprotokoll, Abnahme, Übergabe, Admin-/Kundendoku |
| Doku-Anteil | 2 h | 2/40 = **5 %** (ohne Puffer 5,7 %) | unter dem DIHK-UE-Richtwert von ca. 20 % (E); eine 20-%-Obergrenze gibt es seit dem Beschluss des Prüfungsausschusses vom 04.10.2021 nicht mehr |

**Durchführungszeitraum 01.10.–15.11.2027:** 46 Kalendertage = 6,6 Wochen, 32 Arbeitstage (Mo–Fr), abzüglich 01.11.2027 (Allerheiligen, gesetzlicher Feiertag in Sachsen) **31 Arbeitstage**. 40 h ≈ **1,3 h/Tag** – für ein Teilprojekt dieser Größe plausibel, passt aber nur, wenn Nebenprojekt, Urlaub und Betriebsphasen das zulassen.

**Deine Pufferfrage, direkt beantwortet** (Abschnitt „Zeitplan und Puffer" der Referenz):

- Der Rahmen von **40 h umfasst Projektarbeit und Dokumentation** (VO § 20). Der Puffer ist **keine** Zusatzzeit oberhalb von 40 h, sondern eine benannte Position **innerhalb** des Rahmens.
- Der Antrag braucht **eine** Gesamtsumme. „35 h oder 40 h" ist keine Planung und wird in jedem Fall beanstandet.
- Empfehlung (E): Nach Korrektur der Planungsphase **34 h Phasen + 5 h Puffer = 39 h** ausweisen – eine Zahl, eine Planungsversion. Die verbleibende Stunde im Rahmen bleibt Reserve. Wird der Puffer in der Projektarbeit gebraucht, dokumentierst du im Soll-Ist-Vergleich im Fazit, wofür.
- Dokumentation, Tests und Übergabe sollen im Zeitplan sichtbar sein und nicht zu knapp: 2 h für die komplette Projektdokumentation bei 40 h Umfang wirkt unglaubwürdig, wenn Testprotokolle und eine Admin-/Kundendoku mit im Spiel sind.

---

## 4. Konkrete Überarbeitung

### P-A-Befund 1: Gliederung des Zeitplans (Reihenfolge + fehlende Übergabephase)

**Textbaustein (Originalwortlaut L-CL):**
> „Die Gliederung ist unlogisch: Soll-Konzept vor Variantenvergleich und Entscheidungsfindung. /
> Zur Umgestaltung dieser Zeitplanung orientieren Sie sich vorzugsweise an den Phasen des Software-Lebenszyklus und schlüsseln jeweils die voraussichtlichen Aufgaben in Stichpunkten auf."

**Was im Antrag stehen muss (ohne Fakten zu erfinden):**

1. **Reihenfolge korrigieren** – Analyse → Variantenvergleich → Wirtschaftlichkeit/Entscheidungsfindung → Soll-Konzept → Umsetzung → Test → Übergabe/Abnahme → Dokumentation. Konkret:
   - „Ist-Analyse der bestehenden Infrastruktur – [[OFFEN: Dauer]] h"
   - „Vergleich geeigneter Virtualisierungslösungen – [[OFFEN: Kandidaten, z. B. …]] / [[OFFEN: Dauer]] h"
   - „Wirtschaftlichkeitsbetrachtung und Entscheidungsfindung – [[OFFEN: Dauer]] h"
   - „Erstellung des Soll-Konzepts auf Basis der Entscheidung – [[OFFEN: Dauer]] h"
2. **Übergabe-/Abnahmephase ergänzen** (Kernphase, derzeit komplett fehlend):
   - „Übergabe an den Betrieb/Kunden mit Übergabeprotokoll und Einweisung der Administratoren – [[OFFEN: Dauer]] h"
   - „Abnahme/Testprotokoll-Dokumentation – [[OFFEN: Dauer]] h"
3. **Stunden ausgleichen:** Jede ergänzte Position muss durch Kürzung an anderer Stelle (z. B. Realisierungsphase) oder durch den Puffer gedeckt werden, damit die Summe **≤ 40 h** bleibt. Der Puffer bleibt Puffer und wird nicht nachträglich verbraucht.
4. **Teilaufgaben als Stichpunkte** mit Stundenangabe je Punkt, Phasensummen korrekt, **eine** Gesamtsumme.

**Vorgeschlagene Textbausteine für die übrigen Befunde (P-H, im Originalton, nicht verschärft):**

| Zu | Baustein |
|---|---|
| Mengengerüst (Nr. 4) | „Der Umfang/das Mengengerüst der zu verarbeitenden Daten ist nicht ersichtlich. Stellen Sie dies bitte deutlich innerhalb Ihrer Projektarbeit heraus." |
| intern/extern (Nr. 5) | „Leider ist aus Ihrem Antrag nicht ersichtlich, ob es sich um ein internes oder externes Projekt handelt. Bitte gehen Sie innerhalb Ihrer Projektarbeit darauf ein, um die Plausibilität Ihrer Wirtschaftlichkeitsbetrachtung nachvollziehbar zu gestalten." |
| Schnittstellen (Nr. 7) | „Ihrem Antrag kann keine geplante Betrachtung der Projektschnittstellen (technisch, personell, organisatorisch) entnomment werden. Bitte berücksichtigen Sie dies in Ihrer Projektarbeit." |
| Alternativen (Nr. 9) | „Stellen Sie unbedingt in einer Alternativ Betrachtung dar, warum keine vorhandene Lösung verwendet wird." |
| Wirtschaftlichkeit (Nr. 10) | „Erwähnen Sie zudem in der Projektbeschreibung die kaufm. Aspekte Ihres Projektes, bspw. dass Sie auch eine Wirtschaftlichkeitsanalyse / Kosten-Nutzen-Analyse / Amortisationsrechnung durchführen werden." |
| Testdokumentation (Nr. 14) | „Bitte achten Sie auch auf die Dokumentation der Testergebnisse." |
| Admin-/Benutzerdoku (Nr. 15) | „Es wird die kundenorientierte Dokumentation des Projektgegenstandes erwartet. … Bitte ergänzen Sie die Dokumentationen im Antrag und planen Sie Zeit für die Erstellung ein." |
| Rechenfehler (Nr. 12) | „Die Summe der von Ihnen geschätzten Aufwände ist falsch berechnet." |
| Smartphone (Nr. 19) | „Bezogen auf Ihre beantragten Präsentationsmittel möchten wir Sie darauf hinweisen, dass alle mobilen Geräte, außer dem Laptop (somit also auch das iPhone oder iPad), während der Prüfung zu deaktivieren sind." |
| WLAN (Nr. 20) | „Es wird kein Internet für die Präsentation zur Verfügung gestellt." |

---

## 5. Offene Punkte

**Terminlage „IHK Leipzig, Winter 2027" – bitte klären.** Die Terminkette der IHK Leipzig kennt für die Winterrunde: **Antrag bis 01.09.**, Durchführung **01.10.–15.11.**, Präsentation/Fachgespräch **Januar–Februar**. Dein Antrag nennt 01.10.–15.11.2027 – das Kalenderfenster passt exakt, offen ist nur die Benennung:

- Bezeichnet „Winter 2027" den **Prüfungstermin Januar/Februar 2027**, müsste die Durchführung 01.10.–15.11.2026 lauten, und der Antrag wäre bis **01.09.2026** fällig gewesen. Dieser Termin liegt vor dem heutigen Datum (12.11.2026); laut Recherche-Notiz des Skills wäre der nächste reguläre Antragstermin der **01.03.2027** (Sommer runde, Durchführung 01.04.–15.05.2027).
- Meinst du die Runde mit Durchführung **Oktober/November 2027** (Präsentation Januar/Februar 2028), ist der Antrag bis **01.09.2027** einzureichen und die Bezeichnung sollte im Antrag/Deckblatt eindeutig dazu passen.

Bitte prüfe das am **Genehmigungsbescheid** und an der Frist im Portal, nicht allein an der Bezeichnung.

**Weitere offene Punkte**

1. **Portal-Feldliste** – die Pflichtfelder des FISI-Formulars sind nicht einsehbar (NV). Bitte die Feldliste aus dem Azubi-Infocenter kopieren und die Nummerierung angleichen (im Antrag fehlt die Feldnummer 6; „7. Anlagen" vs. „8. Präsentationsmittel" weichen von der erschlossenen L-CL-Nummerierung ab – die Nummern sind nicht als Vorgabe zu behandeln).
2. **Genehmigungsbescheid / bisherige Hinweise** – wichtig, weil Leipzig nach einem wiederholt fehlerhaften Antrag mit Auflagen statt Ablehnung genehmigt (dritter fehlerhafter Antrag; Zählweise nicht belegt).
3. **Neuere IHK-Unterlagen** – die Referenz hat den Stand 23.10.2026. Liegt ein aktuelleres Merkblatt, eine neuere Handreichung oder ein Bescheid vor, gilt dieses statt der Referenz; Betrieb, Schule oder Bildungsträger dürfen IHK-Vorgaben nicht ändern.
4. **Fakten für die Ergänzungen**: Mengengerüst (Nutzer, Server, VMs), Rollen von Beispiel-IT GmbH und Musterhalle GmbH, Kandidaten für den Variantenvergleich, Testumfang, Zuständigkeit für Admin-/Kundendoku.
5. **Eigenleistung**: Wer macht welchen Teil – das muss im Antrag und später in der Doku dieselbe Geschichte erzählen.

**Hinweis Eigenständigkeit/KI (L-KI, Stand März 2026):** Diese Prüfung hat deinen Antrag nur bewertet, nicht umformuliert. Falls ich oder ein anderes KI-Werkzeug später Text für Antrag oder Projektdoku liefert, muss der Einsatz **mit Bezugsquelle und Verwendungsdatum an der Einsatzstelle** ausgewiesen und im Literatur-/Hilfsmittelverzeichnis geführt werden – sonst gilt er als unzulässiges Hilfsmittel.

---

## 6. Nächster sinnvoller Schritt

1. **Zeitplan neu aufbauen** (Reihenfolge, Übergabephase, Test- und Admindoku mit Stunden), Phasensummen korrigieren und **eine** Gesamtsumme (34 h + 5 h Puffer = 39 h) eintragen – danach die Pufferfrage aus dem Antragstext streichen.
2. **Ausgangssituation und Ziel ergänzen**: Mengengerüst, künftige Nutzer und ihre Anforderungen, intern/extern, Kandidaten für den Variantenvergleich, wirtschaftliche Betrachtung in der Projektbeschreibung, Anlagen benennen.
3. **Präsentationsmittel umstellen** (nur Laptop, keine mobilen Geräte, kein WLAN – Demo offlinefähig vorbereiten, z. B. als integrierte Bildschirmaufzeichnung) und den Antrag **gegenlesen lassen**, bevor du ihn im Portal einreichst.

**Was dich im Fachgespräch erwartet** (typische Prüferfragen zu diesem Antrag): Warum ist gerade dieses Teilprojekt deins und nicht ein anderes? Wer war wofür zuständig, was hast du selbst entschieden? Wie bist du von 11 Teilaufgaben auf 12 Stunden in der Planungsphase gekommen? Warum fällt die Doku mit 2 Stunden so niedrig aus, wenn Testprotokolle und Admin-Doku dazukommen? Welche Alternativen hattest du, warum hast du dich für diese entschieden? Was passiert, wenn das Teilprojekt an der Schnittstelle zu den anderen Teilprojekten scheitert – und wie misst du den Erfolg?

---

## 7. Offene Fragen an dich

1. Meinst du mit „Winter 2027" den Prüfungstermin Januar/Februar 2027 oder die Durchführung Oktober/November 2027? (→ bestimmt die Antragsfrist 01.09.2026 bzw. 01.09.2027)
2. Ist das Projekt intern (eigene IT-Umgebung) oder extern (Kunde Musterhalle GmbH)? Wer ist Auftraggeber, wer Betreiber?
3. Wie viele Nutzer, Server und VMs, wie viel Datenvolumen? Welche Rolle spielt das Projektleiter-Gremium?
4. Welche Virtualisierungslösungen kommen in den Vergleich, nach welchen Kriterien entscheidest du?
5. Ist eine Benutzer-/Kundendokumentation und eine Administratordokumentation vorgesehen – und erstellst du die selbst? (Beides ist nach L-149 erforderlich, je eigener Teil in der Abgabe.)
6. Sind die 1 h Differenz in der Planungsphase ein Zahlfehler oder eine fehlende Aufgabe?
7. Gibt es deinerseits ein aktuelles Merkblatt, einen Genehmigungsbescheid oder Hinweise der IHK zu einem früheren Antrag?

---

## 8. Unabhängige Zweitprüfung (Übereinstimmung)

Der Antrag wurde zusätzlich von einem frischen Prüferdurchgang gegen denselben Katalog geprüft – nur Dokument und Referenzen, ohne meine Begründung.

- **Übereinstimmung:** Vorab-Einschätzung (Ablehnungsrisiko), der einzige P-A-Befund (Gliederung: Soll-Konzept vor Variantenvergleich und Entscheidungsfindung + fehlende Übergabephase), alle P-H- und E-Einstufungen, die Rechenprüfung (11/17/6/5 h; 34 h Phasen, 39 h mit Puffer, Rahmen eingehalten) und die Korrektur der Phasensumme.
- **Ergänzt aus der Zweitprüfung:** Nr. 24–27 (Abgrenzung unvollständig, Sicherheit/Datenschutz, Handreichungs-Hinweis, nicht messbare Ziele) sowie die Aufschlüsselung „4 h Testaktivität, 0 h für Testprotokoll/Abnahme/Übergabe/Admindoku" und der Doku-Anteil von 5 %.
- **Abweichung in einem Punkt:** Der Titel (Nr. 1) wird im Zweitdurchgang als grundsätzlich passend bewertet, P-H sei also vertretbar; ich bleibe bei P-H, weil der Zieltext keine Assoziation herstellt. Die Stufe ändert sich dadurch nicht.
- **Nicht verifizierbar** (jeweils NV bzw. Nachweis durch dich): Realität des Projekts, Richtigkeit der Mengengerüste, Portal-Feldliste, Genehmigungsbescheid.

---
*Erstellt mit dem Skill \`abschlussarbeit\`, Modus \`/fisi-ihk\` (Dokumentart B). Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.*
