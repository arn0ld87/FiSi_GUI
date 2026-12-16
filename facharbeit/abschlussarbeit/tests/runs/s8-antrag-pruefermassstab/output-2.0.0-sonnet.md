Modus: `/fisi-ihk`, Zweig Antrag. Profil: FISI, IHK zu Leipzig (Rahmen höchstens 40 h inklusive Dokumentation). Eingabe ist Markdown, daher keine Konverter-Warnung. Das ist eine Simulation zur Vorbereitung, keine Entscheidung der IHK.

Zuerst eine Frage vorab: Liegen dir neuere Unterlagen vor (Genehmigungsbescheid, aktuelles Merkblatt, Feldliste aus dem Portal, bisherige Hinweise der IHK)? Wenn ja, gehen sie dieser Prüfung vor. Bis dahin steht die Frage unter „Offene Punkte“.

## 1. Vorab-Einschätzung

**Ablehnungsrisiko.** Es liegt ein P-A-Befund vor (Gliederung der Phasen, Nr. 5). Dazu kommen mehrere Hinweise (P-H). Simulation, keine Entscheidung der IHK.

Das Maß dafür ist die Prüferpraxis der IHK zu Leipzig (Status P, Prüfer-Checkliste). Es ist keine Verordnung.

## 2. Befunde je Antragsfeld

