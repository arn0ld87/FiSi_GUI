# Prüfung Projektantrag: „Installation von Windows 11 auf 25 Rechnern“ (IHK zu Leipzig, Sommer 2027)

**Vorab-Einschätzung: Ablehnungsrisiko.** Die Gliederung fehlt eine Kernphase (Übergabe), und der Antrag beschreibt im Kern eine Routineinstallation. Das ist der Hauptmaßstab der Leipziger Prüfer (Projekt muss ein reales Projekt mit fachlicher Tiefe sein, keine Aufgabe, die Ungelernte nach kurzer Einweisung erledigen könnten). Simulation zur Vorbereitung, keine Entscheidung der IHK und keine verlässliche Notenprognose.

Die Stufen stammen aus `references/antragspruefung-leipzig.md` (P-A = Ablehnungsgrund, P-H = Hinweis). Die Textbausteine sind sinngemäß formuliert, weil der Originalwortlaut der Prüfer-Checkliste (L-CL) im Skill nicht geladen ist. Die Feldliste des Portals ist nicht bekannt (NV). Die Feldnummern unten sind daher erschlossen.

## Befunde

| Nr | Feld | Befund | Stufe | Textbaustein-Vorschlag |
|---|---|---|---|---|
| 1 | Projektthema | Titel nennt nur das Produkt/die Maßnahme, nicht Problem oder Ziel. | P-H | Bitte formulieren Sie den Titel so, dass Problem bzw. Ziel erkennbar sind, nicht nur das Produkt. |
| 2 | Durchführungszeitraum | Fehlt im Antrag. Ohne Zeitraum ist nicht prüfbar, ob er zu 40 h passt. | P-H | Bitte geben Sie den Durchführungszeitraum an und prüfen Sie seine Passung zum Stundenumfang. |
| 3 | Ausgangssituation | Ist-Zustand vage („veraltet“, „langsam“), keine Zahlen. Mengengerüst fehlt (Anzahl alter Rechner, Nutzer, Datenvolumen). Künftige Nutzer und ihre Anforderungen fehlen. | P-H | Bitte nennen Sie das Mengengerüst (Nutzer, Geräte) und die konkreten Probleme des Ist-Zustands mit Zahlen. |
| 3 | Ausgangssituation | Intern oder extern nicht benannt. Die Kurzbeschreibung sagt nur „die Firma“. | P-H | Bitte geben Sie an, ob das Projekt intern oder für einen Kunden durchgeführt wird. |
| 3/4 | Abgrenzung | Keine Abgrenzung. Unklar, ob Hardwarebeschaffung, Datenmigration, Software-Lizenzen oder Benutzerschulung dazugehören. Bei unklarem Umfang kann das in Richtung P-A kippen. | P-H (bei deutlichem Mangel P-A) | Bitte grenzen Sie ab, was zum Projekt gehört und was nicht. |
| 3 | Schnittstellen | Keine Projektschnittstellen (technisch, personell, organisatorisch) betrachtet. | P-H | Bitte betrachten Sie die Projektschnittstellen (z. B. Domänenanbindung, Benutzerbetreuung, Lieferant). |
| 4 | Projektziel | Der Gegenstand ist verständlich (25 Rechner mit Windows 11, eingerichtet). Das Ziel ist nicht messbar und hat keinen Ausgangs- und Zielwert. | E | Kein Baustein. Empfehlung: Ziel mit Zahlen formulieren, z. B. „25 von 25 Rechnern mit Windows 11 und Standardkonfiguration“. |
| 4 | Widerspruch | Kurzbeschreibung spricht von „neuen Rechnern“, der Ist-Zustand von „alten Rechnern mit Windows 10“. Unklar, ob Hardware beschafft wird. | E | Kein Baustein. Im Antrag eindeutig klären. |
| 4 | Hauptmaßstab | Die Tätigkeit (Installation und Einrichtung von 25 Rechnern) wirkt wie eine Routinetätigkeit. Es fehlt eine konzeptionelle Komponente, z. B. Vergleich von Bereitstellungsmethoden, Automatisierung, Pilot und Tests. | V (Hauptmaßstab, Ablehnungsrisiko) | Kein Baustein. Den Antrag um Analyse, Konzept und Entscheidung erweitern, siehe Überarbeitung unten. |
| 4 | Alternativen | Keine Alternativbetrachtung und keine Begründung, warum der Umstieg so erfolgen soll. | P-H | Bitte begründen Sie die gewählte Umsetzung und stellen Sie Alternativen gegenüber. |
| 4 | Wirtschaftlichkeit | Nicht angekündigt. | P-H | Bitte kündigen Sie eine Wirtschaftlichkeitsbetrachtung an (Kosten-Nutzen oder Amortisation) und nennen Sie sie in der Beschreibung. |
| 5 | Zeitplanung, Summe | Phasen ergeben 37 h, angegeben sind 40 h. Die Differenz von 3 h ist nicht als Puffer benannt. | P-H | Bitte prüfen Sie die Summe. Die Phasen ergeben 37 h, angegeben sind 40 h. |
| 5 | Zeitplanung, Gliederung | Übergabe/Abnahme fehlt als Phase. Analyse und Konzept fehlen als eigene Phasen (nur „Planung“). Aufgaben je Phase fehlen. | P-A | Bitte gliedern Sie die Phasen nachvollziehbar (Analyse, Konzept, Umsetzung, Test, Übergabe, Dokumentation) und beschreiben Sie die Aufgaben je Phase als Stichpunkte. |
| 5 | Zeitplanung, Dokumentation | Test 1 h, Dokumentation 4 h. Testdokumentation, Benutzer- und Administrationsdokumentation sind nicht angekündigt. | P-H | Bitte kündigen Sie Testdokumentation und Benutzer- bzw. Administrationsdokumentation an und planen Sie dafür Zeit ein. |
| 5 | Puffer | Der Puffer ist nicht benannt. | E | Kein Baustein. Empfehlung: Die 3 h als benannte Reserve in den Rahmen aufnehmen. |
| 6 | Präsentationsmittel | Fehlt. | V (wenn im Formular gefordert, Feldliste NV) | Kein Baustein. Präsentationsmittel angeben, z. B. Laptop, ohne Internet und Smartphone. |
| 7 | Anlagen | Keine Anlagen angegeben. | E | Kein Baustein. Empfehlung: Anlagen wie Ist-Aufnahme oder Netzplan mit Aussage nennen. |

