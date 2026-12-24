# Desktop-App (Tauri 2)

Packt die Web-Version (`facharbeit/gui/build/web`, erzeugt von `build_web.py`) in eine App für macOS, Windows und Linux. Die Prüfungen laufen auf dem Gerät (Pyodide). KI gibt es auf zwei Wegen: über die Claude CLI mit dem lokalen Server (Abschnitt „KI“) oder in der Web-Version über einen selbst eingetragenen Endpunkt. Ohne KI-Lauf wird nichts hochgeladen. Was in welcher Betriebsart möglich ist, steht in der Tabelle [Betriebsarten](../../ARCHITECTURE.md#betriebsarten).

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
- Für den Mac entstehen zwei Dateien: die [native App](../mac/README.md) (`…_macos26_aarch64.dmg`, empfohlen) und diese App (`…_aarch64.dmg`, für ältere macOS-Versionen oder ohne Python).
- Start von Hand (`workflow_dispatch`) → nur Build-Artefakte am Workflow-Lauf, kein Release.

Die Builds sind **unsigniert**. macOS (Gatekeeper) und Windows (SmartScreen) warnen beim ersten Start; der Text im Release erklärt, wie man trotzdem öffnet. Signierung kommt später.

## KI

Ist `python3` und die Claude CLI (`claude`) installiert, startet die App beim Öffnen den mitgelieferten lokalen Server (`fisi-gui.py --no-browser --exit-on-eof`) und zeigt die lokale Oberfläche mit allen Claude-Modi. Die KI läuft über den Login und das Abo des Nutzers, die App enthält keinen Schlüssel (#8). Die Läufe lesen die globalen Claude-Einstellungen (`~/.claude/settings.json`) nicht, damit ein `apiKeyHelper`, Hooks oder Plugins dort sie nicht umleiten oder blockieren; angemeldet sein muss man mit `claude` → `/login`. Ob das klappt, zeigt die App unter „Mit Claude“.

Fehlt eins von beiden, oder ist `FISI_DESKTOP_WEB_ONLY=1` gesetzt, zeigt die App die Web-Version. Dort ist KI nur über einen eigenen Endpunkt mit API-Key möglich (ADR 0004); dann gehen die gewählte Datei und die Projektakte an diesen Endpunkt. Beim Beenden stoppt die App den Server; stürzt sie ab, beendet sich der Server selbst, weil seine Standardeingabe endet.

## iPhone (kostenloser Apple-Account)

Gleicher Kern wie Web und Desktop, aber ohne KI (siehe nächster Abschnitt). Nur für das eigene Gerät, keine Verteilung (#6).

Voraussetzungen: Xcode mit iOS-Plattform, `rustup` mit Ziel `aarch64-apple-ios` (bei Homebrew-Rust: `brew install rustup`, dann `rustup target add aarch64-apple-ios`), Apple-ID in Xcode → Settings → Accounts.

```bash
cd facharbeit/desktop
npm ci
npx tauri ios init          # erzeugt src-tauri/gen/apple (nicht im Git)
npx tauri ios build --debug # danach in Xcode: Signing → Personal Team wählen, iPhone per Kabel, Run
```

Auf dem iPhone einmalig: Einstellungen → Allgemein → VPN & Geräteverwaltung → Entwickler-App → vertrauen. Mit dem kostenlosen Account läuft die Installation nach 7 Tagen ab und muss neu aufgespielt werden. Für den Simulator braucht Xcode zusätzlich die passende Simulator-Laufzeit (mehrere GB).

## iPhone ohne KI (#6)

Das iOS-Ziel verwendet denselben Browser-Kern. Der Build in `gui/build/ios` enthält Pyodide,
Worker und Prüfskripte. Die Oberfläche bietet keine API-Einstellungen an. Die Content Security
Policy der App erlaubt keine externen HTTPS-Endpunkte.

Auf einem Apple-Silicon-Mac mit Xcode, iOS-Simulator, XcodeGen, CocoaPods, Node, Python und
Rustup im Ordner `facharbeit/desktop` ausführen. Für die ersten Downloads ist Netz nötig.

```sh
npm ci
rustup target add aarch64-apple-ios aarch64-apple-ios-sim
npm run tauri ios init -- --ci
xcrun simctl list devices available
export SIMULATOR_UDID="<UDID des gewünschten iPhones im Simulator>"
FISI_IOS_PROBE=1 ./ios-sim.sh
./ios-sim.sh
```

Der erste Lauf ersetzt die Oberfläche durch einen Vergleich mit lokalem Python. Er prüft
`probelauf-8021x/projektantrag.md` und vergleicht den Bericht bis auf das Feld `datei`.
Vor dem zweiten Lauf das Ergebnis ablesen. Der zweite Lauf installiert die normale App.
Ohne SIMULATOR_UDID baut das Skript nur das Paket.

Am 21.12.2026 auf einem simulierten iPhone 17e mit iOS 27.2 und Xcode 27.3 stimmte der
Bericht überein. Vom Worker-Start über das Laden von Python bis zum Ergebnis vergingen
2.989 ms. Nach dem Lauf meldete ps für den App-Prozess 192.080 KiB RSS und für den
WebContent-Prozess des Simulators 288.128 KiB RSS. Das sind Momentaufnahmen mit potenziell
gemeinsam genutztem Speicher. Auf einem echten Gerät können die Werte abweichen.

Für das eigene iPhone in Xcode unter Accounts die eigene Apple-ID einrichten. Für den
Gerätebuild die Rustup-Toolchain wie in `ios-sim.sh` in den PATH aufnehmen und
`npm run tauri ios build -- --open` verwenden. Im generierten iOS-Target unter
Signing & Capabilities das Personal Team auswählen und bei Bedarf eine eindeutige
Bundle-ID in der iOS-Konfiguration setzen. Persönliche Signierdaten bleiben lokal.
