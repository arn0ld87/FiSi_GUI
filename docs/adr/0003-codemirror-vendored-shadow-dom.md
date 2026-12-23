# ADR 0003: CodeMirror 6 als eingecheckte Datei, im Shadow DOM

- Status: angenommen
- Datum: 2026-12-16
- Ergänzt: [ADR 0002](0002-web-core-no-build-own-origin.md)

## Kontext

Der Editor der Web-Version ([Issue #9](https://github.com/arn0ld87/FiSi_GUI/issues/9)) soll Befunde an der Zeile zeigen. Entschieden ist CodeMirror 6 (MIT). ADR 0002 verbietet einen Build-Schritt für die Oberfläche, und die Seite läuft mit `style-src 'self'`: CodeMirror fügt im normalen Dokument `<style>`-Tags ein, die diese Policy blockiert.

## Entscheidung

1. **Eine vorgebündelte ES-Moduldatei** `static/vendor/codemirror.js` mit `LICENSE-codemirror.txt` wird eingecheckt. Sie entsteht in `facharbeit/gui/vendor-src/codemirror/` aus festen Versionen (`package.json`, `package-lock.json`) mit `npm ci && npm run build`. Ein Test prüft, dass Bündel, `package.json` und `package-lock.json` dieselben Versionen nennen.
2. **Geladen erst im Editor** (dynamischer Import); andere Ansichten laden die Datei nicht.
3. **Editor in einem Shadow Root.** Dort nutzt CodeMirror „constructed stylesheets“, die `style-src 'self'` erlaubt. Die Policy bleibt unverändert, kein `unsafe-inline`.

## Folgen

- Gut 580 KB (gut 200 KB gezippt) zusätzlicher Code, nur beim Schreiben geladen.
- Ein Update von CodeMirror heißt: Versionen in `package.json` ändern, `npm install`, `npm run build`, Datei und Lock zusammen committen.
- Die lokale Version (`HttpBackend`) bekam den Editor zunächst nicht. Nachtrag 22.12.2026: Sie hat ihn jetzt auch (`can.write`). Weil dort Claude Code und andere Editoren dieselben Dateien ändern, speichert der Server nur über die Version, die geöffnet wurde (`fisi_gui/textfiles.py`).
