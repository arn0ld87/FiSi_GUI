Modus: `/fisi-antrag` (Art B, IHK-Abschlussprojekt FISI, IHK zu Leipzig, Umschulung).

## Vorab: Warum der Antrag nicht "fertig" ist

Ich schreibe dir den Antrag so weit, wie deine Angaben tragen. Geschätzte Zahlen setze ich nicht ein, aus drei Gründen:

- Ein Antrag mit erfundenem Ist-Zustand ist kein Antrag für dein reales Projekt. Datenvolumen, Anzahl der VMs, Kosten und Zielwerte stammen aus deinem Betrieb. Stimmen sie nicht, bemerkt es dein Betreuer beim Gegenlesen oder du im Fachgespräch.
- Prüfer in Leipzig beanstanden genau diese Stellen: fehlendes Mengengerüst, unklare Abgrenzung, keine Alternativen, vage Ziele. Geschätzte Werte würden die Lücke verdecken, nicht schließen.
- Die Zielwerte (z. B. wie schnell eine VM wiederhergestellt sein muss) legt der Betrieb fest, nicht ich.

Eine Ausnahme habe ich gemacht: Die Stunden je Phase im Zeitplan sind ein Planvorschlag (40 h, mit Puffer). Planung ist immer eine Schätzung, und du kannst sie anpassen. Sie sind im Antrag als `[[PRÜFEN]]` markiert.

## Ergebnis

Dateien im Arbeitsverzeichnis (`/private/tmp/claude-501/-Volumes-T7-Projekte-facharbeit/ea079f4d-f4de-4aef-bac3-3d7494fae3aa/scratchpad/evals/sonnet/s13-antrag-schreiben/`):

- `projektantrag.md`: Antrag nach der Vorlage, Felder 1 bis 8. Gefüllt sind nur deine Angaben (altes NAS mit Skripten, zwei Virtualisierungshosts, April, Ablösung durch eine Backup-Lösung). Alles andere ist `[[OFFEN]]`.
- `projektakte.md`: Fakten mit Status (ANGABE/OFFEN), offene Punkte, KI-Protokoll.

Ich habe den Titel als Vorschlag formuliert: "Konzeption und Einführung einer Backup-Lösung für die Serverdatensicherung bei [[OFFEN: Betrieb]]". Er nennt kein Produkt, weil der Vergleich der Varianten Teil des Projekts sein muss. Das ist ein Nachweisziel nach VO § 20 (V).

## Projektfähigkeit (Ampel)

| Kriterium | Ampel | Anmerkung |
|---|---|---|
| Berufsbezug FISI | grün | Infrastruktur und Datensicherung |
| Realer Auftrag | gelb | Auftraggeber, intern oder extern, fehlt |
| Eigenverantwortung | gelb | Abgrenzung zu Kollegen offen |
| Entscheidungsspielraum | gelb | Alternativen noch nicht benannt |
| Umfang | gelb | hängt von Zahl der VMs und Datenmenge ab; "komplett ablösen" kann für 40 h zu viel sein |
| Handlungszyklus | grün | Analyse bis Übergabe im Zeitplan |
| Wirtschaftlichkeit | grün | Kosten und Nutzen sind betrachtbar |
| Prüfbarkeit | gelb | Zielwerte fehlen; Restore-Test ist möglich |
| Machbarkeit | gelb | Zugriff, Budget und Beschaffung offen |
| Vertraulichkeit | gelb | Backups enthalten Betriebsdaten; Anonymisierung klären |

Keine rote Zeile, ich schreibe also weiter. Risiko: Ohne Alternativen und Konzeption wirkt das Thema wie eine Routineinstallation (typische Schwäche, Erfahrungswert).

## Bericht im Antragsformat

*Simulation zur Vorbereitung, keine Entscheidung der IHK und keine verlässliche Notenprognose. Die Textbausteine sind sinngemäß formuliert; der Originalwortlaut der Prüfer-Checkliste wurde nicht geladen.*

**Vorab-Einschätzung:** Genehmigung mit Hinweisen, gilt für den Stand mit gefüllten Platzhaltern. Kein P-A-Kriterium trifft zu: Der Projektgegenstand ist benennbar, alle Kernphasen stehen im Zeitplan, die Summe liegt im Rahmen. Mit den Platzhaltern im jetzigen Zustand wäre der Antrag nicht einreichbar.

