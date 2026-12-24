# ADR 0008: Prompt und KI-Befunde eines Laufs vor den Backends

- Status: angenommen
- Datum: 2026-12-24
- Ergänzt: [ADR 0002](0002-web-core-no-build-own-origin.md) (zwei Backends hinter einem Interface)

## Kontext

Beide Backends bauen den Prompt eines Laufs selbst: der lokale Server in `modes.py` (`build_prompt`), die Web-Version in `backend/claude-api.js`. Die Regeln sind auseinandergelaufen. Eine unbekannte Prüferrolle lehnt der Server ab, die Web-Version übergeht sie. Sind die Folien dieselbe Datei wie die Dokumentation oder die Projektakte, lässt die Web-Version sie still weg, der Server nennt sie im Prompt.

KI-Befunde verlangt und liest nur `backend/claude-api.js`. Fahrplan, Status und die Warnung vor dem Export sind gemeinsamer Code, bekommen beim lokalen Server aber nichts.

## Entscheidung

1. Ein JavaScript-Modul vor den Backends baut den Prompt und liest die KI-Befunde aus der Antwort. Die Backends übertragen nur noch.
2. Der lokale Server liefert die Vorlagen der Modi, prüft Dateipfade und Rechte und startet Claude Code. `build_prompt` und `/api/prompt` entfallen.
3. Eine unbekannte Prüfer- oder Ausschussrolle ist ein Fehler.
4. Sind die Folien dieselbe Datei wie die Dokumentation oder die Projektakte, startet der Lauf nicht. Die App bittet um eine andere Datei.
5. Die sechs Prüfmodi liefern KI-Befunde auch mit dem lokalen Server, aber nur, wenn die KI keine Dateien ändern darf. Sonst stünde ein schon behobener Befund als offen im Fahrplan.
6. Bei PDF und Word gibt es KI-Befunde mit Kapitel und Zitat, aber ohne Sprung zur Stelle. Die App sagt das.
7. Rückfragen und Läufe ohne gewählte Datei erzeugen keine KI-Befunde. Ältere Läufe wertet die App nicht nachträglich aus.
8. Der technische Block mit den Befunden ist in der Anzeige ausgeblendet, auch im Verlauf.

## Verworfen

- **Beide Prompt-Bauer behalten und mit gemeinsamen Testfällen abgleichen**, wie beim Verlauf (`tests/history.json`). Kleiner im Umbau, aber jede neue Regel bliebe doppelt.
- **KI-Befunde nur in der Web-Version.** Der gemeinsame Code dafür ist schon da.

## Folgen

- Eine neue Regel für den Prompt braucht eine Änderung an einer Stelle.
- Tests für den Prompt ziehen von Python nach JavaScript um. Pfade und Rechte prüft weiter der Server, weil die Seite dafür nicht genügt.
- Ob Claude Code das Format der Befunde einhält, zeigt nur ein echter Lauf. Vor dem Merge der lokalen KI-Befunde läuft jeder der sechs Modi einmal mit dem erfundenen Projekt. Passt das Format einer Antwort nicht, bleibt sie lesbar im Verlauf.
