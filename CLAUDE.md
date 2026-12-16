# FiSi_GUI

Oberfläche („FISI Skill Tool") für den Claude-Skill `abschlussarbeit`, der FISI-Prüflinge bei Projektantrag, Projektdokumentation, Präsentation und Fachgespräch begleitet. Remote: `arn0ld87/FiSi_GUI` (**öffentlich**).

Details zum Arbeitsverzeichnis, Skill und Issue-Tracker: `facharbeit/README.md` und `facharbeit/CLAUDE.md`.

Projektdoku im Root: `README.md`, `PROJECT.md`, `ARCHITECTURE.md`, `API.md`, `DESIGN.md` (maßgeblich, ersetzt `facharbeit/DESIGN.md`), `ROADMAP.md`, `SECURITY.md`, `CONTRIBUTING.md`, `GLOSSARY.md`, `CHANGELOG.md`, `docs/adr/`. Bei Code-Änderungen an Endpunkten `API.md` mitziehen, bei Architekturentscheidungen ein neues ADR anlegen.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `facharbeit/gui/` | Lokaler Python-Server (nur Standardbibliothek) + statisches Frontend (`fisi_gui/static/`). Start: `python3 facharbeit/gui/fisi-gui.py --project <ordner>` |
| `facharbeit/gui/tests/` | `python3 facharbeit/gui/tests/test_gui.py` (Fake-`claude`, keine Kosten) |
| `facharbeit/abschlussarbeit/` | Der Skill: `SKILL.md`, `commands/fisi-*.md`, `scripts/`, `templates/`, `references/` |
| `facharbeit/DESIGN.md`, `facharbeit/PRODUCT.md` | Design- und Produktbeschreibung der GUI |
| `facharbeit/probelauf-8021x/` | Fiktiver Probelauf (Beispielprojekt) |

## Ziel und Roadmap

1. Design an alex-schneider.dev angleichen („Systemwerk": dunkel, `--paper #08090a`, Akzent Eisblau `#b9dcee` nur für Aktion/Link/Fokus, Schrift Archivo + Geist Mono, eckig). Quelle der Tokens: `src/styles/systemwerk.css` im Repo `arn0ld87/alexle135.de`.
2. Prominent auf der Startseite von alex-schneider.dev platzieren (Astro SSR, Arbeit dort über Branch/PR).
3. Online-Komplettversion mit **BYOK**: API-Key und Prüfungsunterlagen bleiben im Browser (direkte Anfragen an die Anthropic-API, Prüfskripte per Pyodide). Keine Unterlagen auf dem Server.
4. Desktop-Apps für macOS, Windows, Linux.
5. iPhone-App.

Architekturentscheidungen deshalb browser-first treffen, damit derselbe Kern für Web, Desktop und iOS taugt.

## Regeln

- Repo ist öffentlich: Keine personenbezogenen Daten, keine fremden Prüfungsunterlagen, keine IHK-/BFW-Dokumente committen. `.gitignore` listet die gesperrten Pfade; vor `git add` prüfen.
- Kein Secret und kein API-Key in Code, Logs oder Commits; BYOK-Keys nie an eigene Server senden.
- Grundsatz des Skills gilt auch für die GUI: nichts erfinden, nichts bescheinigen. „Kein Befund" heißt nie „bestanden".
- GUI ohne Build-Schritt und ohne Python-Abhängigkeiten halten, solange die lokale Variante existiert.
- Arbeit über Branch und PR, nicht direkt auf `main`. Conventional Commits, Code und Kommentare auf Englisch, UI-Texte auf Deutsch.
- Vor „fertig": GUI-Tests laufen lassen und die Oberfläche im Browser ansehen.

## Agent skills

### Issue tracker

Issues liegen in GitHub Issues von `arn0ld87/FiSi_GUI` (öffentlich, Zugriff über die `gh`-CLI). See `docs/agents/issue-tracker.md`.

### Triage labels

Standard-Vokabular: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: `GLOSSARY.md` und `docs/adr/` im Repo-Root. See `docs/agents/domain.md`.
