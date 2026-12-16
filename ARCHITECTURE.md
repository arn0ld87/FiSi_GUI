# Architektur

## Heute: lokale Variante

```
Browser (static/: index.html, app.js, md.js, style.css)
   │  HTTP, Token im Header X-Fisi-Token
   ▼
fisi_gui.server (http.server, 127.0.0.1)
   ├─ runner.py ── Prüfskripte des Skills (python3/bash, ohne Shell, Argumentliste)
   ├─ runner.py ── claude -p … --output-format stream-json (Claude Code, headless)
   ├─ modes.py ─── Modus-Katalog, Prompt aus commands/fisi-<modus>.md
   └─ Verlauf ──── <projekt>/.fisi-verlauf/verlauf.jsonl
```

- Nur Python-Standardbibliothek, kein Build-Schritt.
- Projektordner liegt außerhalb des Skill-Ordners; Dateipfade werden gegen ihn geprüft.
- Lange Läufe (Claude) sind Jobs; das Frontend fragt `GET /api/job/<id>?since=<n>` ab.

Schnittstelle: [API.md](API.md).

## Ziel: ein Kern, drei Hüllen

Online, Desktop und iPhone sollen dieselbe Oberfläche nutzen. Deshalb wird die Logik aus dem Python-Server in einen **Browser-Kern** verlagert (Entscheidung: [ADR 0001](docs/adr/0001-byok-browser-first.md), [ADR 0002](docs/adr/0002-web-core-no-build-own-origin.md)).

```
                ┌─────────────────────── Browser-Kern (ES-Module, JSDoc) ──────────────────┐
                │ UI (heutiges static/, Systemwerk-Design)                                 │
                │ Backend-Interface (siehe API.md, Abschnitt „Kern-Schnittstelle")         │
                │  ├─ LLM: Anthropic Messages API, direkt aus dem Browser, BYOK            │
                │  ├─ Skripte: Pyodide (CPython als WebAssembly) im Web Worker             │
                │  ├─ Dateien: File System Access API / Upload in Pyodide-FS (nur lokal)   │
                │  └─ Verlauf: IndexedDB                                                   │
                └──────────────────────────────────────────────────────────────────────────┘
        Web (eigene Subdomain)        Desktop (Tauri 2: macOS, Windows, Linux)      iPhone (Tauri 2 iOS)
```

### Stand der Web-Version (Stufe 1, ohne KI)

- **Gebaut:** `python3 facharbeit/gui/build_web.py` schreibt die fertige Seite nach `facharbeit/gui/build/web` (nicht im Git). Quelle bleibt der Skill-Ordner. Pyodide wird mit fester Version und Prüfsumme geladen und mit ausgeliefert, zur Laufzeit gibt es keinen fremden Server.
- **Gleiche Prüfung, ein Code:** `checks.py` (Parameter, Aufruf, Auswertung) benutzen der lokale Server und Pyodide. `tests/test_web.mjs` vergleicht beide Wege am fiktiven Probelauf.
- **Daten:** Dateien und Verlauf liegen in IndexedDB. Keine Anfrage enthält Inhalte des Prüflings; die Content-Security-Policy erlaubt nur den eigenen Origin.
- **Umfang:** Antrag und Dokumentation prüfen, Wirtschaftlichkeit rechnen, Vorlagen, Nachschlagen. Eingabe ist Markdown, Text, Word (.docx) oder PDF. Word und PDF werden beim Hinzufügen in Markdown umgewandelt und mit `<!-- fisi:umgewandelt DOCX|PDF -->` markiert; die Prüfskripte behandeln das wie nach pandoc bzw. pdftotext. KI, `check_pdf` (Seitenformat) und Export sind ausgeblendet.
- **Header:** Der Webserver muss die Werte aus `HEADERS` in `build_web.py` senden. Ein Worker bekommt seine Richtlinie aus der eigenen Antwort, das `<meta>` der Seite reicht dafür nicht.

### Bausteine

| Baustein | Heute | Ziel |
|---|---|---|
| LLM-Aufruf | Claude Code CLI | Messages API mit Header `anthropic-dangerous-direct-browser-access: true`, Schlüssel vom Nutzer |
| Werkzeuge des Modells | Read/Grep/Edit von Claude Code | eigene Tool-Definitionen (Datei lesen, Skill-Referenz lesen, Änderung vorschlagen), ausgeführt im Kern |
| Skill-Inhalt | Ordner auf der Platte | gebündelt als statische Assets (SKILL.md, commands, references, templates) |
| Prüfskripte | `python3 scripts/*.py` | dieselben Skripte in Pyodide; Ausgabe als JSON wie heute |
| Konverter (pandoc, typst, pdftotext) | lokale Programme | Web: Einschränkung, nur Markdown/Text direkt; Desktop: Sidecar-Programme über Tauri |
| Verlauf | JSONL im Projektordner | IndexedDB (Web, iOS), Datei im Projektordner (Desktop) |
| Auslieferung | Python-Skript | statische Seite + Tauri-Bundles |

### Offene technische Fragen

- **CORS-Freigabe durch Organisationen:** Direktzugriff aus dem Browser kann auf Organisationsebene gesperrt sein (gemeldet in `anthropics/anthropic-sdk-typescript#741`). Fehlermeldung in der UI muss das erklären.
- **Konverter im Web:** entschieden. DOCX: `fisi_gui/docx_md.py`, nur Standardbibliothek, läuft in Pyodide. PDF: pdf.js (Apache 2.0, Build „legacy“), Version und Prüfsumme in `build_web.py`, wird erst beim ersten PDF geladen. Layout, Seitenformat und Fußzeilen prüft die Web-Version nicht.
- **Export als PDF im Web:** typst als WebAssembly prüfen, sonst Export nur in Desktop-Apps.
- **Pyodide-Größe:** Ladezeit beim ersten Start; Geladen wird erst beim ersten Skriptlauf, danach greift das normale Browser-Caching. Ein Service Worker ist für später vorgesehen.
- **iOS:** Dateizugriff über Dokumentenauswahl; App-Store-Regeln zu BYOK und externem Abrechnungsweg prüfen.

## Deployment (Ziel)

- Web: statische Dateien auf eigener Subdomain, vorgesehen `fisi.alex-schneider.dev` ([ADR 0002](docs/adr/0002-web-core-no-build-own-origin.md), Docker + Traefik auf dem eigenen Server). Kein Server-Endpunkt für Prüfungsdaten.
- Desktop: Tauri-Builds je Plattform über CI, Downloads auf der Projektseite.
- iOS: Tauri 2 iOS-Build, Verteilung zuerst über TestFlight.
