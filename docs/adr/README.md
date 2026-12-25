# Architekturentscheidungen

Jede Datei hält eine Entscheidung fest: Kontext, Entscheidung, Folgen. Wird eine später geändert, bleibt der alte Text stehen und verweist auf die neue.

| Nr. | Entscheidung | Status | Datum | Bezug |
|---|---|---|---|---|
| [0001](0001-byok-browser-first.md) | Online-Version mit eigenem API-Key (BYOK), Kern im Browser | angenommen | 16.12.2026 | geändert durch 0004 und 0010 |
| [0002](0002-web-core-no-build-own-origin.md) | Web-Kern ohne Build-Schritt, auf eigener Subdomain, neben dem lokalen Server | angenommen | 16.12.2026 | ergänzt 0001 |
| [0003](0003-codemirror-vendored-shadow-dom.md) | CodeMirror 6 als eingecheckte Datei, im Shadow DOM | angenommen | 16.12.2026 | ergänzt 0002 |
| [0004](0004-claude-api-own-endpoint.md) | KI in der Web-Version über einen eigenen Endpunkt mit API-Key | angenommen | 16.12.2026 | ändert 0001; geändert durch 0006; gilt seit 22.12.2026 nicht mehr für das iPhone |
| [0005](0005-playwright-browser-tests.md) | Playwright für Browser-Tests, nur als Dev-Abhängigkeit | angenommen | 20.12.2026 | ergänzt 0002 |
| [0006](0006-system-text-per-mode.md) | Systemtext je Modus statt des ganzen Skills | angenommen | 21.12.2026 | ändert 0004 |
| [0007](0007-fixed-list-of-views.md) | Feste Liste der Ansichten statt Selbstanmeldung | angenommen | 22.12.2026 | ergänzt 0002 |
| [0008](0008-run-before-backends.md) | Prompt und KI-Befunde eines Laufs vor den Backends | angenommen | 24.12.2026 | ergänzt 0002 |
| [0009](0009-native-mac-app-beside-tauri.md) | Native Mac-App neben der Tauri-Hülle | angenommen | 24.12.2026 | ergänzt 0001 und 0002; geändert durch 0010 |
| [0010](0010-three-products.md) | Drei Produkte mit gemeinsamem Unterbau, keine iPhone-App | angenommen | 25.12.2026 | ändert 0001 und 0009 |

## Neue Entscheidung

1. Datei `NNNN-kurzer-name.md` mit der nächsten freien Nummer anlegen, Name auf Englisch, Text auf Deutsch.
2. Kopf mit Status und Datum, dazu „Ergänzt“ oder „Ändert“, wenn eine frühere Entscheidung betroffen ist. Danach Kontext, Entscheidung, Folgen und, wenn es Alternativen gab, „Verworfen“.
3. In der geänderten Entscheidung „Geändert durch“ eintragen und die Tabelle hier ergänzen.
