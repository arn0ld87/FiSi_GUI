Ich arbeite im Modus `/fisi-ihk`, Zweig Antrag (Art B: IHK-Abschlussprojekt, FISI, IHK zu Leipzig, Winterprüfung 2027). Die Datei ist Markdown, die Warnung zu Tabellen- und Layoutverlust bei DOCX/ODT/PDF entfällt. Grundlage sind `ihk-anforderungen.md`, `checklisten.md` und der Leipziger Beanstandungskatalog (`antragspruefung-leipzig.md`). Die Stufen sind P-A (Ablehnungsgrund), P-H (Hinweis) und E (Empfehlung, ohne Textbaustein).

*Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.*

## 1. Vorab-Einschätzung

**Ablehnungsrisiko.** Es liegt ein Ablehnungsgrund (P-A) vor: die Gliederung der Phasen (Nr. 5). Dazu kommen mehrere Hinweise (P-H), die für sich allein zu einer Genehmigung mit Hinweisen führen würden. Entscheidend ist der Einzelfall beim Prüfer.

## 2. Befunde je Antragsfeld

Die Feldnummern folgen der Datei. Feld 6 fehlt dort, die Feldliste des Portals ist NV (siehe Offene Punkte).

| Nr. | Feld | Befund | Stufe | Textbaustein-Vorschlag (sinngemäß, so würde es ein Prüfer schreiben) |
|---|---|---|---|---|
| 1 | Projektthema | Kein Befund. Der Titel nennt Umfeld, Maßnahme und Teilprojekt und passt zu Ziel und Zeitplan. Empfehlung: Problem oder Ziel im Titel sichtbarer machen (z. B. das Ergebnis statt nur „Planung und Umsetzung“). | E | kein Baustein |
| 2 | Durchführungszeitraum | Kein Befund. 01.10.2027 bis 15.11.2027 entspricht dem Winterfenster 01.10. bis 15.11. (V, L-TK); der Beginn am 01.10. ist erst nach Genehmigung zulässig. Der Zeitraum passt zu 40 h. Das Jahr 2027 und der konkrete Abgabetermin stehen im Genehmigungsbescheid. | – | – |
| 3 | Ausgangssituation: Mengengerüst | Es fehlen Zahlen: Anzahl Nutzer, Geräte, Server und VMs, Datenvolumen. Der Ist-Zustand bleibt vage („veraltet“, „nur teilweise virtualisiert“) und nennt keine konkreten Systeme. | P-H | „Bitte berücksichtigen Sie in der Projektarbeit das Mengengerüst (z. B. Anzahl Nutzer, Server, VMs, Datenvolumen).“ |
| 3 | Projektumfeld, Nutzer | Künftige Nutzer und ihre Anforderungen sind nicht genannt. Der Katalog führt das als „Hinweis / Ablehnung“. Hier Hinweis, weil das Umfeld (Systemhaus, Kunde, neue Halle) erkennbar ist; ein deutlicher Mangel würde es zur Ablehnung machen. | P-H (bei deutlichem Mangel Ablehnung) | „Bitte beschreiben Sie das Projektumfeld aussagekräftiger, insbesondere die künftigen Nutzer und deren Anforderungen.“ |
| 3 | Intern/extern | Die Musterhalle GmbH ist als Kunde ableitbar, wird aber nicht ausdrücklich als Auftraggeber benannt. Davon hängt die Kostenrechnung ab (Personalkosten gegen Kundenpreis). | P-H | „Bitte geben Sie an, ob es sich um ein internes oder externes Projekt handelt.“ |
| 3 | Abgrenzung | Vorhanden und konkret: Teilprojekt, „nicht Bestandteil“ sind Netzwerkverkabelung, Clientinstallation und Backup. Kein Befund. | – | – |
| 3 | Projektschnittstellen | Genannt ist nur die personelle Abstimmung mit dem Projektleiter. Technische und organisatorische Schnittstellen zu den ausgegrenzten Teilprojekten (Netzwerk, Clients, Backup) fehlen. | P-H | „Bitte betrachten Sie die Projektschnittstellen (technisch, personell, organisatorisch) auch zu den anderen Teilprojekten.“ |
| 4 | Projektziel: Projektgegenstand | Einstufung als Hinweis, nicht als Ablehnungsgrund. Das Ziel besteht überwiegend aus einer Eigenschaftsliste („stabil, skalierbar, wirtschaftlich“). Titel, Ziel und Zeitplan lassen aber in zwei Sätzen sagen, was am Ende existiert: eine virtualisierte Serverumgebung (Hostsystem, VMs) mit zentraler Benutzer- und Rechteverwaltung. Es fehlen nur Details (Plattform, Zahl und Rollen der VMs, Verzeichnisdienst). Nach der Entscheidungshilfe ist ein benennbares Ergebnis P-H. | P-H | „Bitte präzisieren Sie den Projektgegenstand (Umfang der Serverumgebung, Serverrollen, Art der Benutzerverwaltung).“ |
| 4 | Alternativbetrachtung | Ein Vergleich „geeigneter Virtualisierungslösungen“ ist genannt und im Zeitplan sichtbar. Kein Befund. Empfehlung: Vergleichskriterien und Varianten benennen und sagen, warum die vorhandene Umgebung nicht genügt. | E | kein Baustein |
| 4 | Wirtschaftlichkeit | „Wirtschaftlich sinnvoll“ steht nur als Eigenschaft im Ziel; die Wirtschaftlichkeitsanalyse erscheint nur im Zeitplan (2 h). Die kaufmännische Betrachtung (Kosten-Nutzen, Amortisation) gehört auch in die Projektbeschreibung. | P-H | „Bitte nehmen Sie die Wirtschaftlichkeitsbetrachtung (Kosten-Nutzen, Amortisation) in die Projektbeschreibung auf.“ |
| 4 | Ziel messbar | Das Ziel ist nicht messbar („hohe Ausfallsicherheit“, „geringer Administrationsaufwand“ ohne Ausgangs- und Zielwert). Nicht im Katalog, daher kein Baustein. | E | kein Baustein |
| 5 | Zeitplanung: Gliederung | **Ablehnungsgrund.** (a) Das Soll-Konzept (Z. 31, 3 h) steht vor Variantenvergleich und Entscheidung (Z. 32 bis 33). Das widerspricht der Logik und ist im Katalog als Fall von „Gliederung nicht nachvollziehbar“ genannt. (b) Die Kernphase Übergabe fehlt (Abnahme, Einweisung, Übergabe an den Kunden). (c) Teilaufgabe „Planung der Serverrollen“ steht in der Realisierung, gehört aber ins Konzept (allein nur Hinweis). | P-A | „Die Gliederung des Projektes ist nicht nachvollziehbar. Bitte ordnen Sie die Phasen in eine logische Reihenfolge (Analyse, Konzept mit Variantenvergleich und Entscheidung, Umsetzung, Test, Übergabe, Dokumentation) und ergänzen Sie fehlende Phasen.“ |
| 5 | Phasensummen | Phase „Projektplanungsphase – 12 Stunden“ hat Teilaufgaben, die 11 h ergeben (1+3+3+2+2). Die Gesamtsumme liegt im Rahmen, deshalb Hinweis. | P-H | „Bitte prüfen Sie die Berechnung der Stunden je Phase.“ |
| 5 | Gesamtaufwand | Kein Ablehnungsgrund. Die ausgewiesenen 40 h liegen im Rahmen von höchstens 40 h (VO § 20, V). | – | – |
| 5 | Mehrere Gesamtsummen, „ODER“, Zweifelssatz | Der Antrag nennt „35 Stunden ODER 40 Stunden“ und schreibt „Ich weiß nicht, ob man den Puffer mit einplant …“. Der Antrag braucht eine eindeutige Gesamtsumme. Diese Textstellen sind vor Einreichung zu entfernen. | E | kein Baustein |
| 5 | Testdokumentation | Tests sind im Zeitplan vorhanden, Testprotokolle sind aber nicht angekündigt (weder als Anlage noch im Zeitplan). | P-H | „Bitte berücksichtigen Sie eine Testdokumentation (Testprotokolle) in der Projektarbeit.“ |
| 5 | Admin-/Benutzerdokumentation | Nur „Erstellung der Projektdokumentation (2 h)“ ist angekündigt. Kunden- bzw. Administratordokumentation ist weder genannt noch im Zeitplan sichtbar, auch keine Begründung für den Verzicht. | P-H | „Bitte berücksichtigen Sie eine Benutzer-/Administratordokumentation bzw. begründen Sie den Verzicht.“ |
| 5 | Dokumentationszeit | 2 h für die gesamte Dokumentation wirken bei 40 h knapp, sobald Testprotokolle und Admin-/Kundendoku dazukommen. Erfahrungswert, keine Vorgabe. | E | kein Baustein |
| 6/7 | Anlagen | Das Feld „7. Anlagen“ ist leer. Nicht im Katalog. Empfehlung: Anlagen mit Aussage ergänzen, was jede belegt (z. B. Testprotokolle, Netz- oder Architekturplan), oder „keine“ mit Begründung. | E | kein Baustein |
| 8 | Präsentationsmittel: Smartphone | Das Smartphone für die „Vorführung der Verwaltungs-App“ ist beantragt. Alle mobilen Geräte außer dem Laptop sind in der Prüfung zu deaktivieren; eine Vorführung auf kleinem Display ist unerwünscht. | P-H | „Bitte berücksichtigen Sie, dass außer dem Laptop alle mobilen Geräte in der Prüfung zu deaktivieren sind.“ |
| 8 | Präsentationsmittel: WLAN | „Zugriff auf das WLAN der IHK“ ist beantragt. Die IHK stellt kein Internet bereit. Inhalte offline vorbereiten, z. B. als Bildschirmaufzeichnung. | P-H | „Bitte berücksichtigen Sie, dass kein Internet bereitgestellt wird; bereiten Sie Inhalte offline vor.“ |
| 8 | Fachlicher Widerspruch | Eine „Verwaltungs-App“ kommt in Ziel, Ausgangssituation und Zeitplan nirgends vor. Entweder ist das Mittel falsch gewählt, oder dem Projekt fehlt ein Teil. Klären, was vorgeführt werden soll (z. B. Verzeichnisdienst-Konsole, Hypervisor-Verwaltung, Aufzeichnung). | E | kein Baustein |
| – | Nachweisziele (VO § 20 Abs. 2) | Der Antrag lässt keine Analyse von Schwachstellen und keine Schutzmaßnahmen erkennen (Nachweisziel Nr. 5, V). „Überprüfung der Rechtevergabe“ deckt es nur teilweise ab. Im Katalog steht das nicht als Antragsmangel. Für die Dokumentation trotzdem früh einplanen. | E | kein Baustein |
| – | Rechtschreibung | Bei der Durchsicht fällt nichts auf. Maschinell prüft das Skript keine Rechtschreibung; gegenlesen lassen. | P-H (kein Befund erkennbar) | – |

