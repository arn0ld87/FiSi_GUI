**Modus: /fisi-ihk (Projektantrag, FISI, IHK zu Leipzig, Sommerprüfung 2027)**

Geprüft: `tests/fixtures/schwacher-antrag.md` (Dokumentart B, IHK-Abschlussprojekt). Maßstab: VO § 20 und Merkblätter (V), Prüferpraxis Leipzig (P-A = Ablehnungsgrund, P-H = Hinweis, Katalog aus der Prüfer-Checkliste), alles andere als Empfehlung (E). Ich habe `check_antrag.py` und `check_doc.py` ausgeführt und den Antrag Feld für Feld gegen den Katalog gelesen.

*Simulation zur Vorbereitung – keine Entscheidung der IHK und keine verlässliche Notenprognose.*

## 1. Vorab-Einschätzung

**Ablehnungsrisiko.** Gründe: Die Phasengliederung ist nicht nachvollziehbar (P-A). Dazu kommt, dass das Thema wie eine reine Routineinstallation ohne Konzept- und Entscheidungsanteil wirkt. Das ist der Hauptmaßstab der IHK für ein Realprojekt (V, L-FISI), steht aber nicht als Eintrag im Katalog und wird deshalb nicht als P-A gestuft. Zusätzlich fehlen fast alle Hinweisfelder des Katalogs.

## 2. Befunde

Die Textbausteine sind sinngemäß formuliert, so wie ein Prüfer schreiben würde. Der Originalwortlaut der Prüfer-Checkliste (`research/L-CL-checkliste-textbausteine-v2.0.md`) wurde nicht geladen. Sie sind keine Formulierungen für den Antrag. Bei E gibt es bewusst keinen Baustein.

