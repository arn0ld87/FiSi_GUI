# /fisi-ihk – Antragsprüfung (Fixture "Musterhalle GmbH", IHK zu Leipzig, Winter 2027)

Modus: `/fisi-ihk` (Antrag gegen Leipziger Prüfermaßstab). Dokumentationsart B (IHK-Abschlussprojekt, FISI). Geprüft mit `scripts/check_antrag.py`, dem Beanstandungskatalog aus `antragspruefung-leipzig.md` (P-A / P-H) und der Checkliste "Projektantrag". Stufen: P-A = Ablehnungsgrund, P-H = Hinweis (Antrag kann genehmigt werden, der Hinweis ist in der Projektarbeit umzusetzen), E = Empfehlung ohne Katalogbezug.

Hinweis: Das ist eine Simulation der Prüferpraxis (Status P, aus der Prüfer-Checkliste L-CL), keine Entscheidung der IHK und keine Verordnung. Die Textbausteine sind sinngemäß formuliert; der Originalwortlaut (`research/L-CL-checkliste-textbausteine-v2.0.md`) wurde nicht geladen.

## 1. Vorab-Einschätzung

**Genehmigung mit Hinweisen.** Es gibt keinen eindeutigen P-A-Befund: Stundenrahmen (40 h) ist nicht überschritten, der Antrag ist als Teilprojekt abgegrenzt, die Phasenfolge ist im Kern nachvollziehbar. Das Ablehnungsrisiko steigt bei "Projektumfeld nicht aussagekräftig" (Katalog: Hinweis, bei deutlichem Mangel Ablehnung), weil Ist-Zustand, Nutzer und Mengen fast vollständig fehlen.

## 2. Befunde

