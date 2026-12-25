# Architektur

## Drei Produkte, ein Unterbau

| Produkt | Hülle | Prüfungen laufen in |
|---|---|---|
| **Web-Version** | Browser, `build_web.py` | Pyodide im Browser |
| **App für Windows und Linux** | Tauri 2, `facharbeit/desktop` | lokalem Server, wenn Python und Claude Code da sind, sonst Pyodide |
| **App für macOS** | SwiftUI, `facharbeit/mac` | lokalem Server |

Gemeinsam sind der Skill mit seinen Prüfskripten und die JavaScript-Module mit den Regeln. Der lokale Server ist Technik der beiden Apps; wer ihn aus dem Quelltext startet, entwickelt ([ADR 0010](docs/adr/0010-three-products.md)). Den macOS-Build der Tauri-App gibt es noch, bis ein Release mit der aktuellen Mac-App veröffentlicht ist.

## Lokaler Server

```
Browser (static/: index.html, app.js, views.js, navigation.js, ui.js, md.js, style.css)
   │  HTTP, Token im Header X-Fisi-Token
   ▼
fisi_gui.server (http.server, 127.0.0.1)
   ├─ runner.py ── Prüfskripte des Skills (python3/bash, ohne Shell, Argumentliste)
   ├─ runner.py ── claude -p … --output-format stream-json (Claude Code, headless)
   ├─ modes.py ─── Modus-Katalog, Vorlagen für den Prompt aus commands/fisi-<modus>.md (gebaut in static/runs/prompt.js)
   └─ Verlauf ──── <projekt>/.fisi-verlauf/verlauf.jsonl
```

- Nur Python-Standardbibliothek, kein Build-Schritt.
- Projektordner liegt außerhalb des Skill-Ordners; Dateipfade werden gegen ihn geprüft.
- Lange Läufe (Claude) sind Jobs; das Frontend fragt `GET /api/job/<id>?since=<n>` ab.

Schnittstelle: [API.md](API.md).

## Betriebsarten

Diese Tabelle ist die eine Stelle, auf die die anderen Dokumente verweisen. Maßgeblich sind die `can`-Flags der beiden Backends (`backend/http.js`, `backend/browser.js`), `server.py` und `facharbeit/desktop/src-tauri/`. „Endpunkt“ ist der KI-Zugang, den der Nutzer selbst einträgt ([CONTEXT.md](CONTEXT.md)).

