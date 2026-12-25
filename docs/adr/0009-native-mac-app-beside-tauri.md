# ADR 0009: Native Mac-App neben der Tauri-Hülle

- Status: angenommen
- Datum: 2026-12-24
- Ergänzt: [ADR 0001](0001-byok-browser-first.md), [ADR 0002](0002-web-core-no-build-own-origin.md)
- Geändert durch: [ADR 0010](0010-three-products.md) (die native App ersetzt die Tauri-App auf dem Mac)

## Kontext

Bisher gilt: ein Kern, mehrere Hüllen. Auf dem Mac zeigt Tauri die Web-Oberfläche. Alex möchte auf dem Mac eine native App in SwiftUI.

Eine zweite Oberfläche kostet doppelte Pflege. Teuer wären vor allem doppelte Regeln: Fahrplan, Aufgaben, Prompt eines Laufs, Lesen und Schreiben von Projektakte und Antrag.

## Entscheidung

1. **Eigener Ordner `facharbeit/mac/`** mit eigener Kennung (`dev.alex-schneider.fisi.mac`). Tauri-App und Release-Workflow bleiben unverändert, bis die native App alles kann.
2. **Der Python-Server bleibt.** Die App startet ihn wie die Tauri-App und spricht nur über `API.md` mit ihm.
3. **Regeln werden nicht neu geschrieben.** `tools/make_core.py` fasst die vorhandenen ES-Module zu einem Skript für JavaScriptCore zusammen, ohne npm. Die App ruft sie über `core/bridge.js` auf. Neu sind nur die Ansichten.
4. **Aussehen nach `DESIGN.md`.** Fensterrahmen, Seitenleiste, Menüs und Dialoge kommen von macOS.

**Nachtrag, 24.12.2026:** Die native App ist der empfohlene Mac-Download, der Release-Workflow baut sie mit. Die Tauri-App bleibt daneben, weil die native App macOS 26 und Python braucht.

## Folgen

- Eine neue Ansicht oder ein neuer Text in der Web-Oberfläche muss in SwiftUI nachgezogen werden. Eine geänderte Regel nicht.
- Texte, die in der Web-Version fest in einer Ansicht stehen (Exportfrage, Kennzahlen), gibt es in `core/bridge.js` ein zweites Mal.
- Wer Exporte der genutzten Module umbenennt, bricht die Mac-App. `swift test` in `facharbeit/mac/` zeigt das; in der CI läuft es nur beim Bau eines Release.
- Die App braucht macOS 26 und Python ab 3.10.

## Verworfen

- **Alles in Swift, ohne Server:** Die Prüfskripte und Claude-Läufe müssten neu entstehen und liefen auseinander.
- **WKWebView mit nativer Leiste:** Das ist die Tauri-App noch einmal.