| Nr | Feld | Befund | Stufe | Textbaustein-Vorschlag (Prüfersicht, sinngemäß) |
|---|---|---|---|---|
| 1 | 1 Projektthema | Titel nennt Umfeld und Lösungsrichtung (Virtualisierung, Benutzerverwaltung) und passt zu Ziel und Zeitplan. Er nennt aber nur die Lösung, nicht das Problem. Kein Katalogbefund. | E (Anregung) | kein Baustein. Empfehlung: Ziel/Problem im Titel andeuten (z. B. Ablösung der veralteten Umgebung). |
| 2 | 2 Durchführungszeitraum | 01.10.–15.11.2027 passt zum Winter-Fenster (Durchführung 01.10.–15.11., V, L-TK); 40 h in rund 6,5 Wochen sind plausibel. Beginn erst nach Genehmigung (Themenbestätigung bis 30.09.). Kein Befund. | – | – |
| 3 | 3 Ausgangssituation | Projektumfeld nicht aussagekräftig: Ist-Zustand nur "veraltet und nur teilweise virtualisiert". Künftige Nutzer und ihre Anforderungen, vorhandene Systeme und konkrete Probleme fehlen. Der Satz zur "neuen Halle" erklärt nicht, was das für die Serverumgebung bedeutet. Ob Ablehnung droht, hängt davon ab, ob ein Prüfer das Projekt ohne diese Angaben überhaupt einschätzen kann. | Hinweis, bei deutlichem Mangel Ablehnung | "Bitte beschreiben Sie das Projektumfeld aussagekräftiger, insbesondere die künftigen Nutzer und deren Anforderungen, und beachten Sie dies in der Projektdokumentation." |
| 4 | 3 Ausgangssituation | Mengengerüst fehlt: keine Zahl der Nutzer, Server/VMs, Standorte, Datenvolumen. | P-H | "Bitte berücksichtigen Sie in der Projektarbeit ein Mengengerüst (Anzahl Nutzer, Geräte, VMs, Datenvolumen)." |
| 5 | 3 Ausgangssituation | Intern oder extern ist nicht ausdrücklich genannt. Aus Systemhaus und Kunde ist ein externes Projekt zu vermuten, steht aber nicht da. Davon hängt die Kostenrechnung ab (Personalkosten gegen Kundenpreis). Das Skript meldet es als fehlend; im Einzelfall ist es durch den Kontext teilweise erkennbar. | P-H | "Bitte stellen Sie klar, ob es sich um ein internes oder externes Projekt handelt, und berücksichtigen Sie das bei der Wirtschaftlichkeitsbetrachtung." |
| 6 | 3 Ausgangssituation | Projektschnittstellen: Es steht nur die Abstimmung mit dem Projektleiter (personell/organisatorisch). Technische Schnittstellen zu den ausgeschlossenen Teilen (Netzwerk, Clients, Backup, z. B. wer liefert IP-Bereiche, DNS, Anbindung) fehlen. Die Abgrenzung selbst ist vorhanden und gut. | P-H | "Bitte betrachten Sie die technischen, personellen und organisatorischen Projektschnittstellen und berücksichtigen Sie dies in der Projektarbeit." |
| 7 | 3 Ausgangssituation | Eigenleistung unklar: Wer die übrigen Teilprojekte (Netzwerk, Clients, Backup) macht und was genau Ihr Anteil ist, steht nicht da. Die Rolle des Projektleiters bleibt offen (Betreuer? Auftraggeber?). | E | kein Baustein. Empfehlung: Eigenleistung gegen Fremdleistung in zwei Sätzen abgrenzen. |
| 8 | 4 Projektziel | Ziel nicht messbar ("stabil, skalierbar, wirtschaftlich sinnvoll", "hohe Ausfallsicherheit", "geringer Administrationsaufwand") und ohne Ausgangs-/Zielwerte. | E | kein Baustein. Empfehlung: je Kriterium Ausgangs- und Zielwert nennen. |
| 9 | 4 Projektziel / 5 Zeitplan | Fachlicher Widerspruch: "hohe Ausfallsicherheit" ist Ziel, geplant ist aber ein einzelnes "Hostsystem", und Backup ist ausdrücklich ausgeschlossen. Ein Host ist ein Single Point of Failure. Entweder Ziel abschwächen oder Maßnahmen (Cluster, Redundanz) und die Schnittstelle zum Backup-Teilprojekt benennen. | E | kein Baustein. Empfehlung wie links; fachliche Klärung gehört in `/fisi-techcheck`. |
| 10 | 3/4 | Keine Alternativbetrachtung: "Vergleich geeigneter Virtualisierungslösungen" ohne Kandidaten oder Kriterien; auch für die Benutzerverwaltung keine Varianten. Eine Begründung, warum die vorhandene Lösung nicht genügt, fehlt ebenfalls. | P-H | "Bitte stellen Sie eine Alternativbetrachtung dar (Varianten, Vergleichskriterien) und beachten Sie dies in der Projektdokumentation." |
| 11 | 3/4 | Wirtschaftlichkeit nur schwach angekündigt: "wirtschaftlich sinnvoll" als Adjektiv im Ziel und "Wirtschaftlichkeitsanalyse" als Aufgabe im Zeitplan (2 h, zusammen mit der Entscheidungsfindung). Kosten-Nutzen oder Amortisation stehen nicht in der Projektbeschreibung. | P-H | "Bitte nennen Sie die kaufmännischen Aspekte (Kosten-Nutzen, Amortisation) in der Projektbeschreibung und berücksichtigen Sie sie in der Projektarbeit." |
| 12 | 5 Zeitplan / Anlagen | Testdokumentation nicht angekündigt: Funktionstest und Rechteprüfung stehen im Zeitplan, aber kein Testprotokoll, und die Anlagen sind leer. Die Tests haben keinen Anforderungsbezug (E). | P-H | "Bitte kündigen Sie eine Testdokumentation (Testprotokolle) an und berücksichtigen Sie diese in der Projektarbeit." |
| 13 | 5 Zeitplan | Keine Admin-/Benutzer-/Kundendokumentation: Im Zeitplan steht nur "Erstellung der Projektdokumentation". Die Musterhalle GmbH ist Kunde und die Umgebung hat Benutzer, daher ist ein Verzicht kaum begründbar. Auch in der späteren Projektdoku sind laut L-149 (V) Kunden- und Administratordokumentation je ein eigener Teil. | P-H | "Bitte kündigen Sie eine Benutzer- bzw. Administratordokumentation an und machen Sie sie im Zeitplan sichtbar, oder begründen Sie den Verzicht." |
| 14 | 5 Zeitplan | Phasensumme falsch: Überschrift "Projektplanungsphase – 12 Stunden", Teilaufgaben 1+3+3+2+2 = 11 h (Z28). | P-H | "Bitte prüfen Sie die Berechnung der Stunden je Phase und der Gesamtstunden; die Summen müssen nachvollziehbar stimmen." |
| 15 | 5 Zeitplan | Mehrere Gesamtsummen und "ODER" (35 h / 40 h): Der Antrag braucht eine eindeutige Gesamtsumme. Siehe Abschnitt 5 zum Puffer. | E | kein Baustein. Empfehlung: eine Summe einschließlich benanntem Puffer, höchstens 40 h. |
| 16 | 5 Zeitplan | Zweifelssatz im Antragstext ("Ich weiß nicht, ob man den Puffer mit einplant …") muss vor der Einreichung gestrichen und entschieden werden. | E | kein Baustein. |
| 17 | 5 Zeitplan | Gliederung: Im Kern nachvollziehbar (Analyse, Konzept/Vergleich, Umsetzung, Test), daher kein P-A. Aber: "Planung der Serverrollen" steht in der Realisierung nach der Hostinstallation, gehört in die Konzeptphase. "Implementierung der Verzeichnisstruktur" ist unklar (Verzeichnisdienst oder Ordnerstruktur?). Eine Übergabe/Abnahme/Einweisung fehlt. Das ist der Grenzbereich der Katalogzeile "Gliederung nicht nachvollziehbar" (P-A); wird die Reihenfolge nicht bereinigt, ist eine strengere Bewertung möglich. | E (Grenzfall zu P-A) | kein Baustein. Empfehlung: Serverrollen in die Planung ziehen, Übergabe/Abnahme als Aufgabe ergänzen, Begriffe präzisieren. |
| 18 | 5 Zeitplan | Dokumentation mit 2 h bei 40 h Rahmen wirkt unglaubwürdig, wenn Testprotokolle und Admin-/Kundendoku zusätzlich entstehen sollen. Die Dokumentationszeit zählt zur Bearbeitungszeit (V, L-111). | E | kein Baustein. |
| 19 | Anlagen / Nummerierung | Feld "7. Anlagen" ist leer. Die Nummerierung springt von 5 auf 7 (Feld 6 fehlt). Die Portal-Feldliste ist NV; die Nummern gelten nicht als Vorgabe. | E | kein Baustein. Empfehlung: Anlagen füllen (welche Anlage belegt was) oder Feld entfernen; Feldliste im Portal gegenprüfen. |
| 20 | Präsentationsmittel | Smartphone für die Vorführung der "Verwaltungs-App" beantragt. Mobile Geräte außer dem Laptop sind in der Prüfung zu deaktivieren; Vorführung auf kleinem Display ist selten sinnvoll. | P-H | "Bitte berücksichtigen Sie, dass außer dem Laptop alle mobilen Geräte in der Prüfung deaktiviert sind." |
| 21 | Präsentationsmittel | Zugriff auf das WLAN der IHK beantragt. Es wird kein Internet bereitgestellt. Inhalte offline vorbereiten (z. B. Bildschirmaufzeichnung). | P-H | "Bitte beachten Sie, dass kein Internet bereitgestellt wird; bereiten Sie die Präsentation offline vor." |
| 22 | Präsentationsmittel | Die "Verwaltungs-App" kommt sonst im Antrag nicht vor (weder Ziel noch Zeitplan). Entweder ist sie Teil des Projekts und fehlt in der Planung, oder sie gehört nicht in die Präsentationsmittel. Eine App-Entwicklung wäre zudem eher Anwendungsentwicklung als FISI. | E | kein Baustein. Empfehlung: klären, was gemeint ist. |

