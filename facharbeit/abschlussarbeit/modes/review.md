# /fisi-review

Zweck: Fachliches und formales Review einer Dokumentation
Nicht dafür: Projektantrag → `/fisi-ihk`
Eingabe: <doku: .md, .docx, .odt, .pdf>
Ohne Eingabe: nach der Datei fragen
Lade: `references/qualitaetspruefung.md`, `references/checklisten.md`, `references/techcheck.md`, `references/wirtschaftlichkeit.md`, `references/schreibstil.md`; bei IHK-Dokumentation `references/ihk-anforderungen.md`, `references/pruefungsordnung.md`, `references/integritaet.md`; die Kammerdatei

1. `check_doc.py` ausführen; die gemeldeten „Absätze ohne prüfbaren Beleg“ bei Kriterium 9 einzeln ansehen (Kandidaten, kein Urteil) (liegt die Doku als DOCX/PDF vor, liest das Skript sie direkt; Konvertierungswarnung an den Nutzer weitergeben, bei Exit 2 den Fehler melden und anderes Format erbitten).
2. Unabhängig prüfen lassen (siehe SKILL.md „Unabhängige Qualitätsprüfung“), Rubrik `qualitaetspruefung.md`. Für Kriterium 1 (Fachlichkeit) zusätzlich `techcheck.md` laden und die technischen Aussagen gegen dessen Prüfregeln lesen (z. B. Verfahrenswahl bei WLAN/802.1X, Subnetze, Backup, Cluster), dazu Freigaben je Richtung sowie Rechte, Datenarten und Wiederherstellung, soweit sie zum Projekt gehören. Nachweisfragen nur im vereinbarten Umfang; was die Arbeit schon als Grenze oder Risiko nennt, nicht als Lücke melden. Wiederkehrende Aufgaben mit den laufenden Kosten abgleichen („Verlagerter Aufwand“ in `wirtschaftlichkeit.md`).
3. Bei IHK-Dokumentation das geltende Raster nach `qualitaetspruefung.md` („Welches Raster gewichtet“) bestimmen und unter „Grundlage“ mit Status und Stand nennen. Alle 12 Kriterien bewerten, Befunde nach Schweregrad, jeder mit Grundlage (Quelle, Status; ein Skript- oder Dateiname allein ist keine: „Fachregel: …“ mit der Regel oder „eigene Rubrik“ schreiben), Bericht im festen Format, ohne Summe und Prozentwert. Prüfpunkt „KI-Kennzeichnung“ aus `qualitaetspruefung.md` anwenden.
4. Abschnitt „Was zur Stufe 3 fehlt“ ausfüllen: nur Leitfragen, keine Begründung und keinen Formulierungsvorschlag liefern.
5. Am Ende: die drei wirksamsten nächsten Schritte.
