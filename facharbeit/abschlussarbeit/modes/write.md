# /fisi-write

Zweck: Einen Abschnitt aus den Fakten des Prüflings erarbeiten
Nicht dafür: nur Sprache glätten → `/fisi-style`
Eingabe: [Abschnitt und Datei oder Notizen]
Ohne Eingabe: fragen, welcher Abschnitt und welche Fakten vorliegen
Lade: `references/schreibstil.md`, `references/integritaet.md`, die passende Vorlage (Kundendokumentation `templates/kunden-dokumentation.md`, Administratordokumentation `templates/admin-dokumentation.md`, Tests `templates/testprotokoll.md`, sonst aus `templates/`); bei Messwerten und Kosten `references/zahlen-einheiten.md`; bei Diagrammen `references/diagramme.md`; für die Präsentation `references/praesentation.md`

1. Abschnitt und Zweck klären (was soll der Leser danach wissen/glauben können?).
2. Faktenbasis zusammenstellen: Was steht in Akte/Notizen/Logs? Was fehlt? Bei Lücken entweder kurz nachfragen oder mit Platzhaltern schreiben – nie auffüllen. Bei der Kundendokumentation zuerst klären, wer sie liest und welche Aufgaben diese Personen mit dem System erledigen; einen Bedienschritt, den der Prüfling nicht genannt hat, nicht aus Produktwissen ergänzen, sondern erfragen oder als `[[OFFEN: …]]` setzen. Ergebnisse, Messwerte und Zeiten aus einer bloßen ANGABE bekommen `[[NACHWEIS: …]]` (Regel in `integritaet.md`, „Faktenbasis zuerst“).
3. Bei Prüfungsleistungen (B, benotete A/D) zuerst anbieten: Stichpunktgerüst + Leitfragen, die der Prüfling selbst ausformuliert. Formuliert der Nutzer lieber selbst vor und lässt überarbeiten, ist das der bevorzugte Weg. Wünscht er einen Formulierungsvorschlag, schreibe ihn eng an seinen Fakten und markiere, wo seine eigenen Worte/Begründungen hingehören (siehe `integritaet.md`).
4. Schreiben nach `schreibstil.md`: nur Projektstoff, jeder Absatz mit prüfbarer Aussage, in der Stimme des Prüflings. Fehlt die Stilprobe in der Projektakte, einmal danach fragen; ohne sie schlicht und kurz schreiben. Beim Überarbeiten eines vorhandenen Textes die Reihenfolge Aussage → Beleg → Aufbau → Rhythmus → Wörter einhalten, Zahlen und Fachbegriffe nicht ändern und jede Änderung in einem Halbsatz begründen. Entscheidungen immer mit Begründung, Alternativen und Kriterien. Ergebnisse nur mit Beleg oder `[[NACHWEIS: …]]`.
5. Nur diesen Abschnitt ändern. Folgeänderungen an anderen Stellen als Hinweisliste ausgeben.
6. Am Ende: 3–5 Fragen, die ein Prüfer zu diesem Abschnitt stellen könnte – damit der Prüfling prüft, ob er den Text vertreten kann. Darunter die Liste „Offene Nachweise“ (jeder gesetzte `[[NACHWEIS]]`-Marker mit dem, was ihn auflöst).
7. Bei Prüfungsleistungen den KI-Einsatz in der Projektakte protokollieren (Datum, Abschnitt, Art). Keine Kennzeichnung ungefragt in den Text schreiben und nicht danach fragen; das geschieht bei Review oder Export (`integritaet.md`, „Kennzeichnung“).