| Betriebsart | KI | Wohin gehen die Daten | Wo liegen Dateien, Fortschritt, Verlauf | Führung | Schreiben, geführter Antrag, Rechner | Export (PDF/DOCX/HTML) | Gerätewechsel |
|---|---|---|---|---|---|---|---|
| **Web** (Browser, gehostet oder selbst gebaut) | Optional über einen eigenen Endpunkt mit API-Key (OpenAI-kompatibel oder Anthropic), `can.ai`. Ohne Eintrag keine KI. Claude ändert keine Dateien (`can.aiFiles: false`). | Ohne KI nur zum eigenen Ursprung der Seite; Pyodide und pdf.js werden von dort geladen, Prüfungen laufen im Browser. Mit KI gehen API-Key, Modell, der Skill-Text des gewählten Modus ([ADR 0006](docs/adr/0006-system-text-per-mode.md)), Anliegen, die gewählte Datei, `projektakte.md` und bei Rückfragen das bisherige Gespräch an den eingetragenen Endpunkt ([SECURITY.md](SECURITY.md)). | Dateien, Verlauf und Fortschritt in IndexedDB des Browsers (`backend/store.js`), KI-Einstellungen in `localStorage`. | Ja (`can.guide`). | Ja (`can.write`): Rechner mit Reglern, Editor mit Live-Prüfung, geführter Antrag. | Nein: `export` und `check_pdf` fehlen in `can.actions`. Einzelne Dateien lassen sich herunterladen. | Projekt-Sicherung: eine JSON-Datei mit Dateien, Fortschritt und Verlauf (`exportProject`, `importProject`). |
| **Lokaler Server** (`fisi-gui.py`; Unterbau der Apps, direkt nur zum Entwickeln) | Optional über die Claude CLI des Nutzers (eigenes Login und Abo), `can.ai`; auch „Prompt kopieren“ ohne CLI. Modus „Nur lesen / Dateien ändern“. | Ohne KI nur auf dem Rechner (Server auf `127.0.0.1`). Mit KI gehen die Inhalte an den Anbieter, den Claude Code nutzt ([SECURITY.md](SECURITY.md)). | Projektordner auf der Platte; Verlauf in `.fisi-verlauf/verlauf.jsonl`, Fortschritt in `.fisi-verlauf/fortschritt.json`. | Ja (`can.guide`, `/api/guide`, `/api/progress`). | Ja (`can.write`), wie Web. Gespeichert wird im Projektordner (`.md`, `.txt`, `.csv`); hat Claude oder ein anderer Editor die Datei inzwischen geändert, fragt die Oberfläche, welche Fassung gilt. | Ja: Aktion `export` (`export.sh`, benötigt Pandoc bzw. Typst) und `check_pdf`. | Den Projektordner kopieren. `exportProject` und `importProject` gibt es in `http.js` nicht. |
| **App für Windows und Linux** (Tauri 2) | Zeigt zuerst die gebündelte Web-Version. Findet die App `python3` bzw. `python` und die Claude CLI und ist `FISI_DESKTOP_WEB_ONLY=1` nicht gesetzt, startet sie den mitgelieferten lokalen Server und wechselt das Fenster dorthin. Sonst bleibt es bei der Web-Version, mit eigenem Endpunkt möglich (`connect-src https:` in `tauri.conf.json`). | Je nach Fall wie Zeile „Lokaler Server“ oder Zeile „Web“. | Mit lokalem Server: Ordner `Dokumente/FISI-Projekt` (`lib.rs`). Als Web-Version: IndexedDB der WebView. Ob diese Daten dauerhaft erhalten bleiben, ist im Code nicht festgelegt. | Ja, in beiden Fällen. | Ja, in beiden Fällen. | Nur beim lokalen Server (siehe dort), nicht in der Web-Version. | Wie in der jeweiligen Zeile. |
| **App für macOS** (SwiftUI) | Wie „Lokaler Server“: Claude Code des Nutzers, sonst „Prompt kopieren“. Kein eigener Endpunkt. Braucht macOS 26 und Python ab 3.10; ohne Python startet sie nicht und verweist auf python.org und die Web-Version. | Wie „Lokaler Server“. | Projektordner, Standard `Dokumente/FISI-Projekt`, in der App wählbar. | Ja. | Ja, eigene Ansichten in SwiftUI mit denselben Regeln (`core/bridge.js`). | Ja, wie „Lokaler Server“. | Den Projektordner kopieren. Die Projekt-Sicherung der Web-Version liest sie nicht. |

Nicht aus dem Code festgelegt: wie lange der Browser bzw. die WebView IndexedDB-Daten behält. Die Projekt-Sicherung schützt vor einem Verlust.

## Browser-Kern

Web-Version und Tauri-App nutzen dieselbe Oberfläche. Deshalb wird die Logik aus dem Python-Server in einen **Browser-Kern** verlagert (Entscheidung: [ADR 0001](docs/adr/0001-byok-browser-first.md), [ADR 0002](docs/adr/0002-web-core-no-build-own-origin.md)).

```
                ┌─────────────────────── Browser-Kern (ES-Module, JSDoc) ──────────────────┐
                │ UI (heutiges static/, Systemwerk-Design)                                 │
                │ Backend-Interface (siehe API.md, Abschnitt „Kern-Schnittstelle")         │
                │  ├─ LLM: Anthropic Messages API, direkt aus dem Browser, BYOK            │
                │  ├─ Skripte: Pyodide (CPython als WebAssembly) im Web Worker             │
                │  ├─ Dateien: File System Access API / Upload in Pyodide-FS (nur lokal)   │
                │  └─ Verlauf: IndexedDB                                                   │
                └──────────────────────────────────────────────────────────────────────────┘
        Web (eigene Subdomain)        Desktop (Tauri 2: Windows, Linux)
```

### Stand der Web-Version

