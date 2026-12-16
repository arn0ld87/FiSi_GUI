# Desktop-App (Tauri 2)

Packt die Web-Version (`facharbeit/gui/build/web`, erzeugt von `build_web.py`) in eine App für macOS, Windows und Linux. Ohne KI, alle Prüfungen laufen auf dem Gerät (Pyodide), nichts wird hochgeladen.

## Lokal bauen

Voraussetzungen: Rust (stable), Node 24, Python 3, unter Linux die WebKitGTK-Pakete (siehe Workflow).

```bash
cd facharbeit/desktop
npm ci
npx tauri build          # App und Installer unter src-tauri/target/release/bundle/
npx tauri dev            # zum Ausprobieren
```

`beforeBuildCommand` baut die Web-Version vorher neu (unter Windows mit `python` statt `python3`, siehe `tauri.windows.conf.json`).

## Release

Workflow `.github/workflows/desktop-release.yml`:

- Tag `desktop-v<version>` pushen → Builds für macOS (Apple Silicon), Windows und Linux landen in einem **Release-Entwurf** (Vorabversion). Veröffentlichen ist ein manueller Schritt auf GitHub.
- Start von Hand (`workflow_dispatch`) → nur Build-Artefakte am Workflow-Lauf, kein Release.

Die Builds sind **unsigniert**. macOS (Gatekeeper) und Windows (SmartScreen) warnen beim ersten Start; der Text im Release erklärt, wie man trotzdem öffnet. Signierung kommt später.

## KI

Die App enthält keine KI. Geplant (#8): Aufruf der installierten Claude CLI mit dem Login des Nutzers. Ohne eigenes Claude-Konto bleiben alle Prüfungen nutzbar.