Checkliste „Projektantrag“ (`checklisten.md`): erfüllt sind Mindestinhalt (Ausgangssituation, Ziel, Zeitplanung), reales Projekt mit Konzeption, Analyse, Vergleich und Test statt Routinetätigkeit, Abgrenzung, Zeitraum zu Stunden, FISI-Bezug und Stundenrahmen. Nicht erfüllt sind die Punkte der Tabelle oben. Nicht prüfbar sind „alle Portalfelder ausgefüllt“ (Feldliste NV), Eigenleistung abgegrenzt (nur der Projektleiter als Schnittstelle genannt) und vertrauliche Daten.

## 3. Rechenprüfung (`check_antrag.py`, Exit-Code 1: Rechen- oder Rahmenbefund)

Das Skript meldet einen Gesamtaufwand von 40 h bei einem Rahmen von 40 h (weniger wäre kein Fehler). Eine Eingabe dazu lag nicht vor, das Profil ist FISI/Leipzig.

| Phase | angegeben | Summe der Teilaufgaben |
|---|---|---|
| Projektplanungsphase | 12 h | 11 h (Differenz 1 h) |
| Realisierungsphase | 17 h | 17 h |
| Test- und Abschlussphase | 6 h | 6 h |
| Puffer | 5 h | 5 h |
| Summe | 40 h (Variante mit Puffer), 35 h (Variante ohne) | 39 h bzw. 34 h |