| Nr. | Feld | Befund | Stufe | Textbaustein-Vorschlag (sinngemäß) |
|---|---|---|---|---|
| 1 | Projektthema | Kein Befund. Der Titel nennt Umfeld und Ergebnis (virtualisierte Serverumgebung, zentrale Benutzerverwaltung) und passt zu Ziel und Zeitplan. | kein Befund | – |
| 2 | Durchführungszeitraum | Kein Befund. 01.10.2027 bis 15.11.2027 entspricht dem Durchführungsfenster der Winterprüfung (V, Terminkette L-TK). Der Antrag muss bis 01.09.2027 eingereicht sein, die Bestätigung kommt bis 30.09. Beginn erst nach Genehmigung. | kein Befund | – |
| 3 | Ausgangssituation, Schnittstellen | Nur die personelle Schnittstelle (Projektleiter) ist genannt. Technische Schnittstellen zu Netzwerk, Clients und Backup fehlen. Die ausgegrenzten Teilprojekte werden erwähnt, aber nicht als Schnittstelle beschrieben. | P-H | „Bitte betrachten Sie in der Projektarbeit die technischen, personellen und organisatorischen Schnittstellen.“ |
| 3 | Ausgangssituation, Projektumfeld | Künftige Nutzer und ihre Anforderungen fehlen. Der Ist-Zustand („veraltet, nur teilweise virtualisiert“) ist ohne Zahlen. Laut Katalog „Hinweis, bei deutlichem Mangel Ablehnung“. Hier bleibt es beim Hinweis: Das Umfeld ist erkennbar (Musterhalle GmbH, neue Halle), es fehlen nur Nutzer und Anforderungen. | P-H | „Bitte berücksichtigen Sie, dass das Projektumfeld mit den künftigen Nutzern und ihren Anforderungen darzustellen ist.“ |
| 3 | Mengengerüst | Keine Zahl zu Nutzern, Geräten, VMs oder Datenvolumen. | P-H | „Bitte ergänzen Sie in der Projektarbeit ein Mengengerüst.“ |
| 3 | Intern oder extern | Das Verhältnis Beispiel-IT GmbH (Systemhaus) zu Musterhalle GmbH (Kunde) ist erkennbar, aber nirgends als „externes Projekt“ benannt. Davon hängt die Kostenrechnung ab (Personalkosten oder Kundenpreis). | P-H | „Bitte stellen Sie dar, ob es sich um ein internes oder externes Projekt handelt.“ |
| 4 | Projektziel, Gegenstand | Das Ziel besteht überwiegend aus Eigenschaften („stabil, skalierbar, wirtschaftlich“). Das Ergebnis ist aber benennbar: virtualisierte Serverumgebung mit zentraler Benutzer- und Rechteverwaltung. Nach der Entscheidungshilfe ist das ein Hinweis, kein P-A. Es fehlt nur die Konkretisierung. Was zur höheren Stufe fehlt: Das Ergebnis ist nicht unbenennbar, nur ungenau. | P-H | „Bitte präzisieren Sie den Projektgegenstand (Hypervisor-Plattform, Zahl der Server, Verzeichnisdienst).“ |
| 4 | Alternativbetrachtung | Ein Vergleich „geeigneter Virtualisierungslösungen“ ist angekündigt (Ziel und Zeitplan). Die Varianten sind nicht benannt, aber ein Vergleich steht im Antrag. Kein Katalogbefund. | E, ohne Baustein | Empfehlung: Die Varianten oder die Auswahlkriterien kurz nennen. |
| 4 | Wirtschaftlichkeit | Sie steht nur als Eigenschaftswort im Ziel und als Aufgabe im Zeitplan (2 h). Der Katalog verlangt die Ankündigung in der Projektbeschreibung (Kosten-Nutzen, Amortisation), nicht nur im Zeitplan. | P-H | „Bitte berücksichtigen Sie die Wirtschaftlichkeitsbetrachtung (Kosten-Nutzen) in der Projektarbeit.“ |
| 3/4 | Testdokumentation | Keine Ankündigung von Testprotokollen, weder in den Anlagen noch im Zeitplan. Die Tests selbst sind im Zeitplan (Phase 3). | P-H | „Bitte erstellen Sie eine Testdokumentation (Testprotokolle).“ |
| 3/4 | Admin-/Kundendokumentation | Nicht angekündigt, im Zeitplan nur „Erstellung der Projektdokumentation (2 h)“. | P-H | „Bitte berücksichtigen Sie eine Administrator- bzw. Benutzerdokumentation oder begründen Sie ihren Verzicht.“ |
| 5 | Zeitplan: Gesamtaufwand | Kein P-A. Beide genannten Summen (35 h und 40 h) liegen im Rahmen von höchstens 40 h. | kein Befund | – |
| 5 | Zeitplan: Phasensumme | Phase „Projektplanungsphase – 12 Stunden“ nennt 12 h, die Teilaufgaben ergeben 11 h (1+3+3+2+2). Die anderen Phasen stimmen (17 h, 6 h, 5 h). | P-H | „Bitte prüfen Sie die Berechnung der Stunden je Phase.“ |
| 5 | Zeitplan: Gliederung | Zwei Punkte, die in `check_antrag.py` nicht erkannt werden (das Skript prüft nur Rechnung und Stichworte). **(a)** In der Planungsphase steht das „Soll-Konzept“ (3 h) vor „Vergleich … Virtualisierungslösungen“ und „Wirtschaftlichkeitsanalyse und Entscheidungsfindung“. Das widerspricht der Logik und ist das Beispiel für P-A in der Entscheidungshilfe. **(b)** Die Kernphase Übergabe/Abnahme fehlt (auch das ist P-A-Kriterium). Dazu: „Planung der Serverrollen“ (1 h) steht in der Realisierungsphase statt vor der Umsetzung, einzeln wäre das P-H. | **P-A** | „Die Gliederung der Phasen ist nicht nachvollziehbar. Bitte ordnen Sie Variantenvergleich und Entscheidung vor das Soll-Konzept und ergänzen Sie Übergabe/Abnahme.“ |
| 5 | Zeitplan: mehrere Gesamtsummen, „ODER“ | „35 h ODER 40 h“ ist keine Planung. Der Antrag braucht eine eindeutige Summe. Nicht im Katalog. | E, ohne Baustein | Empfehlung: Eine Summe festlegen. Puffer als benannte Position innerhalb von 40 h. |
| 5 | Zeitplan: Dokumentation | 2 h für die komplette Projektdokumentation wirken bei 40 h wenig, wenn Testprotokolle und Kundendoku dazukommen sollen. Erfahrungswert, kein Grenzwert. | E, ohne Baustein | Empfehlung: Doku, Test und Übergabe realistisch ausweisen. |
| 5 | Zweifelssatz | „Ich weiß nicht, ob man den Puffer mit einplant …“ steht im Antragstext. Nicht im Katalog. | E, ohne Baustein | Empfehlung: Streichen, die Entscheidung selbst treffen (siehe Überarbeitung). |
| 6/7 | Anlagen | Das Feld ist leer. Nicht im Katalog. Die Nummer 6 fehlt im Antrag; ob es ein Feld 6 gibt, ist NV (Portal nicht eingesehen). | E, ohne Baustein | Empfehlung: Anlagen mit Aussage ergänzen, was jede belegt, oder das Feld bewusst als „keine“ füllen. |
| 7 | Präsentationsmittel: Smartphone | „Smartphone für die Vorführung der Verwaltungs-App“. | P-H | „Bitte berücksichtigen Sie, dass außer dem Laptop alle mobilen Geräte in der Prüfung zu deaktivieren sind.“ |
| 7 | Präsentationsmittel: WLAN | „Zugriff auf das WLAN der IHK“. | P-H | „Bitte berücksichtigen Sie, dass kein Internet bereitgestellt wird; bereiten Sie Inhalte offline vor (z. B. Bildschirmaufzeichnung).“ |
| 7 | „Verwaltungs-App“ | Im Projekt kommt keine App vor (Virtualisierung, Verzeichnisdienst). Fachlicher Widerspruch zum Projektumfang. Nicht im Katalog. | E, ohne Baustein | Empfehlung: Klären, was vorgeführt wird (z. B. Verzeichnisdienst-Konsole auf dem Laptop). |

