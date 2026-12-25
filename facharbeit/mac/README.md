# FISI-GUI für macOS (SwiftUI)

Die App für macOS; unter Windows und Linux gibt es die [Tauri-App](../desktop/README.md). Warum es sie gibt und was sie sich mit den anderen teilt, steht in [ADR 0009](../../docs/adr/0009-native-mac-app-beside-tauri.md) und [ADR 0010](../../docs/adr/0010-three-products.md).

- **Oberfläche:** SwiftUI, `Sources/FisiGui`.
- **Prüfungen, Dateien, Verlauf, Claude:** der mitgelieferte Python-Server aus `facharbeit/gui`, den die App startet und beendet.
- **Regeln** (Fahrplan, Antrag, Rechner, Prompts): die JavaScript-Module aus `facharbeit/gui/fisi_gui/static`. `tools/make_core.py` packt sie beim Bauen zusammen, die App führt sie mit JavaScriptCore aus. `core/bridge.js` ist die Schnittstelle.

## Bauen

Voraussetzungen: macOS 26, Xcode 26 oder neuer. Zum Benutzen: Python 3; Claude Code, Pandoc und Typst nach Bedarf.

```bash
cd facharbeit/mac
./build.sh               # baut, signiert lokal und installiert nach ~/Applications/FisiGui.app
```

Die App heißt „FISI-GUI“, ihre Kennung ist `dev.alex-schneider.fisi.mac`.

## Release

Seit `desktop-v0.4.0` ist sie der empfohlene Mac-Download im [Release](https://github.com/arn0ld87/FiSi_GUI/releases). Der macOS-Build der Tauri-App entfällt nach dem nächsten Release. Für ältere macOS-Versionen und Macs ohne Python gibt es die [Web-Version](https://fisi.alex-schneider.dev). Die App ist nicht notarisiert, deshalb warnt macOS beim ersten Start.

```bash
tools/make_dmg.sh        # dist/FISI-GUI_<version>_macos26_aarch64.dmg, Version wie die Desktop-App
tools/make_dmg.sh 0.5.0  # mit eigener Version
```

Das Skript signiert ohne Zertifikat und entfernt Pfade dieses Rechners, damit weder Name noch E-Mail-Adresse im Download stehen. `build.sh` ist nur für den eigenen Mac. Beim Tag `desktop-v<version>` baut der Workflow `desktop-release.yml` das DMG und legt es in den Release-Entwurf.

## Prüfen

```bash
tools/test.sh            # Tests ohne Fenster: Regeln, Server, Schnittstelle
tools/selftest.sh        # die installierte App an einer Projektkopie; FISI_APP=<pfad.app> wählt eine andere
tools/snap.sh <ordner>   # ein Bild je Ansicht
```

Selbsttest und Bilder laufen auf einer Kopie (`PROJECT=<ordner>` wählt ein anderes Projekt) und mit `tools/fake_claude.py`. Es entsteht kein KI-Lauf und keine Gebühr. Der Selbsttest startet die App auch einmal ohne Python (`FISI_PATH=<ordner>` ersetzt die Suche nach Programmen) und misst die PDF des Probelaufs. `tools/test.sh` läuft in der CI und beim Bau eines Release. Dort startet danach auch der Selbsttest mit der App aus dem fertigen DMG; schlägt er fehl, kommt das DMG nicht in den Entwurf. Die Bilder bleiben ein manueller Prüfschritt.
