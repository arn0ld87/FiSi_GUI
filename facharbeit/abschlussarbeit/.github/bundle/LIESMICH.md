# FISI-Abschlussarbeit: Skill und Oberfläche

## Was ist das?

Dieses Paket hilft dir bei Projektantrag, Projektdokumentation und Fachgespräch für die IHK-Abschlussprüfung. Es enthält zwei Teile: den Skill `abschlussarbeit` (eine Sammlung von Anleitungen und Prüfprogrammen für die KI Claude) und eine Oberfläche, die du im Browser mit der Maus bedienst.

Die Oberfläche läuft auf deinem eigenen Rechner. Sie ist von außen nicht erreichbar.

## Was du brauchst

**Pflicht: Python 3.10 oder neuer.** Python ist eine kostenlose Programmiersprache. Die Oberfläche ist darin geschrieben. Weitere Pakete musst du nicht installieren.

So prüfst du, ob Python schon da ist:

1. Öffne ein Terminal. Das ist ein Fenster, in das du Befehle tippst.
   - Windows: Startmenü öffnen, `cmd` tippen, Enter drücken.
   - macOS: Programm „Terminal" öffnen (Spotlight-Suche: `Terminal`).
   - Linux: Programm „Terminal" oder „Konsole" öffnen.
2. Tippe `python3 --version` und drücke Enter. Unter Windows tippst du `py --version`.
3. Steht dort `Python 3.10` oder eine höhere Zahl, ist alles in Ordnung.

Fehlt Python oder ist es zu alt? Lade es von <https://www.python.org/downloads/> herunter und installiere es. Unter Windows setzt du beim Installieren den Haken bei „Add python.exe to PATH".

**Freiwillig: Claude Code.** Das ist das Programm, mit dem die KI Claude auf deinem Rechner arbeitet. Du brauchst es für den Knopf „Mit Claude starten". Dafür ist ein Claude-Konto nötig, und du musst in Claude Code angemeldet sein. Anleitung: <https://code.claude.com/docs>. Ohne Claude Code funktionieren die lokalen Prüfungen trotzdem (siehe unten).

## Starten in 3 Schritten

### Windows

1. Entpacke die Zip-Datei: Rechtsklick auf die Datei, dann „Alle extrahieren". Starte nichts direkt aus der Zip-Datei heraus.
2. Öffne den entpackten Ordner und klicke doppelt auf `start-windows.bat`.
3. Ein schwarzes Fenster erscheint, kurz danach öffnet sich dein Browser mit der Oberfläche.

### macOS

1. Entpacke die Zip-Datei mit einem Doppelklick.
2. Öffne den entpackten Ordner und klicke doppelt auf `start-mac.command`. Meldet macOS, dass die Datei nicht geöffnet werden kann, hilft der Abschnitt „Wenn etwas nicht klappt".
3. Ein Terminal-Fenster erscheint, kurz danach öffnet sich dein Browser mit der Oberfläche.

### Linux

1. Entpacke die Zip-Datei, zum Beispiel mit `unzip fisi-abschlussarbeit-*.zip`.
2. Öffne ein Terminal im entpackten Ordner und starte `./start-linux.sh`.
3. Kurz danach öffnet sich dein Browser mit der Oberfläche.

**Wichtig:** Lass das Terminal-Fenster offen, solange du arbeitest. Zum Beenden klickst du in dieses Fenster und drückst `Strg+C` (macOS: `Control+C`) oder schließt es.

## Dein Projektordner

Die Oberfläche arbeitet mit den Dateien aus einem Ordner, dem Projektordner.

- Beim ersten Start entsteht neben den Startdateien der Ordner `mein-projekt`.
- Lege dort deine Unterlagen ab: Antrag, Dokumentation, Tabellen (zum Beispiel `.md`, `.docx`, `.pdf`, `.csv`).
- Lade danach die Seite im Browser neu. Deine Dateien stehen dann zur Auswahl.

Du möchtest einen anderen Ordner benutzen?

- Windows: Ziehe den Ordner mit der Maus auf `start-windows.bat`.
- macOS und Linux: Gib den Ordner im Terminal an, zum Beispiel `./start-mac.command ~/Dokumente/ihk-projekt`.

Lege deine Unterlagen nicht in den Ordner `abschlussarbeit`. Die Oberfläche lehnt einen Projektordner ab, der dort liegt.

## Was geht ohne Claude, was mit Claude?

| Funktion | Ohne Claude Code | Mit Claude Code |
|---|---|---|
| Dokumentation prüfen (Platzhalter, Umfang, mögliche Passwörter im Text) | ja | ja |
| Projektantrag prüfen (Stunden nachrechnen, Rahmen) | ja | ja |
| Wirtschaftlichkeit rechnen (Amortisation, Nutzwertanalyse, Kosten, TCO, Strom) | ja | ja |
| Export nach DOCX, PDF oder HTML | ja, mit Zusatzprogrammen (siehe unten) | ja |
| „Prompt kopieren" (Auftragstext für die KI kopieren und selbst woanders einfügen) | ja | ja |
| „Mit Claude starten" (planen, schreiben helfen, prüfen, Fachgespräch üben und mehr) | nein | ja |

