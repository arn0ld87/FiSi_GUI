# Projekt

## Zweck

Die Oberfläche macht den Skill `abschlussarbeit` ohne Terminal benutzbar. Sie führt entlang des Wegs zur Prüfung und bietet in jeder Phase die passenden KI-Modi und die lokalen Prüfskripte an.

Erfolg heißt: Ein Prüfling findet ohne Anleitung die nächste sinnvolle Handlung, versteht jeden Befund (was, wo, warum, wie belastbar) und weiß am Ende, was offen ist.

## Zielgruppe

1. **Prüflinge** FISI (oft Umschulung), ohne Terminal-Erfahrung. Arbeiten über Wochen an wenigen Dateien: Projektantrag, Projektdokumentation, Anlagen. Sorge: Wird der Antrag genehmigt, ist die Doku abgabefähig, bestehe ich das Fachgespräch?
2. **Autor des Skills** (nachrangig) zum Testen.

## Weg zur Prüfung

| Phase | Modi (KI) | Skripte (ohne KI) |
|---|---|---|
| Antrag | `plan`, `antrag` | `check_antrag.py` |
| Durchführung und Dokumentation | `write`, `style` | `check_doc.py`, `wirtschaftlichkeit.py` |
| Prüfen | `ihk`, `techcheck`, `review`, `redteam`, `sources`, `check` | `check_doc.py --strict` |
| Abgabe | `export` | `export.sh`, `check_pdf.py` |
| Fachgespräch | `fachgespraech` | – |

Die zwölf Modi entsprechen den Befehlen `/fisi-*` des Skills. Der Prompt eines Laufs kommt aus `commands/fisi-<modus>.md`, damit Oberfläche und Skill nicht auseinanderlaufen.

## Funktionen

- KI-Modi starten, Ausgabe fortlaufend lesen, im selben Gespräch antworten (z. B. Fachgespräch üben).
- Prompt anzeigen und kopieren, für die Nutzung in claude.ai ohne lokales Claude Code.
- Prüfskripte mit allen Optionen; Befunde als Liste nach Gewicht, Klick springt zur Zeile in der Dateivorschau.
- Prüfvermerk unter jedem Ergebnis: Datei, Profil, Werkzeug, Zeitpunkt und was nicht geprüft wurde.
- Vorlagen in den Projektordner kopieren (nie überschreiben), Referenzen und fiktive Beispiele lesen.
- Verlauf aller Läufe im Projektordner (`.fisi-verlauf/verlauf.jsonl`).

## Grundsätze

- **Nichts erfinden.** Fehlende Messwerte, Belege oder Vorgaben erscheinen als Platzhalter.
- **Nichts bescheinigen.** Exit-Code 0 heißt „kein Befund der geprüften Art", nie „bestanden".
- **Herkunft zeigen.** Jeder Befund nennt seine Grundlage: Arithmetik, Verordnung, Prüferpraxis oder Heuristik.
- **Der Prüfling bleibt Autor.** Die Oberfläche schreibt nur mit ausdrücklicher Freigabe („Dateien ändern").
- **Daten bleiben beim Prüfling.** Lokal im Projektordner, online im Browser (siehe [SECURITY.md](SECURITY.md)).

## Nicht-Ziele

- Keine Bewertung oder Notenprognose.
- Kein Ghostwriting ganzer Dokumente.
- Keine Speicherung von Prüfungsunterlagen auf Servern des Betreibers.
- Zunächst keine anderen Berufe oder Kammern als die vom Skill über Profile unterstützten.

## Erfolgskriterien

- Erstnutzer startet ohne Anleitung den passenden ersten Schritt für seine Phase.
- Jeder Befund ist ohne Fachwissen über Regel-IDs oder Exit-Codes verständlich.
- Online-Version: keine Prüfungsunterlage und kein API-Schlüssel verlässt den Browser außer Richtung Anthropic-API.
