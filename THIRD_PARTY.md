# Fremde Komponenten

FiSi GUI steht unter der [MIT-Lizenz](LICENSE). Diese Komponenten stammen von anderen und behalten ihre eigene Lizenz. Bei einem Versionswechsel gehört diese Datei mit in den Pull Request.

## Im Repository

| Komponente | Version | Lizenz | Lizenztext | Verwendung |
|---|---|---|---|---|
| [CodeMirror 6](https://codemirror.net) | siehe [`package.json`](facharbeit/gui/vendor-src/codemirror/package.json) | MIT | [`LICENSE-codemirror.txt`](facharbeit/gui/fisi_gui/static/vendor/LICENSE-codemirror.txt) | Editor |
| [Archivo](https://github.com/Omnibus-Type/Archivo) | | SIL OFL 1.1 | [`LICENSE-Archivo.txt`](facharbeit/gui/fisi_gui/static/fonts/LICENSE-Archivo.txt) | Schrift der Oberfläche |
| [Geist Mono](https://github.com/vercel/geist-font) | | SIL OFL 1.1 | [`LICENSE-Geist.txt`](facharbeit/gui/fisi_gui/static/fonts/LICENSE-Geist.txt) | Schrift für Code und Kennungen |
| Carlito | | SIL OFL 1.1 | [`OFL-Carlito.txt`](facharbeit/abschlussarbeit/assets/fonts/OFL-Carlito.txt) | Schrift im PDF-Export |

`codemirror.js` ist ein Bündel aus den `@codemirror`-Paketen und deren Abhängigkeiten (`@lezer/*`, `@marijn/find-cluster-break`, `crelt`, `style-mod`, `w3c-keyname`). Laut [`package-lock.json`](facharbeit/gui/vendor-src/codemirror/package-lock.json) stehen alle unter MIT; dort stehen auch die genauen Versionen.

## In der Web-Version und den Apps

[`build_web.py`](facharbeit/gui/build_web.py) lädt diese Pakete von npm, prüft ihre SHA-512-Prüfsumme und liefert sie unverändert mit aus. Im Repository liegen sie nicht.

| Komponente | Version | Lizenz | Lizenzhinweis im Build | Verwendung |
|---|---|---|---|---|
| [Pyodide](https://github.com/pyodide/pyodide) | 314.0.8 | MPL 2.0 | `pyodide/LIZENZ.txt` | führt die Prüfskripte im Browser aus |
| [CPython](https://www.python.org), in Pyodide enthalten | | PSF License | `pyodide/LIZENZ.txt` | Python-Laufzeit |
| [pdf.js](https://github.com/mozilla/pdf.js) | 6.5.438 | Apache 2.0 | `pdfjs/LICENSE`, `pdfjs/LIZENZ.txt` | liest Text aus PDF-Dateien |

## Nur in der Desktop- und iPhone-App

Die Apps nutzen [Tauri 2](https://github.com/tauri-apps/tauri) (Apache 2.0 oder MIT) und dessen Rust-Abhängigkeiten. Alle Pakete mit Version stehen in [`Cargo.lock`](facharbeit/desktop/src-tauri/Cargo.lock). Ihre Lizenzen sind hier nicht einzeln aufgeführt.

## Nicht mitgeliefert

- **Programme, die Du selbst installierst:** Python, Claude CLI, Pandoc, Typst, Poppler, mermaid-cli. Es gelten deren Lizenzen.
- **Nur für die Entwicklung:** Playwright, ESLint, esbuild, Tauri CLI, Rattle. Nichts davon steckt in der Web-Version oder den Apps.
