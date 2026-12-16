# Glossar

| Begriff | Bedeutung |
|---|---|
| **FISI** | Fachinformatiker/-in Fachrichtung Systemintegration |
| **IHK** | Industrie- und Handelskammer; nimmt die Abschlussprüfung ab |
| **Projektantrag** | Vor dem Projekt einzureichende Beschreibung mit Zeitplanung; wird vom Prüfungsausschuss genehmigt |
| **Projektdokumentation** | Bericht über das durchgeführte betriebliche Projekt |
| **Fachgespräch** | Mündlicher Prüfungsteil nach der Präsentation |
| **Skill** | Der Claude-Skill `abschlussarbeit` mit Regeln, Befehlen, Skripten und Vorlagen |
| **Modus** | Ein KI-Lauf des Skills, z. B. `ihk` oder `fachgespraech`; entspricht `/fisi-<modus>` |
| **Prüfskript** | Lokales Python-Skript ohne KI (`check_antrag`, `check_doc`, `check_pdf`, `wirtschaftlichkeit`) |
| **Befund** | Ein Ergebnis eines Prüfskripts oder Modus, mit Regel, Stelle, Gewicht und Hinweisen |
| **Gewicht** | `immer` (zählt immer), `strict` (nur bei strenger Prüfung), `hinweis` (Anregung) |
| **Prüfvermerk** | Angaben unter jedem Ergebnis: Datei, Profil, Werkzeug, Zeitpunkt, was nicht geprüft wurde |
| **Profil** | Einstellungen für Beruf und Kammer (Stundenrahmen, Seitenrahmen) |
| **Projektordner** | Ordner mit den Unterlagen des Prüflings; liegt nie im Skill-Ordner |
| **Projektakte** | Datei `projektakte.md` im Projektordner; einzige Quelle für Fakten zum Projekt (Thema, Frist, Betrieb) mit Status BELEGT, ANGABE oder OFFEN |
| **Phase** | Abschnitt auf dem Weg zur Prüfung: Antrag, Durchführung (geplant), Dokumentation, Prüfen, Abgabe, Fachgespräch |
| **Fahrplan** | Persönlicher Plan eines Prüflings über alle Phasen mit Terminen und genau einem nächsten Schritt (geplant). Nicht die Roadmap des Programms |
| **Aufgabe** | Abhakbarer Punkt im Fahrplan, aus einer Checkliste oder aus gebündelten Befunden (geplant) |
| **Fortschritt** | Stand der Aufgaben eines Projekts; enthält keine Fakten aus der Projektakte (geplant) |
| **Verlauf** | Gespeicherte Läufe und Gespräche (`.fisi-verlauf/verlauf.jsonl`, online IndexedDB) |
| **BYOK** | Bring Your Own Key: Nutzer trägt eigenen Anthropic-API-Schlüssel ein |
| **Browser-Kern** | Gemeinsame Logik für Web, Desktop und iOS; die Web-Version ohne KI ist umgesetzt |
| **Pyodide** | CPython als WebAssembly; führt die Prüfskripte im Browser aus |
| **Tauri** | Framework für Desktop- und Mobil-Apps mit Web-Oberfläche |
| **Systemwerk** | Designsystem von alex-schneider.dev |
| **NWA** | Nutzwertanalyse |
| **TCO** | Total Cost of Ownership, Gesamtkosten |