Was die Web-Version je Betriebsart kann, steht in der Tabelle [Betriebsarten](#betriebsarten). Die Punkte unten beschreiben den Bau.

- **Gebaut:** `python3 facharbeit/gui/build_web.py` schreibt die fertige Seite nach `facharbeit/gui/build/web` (nicht im Git). Quelle bleibt der Skill-Ordner. Pyodide wird mit fester Version und Prüfsumme geladen und mit ausgeliefert, zur Laufzeit gibt es keinen fremden Server.
- **Gleiche Prüfung, ein Code:** `checks.py` (Parameter, Aufruf, Auswertung) benutzen der lokale Server und Pyodide. `tests/test_web.mjs` vergleicht beide Wege am fiktiven Probelauf.
- **Daten:** Dateien, Verlauf und Fortschritt liegen in IndexedDB. Ohne KI enthält keine Anfrage Inhalte des Prüflings. Mit einem eingetragenen Endpunkt gehen die gewählte Datei und `projektakte.md` an genau diesen Endpunkt. Dafür erlaubt die Content-Security-Policy `connect-src 'self' https:`; das ist keine Anbieter-Liste ([SECURITY.md](SECURITY.md)).
- **Umfang:** Antrag und Dokumentation prüfen, Wirtschaftlichkeit rechnen, Vorlagen, Nachschlagen, Führung, Schreiben im Programm. Eingabe ist Markdown, Text, Word (.docx) oder PDF. Word und PDF werden beim Hinzufügen in Markdown umgewandelt und mit `<!-- fisi:umgewandelt DOCX|PDF -->` markiert; die Prüfskripte behandeln das wie nach pandoc bzw. pdftotext. `check_pdf` (Seitenformat) und Export sind ausgeblendet. KI-Läufe brauchen einen eingetragenen Endpunkt; ohne ihn lassen sich Prompts nur kopieren.
- **Header:** Der Webserver muss die Werte aus `HEADERS` in `build_web.py` senden. Ein Worker bekommt seine Richtlinie aus der eigenen Antwort, das `<meta>` der Seite reicht dafür nicht.

### Bausteine

| Baustein | Heute | Ziel |
|---|---|---|
| LLM-Aufruf | Claude Code CLI | Messages API mit Header `anthropic-dangerous-direct-browser-access: true`, Schlüssel vom Nutzer |
| Werkzeuge des Modells | Read/Grep/Edit von Claude Code | eigene Tool-Definitionen (Datei lesen, Skill-Referenz lesen, Änderung vorschlagen), ausgeführt im Kern |
| Skill-Inhalt | Ordner auf der Platte | gebündelt als statische Assets (SKILL.md, commands, references, templates) |
| Prüfskripte | `python3 scripts/*.py` | dieselben Skripte in Pyodide; Ausgabe als JSON wie heute |
| Konverter (pandoc, typst, pdftotext) | lokale Programme | Web: Einschränkung, nur Markdown/Text direkt; Desktop: Sidecar-Programme über Tauri |
| Verlauf | JSONL im Projektordner | IndexedDB (Web), Datei im Projektordner (Desktop) |
| Auslieferung | Python-Skript | statische Seite + Tauri-Bundles |

### Offene technische Fragen

- **CORS-Freigabe durch Organisationen:** Direktzugriff aus dem Browser kann auf Organisationsebene gesperrt sein (gemeldet in `anthropics/anthropic-sdk-typescript#741`). Fehlermeldung in der UI muss das erklären.
- **Konverter im Web:** entschieden. DOCX: `fisi_gui/docx_md.py`, nur Standardbibliothek, läuft in Pyodide. PDF: pdf.js (Apache 2.0, Build „legacy“), Version und Prüfsumme in `build_web.py`, wird erst beim ersten PDF geladen. Layout, Seitenformat und Fußzeilen prüft die Web-Version nicht.
- **Export als PDF im Web:** typst als WebAssembly prüfen, sonst Export nur in den Apps.
- **Pyodide-Größe:** Ladezeit beim ersten Start; Geladen wird erst beim ersten Skriptlauf, danach greift das normale Browser-Caching. Ein Service Worker ist für später vorgesehen.

## Deployment

- Web: statische Dateien unter `fisi.alex-schneider.dev` ([ADR 0002](docs/adr/0002-web-core-no-build-own-origin.md), Docker + Traefik auf dem eigenen Server). Kein Server-Endpunkt für Prüfungsdaten.
- Apps: Tauri-Builds und das DMG der Mac-App über `desktop-release.yml`, Downloads auf der Release-Seite.