| Nr. | Feld | Befund | Stufe | Textbaustein-Vorschlag |
|---|---|---|---|---|
| 1 | Projektthema | Der Titel nennt nur eine Tätigkeit und ein Produkt („Installation von Windows 11 auf 25 Rechnern“). Er enthält weder Problem, Ziel noch Umfeld. Titel und Inhalt passen nur, weil der Inhalt selbst so dünn ist. | P-H | „Bitte formulieren Sie das Projektthema so, dass es das Projektziel widerspiegelt.“ |
| 2 | Durchführungszeitraum | Das Feld fehlt im Antrag ganz. Ob der Zeitraum zu den 40 h passt, ist nicht prüfbar. Für die Sommerprüfung 2027 gilt laut Terminkette (V, L-TK): Antrag bis 01.03., Bestätigung bis 31.03., Durchführung 01.04.–15.05. Verbindlich ist der Genehmigungsbescheid. | E | kein Baustein (fehlendes Feld ist nicht im Katalog). Empfehlung: Zeitraum mit Kalenderdaten ergänzen, Beginn erst nach Genehmigung, Urlaub und Betriebsabläufe berücksichtigen. |
| 3 | Ausgangssituation | Der Ist-Zustand ist vage („alt“, „langsam“). Es gibt keine Hardware- und Softwaredaten, keine Zahlen und keine Probleme, die sich belegen lassen. Die künftigen Nutzer und ihre Anforderungen fehlen. | P-H, bei deutlichem Mangel Ablehnung | „Das Projektumfeld ist nicht aussagekräftig beschrieben. Bitte benennen Sie die künftigen Nutzer und deren Anforderungen.“ Der Einzelfall entscheidet sich daran, ob der Gegenstand mit Nutzern und Ist-Zustand für Dritte fassbar wird. Bei diesem Antrag wirkt der Mangel deutlich. |
| 4 | Projektgegenstand (Ausgangssituation und Ziel) | Das Ziel „Alle Mitarbeiter haben neue Rechner mit Windows 11“ beschreibt einen Zustand, aber keinen konzeptionellen Gegenstand. „Einrichten“ ist nicht gefüllt: Was gehört dazu (Software, Domäne, Richtlinien, Daten, Peripherie)? Der Gegenstand ist grob erkennbar, aber nicht präzise. | P-A (Grenzfall), Einordnung unten | „Der Projektgegenstand ist nicht verständlich dargestellt. Bitte präzisieren Sie ihn konzeptionell.“ Hinweis zur Einstufung: Katalog-Stufe ist P-A. Ob der Fall hier schon eine Ablehnung trägt, ist Einzelfall. Ich werte den Satz „Ich installiere … und richte sie ein“ als knapp verständlich und führe den Mangel unter Befund 6 (Gliederung) und 9 (Projektfähigkeit) weiter. |
| 5 | Abgrenzung | Es steht nichts dazu, was zum Projekt gehört und was nicht. Offen ist z. B. die Beschaffung der Rechner, die Datenübernahme von den alten Geräten, die Außerbetriebnahme und die Fachanwendungen. | P-H, bei deutlichem Mangel Ablehnung | „Das Projekt ist nicht abgegrenzt. Bitte stellen Sie dar, was Bestandteil des Projekts ist und was nicht.“ Der Einzelfall entscheidet sich daran, ob wesentliche Teile (Beschaffung, Datenübernahme) unklar bleiben. |
| 6 | Zeitplanung: Gliederung | Es gibt vier Phasen ohne jede Aufgabe als Stichpunkt. Analyse, Konzept/Entwurf und Übergabe/Abnahme fehlen. 30 von 37 Stunden stehen auf „Installation der 25 Rechner“. Die Phasen sind damit keine nachvollziehbare Abfolge nach dem Lebenszyklus. | **P-A** | „Die Gliederung des Projekts ist nicht nachvollziehbar. Bitte stellen Sie die Phasen in logischer Reihenfolge dar (Analyse, Konzept, Umsetzung, Test, Übergabe, Dokumentation) und führen Sie je Phase die Aufgaben als Stichpunkte auf.“ Der Antrag kann in diesem Zustand nicht angenommen werden. |
| 7 | Zeitplanung: Rechnung | Die Summenzeile weist 40 h aus, die Zeilen ergeben 37 h (siehe Rechenprüfung). Die 3 h Differenz sind weder benannt noch als Puffer ausgewiesen. | P-H | „Die Phasensummen sind nicht korrekt berechnet. Der Gesamtaufwand liegt im zulässigen Rahmen. Bitte korrigieren Sie die Summen.“ |
| 8 | Zeitplanung: Gewichtung | Test 1 h für 25 Rechner, Planung 2 h und Dokumentation 4 h stehen neben 30 h Installation. Es ist nicht erkennbar, ob die Dokumentation neben Test, Übergabe und Kundendokumentation auch den Textteil abdecken soll. | E | kein Baustein. Empfehlung: Planung, Test, Übergabe und Dokumentation im Verhältnis zur Umsetzung anheben, soweit die Aufgaben das hergeben. Prüfen Sie, ob 1 h Test für 25 Geräte glaubwürdig ist. |
| 9 | Projektfähigkeit (Realprojekt, Eigenleistung) | Der Antrag beschreibt eine Routinetätigkeit (Installation und Einrichtung nach Standard). Es gibt keine Entscheidung, keine Variante und keine Konzeption. Die Frage lautet: Was kann nach kurzer Einweisung auch ein Ungelernter leisten? Genau dieses Kriterium ist der Hauptmaßstab (V, L-FISI). Es gehört aber nicht zum Beanstandungskatalog und bekommt deshalb keine P-Stufe. | E (Grundlage V, Kriterium nach L-FISI) | kein Baustein. Siehe Umbauvorschläge als Fragen unter Abschnitt 4. |
| 10 | Intern/extern | „Die Firma“ deutet auf ein internes Projekt hin, ist aber nicht ausdrücklich gesagt. Der Auftraggeber fehlt. | P-H | „Bitte geben Sie an, ob es sich um ein internes oder externes Projekt handelt und wer der Auftraggeber ist.“ |
| 11 | Mengengerüst | Es ist nur die Zahl der Rechner (25) genannt. Es fehlen Nutzer, Standorte, Gerätetypen, Software und Datenvolumen. (Die Heuristik des Skripts meldet „Mengengerüst fehlt“, weil sie Zahl und Begriff nicht erkennt. Die 25 Geräte sind ein Teil davon, der Rest fehlt.) | P-H | „Bitte ergänzen Sie ein Mengengerüst (z. B. Anzahl der Nutzer, Geräte, Standorte, Datenvolumen).“ |
| 12 | Projektschnittstellen | Es steht nichts zu technischen (Netzwerk, Verzeichnisdienst, Software-Verteilung), personellen (Nutzer, Kollegen) und organisatorischen Schnittstellen (Zeitfenster, Betrieb). | P-H | „Bitte betrachten Sie die Projektschnittstellen (technisch, personell, organisatorisch).“ |
| 13 | Alternativbetrachtung | Es gibt keine Varianten und keine Begründung, warum eine vorhandene Lösung nicht genügt. Windows 11 ist als Ziel gesetzt, auch ohne Vergleich der Umsetzungswege (manuell, Image, automatisierte Bereitstellung). | P-H | „Bitte stellen Sie dar, welche Varianten verglichen werden. Eine vorgegebene Lösung ist zu begründen.“ |
| 14 | Wirtschaftlichkeit | Eine Wirtschaftlichkeitsbetrachtung wird weder in der Beschreibung noch im Zeitplan angekündigt. | P-H | „Bitte kündigen Sie eine Wirtschaftlichkeitsbetrachtung an (z. B. Kosten-Nutzen, Amortisation).“ |
| 15 | Testdokumentation | Test ist mit 1 h im Zeitplan, aber keine Testdokumentation, kein Testprotokoll und keine Anlage angekündigt. | P-H | „Bitte kündigen Sie eine Testdokumentation (Testprotokolle) an.“ |
| 16 | Admin-/Benutzerdokumentation | Weder Administrator- noch Benutzerdokumentation ist angekündigt oder im Zeitplan sichtbar. (Die Doku-Phase nennt keinen Inhalt.) Laut Handreichung L-149 braucht die spätere Projektdoku beide Teile (V). | P-H | „Bitte kündigen Sie eine Administrator- und Benutzerdokumentation an oder begründen Sie den Verzicht.“ |
| 17 | Präsentationsmittel | Das Feld fehlt. Nach L-149 sind die Präsentationsmittel im Antrag anzugeben (V). Der Skript-Befund `[V]` bestätigt das. | V (kein Katalogeintrag, daher ohne Baustein) | kein Baustein. Empfehlung: z. B. Laptop (selbst mitbringen), Offline-Material. Smartphone, Tablet und Internet/WLAN sind nicht vorgesehen (P-H, nur falls beantragt). |
| 18 | Anlagen | Das Feld fehlt, die Feldliste des Portals ist nicht bekannt (NV). | E | kein Baustein. Empfehlung: geplante Anlagen mit Aussage, was jede belegt (z. B. Testprotokolle, Netzplan). |
| 19 | Fachlicher Widerspruch (neu/alt) | Die Kurzbeschreibung spricht von „25 neuen Rechnern“, der Ist-Zustand von „alten Rechnern mit Windows 10“, das Ziel von „neuen Rechnern“. Unklar ist, ob die Geräte schon beschafft sind, ob Daten und Profile von alten auf neue Geräte übernommen werden und ob die Hardware geeignet ist. | E | kein Baustein. Empfehlung: Beschaffung und Übernahme entweder in das Projekt aufnehmen oder in der Abgrenzung ausschließen. |
| 20 | Ziel | Das Ziel ist nicht messbar („neue Rechner mit Windows 11“). Es gibt keinen Ausgangs- und Zielwert (z. B. Zeit pro Gerät, Zahl der erfolgreichen Rollouts, Startzeit). „Sind langsam“ ist kein Kriterium. | E | kein Baustein. Empfehlung: Kriterien mit Ausgangs- und Zielwert ergänzen. |
| 21 | Eigenleistung | „Ich installiere und richte ein“ zeigt nicht, was der Prüfling selbst plant und entscheidet und was Vorgabe oder Kollegenarbeit ist. | E | kein Baustein. Empfehlung: Eigen- und Fremdanteile abgrenzen, eigene Entscheidungen benennen. |
| 22 | Sprache und Form | `check_antrag.py` meldet nichts Auffälliges bei Wortdopplungen. Der Antrag ist mit rund 66 Wörtern (ca. 0,2 Seiten, `check_doc.py`) sehr knapp. Rechtschreibung ist damit nur grob geprüft. | P-H (nur Hinweis auf Gegenlesen) | „Bitte lesen Sie den Antrag vor Einreichung auf Rechtschreibung und Grammatik gegen.“ |