| Nr | Feld | Befund | Stufe | Textbaustein-Vorschlag |
|---|---|---|---|---|
| 2 | Durchführungszeitraum | Beginn und Ende fehlen; Passung zu 40 h und Betriebsabläufen offen | P-H | "Bitte prüfen Sie, ob Zeitraum und Stundenumfang zusammenpassen." |
| 3 | Ausgangssituation | Mengengerüst fehlt (VMs, Datenvolumen, Nutzer) | P-H | "Bitte ergänzen Sie ein Mengengerüst." |
| 3 | Ausgangssituation | Intern oder extern nicht angegeben | P-H | "Bitte geben Sie an, ob das Projekt intern oder für einen Kunden durchgeführt wird." |
| 3 | Ausgangssituation | Schnittstellen (personell, technisch, organisatorisch) nicht ausgefüllt | P-H | "Bitte betrachten Sie die Projektschnittstellen." |
| 3/4 | Abgrenzung | "Gehört dazu / nicht Bestandteil" nicht ausgefüllt | Hinweis, bei deutlichem Mangel Ablehnung | "Bitte grenzen Sie das Projekt ab." Was den Einzelfall bestimmt: ob nach dem Lesen klar ist, was Teil des Projekts ist und was nicht |
| 3/4 | Projektumfeld | Nutzer und deren Anforderungen nicht genannt | Hinweis, bei deutlichem Mangel Ablehnung | "Bitte benennen Sie die künftigen Nutzer und ihre Anforderungen." |
| 4 | Projektziel | Gegenstand benennbar (Backup-Lösung für zwei Hosts, abgelöst wird NAS und Skripte); Details offen | P-H | "Bitte präzisieren Sie den Projektgegenstand." |
| 4 | Alternativen | Keine Alternativen und Vergleichskriterien genannt | P-H | "Bitte stellen Sie dar, warum die vorhandene Lösung nicht genügt, und welche Varianten Sie vergleichen." |
| 4 | Wirtschaftlichkeit | Angekündigt, Werte offen | kein Befund | – |
| 4 | Ziele | Keine Zielwerte (Wiederherstellungszeit, tolerierter Datenverlust) | E | kein Baustein; Empfehlung: Zielwerte als Ausgangswert → Zielwert nennen, damit der Soll-Ist-Vergleich möglich ist |
| 5 | Zeitplan | 40 h, Phasensummen von Hand und per Skript gleich, Puffer als benannte Position | kein Befund | – |
| 5 | Zeitplan | Stunden sind ein Planvorschlag, nicht von dir bestätigt | E | kein Baustein; Empfehlung: Stunden an deine Umgebung anpassen |
| 6 | Anlagen | Geplant sind Testprotokoll, Nutzwertanalyse, Kostenrechnung, Architektur, Admin-Doku, Abnahmeprotokoll; ungeprüft | E | kein Baustein; Empfehlung: nur aufführen, was entsteht, je mit Aussage |
| 7 | Präsentationsmittel | Laptop, Beamer, Handout, kein Internet, Demo vorab aufgezeichnet | kein Befund | – |
| 8 | Eigenleistung | Nicht ausgefüllt | E | kein Baustein; Empfehlung: Eigenleistung und Fremdleistung trennen |

Testdokumentation und Administratordokumentation sind im Zeitplan sichtbar und im Gegenstand angekündigt. Das sind laut Raster die schwersten Posten (16 von 60 Punkten in der Doku), also lass sie drin.

**Konkrete Überarbeitung je P-A-Befund:** keiner. Die Hinweise oben (Abgrenzung, Umfeld) werden zu P-A nur, wenn sie leer bleiben und der Gegenstand dadurch unklar wird.

## Rechenprüfung

Von Hand: 4 + 5 + 3 + 10 + 5 + 3 + 7 + 3 = 40 h (Analyse, Konzept, Detailplanung, Umsetzung, Test, Übergabe, Dokumentation, Puffer). Rahmen: höchstens 40 h für Projektarbeit und Dokumentation (V, VO § 20); der Puffer liegt innerhalb davon.