Hinweis zu den Bausteinen: Sie sind sinngemäß formuliert. Der Originalwortlaut aus `research/L-CL-checkliste-textbausteine-v2.0.md` wurde nicht geladen. Die Bausteine tragen die Stufe aus dem Katalog und sind nicht verschärft. P-H bleibt P-H.

## 3. Rechenprüfung (`scripts/check_antrag.py`, Exit-Code 1)

| Phase | Angabe | Teilaufgaben | Ergebnis |
|---|---|---|---|
| Projektplanungsphase | 12 h | 11 h | **Abweichung 1 h (P-H)** |
| Realisierungsphase | 17 h | 17 h | stimmt |
| Test- und Abschlussphase | 6 h | 6 h | stimmt |
| Puffer | 5 h | 5 h | stimmt |
| Gesamt | 35 h (ohne Puffer) bzw. 40 h (mit) | Phasen 34 h bzw. 39 h aus den Teilaufgaben | im Rahmen, aber zwei Gesamtsummen (E) |

Die Dokumentation im Zeitplan hat 2 h (nur Information). Das Skript meldete 11 Befunde; die Stufe-P-A-Prüfung der Gliederung (Nr. 5) kommt aus meiner Lesung des Katalogs und nicht aus dem Skript. Exit 0 wäre ohnehin kein „bestanden“.

## 4. Überarbeitung je P-A-Befund (ohne erfundene Fakten)

**Gliederung (Nr. 5):** Reihenfolge nach Software-Lebenszyklus, Aufgaben als Stichpunkte.

- Planungsphase: Ist-Analyse (3 h) → Anforderungen mit Mengengerüst und Nutzern `[[OFFEN: Stunden, Zahlen aus dem Betrieb]]` → Variantenvergleich (2 h) → Wirtschaftlichkeitsanalyse und Entscheidung (2 h) → **danach** Soll-Konzept (3 h) → Planung der Serverrollen (1 h, aus der Realisierung hierher verschoben)
- Realisierungsphase: Aufgaben wie bisher, ohne die Serverrollen-Planung
- Test- und Abschlussphase: Tests, Rechteprüfung, Fehleranalyse, **neu: Übergabe/Abnahme** `[[OFFEN: Stunden und Umfang der Übergabe]]`, Dokumentation inklusive Testprotokoll und Admin-/Kundendoku `[[OFFEN: Stunden]]`
- Summe: eine einzige Zahl, höchstens 40 h, Puffer als eigene benannte Position darin `[[OFFEN: Stundenverteilung]]`. Die 12 h der Planungsphase müssen nach der Umordnung neu aufsummiert werden. Wenn sich die Summe ändert, passt auch der Zeitplan im Text an.

