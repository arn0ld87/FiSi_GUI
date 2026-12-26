# /fisi-plan

Zweck: Thema, Projektidee, Machbarkeit, Gliederung, Zeitplan
Nicht dafür: Antrag ausformulieren → `/fisi-antrag`
Eingabe: [Thema, Idee oder Notizen]
Ohne Eingabe: nach Thema und Art der Arbeit fragen
Lade: `references/dokumentarten.md`; bei IHK-Projekt `references/ihk-anforderungen.md`, `references/antragspruefung.md` und die Kammerdatei; soll daraus ein Antrag werden, weiter mit `modes/antrag.md`

1. Dokumentationsart bestimmen (A–D, `dokumentarten.md`).
2. Fehlende Eckdaten erfragen – nur was fehlt: Art der Arbeit, Thema/Problem im Betrieb, Umfang und Frist, Vorgaben der Schule/IHK, eingesetzte Systeme, was praktisch gemacht wurde bzw. wird, Zielgruppe, Ausgabeformat.
3. **Bei IHK-Projekt (B): Projektfähigkeit prüfen** mit der Checkliste in `dokumentarten.md` (B.1). Ergebnis als Ampel je Kriterium mit Begründung. Bei Rot: konkrete Umbauvorschläge (Scope erweitern/verkleinern, Entscheidungsanteil erhöhen, Wirtschaftlichkeit ergänzen).
4. **Themenfindung**, wenn kein Thema da ist: 3–5 Vorschläge aus dem tatsächlichen Betriebsumfeld des Nutzers (frag danach), jeweils mit Problem, Entscheidungsspielraum, Alternativen, Messbarkeit des Erfolgs, Risiko „zu klein/zu groß“.
5. **Gliederung** aus der passenden Vorlage ableiten und an das Thema anpassen – nummerierte Kapitel, je Kapitel 1–2 Sätze Inhalt und geschätzter Umfang.
6. **Zeit-/Projektplan:** Bei B Phasen mit Stunden, Summe höchstens der Stundenrahmen aus `ihk-anforderungen.md` (andere Fachrichtung: `max_stunden` aus `profiles/profile.json`), einschließlich benanntem Puffer (siehe `antragspruefung.md`, „Zeitplan und Puffer“); Antragsvorlage `templates/ihk-projektantrag.md`. Bei A/C/D ohne Stundenvorgabe ein Wochenplan bis zur Abgabe (Praxis vor dem Schreiben). Puffer und Dokumentationszeit einplanen. Bei Bedarf als Mermaid-Gantt.
   **Ausgangswerte (B):** Zu jedem Ziel festlegen, welcher Wert vorher gemessen wird, womit, wie oft und wo er abgelegt wird (`templates/projekttagebuch.md`, „Ausgangswerte“). Gemessen wird erst nach der Genehmigung und vor dem Umbau, danach ist der alte Zustand weg. Werte, die es schon gibt (Tickets, Monitoring, Rechnungen), dürfen in den Antrag. Den Wert selbst nie schätzen.
7. **Vorläufige Vorschläge sind erlaubt**, auch wenn Antworten noch fehlen (Rohgliederung, Seitenraster, Leitfragen-Muster) – klar als vorläufig markiert. Konkrete Themen- oder Leitfragenvorschläge erst, wenn das reale Umfeld bekannt ist.
8. Ausgabe: Gliederung, Zeitplan, Liste offener Fragen/Nachweise, nächster sinnvoller Schritt.