Weitere Skriptbefunde: mehrere Gesamtsummen (35 h und 40 h, E), „ODER“ in Z. 50 (E), leeres Feld „Anlagen“ (E), keine Hinweise auf Projektschnittstellen, Testdokumentation, Admin-/Benutzerdokumentation, Intern/extern und Mengengerüst (jeweils P-H) sowie die beiden Präsentationsmittel (P-H). Die Dokumentation steht mit 2 h im Zeitplan (nur Information). Der Skriptbefund zum Soll-Konzept vor der Entscheidung und zur fehlenden Übergabe kommt aus meiner Feldprüfung, nicht aus dem Skript. Exit 0 oder Treffer des Skripts heißen nicht „bestanden“; es ist eine Heuristik.

**Zur Puffer-Frage:** Der Antrag braucht eine eindeutige Gesamtsumme; „35 h ODER 40 h“ ist keine Planung. Die 40 h gelten für Projektarbeit und Dokumentation zusammen, die Summe einschließlich Puffer muss also höchstens 40 h betragen. Empfehlung (E): den Puffer als eigene benannte Position im Rahmen führen oder bewusst unter 40 h bleiben und schreiben, dass der Rest Reserve ist. Der Puffer ist keine Zusatzzeit über 40 h. Im Fazit der Dokumentation gehört dazu ein Soll-Ist-Vergleich, ob und wofür er genutzt wurde.

