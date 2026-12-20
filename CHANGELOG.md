# Changelog

Format nach [Keep a Changelog](https://keepachangelog.com/de/1.1.0/), Versionen nach [SemVer](https://semver.org/lang/de/).

## [Unveröffentlicht]

- Web-Version, Schreiben: Wer eine Datei änderte und sofort eine andere öffnete, konnte die erste mit dem Text der zweiten überschreiben (Gutachten-Befund F01). Jede Datei speichert jetzt fest unter ihrem eigenen Namen und mit ihrem eigenen Text, Schreibvorgänge laufen nacheinander. Vor dem Wechsel zu einer anderen Datei oder Ansicht wird gespeichert; schlägt das fehl, bleibt die Datei mit dem Text geöffnet.
- Führung: Die als Antrag oder Dokumentation festgelegte Datei ist jetzt in der Leiste oben vorausgewählt, sobald man die passende Phase öffnet (Antrag in „Antrag“, Dokumentation in „Dokumentation“, „Prüfen“ und „Abgabe“); „Übernehmen“ setzt sie sofort. Bisher blieb dort „Datei wählen …“ stehen und „Dokument prüfen“ verlangte eine zweite Auswahl. Eine von Hand gewählte andere Datei bleibt, bis man die Phase verlässt. Eine automatisch gewählte Dokumentation bleibt nicht in der Antragsphase stehen, wenn dort noch kein Antrag festgelegt ist (#50).
- Wirtschaftlichkeit: Die Amortisation nannte oft eine Periode zu viel, wenn sie genau auf eine Periodengrenze fiel (z. B. 439,10 € bei 43,91 € Netto-Einsparung: „ab Monat 11“ statt 10). Grund war Gleitkomma in `math.ceil`. `cmd_amort` rechnet jetzt exakt mit `fractions.Fraction`, auch die Tabelle; damit verschwindet auch das „-0,00 €“ beim Break-even. Gefunden hat den Fehler der neue Differenztest.
- Rechner: Eingaben wie `0.30` wurden als 30 gelesen (Faktor 100 bei den Stromkosten); jetzt gelten `0,30`, `0.30` und `1.890,50` einheitlich, ungültige Eingaben werden am Feld gemeldet und sperren „Kopieren“ und „Speichern“ (Gutachten-Befund F07). Gesamtkosten: Schlüssel mit Leerzeichen gingen verloren, unbekannte und doppelte Schlüssel werden jetzt abgelehnt (F08). Nutzwertanalyse: Gewichte müssen größer als 0 sein und zusammen 100 % ergeben, sonst gibt es keine Rangfolge (F09). Alle Zahlen der Rechner erscheinen im deutschen Format (z. B. „9,64 Monate“ statt „9.64“).
- Rechner: „Als Datei speichern“ ersetzte eine vorhandene Datei gleichen Namens still (z. B. eigene Notizen in `amortisation.md`); jetzt fragt die Web-Version: ersetzen, unter anderem Namen speichern oder abbrechen (Gutachten-Befund F04).
- Web-Version, Schreiben: `projektakte.md` stand als „Dokumentation“ in der Liste und wurde beim Öffnen wie eine Projektdokumentation geprüft; die Befunde dazu führten in die Irre. Sie heißt jetzt „Projektakte“ und wird nicht von selbst geprüft. Eine in der Führung festgelegte Datei gilt als Antrag oder Dokumentation, auch wenn ihr Name etwas anderes nahelegt. Neu im Auswahlfeld „Prüfen“: „nicht prüfen“. Ein Wechsel der Prüfart wirkt sofort, bisher erst nach dem nächsten Tastendruck (#51).
- Neu: `verified/` mit der Amortisation in Rattle, mathematisch bewiesen (kleinste deckende Periodenzahl, ohne Überlauf). Der Workflow `verified.yml` prüft die Beweise und vergleicht `wirtschaftlichkeit.py` an 50.000 Zufallsfällen mit der bewiesenen Version.
- Fahrplan: „Anforderungen aus dem Antrag holen“ brach mit einem Programmfehler ab (Gutachten-Befund F06). Die Anforderungen kommen jetzt auch aus Tabellen und nur noch aus Abschnitten zu Zielen und Anforderungen, nicht mehr aus „Alternativen“ oder „Wirtschaftlichkeit“; ein zweiter Klick legt nichts doppelt an. CI: neue Prüfung auf nicht definierte Namen in der Web-Oberfläche (ESLint, nur `no-undef`).
- Export: Fehlt eine Abbildung, auf die das Dokument verweist, nennt `export.sh` jetzt jede fehlende Datei einzeln mit Zeile und Pfad und schreibt nichts, in keinem Format. Bisher brach der PDF-Export ohne Namen ab, DOCX und HTML entstanden mit Lücken (aus Gutachten-Befund F12, #57). Verweise im Referenzstil (`![Text][marke]`) prüft der Vorablauf noch nicht.

- Sicherheit (Red-Team-Befunde M1, M2): Projektakte, Fortschritt und Verlauf schreiben nicht mehr durch Verknüpfungen (Symlinks) aus dem Projektordner heraus; ein präparierter Ordner konnte damit Dateien anderswo überschreiben oder löschen. Claude-Läufe dürfen den Skill-Ordner nicht mehr ändern (`--disallowedTools Edit/Write` auf den Skill), damit eine Prompt-Injection aus Projektunterlagen die Prüfskripte nicht umschreiben kann.
- Prüfungen: Das Profil (Beruf und Kammer) kommt jetzt in jeder Ansicht aus der Projektakte: im geführten Antrag, unter „Schreiben“ und in der Einzelprüfung „Antrag nachrechnen“ (dort vorbelegt und änderbar). Bisher zeigte das Formular für FIAE „höchstens 80 h“, während die Prüfung daneben mit dem Standard FISI rechnete und 70 Stunden als Überschreitung meldete (Gutachten-Befund F05, #49). Jedes Ergebnis nennt das benutzte Profil („Geprüft als: …“). Ohne Angabe gilt der Standard FISI, IHK zu Leipzig. Eine Kammer ohne eigenes Profil wird nur nach der Verordnung geprüft; die Liste „Woran die Prüfer Anträge hier oft beanstanden“ ist dann als Anhaltspunkt der IHK zu Leipzig gekennzeichnet.
- Lokale Version und Desktop-App: Claude-Läufe lesen keine Einstellungsdateien mehr (`--setting-sources ""`): weder die globalen (`~/.claude/settings.json`) noch die des Projektordners, deren Hooks sonst beim ersten Claude-Klick Code aus einem fremden Ordner ausführen konnten, ohne Rückfrage. Läufe nutzen immer den gespeicherten claude.ai-Login. Ein veralteter `apiKeyHelper` in den globalen Einstellungen ließ jeden Lauf endlos hängen. Neu: Anzeige „Mit Deinem Claude verbunden“ bzw. Hinweis zum Anmelden im Block „Mit Claude“, in jedem Modus und unter „Einrichtung“ (Endpunkt `/api/claude/status`, ohne Kosten).
- Dokumentation: `ARCHITECTURE.md` hat jetzt eine Tabelle „Betriebsarten“ (Web, lokaler Server, Desktop-App, iPhone) mit KI-Weg, Datenfluss, Speicherort, Führung, Schreiben und Rechner, Export und Gerätewechsel. `API.md`, `README.md`, `SECURITY.md`, die Anleitungen für Desktop und Bereitstellung und der Text der Release-Notizen verweisen darauf oder stimmen damit überein. Vorher nannten mehrere Dokumente die Web-Version und die Desktop-App „ohne KI“ und die Führung „nur im Web“; beides stimmte nicht mehr (Gutachten-Befund F21, #54).
- CI/CD: Der Release-Workflow `desktop-release.yml` brach auf allen Plattformen mit „GITHUB_TOKEN is required“ ab; `tauri-action` bekommt das Token jetzt. Neuer CI-Job „Desktop app“: `cargo fmt --check` und `cargo clippy -D warnings` für `facharbeit/desktop/src-tauri` bei jedem PR, damit Desktop-Fehler nicht erst beim Release auffallen. `lib.rs` einmal mit `cargo fmt` formatiert.
- Web-Version und iPhone-App: Claude über einen eigenen Endpunkt mit API-Key, einzutragen unter „Deine Dateien“, wahlweise OpenAI-kompatibel (Chat Completions) oder Anthropic (Messages-API). Endpunkt, Key und Modell bleiben auf dem Gerät. Alle Modi und „Mit Claude“ im Fahrplan laufen damit; Claude antwortet nur und ändert keine Dateien. CSP erlaubt dafür `https:` als Verbindungsziel.
- Lokale Version und Desktop-App: Fahrplan wie in der Web-Version, Fortschritt in `.fisi-verlauf/fortschritt.json`, Fakten in `projektakte.md` (neue Endpunkte `/api/guide`, `/api/progress`, `/api/akte`). Beim aktuellen Schritt und in jeder Phase führt ein Block „Mit Claude“ direkt in die passenden Modi.
- Claude-Läufe: Abgelehnte API-Anfragen (z. B. 401) erscheinen als Fehler, stille Wiederholungen der CLI als Statuszeile, statt dass die Oberfläche hängt.
- Desktop-App: `research/quellen.md` fehlte im Paket, der Fahrplan brach mit „Interner Fehler (FileNotFoundError)“ ab.

- Repo verschlankt: Auf GitHub liegen nur noch App-Code, Skill, Tests, CI und die Doku zur App. Arbeitsnotizen, Agenten-Konfiguration (`CLAUDE.md`, `docs/agents/`, `.impeccable/`), `PROJECT.md`, `ROADMAP.md`, `GLOSSARY.md` und vom Probelauf alles außer den Testdaten (Werbevideos, Abbildungen, Prüfergebnisse) sind nur noch lokal; `.gitignore` hält sie draußen.

- Anleitung zum Bauen der iPhone-App mit kostenlosem Apple-Account (`facharbeit/desktop/README.md`, #6).

- Red-Team-Nachprüfung der neuen Teile (Web-Version, Desktop, Bereitstellung): Überschriften-Erkennung im Fahrplan und Editor war bei langen Leerzeichen-Zeilen kubisch (3000 Zeichen: 5 s) und ist jetzt linear; Regel-Kennungen wie `constructor` führen nicht mehr zum Absturz; importierte Verläufe werden gekappt und auf Text geprüft; PDF-Text ist begrenzt; DOCX: Gesamtgrenze für entpackte XML-Teile, tief verschachtelte Dateien ergeben eine Meldung statt eines Absturzes; Skriptausgabe in der Web-Version auf 1 MB je Strom begrenzt; Downloads beim Bauen auf 64 MB begrenzt; nginx mit COOP und Permissions-Policy, fehlende Laufzeitdateien ergeben 404; Compose mit Speicher-, Prozess-Grenze und Healthcheck.

- Fachgespräch üben (#5): Prüferrolle in der lokalen und der Desktop-Version wählbar (fachlich-technisch, wirtschaftlich, kritisch nachhakend, gemischt oder vorschlagen lassen). Nur Texteingabe. Am Ende Punkte und Note nach dem 100-Punkte-Schlüssel der IHK zu Leipzig, ausdrücklich als unverbindliche Übungseinschätzung.

- Web-Version: Ansicht „Antrag geführt“ (#9). Der Projektantrag entsteht Feld für Feld in der Gliederung der Skill-Vorlage; je Feld steht, was hinein gehört, woran die Leipziger Prüfer oft beanstanden und ein ausdrücklich fiktives Beispiel. Zeitplanung als Tabelle mit Live-Summe gegen den Stundenrahmen des Berufs aus der Projektakte. Gespeichert wird als `projektantrag.md`, geprüft mit `check_antrag` nach jeder Pause im Tippen, Download als Markdown. Die Felder liest `antrag_data.py` beim Bauen aus Vorlage, Prüfkatalog und Beispiel 4.
- Fahrplan und Editor: Leere Platzhalter `[[OFFEN]]` landeten alle auf der ersten Fundstelle; jede Fundstelle zählt jetzt einzeln.

- Web-Version: Ansicht „Schreiben“ mit CodeMirror 6 (#9). Befunde von `check_antrag`/`check_doc` erscheinen nach einer Pause im Tippen am Zeilenrand, der Text wird automatisch gespeichert. CodeMirror liegt als vorgebündelte Datei unter `static/vendor/` und läuft im Shadow DOM, damit die strenge CSP bleibt ([ADR 0003](docs/adr/0003-codemirror-vendored-shadow-dom.md)).

- Web-Version: Rechner für Amortisation, Projektkosten, Nutzwertanalyse und Stromkosten mit Reglern und Diagramm (#9). Die Zahlen rechnet weiter `wirtschaftlichkeit.py`; Ergebnis als Tabelle kopier- oder als Datei speicherbar, ohne Verlaufseintrag je Reglerbewegung.

- Desktop-App: KI über die installierte Claude CLI des Nutzers (#8). Fehlt `python3` oder `claude`, bleibt die Web-Version ohne KI. Neuer Server-Schalter `--exit-on-eof`.

### Hinzugefügt
- Desktop-App mit Tauri 2 (`facharbeit/desktop/`): packt die Web-Version für macOS, Windows und Linux, ohne KI. Workflow `desktop-release.yml` baut auf Tag `desktop-v*` unsignierte Installer in einen Release-Entwurf.
- Projektdokumentation: README, PROJECT, ARCHITECTURE, API, DESIGN, ROADMAP, SECURITY, CONTRIBUTING, GLOSSARY, ADR 0001.
- ADR 0002: Web-Kern ohne Build-Schritt, auf eigener Subdomain, neben dem lokalen Server.
- Web-Version ohne KI (noch nicht veröffentlicht): Antrag und Dokumentation prüfen, Wirtschaftlichkeit rechnen, Vorlagen und Nachschlagen laufen ganz im Browser. Dateien und Verlauf bleiben dort und lassen sich löschen. Bauen mit `facharbeit/gui/build_web.py`.
- Führung in der Web-Version: Einstieg „Wo stehst Du?“, Fahrplan mit genau einem nächsten Schritt, neue Phase „Durchführung“, Fristen der IHK zu Leipzig mit Quelle, Checklisten aus `references/checklisten.md`, Befunde gebündelt als Aufgaben mit Vergleich „behoben / noch offen / neu“, Abgleich Antrag gegen Dokumentation zum Selbstabhaken, Projekt als eine Datei herunterladen und laden. Fakten stehen in `projektakte.md`, der Fortschritt getrennt davon.

- Web-Version liest Word (.docx) und PDF: Umwandlung beim Hinzufügen, ganz im Browser. DOCX mit eigenem Umwandler (Standardbibliothek, Pyodide), PDF mit pdf.js 6.5.438 (Download mit Prüfsumme in `build_web.py`). Ein Hinweis nennt, was dabei nicht geprüft wird.

- Bereitstellung der Web-Version vorbereitet (`deploy/web/`): Container mit nginx ohne root, Sicherheits-Header passend zu `build_web.py`, Traefik-Beispiel für `fisi.alex-schneider.dev`. Noch nicht gebaut und nicht ausgerollt.
- Lizenz: FiSi GUI steht jetzt unter der MIT-Lizenz (`LICENSE` im Stammordner). Nutzen, Verändern und Weitergeben sind erlaubt, der Copyright-Vermerk muss erhalten bleiben.
- Tests: Browser-Abläufe mit Playwright (Chromium) unter `facharbeit/gui/tests/browser/`, in der CI als eigener Job. Sie bedienen die Oberfläche wie ein Lernender und vergleichen danach den gespeicherten Endstand mit festen Sollwerten (Editor-Dateiwechsel, Rechner mit `0,30` und `0.30`, Fahrplan-Abgleich, Rechner-Speichern bei vergebenem Namen, Projekt-Sicherung, Projektwechsel in der lokalen Version). Playwright ist nur Dev-Abhängigkeit ([ADR 0005](docs/adr/0005-playwright-browser-tests.md)).

### Geändert
- Checklisten im Fahrplan in einfacher Sprache: Stufen heißen „Pflicht“, „Empfehlung“, „Prüfer achten darauf“ oder „Ablehnungsgrund“, Kürzel wie `[P-A]`, `L-FISI`, `VO § 20` und Dateinamen des Skills werden umschrieben. Der Wortlaut des Skills bleibt die Quelle und steht im Tooltip; ein Test meldet neue Kürzel.
- Die Oberfläche spricht über eine gemeinsame Schnittstelle mit dem lokalen Server oder dem Browser-Kern; die lokale Variante verhält sich wie bisher.
- Design wird auf „Systemwerk" von alex-schneider.dev umgestellt (in Arbeit).

### Sicherheit
- Claude-Zugang (Web und iPhone): Wer nur den Endpunkt änderte und das Key-Feld leer ließ, schickte den gespeicherten API-Key an den neuen Server (Gutachten-Befund F11). Der Key gilt jetzt nur für den Server, für den er eingegeben wurde: Bei einem anderen Server verlangt die App eine neue Eingabe, speichert nichts und sendet nichts. Ändern sich nur Pfad, Schnittstelle oder Modell, bleibt der Key. Weiterleitungen des Endpunkts folgt die App nicht mehr, weil der Key sonst an die neue Adresse mitginge.
- Läufe von Claude Code: nur noch namentlich erlaubte Skripte, Zeitlimit von 60 Minuten, begrenzte Puffer. Abbrechen und Beenden der Oberfläche beenden auch die gestarteten Werkzeuge.
- Unerwartete Ausgaben von Claude Code lassen einen Lauf nicht mehr endlos hängen.
- Verlauf: wird in einem Schritt ersetzt (ein Abbruch beim Schreiben zerstört ihn nicht) und ist nur für den eigenen Benutzer lesbar.
- Server: jede Anfrage bekommt eine Antwort, auch bei kaputtem `Content-Length` oder Token; hängende Verbindungen enden nach 30 Sekunden; strengere Content-Security-Policy.
- Prüfskripte und Markdown-Anzeige: präparierte oder sehr lange Eingaben führen nicht mehr zu Hängern (Details im Changelog des Skills).

### Behoben
- Lokale Version, Projektwechsel: Abgehakte Punkte des Fahrplans aus dem bisherigen Projekt erschienen im neuen Projektordner und wurden dort gespeichert (Gutachten-Befund F03). Nach dem Wechsel kommt der Fortschritt jetzt aus dem neuen Ordner; ein Speichern oder ein Prüfergebnis, das noch zum alten Projekt gehört, wird nicht übernommen und als nicht gespeichert gemeldet.
- Antrag geführt: Das Formular schrieb fremde Anträge um und verlor dabei Text (z. B. den Hinweis auf das fiktive Projekt) und zeigte falsche Stunden (78,5 statt 40 h im Probelauf). Jetzt speichert es nur, wenn es die Datei ohne Verlust wieder aufbauen kann. Sonst bleibt die Datei unverändert, das Formular erklärt es und bietet eine neue Datei an. Die Summe erscheint nur, wenn die Prüfung dieselbe nennt.
- Zahlenfelder: `0.325` wurde als `0325` weitergegeben, die Stromkosten rechneten dann mit 325 €/kWh. Auch `14,025` kam als 14025 an. Oberfläche und Skripte lesen Zahlen jetzt nach derselben Regel.
- Stunden, Seiten und Jahre nehmen die deutsche Schreibweise (`15,5`) an; unmögliche Werte ergeben eine deutsche Meldung statt einer englischen.
- Befunde zeigen den Hinweis im Wortlaut statt interner Kennungen wie `nicht_uebertragbar`.
- Verlauf: Gleichzeitige Läufe überschreiben sich nicht mehr, und ein Prüfergebnis landet auch dann im richtigen Projektordner, wenn der Ordner währenddessen gewechselt wird.
- Verlauf: Sehr große Einträge und Einträge mit Unicode-Zeilentrennern gehen nicht mehr still verloren.
- Schon der erste Klick auf einen Befund springt in der Dateivorschau zur richtigen Zeile.
- Eine Antwort im Gespräch, die mit einem Bindestrich beginnt („- Punkt 1“), wird als Text übergeben und nicht als Option.
- Web-Version: Die Projektsicherung behält auch die Gespräche mit Claude. Einträge, die sich nicht lesen lassen, werden vor dem Ersetzen gezählt; Abbrechen ändert nichts.

## [0.1.0] – 2026-12-16

### Hinzugefügt
- Erster Import der lokalen Oberfläche und des Skills `abschlussarbeit`.
