# Sicherheit und Datenschutz

## Schutzgüter

1. Prüfungsunterlagen der Nutzer (Antrag, Doku, Anlagen) – enthalten oft Firmen-, Netz- und Personendaten.
2. API-Schlüssel der Nutzer (BYOK).
3. Rechner der Nutzer (lokale Variante startet Programme).

## Lokale Variante

- Server lauscht nur auf `127.0.0.1`; fremde `Host`-Header werden abgewiesen (Schutz vor DNS-Rebinding).
- Zufallstoken je Start, übergeben im URL-Fragment (landet nicht in Logs), Vergleich in konstanter Zeit.
- Die Datei-API der Oberfläche ist auf den gewählten Projektordner beschränkt. Der Projektordner darf nicht im Skill-Ordner liegen.
- Schreiben darf die Oberfläche dort nur Dateien mit der Endung `.md`, `.txt` oder `.csv`, nie in versteckte Dateien oder Ordner und nie über Verknüpfungen aus dem Ordner hinaus. Jeder Speichervorgang nennt Projekt und Version der geöffneten Datei; passt eines nicht mehr, wird nichts geschrieben.
- Ungespeicherter Text wird für die Prüfung beim Tippen in einen temporären Ordner geschrieben und danach gelöscht.
- Skripte laufen ohne Shell mit Argumentliste und Zeitlimit (300 s).
- Die Oberfläche startet Claude Code standardmäßig im Lese-Modus. Bearbeitung wird erst mit „Dateien ändern“ freigegeben. Ein Claude-Lauf ist nicht automatisch offline: Für die Modellverarbeitung gilt der in Claude Code genutzte Anbieter.
- Claude Code darf in einem Lauf nur die vier Prüf- und Rechenskripte und `export.sh` starten. Unterlagen aus fremder Hand können trotzdem Anweisungen enthalten: solche Dateien nur mit „Nur lesen“ prüfen.
- `FISI_CLAUDE_UNSAFE=1` hebt die Rechteprüfung auf – nur für eigene Rechner, nie im Paket für Endnutzer.
- Verlauf (`.fisi-verlauf/`) enthält Auszüge der Unterlagen und gehört nicht in öffentliche Repositories.

## Web und iPhone: lokal prüfen, KI nur im Web (BYOK, optional)

Die iPhone-App hat keine KI: Sie zeigt keine API-Einstellungen, und ihre Content Security Policy sperrt externe Endpunkte. Für sie gelten nur die Punkte „Ohne KI-Lauf“ und „Verlauf und Export“.