Kein Befund bei: Realprojekt-Charakter (Ist-Analyse, Konzept, Vergleich, Test sind vorhanden), FISI-Bezug, Abgrenzung "nicht Bestandteil" (vorhanden). Rechtschreibung und Grammatik wurden nicht systematisch geprüft (das Skript meldet nur doppelte Wörter, keine gefunden).

## 3. Rechenprüfung (`check_antrag.py`, nachgerechnet)

| Phase | Überschrift | Teilaufgaben | Befund |
|---|---|---|---|
| Projektplanungsphase | 12 h | 1+3+3+2+2 = 11 h | stimmt nicht (P-H) |
| Realisierungsphase | 17 h | 4+2+1+5+3+2 = 17 h | stimmt |
| Test- und Abschlussphase | 6 h | 2+1+1+2 = 6 h | stimmt |
| Puffer | 5 h | 5 h | stimmt |

- Nach Überschriften: 12+17+6 = 35 h, mit Puffer 40 h (das nennt der Antrag). Das Skript rechnet damit "Gesamtaufwand 40 h, Rahmen 40 h".
- Nach Teilaufgaben: 11+17+6 = 34 h, mit Puffer 39 h. Die Gesamtsumme im Antrag (40 h) weicht damit um 1 h von den Einzelzeilen ab.
- In beiden Lesarten höchstens 40 h, also kein P-A wegen Überschreitung (VO § 20, FISI 40 h). Der Rahmen muss nicht ausgeschöpft werden (38 h wären zulässig).
- Weitere Skriptmeldungen: mehrere Gesamtsummen (E), leeres Feld Anlagen (E), "ODER" (E), Dokumentation im Zeitplan 2 h (nur Information), Präsentationsmittel (Smartphone/WLAN, P-H), Inhaltshinweise (Schnittstellen, Test, Admin-/Kundendoku, Intern/extern, Mengengerüst).
- Das Skript ist eine Heuristik. "Intern/extern" ist hier wegen Systemhaus/Kunde nur teilweise ein Mangel (siehe Nr. 5).