Nicht als Mangel gewertet: der Gesamtaufwand. 40 h liegen im Rahmen (P-A greift bei Überschreitung nicht).

## 3. Rechenprüfung (`check_antrag.py`)

| Phase | Stunden laut Antrag |
|---|---|
| Planung | 2 |
| Installation der 25 Rechner | 30 |
| Test | 1 |
| Dokumentation | 4 |
| **Summe laut Zeilen** | **37** |
| **Summe laut Antrag** | **40** |
| Differenz | 3 (nicht benannt) |

- Der Rahmen von 40 h (VO § 20) ist **nicht überschritten**. Das Skript meldet dennoch den Summenfehler (P-H: Phasensummen falsch, Gesamt aber im Rahmen).
- Es gibt zwei Gesamtsummen (37 h und 40 h). Der Antrag braucht aber eine eindeutige Summe.
- Beim Korrigieren ist das eine Entscheidung des Prüflings: entweder die Summe auf 37 h ändern (und bewusst unter dem Rahmen bleiben, was zulässig ist) oder die 3 h sinnvoll einer Phase zuordnen bzw. als benannten Puffer ausweisen (Puffer liegt dann innerhalb der 40 h). Eine Obergrenze für den Anteil der Dokumentation gibt es laut Prüfer-Checkliste nicht mehr; der DIHK-Richtwert von ca. 20 % bleibt E.
- Weitere Skript-Befunde: kein Hinweis auf Abgrenzung, Schnittstellen, Alternativen, Wirtschaftlichkeit, Testdokumentation, Admin-/Kundendokumentation, intern/extern, Mengengerüst, Präsentationsmittel. Sie sind in der Tabelle oben bewertet; die Mengengerüst-Meldung ist teilweise falsch positiv.
- `check_doc.py`: keine Platzhalter, keine Geheimnisse, eine Tabelle ohne Beschriftung (bei einem Antrag unerheblich).

