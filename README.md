# FISI Abschlussarbeit – Oberfläche

Grafische Oberfläche für den Claude-Skill `abschlussarbeit`. Sie begleitet Prüflinge im Beruf Fachinformatiker/-in Systemintegration (zuerst IHK zu Leipzig) durch Projektantrag, Projektdokumentation, Abgabe und Fachgespräch, ohne Terminal.

> Die Oberfläche erfindet nichts und bescheinigt nichts. „Kein Befund" heißt nie „bestanden".

## Stand

| Variante | Status |
|---|---|
| Lokal (Python-Server + Browser, Claude Code auf dem eigenen Rechner) | läuft |
| Design wie alex-schneider.dev | in Arbeit |
| Online auf alex-schneider.dev mit eigenem API-Schlüssel (BYOK) | geplant |
| Apps für macOS, Windows, Linux | geplant |
| iPhone-App | geplant |

Details: [ROADMAP.md](ROADMAP.md).

## Schnellstart (lokal)

Voraussetzung: Python 3.11 oder neuer. Für die KI-Modi zusätzlich Claude Code (`claude`) im `PATH`; für Export und Konvertierung je nach Aufgabe `pandoc`, `typst`, `pdftotext`.

```bash
python3 facharbeit/gui/fisi-gui.py --project ~/Projekte/mein-ihk-projekt
```

Der Browser öffnet `http://127.0.0.1:<port>/#t=<token>`. Beenden mit Strg+C.

Tests:

```bash
python3 facharbeit/gui/tests/test_gui.py
```

## Dokumentation

| Datei | Inhalt |
|---|---|
| [PROJECT.md](PROJECT.md) | Zweck, Zielgruppe, Funktionsumfang, Grenzen |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Aufbau heute und Zielarchitektur (Web, Desktop, iOS) |
| [API.md](API.md) | HTTP-API des lokalen Servers und geplante Kern-Schnittstelle |
| [DESIGN.md](DESIGN.md) | Designsystem, angelehnt an alex-schneider.dev |
| [ROADMAP.md](ROADMAP.md) | Phasen bis Web, Desktop und iPhone |
| [SECURITY.md](SECURITY.md) | Sicherheitsmodell, BYOK, Datenschutz, Meldewege |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Arbeitsweise, Branches, Commits, Tests |
| [GLOSSARY.md](GLOSSARY.md) | Begriffe aus Prüfung und Werkzeug |
| [CHANGELOG.md](CHANGELOG.md) | Änderungen |
| [docs/adr/](docs/adr/) | Architekturentscheidungen |
| `facharbeit/README.md` | Arbeitsverzeichnis rund um den Skill |
| `facharbeit/gui/README.md` | Bedienung und Optionen der lokalen Oberfläche |

## Lizenz

Noch nicht festgelegt. Schriften: Archivo und Geist Mono unter SIL OFL 1.1 (Lizenztexte in `facharbeit/gui/fisi_gui/static/fonts/`).
