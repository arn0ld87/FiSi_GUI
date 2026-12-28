# API

Zwei Teile: die HTTP-API des heutigen lokalen Servers (Stand des Codes in `facharbeit/gui/fisi_gui/server.py`) und die geplante Kern-Schnittstelle für Web und Desktop.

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
| `/api/source` | `path`, optional `text=1` | SHA-256 der vollständigen Datei (bis 20 MiB), `rules`-Hash der Prüfregeln; optional ganzer Text (bei Binärdateien null) |
| `/api/text` | `path` | `{"text", "version"}`: ganzer Text zum Bearbeiten (`.md`, `.txt`, `.csv`, höchstens 800 KB, nur UTF-8) |
| `/api/antrag` | – | Felder des geführten Antrags (wie `antrag.json` der Web-Version) |
| `/api/library` | – | Vorlagen, Beispiele, Referenzen des Skills |
| `/api/library/doc` | `kind`, `name` | Inhalt eines Bibliotheksdokuments |
| `/api/guide` | – | Checklisten und Fristen des Skills für den Fahrplan (wie `guide.json` der Web-Version) |
| `/api/progress` | – | `{"progress": <Fortschritt>\|null}` aus `.fisi-verlauf/fortschritt.json` |
| `/api/tools/mmdc` | – | `{"ok": bool\|null, "reason": "<Grund und Abhilfe>"}`; zeichnet ein Probe-Diagramm mit mermaid-cli (startet einen Browser, dauert Sekunden). `null`: nicht ausprobiert, weil ein Programm fehlt |
| `/api/history` | – | `{"entries": [<Kurzfassung>, …]}` |
| `/api/history/<id>` | – | Vollständiger Verlaufseintrag. Bei Gesprächen mit Datei zusätzlich `dokument` (`stand`: `aktuell`, `geaendert` oder `unbekannt`, `titel`, `sub`, `neu`), verglichen mit den Fingerabdrücken in `fassung` |
| `/api/prompts` | – | `{"commands", "rollen", "ausschuss"}`: Vorlagen der Modi und Namen der Rollen, aus denen die Oberfläche den Prompt baut (`static/runs/prompt.js`, [ADR 0008](docs/adr/0008-run-before-backends.md)) |
| `/api/claude/status` | – | `{"connected": bool, "via"?, "reason"?, "expires"?, "protection": {"system": bool, "text"}}` aus `claude auth status`, ohne kostenpflichtige Anfrage. Zählt nur der gespeicherte claude.ai-Login oder `ANTHROPIC_API_KEY`, weil Läufe keine Einstellungsdateien lesen (weder global noch im Projektordner). `protection`: was einen Lauf im Projektordner hält; `system` ist wahr, wenn auch das Betriebssystem die Skripte begrenzt |
| `/api/job/<id>` | `since` (Ereignisindex, Standard 0) | Stand eines Claude-Laufs: neue Ereignisse, Status, Exit-Code. Wurde ein Aufruf von `export.sh` nicht zugelassen, trägt das Ereignis `result` das Feld `denied_export` (`{"file", "params"}`, Namen wie bei `/api/script`, nie `force`); die Oberfläche füllt damit den lokalen Export vor |

### POST (Body: JSON, max. 1 MB)

| Pfad | Body | Antwort |
|---|---|---|
| `/api/project` | `{"path": "<Ordner>"}` | neuer Zustand; Ordner im Skill-Ordner wird abgelehnt |
| `/api/script` | `{"action", "params"}` | Skriptergebnis inkl. `history_id`; Antrag/Doku zusätzlich `proof` (Hash der tatsächlich geprüften Kopie, Regelstand, Prüfart, geprüfte Optionen und Profil), `checked_text` nur in der Antwort, nicht im Verlauf; `export` und `check_pdf` zusätzlich `ausgabe` mit dem Stand der Datei (`stand`: `aktuell`, `veraltet`, `unbekannt`, `fehlt`) und den Seiten je Teil |
| `/api/template/copy` | `{"name", "target"}` | `{"file": "<Pfad>"}`; vorhandene Dateien werden nie überschrieben |
| `/api/progress` | `{"progress": {…}}` | `{"ok": true}`; speichert den Fahrplan-Fortschritt im Projektordner |
| `/api/text` | `{"path", "text", "version": "<Version>"\|null, "project"}` | `{"file", "version"}`; `version: null` legt eine neue Datei an. Hat die Datei inzwischen eine andere Version: `409` mit `{"error", "code": "exists"\|"changed", "version"}`, nichts wird geschrieben. Ein anderes Projekt → `400` |
| `/api/draft` | `{"action", "params", "text"?}` | Ergebnis von `check_antrag`, `check_doc` oder `wirtschaftlichkeit` für ungespeicherten Text, ohne Verlaufseintrag |
| `/api/history/clear` | `{}` | `{"ok": true}` |
| `/api/claude` | `{"mode", "prompt", "file"?, "request"?, "permission": "read"\|"edit", "model"?, "session_id"?, "history_id"?, "followup"?, "folien"?, "system"?}` | `{"job": "<id>"}` |
| `/api/export/plan` | `{"params", "kammer"}`, `params` wie bei `/api/script` mit `export` | `{"ziel", "teile", "stand"}`: Teile der Datei in ihrer Reihenfolge (`zustand`: `dabei`, `offen` = von der Kammer verlangt und nicht enthalten, `ohne`), Zieldatei und deren Stand; baut nichts |
| `/api/export/open` | `{"path"}` | `{"ok": true}`; öffnet eine PDF des Projekts im PDF-Programm des Rechners, andere Dateien nicht |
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