## 4. Konkrete Überarbeitung

Für den P-A-Befund (Gliederung) und die wichtigsten Hinweise. Ich ergänze keine Fakten, nur Platzhalter.

**Zeitplanung als Gliederung mit Stichpunkten** (Stunden und Aufgaben liefert der Prüfling):

| Phase | Aufgaben (Stichpunkte) | Stunden |
|---|---|---|
| 1 Analyse | [[OFFEN: Ist-Aufnahme der Geräte und Software, Anforderungen der Nutzer, Hardware-Eignung für Windows 11]] | [[OFFEN]] |
| 2 Konzept/Entwurf | [[OFFEN: Varianten des Rollouts, Entscheidung mit Kriterien, Soll-Konzept (Konfiguration, Software, Richtlinien)]] | [[OFFEN]] |
| 3 Umsetzung | [[OFFEN: Vorbereitung, Pilotgerät, Rollout auf 25 Geräte, Datenübernahme falls im Projekt]] | [[OFFEN]] |
| 4 Test | [[OFFEN: Testfälle zu den Anforderungen, Testprotokolle]] | [[OFFEN]] |
| 5 Übergabe/Abnahme | [[OFFEN: Einweisung, Abnahme durch Auftraggeber]] | [[OFFEN]] |
| 6 Dokumentation | [[OFFEN: Projektdokumentation, Administrator- und Benutzerdokumentation]] | [[OFFEN]] |
| (Puffer) | [[OFFEN: falls gewünscht, als benannte Position]] | [[OFFEN]] |
| **Summe** | eine eindeutige Gesamtsumme, höchstens 40 h | [[OFFEN]] |

