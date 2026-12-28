# /fisi-techcheck

Zweck: Technische Aussagen, Konfigurationen, Rechnungen, Architektur
Nicht dafür: Form und Sprache
Eingabe: <datei oder eingefügter Abschnitt>
Ohne Eingabe: nach dem zu prüfenden Text oder der Datei fragen
Lade: `references/techcheck.md`, `references/wirtschaftlichkeit.md`, `references/zahlen-einheiten.md`, Schweregrade aus `references/qualitaetspruefung.md`; bei Diagrammen die Prüfliste in `references/diagramme.md`; bei IHK-Dokumentation den Stundenrahmen aus `references/ihk-anforderungen.md` und der Kammerdatei

1. Alle technischen Aussagen extrahieren (Behauptung, Ort im Dokument).
2. Jede Aussage einordnen: korrekt / ungenau / falsch / nicht prüfbar ohne Nachweis. Prüfregeln und typische Fehler in `techcheck.md`.
3. Zahlen und Diagramme: Schreibweise, Rundung und Plausibilität nach `zahlen-einheiten.md`; jedes Diagramm mit der Prüfliste „Diagramm gegen Text“ aus `diagramme.md` gegen Tabellen und Text halten.
3a. Konfigurationen und Befehle: Syntax, Version, Voraussetzungen, Sicherheitsfolgen, Prüfbarkeit. Wo möglich gefahrlos nachprüfen (Subnetzrechnung mit `python3 -c "import ipaddress; …"`, Rechnungen mit `scripts/wirtschaftlichkeit.py`). Nie Befehle gegen fremde/produktive Systeme ausführen.
3b. Verbindungen, auch geplante, nach „Verbindungen und Freigaben“ in `techcheck.md` gegen Netzplan und Freigabematrix halten; beide Fundstellen nennen.
3c. Wiederkehrende Aufgaben aus Anleitungen und Übergabe mit den laufenden Kosten abgleichen („Verlagerter Aufwand“ in `wirtschaftlichkeit.md`).
4. Architektur: Passt die Lösung zu den Anforderungen? Single Points of Failure, Sicherheitszonen, Backup-Regel, Rechte nach Least Privilege? Überwacht oder alarmiert das Projekt etwas, dazu das Raster „Überwachung und Alarmierung“ aus `techcheck.md`.
5. Tests: Verifiziert jeder Test eine Anforderung? Gibt es für jede Muss-Anforderung einen Test?
6. Bei IHK-Doku: Stundensummen gegen den Rahmen aus `ihk-anforderungen.md` und eine Untergrenze der Kammerdatei prüfen.
7. Ausgabe: Tabelle `Nr | Stelle | Aussage | Befund | Begründung/Korrektur | Schwere` (Schweregrade KRITISCH/HOCH/MITTEL/NIEDRIG wie in `qualitaetspruefung.md`). Korrekturvorschläge mit Quelle oder Begründung.