Aus `claude --output-format stream-json` abgeleitet: Text des Modells, Werkzeugaufrufe als Kurzfassung, Fehler, Sitzungs-ID (für `--resume`). Abgelehnte API-Anfragen (z. B. 401) kommen als Ereignis `error`, Wiederholungsversuche der CLI (`api_retry`) als `log`, damit ein hängender Lauf erkennbar ist. Folgefragen gehen mit `session_id` und `followup: true` an `/api/claude`. Ein neuer Lauf bringt den fertigen `prompt` mit, eine Folgefrage nur `request`. `request` ist außerdem der Text, der im Verlauf als Nachricht des Prüflings steht. `system` ist zusätzlicher Systemtext für diesen Lauf und geht über `--append-system-prompt` an Claude Code. Der Server prüft `mode` und ob `file` und `folien` im Projektordner liegen; andere Werte ergeben 400.

Den Prompt baut für beide Backends `static/runs/prompt.js`. `rolle` gilt nur im Modus `fachgespraech`: `vorschlagen`, `fachlich`, `wirtschaftlich`, `kritisch`, `gemischt` (Auswahl der Oberfläche). `ausschuss` gilt ebenfalls nur dort und nennt die Rolle des Ausschusses in der Präsentation: `keine`, `kunde`, `geschaeftsleitung`, `projektteam`; fehlt der Wert, fragt der Modus selbst nach. `folien` gilt nur im Modus `praesentation` und muss eine andere Datei sein als `file` und die Projektakte. Unbekannte Modi und Rollen und doppelte Dateien sind Fehler, der Lauf startet nicht.