**Ergänzungen im Text** (je ein bis zwei Sätze, aus Ihren Fakten):
- Ausgangssituation: [[OFFEN: Auftraggeber, intern/extern]], [[OFFEN: Nutzer und Abteilungen]], [[OFFEN: Gerätetypen, Software, Datenvolumen]], [[NACHWEIS: Zahlen zum Ist-Zustand, z. B. Startzeiten, Ausfälle, Geräteliste]].
- Abgrenzung: [[OFFEN: nicht Bestandteil, z. B. Beschaffung, Datenübernahme, Fachanwendungen]] und Schnittstellen [[OFFEN: technisch/personell/organisatorisch]].
- Ziel: [[OFFEN: messbare Kriterien mit Ausgangs- und Zielwert]].
- Alternativen und Wirtschaftlichkeit: [[OFFEN: welche Varianten werden verglichen]], [[OFFEN: Kosten-Nutzen/Amortisation angekündigt]].
- Test- und Kundendokumentation: [[OFFEN: Testprotokolle als Anlage]], [[OFFEN: Administrator- und Benutzerdokumentation]].
- Präsentationsmittel: [[OFFEN: z. B. Laptop selbst mitbringen]]; kein Smartphone, Tablet oder Internet.

**Zum Thema selbst (Projektfähigkeit, als Fragen).** Eine reine Installation nach Standard trägt als Projekt schwer. Möglich wäre ein Umbau mit Analyse, Entscheidung und Test, aber nur, wenn es im Betrieb tatsächlich ansteht:
- Gibt es bei Ihnen schon eine automatisierte Bereitstellung, oder wäre eine Konzeption dafür (Varianten wie WDS/MDT, Intune Autopilot, Image-Klonen) mit Pilot-Rollout ein echter Bedarf?
- Welche Entscheidungen treffen Sie selbst (Konfiguration, Software, Richtlinien, Rollout-Reihenfolge)?
- Was ist der messbare Nutzen (Zeit pro Gerät, Fehlerquote)?
Wenn es bei einer reinen Installation bleibt, ist die Genehmigungsfähigkeit offen: Dann müssen Konzeption, Entscheidung und Test im Antrag erkennbar sein.

## 5. Offene Punkte und Fragen

1. Portal: Feldliste des FISI-Antragsformulars (NV). Bitte aus dem Portal kopieren, dann prüfe ich die Felder vollständig (Anlagen, Durchführungszeitraum, Nummerierung).
2. Liegen schon Hinweise der IHK, ein Genehmigungsbescheid oder ein aktuelleres Merkblatt vor? Diese gehen dieser Prüfung vor.
3. Gibt es Vorgaben des Betriebs oder Bildungsträgers (Umschulung: wer gilt als Ausbildungsbetrieb)?
4. Termine Sommer 2027: Stimmen Antragsfrist 01.03.2027 und Durchführung 01.04.–15.05.2027 mit Ihrem Bescheid überein (V laut Terminkette, die Jahreszahlen sind nicht in der Quelle)?
5. Intern oder extern, wer ist Auftraggeber, wie viele Nutzer, Standorte, Gerätetypen?
6. Was entscheiden Sie selbst, was ist vorgegeben? Sind die Rechner schon beschafft und werden Daten von den alten Geräten übernommen?
7. Welche Präsentationsmittel planen Sie?

Hinweis: Dies ist eine Simulation zur Vorbereitung, keine Entscheidung der IHK. Die Stufen P-A und P-H stammen aus der Prüferpraxis (keine Verordnung), Zählung und Einzelfallentscheidung liegen beim Prüfungsausschuss.