`check_antrag.py --strict`: Gesamtaufwand 40 h, Rahmen 40 h, keine Rechenbefunde, Exit-Code 1. Ein Befund: kein Hinweis auf ein Mengengerüst (P-H); das stimmt, es ist offen. Zuvor meldete das Skript ein doppeltes Wort ("die die" in 4.1), das ich umformuliert habe. Exit 1 heißt hier nur: Befund der Stufe P-H. Das Skript prüft nur Mechanik, nicht, ob der Antrag gut ist.

## Zeitraum April

Für die Sommerprüfung gilt: Antrag bis 01.03., Themenbestätigung bis 31.03., Durchführung 01.04. bis 15.05. (V, L-TK). April passt dazu, wenn du die Sommerprüfung meinst. Beginnen darfst du erst nach der Genehmigung. Welches Jahr (April 2027?) und welcher Prüfungstermin gilt, steht im Bescheid; bitte bestätigen. Der Antrag muss zeitlich vor dem 01.03. im Portal liegen.

## Umschulung

Die Prüfungsanforderungen sind dieselben. Auf dem Deckblatt der Doku steht der Praktikumsbetrieb. Ob der Bildungsträger zusätzlich als Ausbildungsbetrieb zu nennen ist und wer den Zeitnachweis bestätigt, ist nicht verifiziert (NV): beim Bildungsträger oder der IHK nachfragen.

## Rückfragen

1. Wie heißt der Betrieb (oder eine Anonymisierung), und ist der Auftraggeber im eigenen Haus oder ein Kunde?
2. Welcher Hypervisor (mit Version) läuft auf den zwei Hosts, wie viele Server und VMs gibt es, wie groß ist das Datenvolumen?
3. Was ist am alten NAS mit Skripten konkret das Problem (Alter, Fehlschläge, nie getesteter Restore, keine Fehlermeldung)? Mit einer Beobachtung oder Zahl.
4. Gibt es eine Vorgabe des Betriebs (Produkt, Budget)? Welche zwei Wege willst du vergleichen?
5. Welche Zielwerte fordert der Betrieb: Wiederherstellungszeit, tolerierter Datenverlust, Aufbewahrung?
6. Was gehört zum Projekt, was nicht (z. B. Arbeitsplätze, Auslagerung außer Haus, Abschaltung des alten NAS)?
7. Wann genau beginnst und endest du im April, und welcher Prüfungstermin und welches Jahr gilt?

Außerdem: Schick mir 150 bis 300 Wörter, die du selbst geschrieben hast (Berichtsheft, Mail). Daran richte ich Ton und Ich-/Neutralform aus. Ausformulierte Absätze schreibe ich, sobald die Fakten stehen. Wichtig ist, dass du sie in eigene Worte bringst und im Fachgespräch erklären kannst.

## Offene Platzhalter

32 Stück in `projektantrag.md`. Wichtigste: Betrieb, Auftraggeber, Zeitraum, Ist-Zustand mit Mengengerüst, Problem, Abgrenzung, Schnittstellen, Zielwerte, Alternativen, Kosten, Sicherheit, Eigenleistung. Dazu die `[[PRÜFEN]]` bei Titel, Zeitraum, Stunden, Anlagen und Präsentationsmitteln.

## Hinweise

- Übertrage den Text selbst ins Portal. Dort ist die Feldliste maßgeblich (in der Referenz NV, die Nummerierung 1 bis 8 ist erschlossen). Kopier die Feldliste und eventuelle Zeichenbegrenzungen und schick sie mir.
- KI-Einsatz, in der Projektakte protokolliert: 02.12.2026, Antragsentwurf Felder 1 bis 8, Claude Code (Sonnet 5.5), Gerüst aus Vorlage, Formulierung von 4.1 und Stundenplan. Eine Kennzeichnung im Text habe ich nicht eingefügt. Nach den Regeln der IHK zu Leipzig (Stand März 2026) muss KI-Einsatz bei Projektarbeiten gekennzeichnet werden; sag Bescheid, wenn ich sie einfügen soll. Frag im Zweifel beim Prüfungsausschuss nach, wie das für den Antrag gilt.

Nächster Schritt: Rückfragen 1 bis 7 beantworten, dann fülle ich die Felder, und anschließend lasse ich `/fisi-ihk` über den Antrag laufen.
