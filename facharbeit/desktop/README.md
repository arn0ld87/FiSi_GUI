# Desktop-App (Tauri 2)

Packt die Web-Version (`facharbeit/gui/build/web`, erzeugt von `build_web.py`) in eine App für Windows und Linux. Auf dem Mac löst die [native App](../mac/README.md) sie ab ([ADR 0010](../../docs/adr/0010-three-products.md)); bis zu einem Release mit deren aktuellem Stand baut der Workflow noch beide. Die Prüfungen laufen auf dem Gerät (Pyodide). KI gibt es auf zwei Wegen: über die Claude CLI mit dem lokalen Server (Abschnitt „KI“) oder in der Web-Version über einen selbst eingetragenen Endpunkt. Ohne KI-Lauf wird nichts hochgeladen. Was in welcher Betriebsart möglich ist, steht in der Tabelle [Betriebsarten](../../ARCHITECTURE.md#betriebsarten).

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

- Tag `desktop-v<version>` pushen → Builds für macOS (Apple Silicon), Windows und Linux landen in einem **Release-Entwurf** (Vorabversion). Veröffentlichen ist ein manueller Schritt auf GitHub. Die Build-Jobs dürfen nur lesen; der Job `release` lädt ihre Artefakte hoch und hat als einziger Schreibrechte.
- Für den Mac entstehen zwei Dateien: die [native App](../mac/README.md) (`…_macos26_aarch64.dmg`, empfohlen) und diese App (`…_aarch64.dmg`, für ältere macOS-Versionen oder ohne Python).
- Start von Hand (`workflow_dispatch`) → nur Build-Artefakte am Workflow-Lauf, kein Release.

Die Builds sind **unsigniert**. macOS (Gatekeeper) und Windows (SmartScreen) warnen beim ersten Start; der Text im Release erklärt, wie man trotzdem öffnet. Signierung kommt später.

## KI

Ist `python3` und die Claude CLI (`claude`) installiert, startet die App beim Öffnen den mitgelieferten lokalen Server (`fisi-gui.py --no-browser --exit-on-eof`) und zeigt die lokale Oberfläche mit allen Claude-Modi. Die KI läuft über den Login und das Abo des Nutzers, die App enthält keinen Schlüssel (#8). Die Läufe lesen die globalen Claude-Einstellungen (`~/.claude/settings.json`) nicht, damit ein `apiKeyHelper`, Hooks oder Plugins dort sie nicht umleiten oder blockieren; angemeldet sein muss man mit `claude` → `/login`. Ob das klappt, zeigt die App unter „Mit Claude“.

Fehlt eins von beiden, oder ist `FISI_DESKTOP_WEB_ONLY=1` gesetzt, zeigt die App die Web-Version. Dort ist KI nur über einen eigenen Endpunkt mit API-Key möglich (ADR 0004); dann gehen die gewählte Datei und die Projektakte an diesen Endpunkt. Beim Beenden stoppt die App den Server; stürzt sie ab, beendet sich der Server selbst, weil seine Standardeingabe endet.