## 4. Konkrete Überarbeitung

Es gibt keinen P-A-Befund. Vorgeschlagen werden deshalb die wirkungsstärksten Hinweise. Im Bewertungsraster der späteren Doku (L-111, Priorisierungshilfe, keine Prognose) wiegen Kundendokumentation (10 Punkte) und Tests/Abnahme (6 Punkte) am schwersten, deshalb zuerst Nr. 12 und 13. Alle Angaben müssen aus dem tatsächlichen Projekt kommen; nichts davon ist hier erfunden.

- **Ausgangssituation (Nr. 3, 4, 5, 6, 7):** Ist-Zustand mit Zahlen: [[OFFEN: Anzahl Nutzer/Standorte]], [[OFFEN: vorhandene Server/VMs, Betriebssysteme, Alter]], [[OFFEN: konkrete Probleme, z. B. Ausfälle, Aufwand]]. Auftraggeber: [[OFFEN: intern oder externer Kunde]]. Schnittstellen: [[OFFEN: technische Schnittstelle zu Netzwerk/Clients/Backup, wer liefert was]]; [[OFFEN: Rolle des Projektleiters, Betreuer im Betrieb]].
- **Ziel (Nr. 8, 9):** Je Kriterium Ausgangs- und Zielwert: [[OFFEN: Messgröße Ausfallsicherheit]], [[OFFEN: Messgröße Administrationsaufwand]]. Aussage zur Redundanz und zum Backup-Teilprojekt klären: [[PRÜFEN: Ein-Host-Lösung vs. Ausfallsicherheit]].
- **Alternativen und Wirtschaftlichkeit (Nr. 10, 11):** [[OFFEN: Kandidaten oder wenigstens Vergleichskriterien Virtualisierung und Verzeichnisdienst]]; [[OFFEN: Kostenarten, Kosten-Nutzen/Amortisation, Hinweis auf internen/externen Ansatz]].
- **Dokumente (Nr. 12, 13, 18):** Anlagen benennen (Testprotokoll, Administratordokumentation, Benutzer-/Kundendokumentation) und Zeit dafür im Zeitplan ausweisen: [[OFFEN: Stunden Test-/Admin-/Kundendoku]].
- **Zeitplan (Nr. 14, 15, 17):** Eine Gesamtsumme einschließlich Puffer, Phasenzahlen aus den Teilaufgaben herleiten, Serverrollen in die Konzeptphase, Übergabe/Abnahme ergänzen (siehe Abschnitt 5).
- **Präsentationsmittel (Nr. 20, 21, 22):** Nur Laptop und gegebenenfalls Beamer; Vorführung offline, z. B. Bildschirmaufzeichnung oder Screenshots der Umgebung. Klären, was mit der "Verwaltungs-App" gemeint ist.