Das Folgende gilt auch für die Desktop-App, wenn sie die Web-Version zeigt (ohne Python oder Claude CLI). Mit lokalem Server gilt der Abschnitt „Lokale Variante“. Die Übersicht steht in der Tabelle [Betriebsarten](ARCHITECTURE.md#betriebsarten).

- **Ohne KI-Lauf:** Prüfungen laufen im Browser bzw. in der WebView. Dateien, Projektfortschritt und Verlauf bleiben in der lokalen IndexedDB. Der statische FiSi-GUI-Webserver hat keinen Upload-Endpunkt für Prüfungsunterlagen.
- **Mit KI-Lauf:** Die App sendet die Anfrage direkt an den unter „Deine Dateien“ eingetragenen **HTTPS-Endpunkt**. Sie unterstützt OpenAI-kompatible Chat Completions und die Anthropic Messages API, auch über einen eigenen Proxy. „OpenAI-kompatibel“ bezeichnet das API-Format, nicht den Datenempfänger.
- **Was der Endpunkt erhält:** den API-Key zur Authentifizierung, das Modell, den Skill-Prompt (nur den Teil des Skills, den der gewählte Modus braucht, [ADR 0006](docs/adr/0006-system-text-per-mode.md)), dein Anliegen und, wenn vorhanden, die ausgewählte Datei als Text sowie `projektakte.md` als Kontext. Bei Rückfragen wird der bisherige Gesprächskontext erneut gesendet. Hat sich der KI-Zugang (URL, Schnittstelle oder Zugangsdaten) geändert oder lässt er sich nicht eindeutig zuordnen, ist zuvor eine eigene Bestätigung nötig. Der Verlauf speichert dafür nur eine zufällige Zugangskennung, keine URL mit Pfad oder API-Key. Der Verbindungstest sendet nur einen kurzen Testprompt mit Modell und Key, keine Projektdateien.
- **Wer die Daten verarbeitet:** der Betreiber des eingetragenen Endpunkts und gegebenenfalls dessen nachgelagerte Anbieter. FiSi GUI leitet die Anfrage nicht über einen eigenen Proxy. Nutze für vertrauliche Prüfungsunterlagen nur einen dafür zugelassenen Endpunkt. Prüfe vorher, ob du Firmen- oder Personendaten an diesen Anbieter weitergeben darfst. HTTPS schützt die Übertragung, nicht vor Einsicht beim Endpunkt.
- **API-Key auf dem Gerät:** Beim Speichern legt die App Endpunkt, Modell und Key im `localStorage` der Website bzw. WebView ab. Der Key bleibt über das Schließen des Tabs hinaus gespeichert und wird nicht in einem vom Browser getrennten Schlüsselspeicher verwaltet. Auf gemeinsam genutzten Geräten solltest du keinen Key hinterlegen. „Zugang löschen“ entfernt die lokalen API-Einstellungen, aber weder den Projektverlauf noch beim Anbieter gespeicherte Daten. Einen kompromittierten Key beim Anbieter widerrufen.
- **Key und Server gehören zusammen:** Der gespeicherte Key gilt nur für den Ursprung (Schema, Host, Port) des Endpunkts, für den er eingegeben wurde. Trägst du einen anderen Server ein, verlangt die App den Key neu und sendet vorher nichts. Weiterleitungen des Endpunkts folgt sie nicht.
- **Verlauf und Export:** Der lokale Verlauf kann Auszüge aus Unterlagen, KI-Antworten und Gesprächskontext enthalten. Ein Projektexport kann Dateien und Verlauf enthalten. Prüfe ihn deshalb vor dem Teilen. Beim Löschen oder Ersetzen des Projekts bzw. Verlaufs werden laufende Antworten nicht mehr in den neuen Stand übernommen.
- **Keine Modell-Werkzeuge für Dateien:** Die optionale Web-KI erhält Text, aber keinen eigenen Dateizugriff. Die App übernimmt Modellvorschläge nicht automatisch als Dateiänderungen. Modellantworten werden als Text bzw. bereinigtes Markdown dargestellt, nicht als ungeprüftes HTML.
- **Browser-Richtlinie:** `connect-src 'self' https:` erlaubt neben dem eigenen Ursprung HTTPS-Verbindungen, damit ein frei gewählter Endpunkt funktioniert. Das ist **keine Anbieter-Allowlist**. Die Anwendung lädt Skripte nur vom eigenen Ursprung. Beim Hosting die Richtlinien aus [`deploy/web/nginx.conf`](deploy/web/nginx.conf) auch für die Worker-Antworten beibehalten. Für das Hosting eine eigene Origin verwenden und dort keine fremden Skripte ergänzen.

Details zur aktuellen API-Entscheidung: [ADR 0004](docs/adr/0004-claude-api-own-endpoint.md).

## Repository

- Das Repository ist öffentlich. Keine echten Prüfungsunterlagen, keine personenbezogenen Daten, keine IHK-/BFW-Dokumente, keine Schlüssel. Die gesperrten Pfade stehen in `.gitignore`.
- Beispiele und Probeläufe sind ausdrücklich fiktiv.

## Schwachstellen melden

Bitte nicht als öffentliches Issue. Kontakt über die Kontaktseite von alex-schneider.dev. Antwort innerhalb einer Woche angestrebt.