Hinweise dazu:

- Die lokalen Prüfungen rechnen und suchen nach festen Regeln. Sie ersetzen keine inhaltliche Prüfung. „Keine Befunde" heißt nicht „bestanden".
- Der Export braucht die Programme `bash` und `pandoc`, für PDF je nach Vorlage weitere. Unter Windows ist `bash` nicht von Haus aus dabei. Fehlt etwas, nennt die Meldung das fehlende Programm.
- Für Word- und PDF-Dateien brauchen die Prüfungen ebenfalls `pandoc` oder `pdftotext`. Mit Markdown-Dateien (`.md`) geht es ohne.
- „Mit Claude starten" kann dein Claude-Kontingent verbrauchen oder Kosten auslösen, je nach deinem Claude-Vertrag.

## Skill in Claude Code installieren

Du kannst den Skill auch ohne die Oberfläche direkt in Claude Code benutzen. Dazu muss der Ordner `abschlussarbeit` im Skill-Ordner von Claude Code liegen: `~/.claude/skills/abschlussarbeit`. Das Zeichen `~` steht für deinen Benutzerordner.

macOS und Linux, im Terminal im entpackten Ordner:

```bash
mkdir -p ~/.claude/skills
cp -R abschlussarbeit ~/.claude/skills/abschlussarbeit
```

Windows, in der Eingabeaufforderung (`cmd`) im entpackten Ordner:

```bat
xcopy /E /I abschlussarbeit "%USERPROFILE%\.claude\skills\abschlussarbeit"
```

Statt einer Kopie geht unter macOS und Linux auch eine Verknüpfung (Symlink). Dann musst du bei einer neuen Version nichts doppelt austauschen:

```bash
ln -s "$PWD/abschlussarbeit" ~/.claude/skills/abschlussarbeit
```

Starte Claude Code danach neu. Die Befehle beginnen mit `/fisi-`, zum Beispiel `/fisi-plan`.

## Wenn etwas nicht klappt

**„Python wurde nicht gefunden" oder „Python ist zu alt"**
Installiere Python 3.10 oder neuer von <https://www.python.org/downloads/>. Unter Windows: Haken bei „Add python.exe to PATH" setzen. Starte danach die Startdatei noch einmal.

**macOS blockiert `start-mac.command`**
macOS schützt dich vor Dateien aus dem Internet (dieser Schutz heißt Gatekeeper). So gibst du die Datei frei:

1. Rechtsklick (oder Control-Klick) auf `start-mac.command`, dann „Öffnen" wählen und im Fenster noch einmal „Öffnen" bestätigen.
2. Fehlt dort der Knopf „Öffnen"? Dann gehe zu Systemeinstellungen → „Datenschutz & Sicherheit", scrolle nach unten und klicke bei `start-mac.command` auf „Dennoch öffnen".

**macOS meldet „Zugriff verweigert" oder „keine Berechtigung"**
Öffne das Terminal, tippe `chmod +x ` (mit Leerzeichen am Ende), ziehe die Datei `start-mac.command` in das Terminal-Fenster und drücke Enter. Danach geht der Doppelklick.

**Der Browser öffnet sich nicht**
Im Terminal-Fenster steht eine Zeile wie `FISI-Oberfläche läuft: http://127.0.0.1:50123/#t=...`. Kopiere die ganze Adresse ab `http` in die Adresszeile deines Browsers. Der Teil hinter `#t=` gehört dazu, ohne ihn verweigert die Oberfläche den Zugriff.

**Die Seite zeigt nach einem Neustart einen Fehler**
Bei jedem Start gilt eine neue Adresse. Alte Browser-Tabs funktionieren dann nicht mehr. Nimm die Adresse aus dem aktuellen Terminal-Fenster.

**„Claude Code nicht gefunden"**
Die lokalen Prüfungen und „Prompt kopieren" gehen trotzdem. Für „Mit Claude starten" installierst du Claude Code und meldest dich dort an.

**„Skill nicht gefunden"**
Die Ordner `abschlussarbeit` und `gui` müssen nebeneinander liegen, so wie sie in der Zip-Datei waren. Entpacke das Paket noch einmal vollständig.

## Wichtiger Hinweis

- Dieses Paket ist eine Vorbereitungshilfe. Es ist kein Angebot einer IHK und steht mit keiner IHK in Verbindung.
- Verbindlich sind immer die Vorgaben deiner eigenen IHK und deines Prüfungsausschusses. Frag im Zweifel dort nach.
- Der Skill erfindet keine Inhalte. Er schreibt nicht an deiner Stelle: Messwerte, Quellen, Kosten und Projektergebnisse müssen von dir stammen. Die Arbeit bleibt deine eigene Leistung.

---

## English

This package contains the `abschlussarbeit` skill for Claude and a local web interface for German IT apprentices preparing their IHK final project.
You need Python 3.10 or newer; Claude Code is optional and required for the AI functions.
Unzip, then run `start-windows.bat`, `start-mac.command` or `./start-linux.sh`; your browser opens the interface.
Put your documents into the `mein-projekt` folder that is created next to the start files.
The interface and this guide are in German. This is a preparation aid, not affiliated with any IHK.