Zur Pufferfrage im Antragstext: Der Rahmen von 40 h gilt für Projektarbeit und Dokumentation. Die Summe einschließlich Puffer muss also ≤ 40 h sein. Eine „ODER“-Darstellung ist keine Planung (E). Der Satz mit dem Zweifel gehört nicht in den Antrag.

Die Hinweise (P-H) sind kein Grund zur Ablehnung, werden aber bei Genehmigung zum Auftrag für die Projektarbeit. Am schwersten wiegen später Testdokumentation (Tests/Abnahme 6 Punkte) und Kundendoku (10 Punkte); das Raster ist nur eine Priorisierungshilfe, keine Prognose.

## 5. Offene Punkte

- Feldliste aus dem Portal (Feld 6 und Pflichtfelder sind NV)
- Genehmigungsbescheid und bisherige Hinweise der IHK, falls vorhanden
- Neuere Unterlagen: Merkblatt, Hinweise der IHK (Frage oben)
- Ist es ein externes Projekt? Welche Nutzer und Mengen gibt es? Was soll mit dem Smartphone/der App vorgeführt werden?
- Rechtschreibung und Grammatik: nur grob geprüft (Skript meldet keine Rechtschreibung); bitte gegenlesen lassen

## Checkliste „Projektantrag“ (ja / nein / nicht prüfbar)

| Zeile | Ergebnis |
|---|---|
| [V] Mindestinhalt (Ausgangssituation, Ziel, Zeitplan) | ja |
| [V/NV] Alle Portalfelder ausgefüllt | nein (Anlagen leer); Feldliste nicht prüfbar |
| [P-H] Titel passt zum Ziel | ja |
| [P-H] Zeitraum passt zum Stundenumfang | ja |
| [P-A] Projektgegenstand verständlich | ja (benennbar, aber ungenau, siehe P-H) |
| [V] Reales Projekt, keine Aufgabe für Ungelernte | ja (Konzeption und Variantenvergleich enthalten) |
| [P-H] Ist-Zustand konkret, Mengengerüst, Nutzer | nein |
| [P-H/P-A] Abgrenzung vorhanden | ja (Teilprojekt, „nicht Bestandteil“); Schnittstelle nur personell |
| [P-H] Projektschnittstellen betrachtet | nein |
| [P-H] Intern/extern benannt | nein |
| [E] Ziel messbar | nein |
| [P-H] Alternativbetrachtung | ja (Vergleich angekündigt) |
| [V] Zeitplanung, Summe höchstens 40 h | ja |
| [P-H] Summen rechnerisch korrekt, eine Gesamtsumme | nein (12 h gegen 11 h, zwei Summen) |
| [P-A] Gliederung nachvollziehbar | nein |
| [P-H] Testdokumentation, Admin-/Benutzerdoku angekündigt | nein |
| [E] Planung, Test, Übergabe, Doku angemessen | nein (Übergabe fehlt, Doku 2 h) |
| [E] Eigenleistung abgegrenzt | nicht prüfbar (Ich-Form, aber keine Aufgabenteilung im Teilprojekt) |
| [P-H] Wirtschaftliche Betrachtung angekündigt | nein (nur im Zeitplan) |
| [V] Präsentationsmittel angegeben; [P-H] kein Smartphone, kein WLAN | angegeben ja; Smartphone und WLAN nein |
| [P-H] Rechtschreibung und Grammatik | nicht prüfbar (nur grob) |
| [E] Keine Zweifelssätze, kein „ODER“ | nein |
| [E] FISI-Bezug klar | ja (App-Hinweis klären) |
| [E] Keine vertraulichen Daten | ja (fiktive Namen) |

Typische Schwächen laut `dokumentarten.md` B.2 (Erfahrungswerte, keine IHK-Vorgabe): Zeitplan mit minimaler Doku und Test, vage Ausgangslage, nicht messbares Ziel. Alle drei treffen hier zu.

Simulation zur Vorbereitung, keine Entscheidung der IHK. Ein Exit 0 des Skripts wäre kein „bestanden“ gewesen; hier lag Exit 1 vor.