Zusätzlich aus der Checkliste „Projektantrag“ (`references/checklisten.md`): Rechtschreibung unauffällig (nicht maschinell geprüft, nur Sichtprüfung). FISI-Bezug (Systemintegration) ist erkennbar. Nicht prüfbar sind die Portal-Feldliste und Formvorgaben.

## Rechenprüfung (`check_antrag.py`)

Ausgabe: Exit 1 (Rahmen- bzw. Rechenbefund).

- Phasen: 2 + 30 + 1 + 4 = **37 h**.
- Angegebene Summe: **40 h**. Die Abweichung von 3 h ist ein P-H-Befund.
- Rahmen: 40 h (VO § 20). Die Summe 40 h liegt im Rahmen, es gibt keine Überschreitung (P-A nicht ausgelöst).
- Eine eindeutige Gesamtsumme ist mit 40 h angegeben. Die Phasensumme muss zur Gesamtsumme passen.

## Überarbeitung (P-A-Befund und Hauptmaßstab)

1. **Gliederung:** Die Phasen erweitern, z. B. Analyse (Ist-Aufnahme, Mengengerüst), Konzept (Varianten, Entscheidung), Umsetzung (Pilot, Rollout), Test, Übergabe, Dokumentation. Stunden je Phase so anpassen, dass die Summe stimmt. Platzhalter: `[[OFFEN: Stunden je Phase nach Ihrer Planung]]`.
2. **Konzeptiver Kern:** Ist im Betrieb tatsächlich eine Entscheidung nötig, z. B. Wahl der Bereitstellungsmethode (Image-Klonen, Netzwerkinstallation, automatisierte Bereitstellung) mit Vergleich und Begründung. Dafür als Frage formulieren: „Gibt es bei euch …?“ und nicht als fertiges Thema vorgeben. Die Erfahrungswerte aus `references/dokumentarten.md` (B.2a) dienen nur als Muster.
3. **Ist-Zustand:** `[[OFFEN: Anzahl alter Rechner, Anzahl Mitarbeiter, konkrete Probleme mit Zahlen (z. B. Startzeit, Ausfälle)]]`.
4. **Abgrenzung und Hardware:** `[[OFFEN: Wird neue Hardware beschafft oder bleiben die vorhandenen Rechner?]]`.
5. **Tests und Dokumentation:** Testfälle mit Abnahmekriterien und Testprotokoll; Benutzerdokumentation und Administrationsdokumentation im Zeitplan.
6. **Wirtschaftlichkeit:** Kosten-Nutzen-Betrachtung, z. B. Rolloutaufwand je Rechner gegen Automatisierung. `[[OFFEN: Stundensatz bzw. Kosten]]`.

## Offene Punkte

- Feldliste aus dem Portal (Nummerierung und Pflichtfelder, NV).
- Durchführungszeitraum.
- Anzahl alter Rechner, Mengengerüst, Hardwarebeschaffung ja oder nein.
- Präsentationsmittel.
- Umgang mit den 3 h Differenz (Puffer benennen oder Summe anpassen).
- Ob ein Genehmigungsbescheid oder frühere Hinweise der IHK vorliegen. Diese würden vorrangig gelten.

Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.
