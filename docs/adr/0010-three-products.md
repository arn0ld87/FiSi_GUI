# ADR 0010: Drei Produkte mit gemeinsamem Unterbau

- Status: angenommen
- Datum: 2026-12-25
- Ändert: [ADR 0001](0001-byok-browser-first.md) (iPhone-App, Tauri auf dem Mac), [ADR 0009](0009-native-mac-app-beside-tauri.md) (Tauri-App bleibt auf dem Mac daneben)

## Kontext

Zuletzt gab es Web-Version, lokalen Server im Browser, Tauri-App für drei Systeme, native Mac-App und eine iPhone-App zum Selbstbauen. Für Prüflinge ist das unübersichtlich, und jede Form braucht Doku und Tests. Die iPhone-App hatte keine KI, keine Verteilung und keinen Build in der CI. Auf dem Mac standen zwei Apps nebeneinander im Release.

## Entscheidung

1. **Drei Produkte:** die Web-Version im Browser, die Tauri-App für Windows und Linux, die native App (SwiftUI) für macOS.
2. **Der lokale Server bleibt als Technik.** Beide Apps nutzen ihn für KI über Claude Code und für den Export. Als eigener Weg für Prüflinge wird er nicht mehr beworben. Der Start aus dem Quelltext bleibt für Entwickler dokumentiert.
3. **Die iPhone-App entfällt**, samt Build-Skripten und Offline-Modus.
4. **Der macOS-Build der Tauri-App entfällt erst**, wenn die native App das Nötige kann und in einem Release zum Herunterladen bereitsteht. Bis dahin baut der Release-Workflow beide.
5. **Der Skill** wird nur in `facharbeit/abschlussarbeit/` gepflegt.

## Folgen

- Auf dem iPhone und auf Macs vor macOS 26 oder ohne Python bleibt die Web-Version. Sie prüft und rechnet, kennt KI über einen eigenen Endpunkt, exportiert aber kein PDF, DOCX oder HTML.
- Die native App bekommt keinen eigenen Endpunkt mit API-Key. Wer den will, nimmt die Web-Version.
- Wer in der Tauri-App auf dem Mac ohne lokalen Server gearbeitet hat, nimmt seine Daten mit „Projekt herunterladen“ in die Web-Version mit. Die native App liest diese Datei nicht.
- Unter Windows und Linux startet die Tauri-App den lokalen Server nur, wenn Python und Claude Code installiert sind. Ohne Claude Code gibt es dort keinen Export.

## Verworfen

- **Nur die Web-Version:** Export und Claude Code brauchen Programme auf dem Rechner.
- **Tauri auch auf dem Mac:** zwei Mac-Downloads, von denen einer erklärt werden muss.