KI-Befunde verlangt und liest für beide Backends `static/conversation.js` mit `static/guide/ai-findings.js` ([ADR 0008](docs/adr/0008-run-before-backends.md)). Neue Läufe in `ihk`, `techcheck`, `review`, `redteam`, `check` und `sources` mit gewählter Datei schicken das Format in `system` mit, außer die KI darf Dateien ändern (`permission: "edit"` oder `FISI_CLAUDE_UNSAFE=1`). Der Block ```` ```befunde ```` am Ende der Antwort bleibt in Ereignissen und Verlauf erhalten, die Oberfläche blendet ihn aus. Ist er nicht lesbar, bleibt er sichtbar und es entstehen keine KI-Befunde.

## 2. Kern-Schnittstelle

Die Oberfläche spricht kein HTTP, sondern ein `Backend`. Maßgeblich sind die JSDoc-Typen in `facharbeit/gui/fisi_gui/static/backend/backend.js`. Welche Umsetzung geladen wird, steht in der ausgelieferten Seite (`<meta name="fisi-backend" content="browser">`, ohne Angabe `http`).

| Umsetzung | Datei | Wofür |
|---|---|---|
| `http` | `backend/http.js` | lokaler Python-Server, Endpunkte aus Abschnitt 1 |
| `browser` | `backend/browser.js` | Web-Version ohne Server: Pyodide im Web Worker, Dateien und Verlauf in IndexedDB |

Die Oberfläche fragt nie, welches Backend läuft, sondern was es kann (`can`) und wie es das nennt (`texts`):

| Methode | Vorhanden |
|---|---|
| `state`, `listFiles`, `readFile`, `library`, `libraryDoc`, `copyTemplate`, `runScript`, `history`, `historyEntry`, `clearHistory` | immer |
| `setProject` | nur bei `can.projectFolder` (Projekt ist ein Ordner auf der Platte) |
| `fileText` | in beiden |
| `addFile`, `removeFile`, `clearProject` | nur ohne `can.projectFolder` |
| `prompts`, `startRun`, `runStatus`, `cancelRun` | nur bei `can.ai` |
| `guide`, `progress`, `saveProgress` | nur bei `can.guide` (Führung; `http` und `browser`) |
| `exportProject`, `importProject` | nur bei `can.guide`, bisher nur in `browser` umgesetzt (Projekt-Sicherung) |
| `calculate`, `checkText`, `openText`, `saveFile`, `antragFields` | nur bei `can.write` (Rechner, Editor und geführter Antrag; `http` und `browser`) |

Welche Betriebsart was kann, fasst die Tabelle [Betriebsarten](ARCHITECTURE.md#betriebsarten) zusammen.

- `can.actions` nennt die Aktionen, die `runScript` annimmt. Was fehlt, zeigt die Oberfläche nicht an.
- `runScript` liefert in beiden Fällen dasselbe Ergebnis wie `/api/script`. Parameter prüfen und Ergebnis zusammenstellen macht überall `fisi_gui/checks.py`, im Browser aufgerufen über `fisi_gui/webrun.py`.
- `guide` liefert `checklisten` (alle Kammern), `checklisten_kammer` und `fristen` (je Kammerschlüssel, Fristen bisher nur `leipzig`), beim Bauen aus `references/checklisten.md`, den Dateien `references/kammer-<key>.md` und `research/quellen.md` gelesen (`fisi_gui/guide_data.py`). Ändert sich deren Form, bricht der Bau ab.
- Der Fortschritt (`progress`) enthält keine Fakten. Fakten schreibt die Führung als Zeilen in `projektakte.md` (Status `ANGABE`, `BELEGT` setzt nur der Prüfling). Wiedererkannt wird ein Befund über Regel, Stelle und Text ohne Zahlen, nie über die Zeile. Format der Projektdatei: `{"format": "fisi-projekt", "version": 1, "dateien", "fortschritt", "verlauf"}`; ein Import ersetzt alles oder nichts.
- `checkState(path)` liefert den vollständigen Datei- und Regelhash. Alte Läufe ohne Prüfnachweis werden als veraltet behandelt. Die Projektakte bestimmt den Profilkontext; die Rollen bleiben an die passende Prüfart gebunden.
- `calculate(params, csv?)` rechnet `wirtschaftlichkeit` wie `runScript`, legt aber keinen Verlaufseintrag an (Rechner mit Reglern). Bei `csv` wird daraus die Datei der Nutzwertanalyse. Diagramme lesen ihre Zahlen aus der Markdown-Tabelle des Skripts, es gibt keine zweite Rechenlogik in JavaScript.
- `antragFields()` liefert die Felder des geführten Antrags (`skill/antrag.json` oder `/api/antrag`, aus Vorlage, `references/antragspruefung.md`, den Katalogen der Kammern und fiktivem Beispiel 4 erzeugt): Kopf, je Feld Nummer, Titel, Erwartung, Prüffragen, Beanstandungen je Kammerschlüssel, Beispiel; Feld 5 mit den Phasen des Zeitplans.
- `checkText(action, text)` prüft ungespeicherten Text mit `check_antrag` oder `check_doc`, ohne Verlaufseintrag (Editor, nach einer Pause im Tippen).
- `openText(path)` liest eine Datei, die danach gespeichert werden soll. `saveFile(path, text, replace, version)` legt eine Textdatei an oder ersetzt sie. In `http` und `browser` ersetzt es nur die Version, die `openText` geliefert hat; sonst kommt `FileChangedError` mit der jetzigen Version. Erst wenn der Nutzer entscheidet, geht diese Version als vierter Parameter mit. Der Browser prüft Dateiversion und Projektidentität zusammen mit dem Schreiben in derselben IndexedDB-Transaktion. Nach einem Projektwechsel oder Löschen können verspätete Änderungen am alten Projekt nicht geschrieben werden. Unabhängige Fortschrittsänderungen aus zwei Tabs werden zusammengeführt; konkurrierende Änderungen desselben Werts werden abgewiesen. Export und Import von Projekt-Sicherungen haben dieselbe Obergrenze von 100 MB (Bytes). Ist eine Sicherung größer, wird kein nicht wiederherstellbarer Download erzeugt.
- Fehler kommen als `Error` mit deutscher Meldung. `FileExistsError` heißt: Die Datei gibt es schon, erst nachfragen.

### KI

Lokaler Server (Mac-App, Tauri-App mit Python und Claude CLI, Start aus dem Quelltext): KI über die installierte Claude CLI des Nutzers (#8, eigenes Login und Abo). Ohne Python oder Claude CLI zeigt die Tauri-App die Web-Version (Details: [Betriebsarten](ARCHITECTURE.md#betriebsarten)).

Web-Version und Tauri-App im Web-Modus: KI über einen Endpunkt, den der Nutzer unter „Deine Dateien“ einträgt, mit eigenem API-Key, wahlweise OpenAI-kompatibel (Chat Completions) oder Anthropic (Messages-API) ([ADR 0004](docs/adr/0004-claude-api-own-endpoint.md), `static/backend/claude-api.js`):

- Einstellungen `{format, endpoint, key, model}` liegen nur in `localStorage` dieses Geräts (`fisi-claude-api`). Endpunkt nur `https://`, Modell Pflicht (bei Anthropic Standard `claude-opus-5-5`).
- OpenAI-kompatibel (`format: "openai"`, Standard): Endpunkt ist die Basis-URL wie in den OpenAI-SDKs (meist mit `/v1`), `…/chat/completions` wird gekürzt. Anfrage `POST {endpoint}/chat/completions`, `Authorization: Bearer`, `stream: true`, Systemtext als erste Nachricht mit Rolle `system`, kein `max_tokens`. `finish_reason: "length"` und `"content_filter"` werden gemeldet.
- Anthropic (`format: "anthropic"`): `…/v1` und `…/v1/messages` werden auf die Basis gekürzt. Anfrage: `POST {endpoint}/v1/messages`, `stream: true`, `max_tokens` 32000, Header `x-api-key`, `anthropic-version: 2023-06-01`, `anthropic-dangerous-direct-browser-access: true`; bei anderen Hosts als `api.anthropic.com` zusätzlich `Authorization: Bearer`. Nur bei `api.anthropic.com` und passenden Modellen `fallbacks: "default"` mit Beta `server-side-fallback-2026-07-01`.
- Der Verbindungstest verlangt eine Textantwort im gewählten API-Format. HTTP 200 allein reicht nicht. Ein erfolgreicher Stream braucht Text und ein Abschlusssignal (OpenAI-kompatibel `finish_reason` oder `[DONE]`, Anthropic `message_stop`). Bei einem Abbruch meldet `runStatus` den Exit-Code 1 und der Verlauf einen Fehler. Unvollständige Antworten gehen nicht in den Kontext der nächsten Rückfrage ein.
- System je Modus ([ADR 0006](docs/adr/0006-system-text-per-mode.md), `systemBlocks` in `claude-api.js`), aus `skill/ai.json` (beim Bauen aus `modes.api_material`). Block 1 ist für alle Modi gleich: Hinweis auf fehlenden Dateizugriff, `SKILL.md`, `references/integritaet.md`. Block 2: Liste der beigelegten und fehlenden Dateien, das Profil nur mit der festgelegten Kammer, `modes/<modus>.md`, die Referenzen, die dieser Modus nennt (`references_by_mode`, abgeleitet von `modes.mode_references`), die Datei der festgelegten Kammer (nur FISI, dazu ihr Antragskatalog, wenn der Modus den Antrag prüft) und die Vorlagen, die er als `templates/<name>.md` nennt (`templates_by_mode`, `modes.mode_templates`, #126). Die Kammer kommt nur aus der Zeile „Kammerprofil“ der Projektakte; fehlt sie, startet kein Lauf, außer in den Modi aus `ohne_kammer` (`style`, `export`). Dateien und Namen anderer Kammern stehen nie im Systemtext. Eine genannte, aber fehlende Referenz oder Vorlage lässt den Bau scheitern. Anthropic bekommt beide Blöcke mit je einem `cache_control`, OpenAI-kompatibel eine Systemnachricht aus beiden. Rückfragen schicken denselben Systemtext wie die erste Runde, auch wenn das Gespräch aus dem Verlauf fortgesetzt wird. Die Nachricht ist der Befehl aus `commands/fisi-<modus>.md` wie bei der CLI, dazu der Text der gewählten Datei und `projektakte.md`.
- `startRun`, `runStatus`, `cancelRun` haben dieselbe Form wie bei `/api/claude`. Gestreamter Text kommt als `{kind: "text", block, text}`; gleiche `block`-Kennung heißt: den angezeigten Text ersetzen. `can.aiFiles: false`: Die KI ändert keine Dateien, die Auswahl „Nur lesen / Dateien ändern“ entfällt.
- Jeder KI-Eintrag (`art: "claude"`) trägt `model` und `host` des letzten Laufs, jedes Text-Ereignis die Angaben seiner eigenen Runde. Als Modell gilt der Name aus der Antwort (`model` bzw. `message_start.message.model`), ersatzweise der angefragte Name. `host` enthält nur den Hostnamen ohne Port oder Pfad. Diese Felder sind in älteren Sicherungen optional.
- Der Verlauf speichert Ereignisse und das Gespräch (`messages`); Folgefragen hängen am selben Eintrag. Wird ein Eintrag zu groß, fällt `messages` weg und das Gespräch lässt sich nach dem Neuladen nicht mehr fortsetzen.
- CSP `connect-src 'self' https:` (Seite, Tauri, nginx), damit der eingetragene Endpunkt erreichbar ist. Der Endpunkt muss Anfragen aus dem Browser zulassen (CORS).
