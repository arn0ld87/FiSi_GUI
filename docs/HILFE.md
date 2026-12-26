# Hilfe bei Problemen

Such die Meldung, die Du siehst, oder das, was nicht klappt. Steht es hier nicht, [melde es](https://github.com/arn0ld87/FiSi_GUI/issues/new/choose). Häng dabei keine echten Unterlagen und keinen API-Key an: Die Meldung ist öffentlich.

## Starten

### Windows oder macOS warnt vor der App

Die Apps sind nicht signiert, deshalb kennt das Betriebssystem den Herausgeber nicht. Lade sie nur von der [Release-Seite](https://github.com/arn0ld87/FiSi_GUI/releases).

- **Windows:** „Weitere Informationen“, dann „Trotzdem ausführen“.
- **macOS:** App einmal starten und die Meldung schließen. Dann in den Systemeinstellungen unter „Datenschutz & Sicherheit“ auf „Dennoch öffnen“.

### Mac-App: „Python 3 fehlt“ oder „Python 3 ist zu alt“

Die Mac-App braucht Python ab Version 3.10. Installiere es von [python.org](https://www.python.org/downloads/macos/) und klick auf „Erneut versuchen“. Willst Du nichts installieren, nimm die [Web-Version](https://fisi.alex-schneider.dev). Sie prüft und rechnet genauso, exportiert aber kein PDF und nutzt kein Claude Code.

### Mein Mac hat eine ältere Version als macOS 26

Die Mac-App läuft dort nicht. Nimm die [Web-Version](https://fisi.alex-schneider.dev).

### „Der lokale Server antwortet nicht. Läuft das Startfenster noch?“

Das Hilfsprogramm im Hintergrund läuft nicht mehr. Beende die App und starte sie neu. Hast Du das Programm aus dem Quelltext gestartet, muss das Terminal offen bleiben. Ist es zu, starte neu und nimm die neue Adresse.

### „Der Zugang fehlt“

Das gibt es nur beim Start aus dem Quelltext. Du hast die Adresse ohne ihren letzten Teil geöffnet. Nimm die vollständige Adresse aus dem Startfenster, sie endet auf `#t=…`. Bei jedem Start gibt es eine neue, ein altes Lesezeichen geht deshalb nicht.

### „Der Projektordner darf nicht im Skill-Ordner liegen“

Leg Deine Unterlagen in einen eigenen Ordner außerhalb von `facharbeit/abschlussarbeit` und wähle diesen als Projektordner. Beim Start aus dem Quelltext gibst Du ihn bei `--project` an.

## Dateien hinzufügen (Web-Version)

### „In dieser PDF steht kein lesbarer Text, vermutlich ist sie gescannt“

Das Programm liest Text, keine Bilder. Nimm die Word-Datei, aus der die PDF entstanden ist. Hast Du nur den Scan, brauchst Du vorher ein Programm mit Texterkennung (OCR).

### „Die PDF ist mit einem Passwort geschützt“

Speichere die PDF ohne Passwort oder nimm die Word-Datei.

### Tabellen oder Abstände sehen nach dem Hinzufügen anders aus

Word und PDF werden in einfachen Text (Markdown) umgewandelt, dabei kann Gestaltung verloren gehen. Vergleiche Summen und Tabellen mit Deinem Original. Seitenformat und Fußzeilen prüft die Web-Version nicht.

### Die Datei ist zu groß

Word und PDF dürfen höchstens 20 MB haben, Textdateien 5 MB. Verkleinere bei Word und PDF zuerst die Bilder.

## Prüfungen

### Die erste Prüfung dauert lange

In der Web-Version lädt der Browser beim ersten Mal die Prüfprogramme. Danach geht es schneller.

### Ein Befund stimmt nicht

Das kommt vor: Die Prüfung sucht nach festen Mustern und versteht den Inhalt nicht. Trifft ein Befund nicht zu, lass Deinen Text, wie er ist. [Melde ihn](https://github.com/arn0ld87/FiSi_GUI/issues/new/choose) mit einem erfundenen Beispielsatz, dann lässt sich die Regel verbessern.

### Kein Befund: Bin ich fertig?

Nein. Das Programm prüft Form, Aufbau, Zahlen und Widersprüche. Ob Dein Projekt fachlich trägt, beurteilt der Prüfungsausschuss.

### Meine Kammer verlangt etwas anderes

Dann gilt Deine Kammer. Das Programm kennt für FiSi die Vorgaben von 17 Kammern (Stand 26.12.2026, Liste unter „Kammer“ in „Deine Angaben“). Das Merkblatt Deiner Kammer und Dein Genehmigungsbescheid gehen immer vor. Steht Deine nicht in der Liste, wähl „Andere Kammer“: Dann prüft es nur nach der Ausbildungsverordnung.

### Warum muss ich die Kammer selbst wählen?

Seitenzahl, Fristen und Regeln unterscheiden sich, und ein Ortsname im Text sagt nichts über die zuständige IHK. Deshalb rät das Programm nicht. Ohne Kammer starten weder Prüfungen noch KI-Läufe, nur Sprachprüfung und Export. Steht in der Projektakte eine andere Kammer, bekommst Du einen Hinweis; umgestellt wird nichts. Wechselst Du die Kammer, gelten ältere Berichte weiter für die vorherige.

### Nach welchem Raster gewichtet der KI-Prüfbericht?

Nach dem Deiner Kammer, wenn ihre Gewichte bekannt sind: für FiSi bei Leipzig, Dortmund, Frankfurt am Main, Hannover, Koblenz und Nord Westfalen. Berlin, Hamburg, Nürnberg und Stuttgart nennen nur Kriterien ohne Gewichte; dann ordnet der Bericht nur nach Schweregrad. In allen anderen Fällen, auch bei FIAE, FIDP und FIDV, gilt das Muster von BIBB und DIHK als Empfehlung.

Welches Raster die KI benutzt hat, steht im Bericht unter „Grundlage“. Hast Du den Bogen Deiner Kammer, geht er vor. Die Gewichte ordnen nur die Befunde, sie ergeben keine Note.

## KI in der Web-Version

Das gilt auch für die App unter Windows und Linux, solange Python oder Claude Code dort fehlen. Den Zugang richtest Du unter „Deine Dateien“ im Abschnitt „KI“ ein. „Speichern und testen“ zeigt sofort, ob er klappt. Alle Prüfungen laufen auch ohne KI.

| Meldung | Was Du tun kannst |
|---|---|
| „Endpunkt oder API-Key stimmen nicht“ (HTTP 401 oder 403) | API-Key neu kopieren, ohne Leerzeichen. Prüfen, ob er zu diesem Anbieter gehört und noch gültig ist. |
| „Unter diesem Endpunkt gibt es keine …“ (HTTP 404) | Adresse und Schnittstelle prüfen. Bei „OpenAI-kompatibel“ endet die Adresse meist auf `/v1`. |
| „Das Modell … gibt es bei diesem Anbieter nicht“ | Den Modellnamen genau so eintragen, wie ihn der Anbieter schreibt. |
| „Zu viele Anfragen oder kein Guthaben“ (HTTP 429) | Guthaben beim Anbieter ansehen, sonst später noch einmal versuchen. |
| „… ist nicht erreichbar, lässt Anfragen aus der App nicht zu (CORS) …“ | Internetverbindung und Adresse prüfen. Manche Anbieter erlauben keine Anfragen aus dem Browser, dann hilft nur ein anderer Endpunkt. |
| „Der gespeicherte API-Key gehört zu …“ | Du hast den Server gewechselt. Gib den Key neu ein; er geht nie an einen anderen Server als den, für den Du ihn eingetragen hast. |
| „Die Antwort wurde an der Längengrenze abgeschnitten“ | Frag im selben Gespräch nach dem Rest. |

Glaubst Du, dass jemand Deinen API-Key kennt, sperre ihn beim Anbieter. „Zugang löschen“ entfernt ihn nur von Deinem Gerät.

## KI mit Claude Code (Apps)

- **„Claude Code ist nicht installiert“:** Installiere [Claude Code](https://claude.com/claude-code) oder kopiere den Prompt und nutze ihn in einem anderen Programm.
- **„Nicht angemeldet“:** Öffne ein Terminal, starte `claude` und gib `/login` ein.
- **Die App unter Windows oder Linux zeigt keine Claude-Modi:** Sie braucht Python ab 3.10 und Claude Code. Fehlt eins davon, zeigt sie die Web-Version. Nach der Installation die App neu starten.

## Export als PDF, DOCX oder HTML

### Ich finde keinen Export

- **Mac-App:** Der Export steht unter „Abgabe“.
- **App für Windows und Linux:** Den Export gibt es nur, wenn Python ab 3.10 und Claude Code installiert sind. Installiere beides und starte die App neu. Anmelden musst Du Dich bei Claude Code dafür nicht.
- **Web-Version:** Sie hat keinen Export.

Ohne Export lädst Du einzelne Dateien unter „Deine Dateien“ herunter.

### „pandoc nicht gefunden“ oder „typst nicht gefunden“

Der Export braucht [Pandoc](https://pandoc.org/installing.html), für PDF zusätzlich [Typst](https://typst.app). Auf dem Mac mit Homebrew:

```bash
brew install pandoc typst
```

## Daten sichern

### Wo liegen meine Dateien?

- **Web-Version:** nur in diesem Browser auf diesem Gerät. Der Browser kann den Speicher leeren, zum Beispiel nach längerer Pause. Löschst Du die Browserdaten, sind sie auch weg.
- **Mac-App:** in Deinem Projektordner, am Anfang `FISI-Projekt` unter „Dokumente“. Verlauf und Fortschritt stehen dort im versteckten Ordner `.fisi-verlauf`.
- **App für Windows und Linux:** mit Python und Claude Code wie bei der Mac-App. Sonst im Speicher der App, wie in der Web-Version. Installierst Du beides erst später, wechselt die App zum Projektordner. Lade Deine Texte vorher unter „Deine Dateien“ einzeln herunter und leg sie danach in den Projektordner, sonst fehlen sie dort.

### Sichern und auf ein anderes Gerät mitnehmen

- **Web-Version:** Unter „Deine Dateien“ auf „Projekt herunterladen“ klicken. Auf dem anderen Gerät mit „Projekt laden …“ öffnen. Mach das regelmäßig und behalte Deine Originaldateien.
- **Apps mit Projektordner:** Kopiere den Projektordner.

Die Sicherung enthält Deine Unterlagen und den Verlauf. Gib sie nicht ungeprüft weiter.

### Von der alten Mac-App umsteigen

Bisher gab es auf dem Mac noch eine zweite App. Sie wird durch die neue Mac-App (ab macOS 26) ersetzt.

- **Du siehst in der alten App einen Projektordner:** Wähle in der neuen App denselben Ordner. Alles ist da.
- **Du siehst dort „Deine Dateien“:** Klick auf „Projekt herunterladen“ und öffne die Datei in der [Web-Version](https://fisi.alex-schneider.dev) mit „Projekt laden …“. Die neue Mac-App liest diese Datei nicht. Willst Du dort weiterarbeiten, lade Deine Texte in der Web-Version einzeln herunter und leg sie in den Projektordner.

### „Der Browser lässt hier kein Speichern zu“

Du bist vermutlich in einem privaten Fenster. Öffne die Seite in einem normalen.

### „Der Speicher des Browsers ist voll“

Lade Dein Projekt herunter und lösche dann Dateien, die Du nicht mehr brauchst.
