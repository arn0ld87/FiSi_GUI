# FISI-GUI für macOS (SwiftUI)

Native Mac-App neben der [Desktop-App](../desktop/README.md). Warum es sie gibt und was sie sich mit den anderen Versionen teilt, steht in [ADR 0009](../../docs/adr/0009-native-mac-app-beside-tauri.md).

- **Oberfläche:** SwiftUI, `Sources/FisiGui`.
- **Prüfungen, Dateien, Verlauf, Claude:** der mitgelieferte Python-Server aus `facharbeit/gui`, den die App startet und beendet.
- **Regeln** (Fahrplan, Antrag, Rechner, Prompts): die JavaScript-Module aus `facharbeit/gui/fisi_gui/static`. `tools/make_core.py` packt sie beim Bauen zusammen, die App führt sie mit JavaScriptCore aus. `core/bridge.js` ist die Schnittstelle.

## Bauen

Voraussetzungen: macOS 26, Xcode 26 oder neuer. Zum Benutzen: Python 3; Claude Code, Pandoc und Typst nach Bedarf.

```bash
cd facharbeit/mac
./build.sh               # baut, signiert lokal und installiert nach ~/Applications/FisiGui.app
```

Die App heißt „FISI-GUI“, ihre Kennung ist `dev.alex-schneider.fisi.mac`. Sie ist nicht notarisiert und in keinem Release.

## Prüfen

```bash
tools/test.sh            # Tests ohne Fenster: Regeln, Server, Schnittstelle
tools/selftest.sh        # die installierte App an einer Projektkopie
tools/snap.sh <ordner>   # ein Bild je Ansicht
```

Selbsttest und Bilder laufen auf einer Kopie (`PROJECT=<ordner>` wählt ein anderes Projekt) und mit `tools/fake_claude.py`. Es entsteht kein KI-Lauf und keine Gebühr. In der CI laufen sie noch nicht.