## 4. Konkrete Überarbeitung für den P-A-Befund (Gliederung)

Nichts davon sind Fakten aus dem Projekt; die Stunden und Inhalte legen Sie fest.

1. Reihenfolge der Planungsphase: Ist-Analyse und Anforderungen, dann Variantenvergleich (Kriterien: `[[OFFEN: Vergleichskriterien und Varianten]]`), dann Wirtschaftlichkeit und Entscheidung, danach das Soll-Konzept inklusive „Planung der Serverrollen“ (aus der Realisierung hierher verschieben).
2. Eine Phase oder Teilaufgaben für **Übergabe** ergänzen, z. B. `[[OFFEN: Abnahme mit Auftraggeber, Einweisung/Übergabe, Stunden]]`.
3. Test- und Doku-Aufgaben ausformulieren: `[[OFFEN: Testprotokolle als Anlage, Stunden]]` und `[[OFFEN: Administrator-/Benutzerdokumentation oder Begründung des Verzichts, Stunden]]`.
4. Die Stunden dafür aus dem Puffer oder durch Umverteilen gewinnen, sodass die Summe eindeutig bei höchstens 40 h liegt (Phasensumme der Planungsphase dabei korrigieren: 11 h oder 12 h?). Welche Variante gilt, entscheiden Sie.
5. Folgeänderungen: Mit anderer Stundenverteilung ändern sich Phasensummen und später der Soll-Ist-Vergleich in der Dokumentation.

## 5. Offene Punkte

- Gibt es neuere Unterlagen (Genehmigungsbescheid, aktuelles Merkblatt, Feldliste aus dem Portal, Hinweise der IHK)? Wenn ja, gelten sie vorrangig. Ich konnte nicht nachfragen; die Prüfung stützt sich auf den Rechercheaufstand in `ihk-anforderungen.md` (02.12.2026).
- Bitte die Feldliste aus dem Portal kopieren. In der Datei fehlt Feld 6 (Nummerierung 1 bis 5, 7, 8), und Anlagen stehen dort als Feld 7, Präsentationsmittel als Feld 8. Die Feldnummern des Katalogs weichen davon ab; das Portal ist nicht eingesehen (NV).
- Sind bereits Hinweise der IHK zu einem früheren Antrag da? Das wäre für die Einstufung wichtig („3. fehlerhafter Projektantrag“, Zählweise NV).
- Die Textbausteine sind sinngemäß formuliert, der Originalwortlaut von L-CL wurde nicht geladen.
- Antragsfrist Winter laut Terminkette: 01.09.; Themenbestätigung bis 30.09. Beginn am 01.10. nur mit Genehmigung.
- Zuständigkeit: Das gilt nur für Fachinformatiker/-in Systemintegration bei der IHK zu Leipzig.

Nächster sinnvoller Schritt: Zeitplan umbauen (Reihenfolge, Übergabe, Test- und Doku-Ankündigung, eine Summe), dann die Präsentationsmittel anpassen und danach den Antrag noch einmal mit `/fisi-ihk` prüfen. Auf Wunsch lege ich eine `projektakte.md` im Arbeitsverzeichnis an, die diese Befunde als offene Punkte führt.