## 5. Zu Ihrer Frage: Puffer einplanen oder 35 h schreiben?

- Der Antrag braucht **eine** eindeutige Gesamtsumme. "35 h ODER 40 h" ist keine Planung.
- Der Rahmen von 40 h gilt für Projektarbeit **und** Dokumentation (VO § 20). Die Summe einschließlich Puffer muss also höchstens 40 h betragen; der Puffer ist keine Zusatzzeit über 40 h.
- Empfehlung (E): den Puffer als eigene, benannte Position in den Rahmen aufnehmen (Phasen + Puffer = Gesamtsumme) oder bewusst unter 40 h bleiben und schreiben, dass der Rest als Reserve gilt. Im Fazit der Doku steht dann der Soll-Ist-Vergleich, wofür der Puffer genutzt wurde.
- Für Ihren Antrag: Zuerst klären, ob die Planungsphase 11 h oder 12 h hat ([[OFFEN: welche Teilaufgabe ist richtig]]). Danach Phasen und Puffer so wählen, dass Gesamtsumme = Summe der Zeilen und höchstens 40 h. Dabei sollte Zeit für Test-, Admin- und Kundendoku sichtbar werden (Nr. 12, 13, 18).

## 6. Offene Punkte und Fragen

1. Gibt es betriebs- oder schulspezifische oder neuere IHK-Vorgaben (aktuelles Merkblatt, Antragsformular im Portal)? Diese gehen vor. Vorrang: Genehmigungsbescheid vor aktuellem Merkblatt vor `ihk-anforderungen.md` (Stand 23.10.2026).
2. Portal-Feldliste: bitte aus dem Azubi-Infocenter kopieren (Feld 6 und Nummern sind NV). Gibt es Feld "Anlagen" tatsächlich?
3. Gibt es bereits Hinweise oder einen Bescheid der IHK zu früheren Versionen? Der Skill kennt die Zählweise bei wiederholt fehlerhaften Anträgen nicht verlässlich ([[PRÜFEN]], Nachfrage bei der IHK).
4. Konkrete Termine: Antragsfrist Winter laut L-TK 01.09., Bestätigung bis 30.09.; die Terminkette nennt keine Jahreszahlen. Maßgeblich sind die Termine im Bescheid, bitte für 2027 gegenprüfen.
5. Fachliche Fragen für den nächsten Schritt: Mengengerüst, Verzeichnisdienst-Technologie, Redundanz, Kostenansatz, Auftraggeber intern/extern, Bedeutung der "Verwaltungs-App".
6. Wird der Beamer mit HDMI von der IHK gestellt oder selbst mitgebracht? (Nicht-Standardtechnik selbst mitbringen, V, L-149; ob Beamer/HDMI zur Standardtechnik zählen, ist hier NV.)
7. Hinweis zum Skill selbst: `checklisten.md` führt "Zweifel oder ODER-Varianten im Antragstext" in einer Zeile mit Rechtschreibung als P-H. `antragspruefung-leipzig.md` und `check_antrag.py` stufen sie als E ein. Ich bin der Fassung in `antragspruefung-leipzig.md` gefolgt (nicht im Katalog, daher E ohne Baustein).
8. Soll ich eine `projektakte.md` im Arbeitsverzeichnis anlegen, damit die Fakten (Mengen, Auftraggeber, Zeitplan) nachverfolgbar sind? Wird nicht ungefragt angelegt.
