# ADR 0001: Online-Version mit BYOK, Kern im Browser

- Status: angenommen
- Datum: 2026-12-16
- Geändert durch: [ADR 0004](0004-claude-api-own-endpoint.md) (freier Endpunkt), [ADR 0010](0010-three-products.md) (keine iPhone-App, auf dem Mac native App statt Tauri)

## Kontext

Die Oberfläche läuft heute als lokaler Python-Server, der Claude Code und die Prüfskripte auf dem Rechner des Prüflings startet. Sie soll zusätzlich online auf alex-schneider.dev, als Desktop-App (macOS, Windows, Linux) und als iPhone-App verfügbar sein. Prüfungsunterlagen enthalten Firmen-, Netz- und Personendaten.

Erwogene Varianten für online:

1. Nur Landingpage und Downloads.
2. Server des Betreibers mit eigenem API-Schlüssel: Kosten, Missbrauch, Unterlagen Dritter auf eigenem Server (DSGVO, Auftragsverarbeitung).
3. Komplettversion mit BYOK, Verarbeitung im Browser.

## Entscheidung

Variante 3. Der Nutzer trägt seinen eigenen Anthropic-API-Schlüssel ein. Anfragen gehen direkt vom Browser an die Anthropic-API (CORS-Freigabe über den Header `anthropic-dangerous-direct-browser-access`). Die Prüfskripte laufen per Pyodide im Browser. Weder Schlüssel noch Unterlagen erreichen den Server des Betreibers.

Die Logik wandert dafür in einen Browser-Kern hinter einem `Backend`-Interface. Desktop- und iOS-Apps verpacken denselben Kern mit Tauri 2.

## Folgen

- Keine laufenden API-Kosten und keine Prüfungsdaten beim Betreiber.
- Ein Kern für Web, Desktop und iOS.
- Claude-Code-Werkzeuge müssen durch eigene Tool-Definitionen ersetzt werden.
- Externe Konverter (pandoc, typst, pdftotext) fehlen im Web; Funktionsumfang im Web zunächst kleiner als lokal.
- Organisationen können den Browser-Zugriff auf die API sperren; die UI muss das erklären.
- Der Schlüssel im Browser ist durch XSS gefährdet: strenge CSP, kein ungeprüftes HTML aus Modellausgaben.
