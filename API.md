# API

Zwei Teile: die HTTP-API des heutigen lokalen Servers (Stand des Codes in `facharbeit/gui/fisi_gui/server.py`) und die geplante Kern-Schnittstelle für Web, Desktop und iOS.

## 1. Lokaler Server

### Grundlagen

- Adresse: `http://127.0.0.1:<port>`; andere `Host`-Header → `403 Host nicht erlaubt`.
- Jede Anfrage unter `/api/` braucht `X-Fisi-Token: <token>` (aus `#t=<token>` der Startadresse). Fehlt oder falsch → `403`.
- Antworten: JSON, UTF-8. Fehler: `{"error": "<Text>"}` mit `400` (Eingabe), `403`, `404`, `500` (interner Fehler, nur mit Fehlerart, ohne Pfade).
- Dateipfade (`path`, `file`) sind relativ zum Projektordner und dürfen ihn nicht verlassen.

### GET

| Pfad | Parameter | Antwort |
|---|---|---|
| `/api/state` | – | Zustand: Projektordner, Skill-Version, Modi, Profile, gefundene Werkzeuge |
| `/api/files` | – | `{"files": [<relativer Pfad>, …]}` (max. 500, Dokumentendateien) |
| `/api/file` | `path` | Dateivorschau (Text, max. 1 MB) |
| `/api/library` | – | Vorlagen, Beispiele, Referenzen des Skills |
| `/api/library/doc` | `kind`, `name` | Inhalt eines Bibliotheksdokuments |
| `/api/history` | – | `{"entries": [<Kurzfassung>, …]}` |
| `/api/history/<id>` | – | Vollständiger Verlaufseintrag |
| `/api/job/<id>` | `since` (Ereignisindex, Standard 0) | Stand eines Claude-Laufs: neue Ereignisse, Status, Exit-Code |

### POST (Body: JSON, max. 1 MB)

| Pfad | Body | Antwort |
|---|---|---|
| `/api/project` | `{"path": "<Ordner>"}` | neuer Zustand; Ordner im Skill-Ordner wird abgelehnt |
| `/api/prompt` | `{"mode", "file"?, "request"?}` | `{"prompt": "<Text>"}` |
| `/api/script` | `{"action", "params"}` | Skriptergebnis inkl. `history_id` |
| `/api/template/copy` | `{"name", "target"}` | `{"file": "<Pfad>"}`; vorhandene Dateien werden nie überschrieben |
| `/api/history/clear` | `{}` | `{"ok": true}` |
| `/api/claude` | `{"mode", "file"?, "request"?, "permission": "read"\|"edit", "model"?, "session_id"?, "history_id"?, "followup"?}` | `{"job": "<id>"}` |
| `/api/job/<id>/cancel` | `{}` | `{"ok": true}`; beendet Claude Code samt gestarteter Werkzeuge. Nach 60 Minuten endet ein Lauf von selbst. |

### Aktionen von `/api/script`

| `action` | Zweck | Exit-Codes |
|---|---|---|
| `check_antrag` | Zeitplanung, Stundenrahmen, Pflichtangaben | 0 kein Rechen-/Rahmenbefund · 1 Befund · 2 nichts geprüft |
| `check_doc` | Platzhalter, Gliederung, Beschriftungen, Umfang | 0 Befunde im Bericht · 1 Platzhalter/Geheimnisse (`--strict`) · 2 nichts geprüft |
| `check_pdf` | Seiten, Format, Dateigröße, Schriften | 0 gemessen · 1 Befund (`--strict`) · 2 nichts geprüft |
| `wirtschaftlichkeit` | `params.sub`: `amort`, `nwa`, `kosten`, `strom`, `tco` | 0 gerechnet · 2 Eingabefehler |
| `export` | Markdown → PDF/DOCX/HTML | 0 erstellt · 1 Satzfehler · 2 nichts exportiert |

Exit 0 heißt nie „bestanden". Jedes Ergebnis trägt zusätzlich, was **nicht** geprüft wurde.

### Befund-Format (`check_*`)

```json
{
  "regel": "<ID>",
  "kategorie": "<Bereich>",
  "stufe": "V | P-A | P-H | E | leer",
  "gewicht": "immer | strict | hinweis",
  "zeile": 42,
  "stelle": "<Auszug>",
  "befund": "<Was ist auffällig>",
  "hinweise": ["<Kennung>"]
}
```

`hinweise` enthält Kennungen wie `nicht_uebertragbar`. Den Wortlaut für die Anzeige liefert der Bericht neben `befunde` im Feld `hinweistexte` (`{"<Kennung>": "<Text>"}`); es fehlt, wenn kein Befund einen Hinweis trägt.

### Ereignisse eines Claude-Laufs

Aus `claude --output-format stream-json` abgeleitet: Text des Modells, Werkzeugaufrufe als Kurzfassung, Fehler, Sitzungs-ID (für `--resume`). Folgefragen gehen mit `session_id` und `followup: true` an `/api/claude`.

## 2. Kern-Schnittstelle (geplant)

Ziel: Die UI spricht nicht mehr HTTP, sondern ein `Backend`-Interface. Dafür gibt es zwei Umsetzungen: `HttpBackend` (heutiger Server) und `BrowserBackend` (BYOK, Pyodide). Entwurf:

```ts
interface Backend {
  state(): Promise<AppState>;
  listFiles(): Promise<string[]>;
  readFile(path: string): Promise<FilePreview>;
  library(): Promise<Library>;
  libraryDoc(kind: LibraryKind, name: string): Promise<Doc>;
  prompt(req: ModeRequest): Promise<string>;
  runScript(action: ScriptAction, params: Record<string, unknown>): Promise<ScriptResult>;
  copyTemplate(name: string, target: string): Promise<string>;
  startRun(req: RunRequest): AsyncIterable<RunEvent>;   // ersetzt Job-Polling
  cancelRun(id: string): Promise<void>;
  history(): Promise<HistorySummary[]>;
  historyEntry(id: string): Promise<HistoryEntry>;
  clearHistory(): Promise<void>;
}
```

### BYOK im `BrowserBackend`

- Endpunkt: `POST https://api.anthropic.com/v1/messages`, Streaming über Server-Sent Events.
- Header: `x-api-key`, `anthropic-version`, `content-type: application/json`, `anthropic-dangerous-direct-browser-access: true`.
- Systemprompt: `SKILL.md` + `commands/fisi-<modus>.md`; Datei des Prüflings als Inhalt der Nutzernachricht.
- Werkzeuge (Tool Use) statt Claude-Code-Tools: `read_project_file`, `read_skill_reference`, `run_check_script`, `propose_edit` (Änderung wird angezeigt und erst nach Bestätigung angewandt).
- Modellwahl in der UI; Standardmodell und Preise nicht fest im Code verdrahten, sondern konfigurierbar halten.
- Schlüssel: nur auf Wunsch gespeichert (`localStorage`), sonst nur im Speicher der Sitzung; Löschen-Knopf in den Einstellungen.
