# FiSi GUI

![FiSi GUI im Systemwerk-Design: Projektantrag und Doku prüfen. Die Arbeit bleibt deine.](docs/readme/fisi-gui-hero.svg)

FiSi GUI begleitet dich durch das Abschlussprojekt als Fachinformatiker: vom Projektantrag über die Dokumentation bis zum Fachgespräch. Es prüft Antrag und Doku gegen die Vorgaben, rechnet die Wirtschaftlichkeit durch und sagt dir, was noch offen ist. Die Arbeit schreibst du selbst.

Alle Prüfungen und Rechner laufen auf deinem Gerät, **ohne KI, ohne API-Key und ohne Konto**. Eine KI brauchst du nur, wenn du das Fachgespräch üben oder Rückfragen zu deinem Text stellen willst.

[Herunterladen](#loslegen) · [Was es kann](#was-es-kann) · [Grenzen](#grenzen) · [Datenschutz](#datenschutz) · [Fehler melden](https://github.com/arn0ld87/FiSi_GUI/issues/new/choose)

> [!WARNING]
> **Frühes Stadium.** Das Programm hat Fehler, und genau die suche ich. Verlass dich bei deiner echten Abgabe noch nicht darauf.
>
> **Kein Befund heißt nicht bestanden.** FiSi GUI zeigt, was geprüft wurde und was offenbleibt. Die fachliche Bewertung bleibt bei dir und beim Prüfungsausschuss. Das Projekt ist kein Angebot der IHK.

## So sieht es aus

Die Bilder zeigen die Web-Version mit dem frei erfundenen Probelauf-Projekt.

![Fahrplan: der nächste Schritt „Antrag prüfen lassen“, darunter Termine und Checkliste, rechts die Vorschau des Projektantrags](docs/readme/screenshot-fahrplan.png)

Der Fahrplan nennt immer den nächsten Schritt, dazu Termine und Checkliste.

![Dokument prüfen: 135 Befunde an der Projektdokumentation, jeder mit Zeilennummer, rechts die Vorschau der Datei](docs/readme/screenshot-dokument-pruefen.png)

Die Prüfung läuft im Browser und nennt jeden Befund mit Zeile.

![Rechner Amortisation: Investition, Einsparung und Zusatzkosten als Regler, darunter Diagramm, Amortisationsdauer und Tabelle](docs/readme/screenshot-rechner.png)

Die Rechner zeigen Formel, Ergebnis und Tabelle zum Übernehmen in die Doku.

## Loslegen

Es gibt drei Wege. Für den Anfang reicht der erste.

### 1. App herunterladen

Unter [Releases](https://github.com/arn0ld87/FiSi_GUI/releases) liegen Installer für macOS (Apple Silicon), Windows und Linux. Die App enthält die Web-Version: Prüfungen und Rechner laufen ohne Python und ohne Einrichtung. Sind Python und die Claude CLI installiert, startet sie von selbst den lokalen Server; dann stehen auch KI und Export bereit.

Die Installer sind **nicht signiert**, deshalb warnt das Betriebssystem beim ersten Start:

- **Windows:** „Weitere Informationen“, dann „Trotzdem ausführen“.
- **macOS:** App einmal starten, die Meldung schließen, dann in den Systemeinstellungen unter „Datenschutz & Sicherheit“ auf „Dennoch öffnen“.
- **Linux:** `.deb` installieren oder das AppImage ausführbar machen und starten.

### 2. Aus dem Quelltext starten

Du brauchst Python 3.11 oder neuer, sonst nichts. Im Stammordner des Repos:

```bash
demo="$(mktemp -d)"
cp -R facharbeit/probelauf-8021x/. "$demo/"
python3 facharbeit/gui/fisi-gui.py --project "$demo"
```

Unter Windows in PowerShell:

```powershell
$demo = Join-Path $env:TEMP ([guid]::NewGuid())
New-Item -ItemType Directory $demo | Out-Null
Copy-Item -Recurse facharbeit/probelauf-8021x/* $demo
py facharbeit/gui/fisi-gui.py --project $demo
```

Der Browser öffnet sich von selbst. Wähle den Projektantrag aus dem Probelauf und starte „Antrag prüfen“. Der Probelauf enthält absichtlich offene Stellen, und du arbeitest an einer Kopie. Beenden mit Strg+C.

Für dein eigenes Projekt gibst du bei `--project` einfach deinen Ordner an.

### 3. Web-Version selbst bauen

Die Oberfläche läuft auch ganz im Browser; die Prüfskripte laufen dort mit Pyodide.

```bash
python3 facharbeit/gui/build_web.py --serve 8080
```

Danach `http://localhost:8080` öffnen. Wie du sie auf einem eigenen Server bereitstellst, steht in [deploy/web](deploy/web/README.md).

Klappt etwas nicht? Die häufigsten Meldungen und was dann hilft, stehen in der [Hilfe](docs/HILFE.md).

## Was es kann

| Phase | Das machst du damit |
| --- | --- |
| **Antrag** | Projektantrag anlegen, geführt ausfüllen und auf offene Stellen, Stundenrahmen und Aufbau prüfen. |
| **Dokumentation** | Formale Vorgaben prüfen, zur betroffenen Textstelle springen, Aufgaben in der Projektakte festhalten. |
| **Abgabe** | Wirtschaftlichkeit belegen (Kosten, Nutzwert, Amortisation, TCO, Stromverbrauch). Der Export als PDF, DOCX oder HTML läuft mit dem lokalen Server, nicht in der reinen Web-Version. |
| **Fachgespräch** | Mit optionaler KI Rückfragen üben. Vorlagen und Nachschlagetexte gibt es auch ohne KI. |

Dazu kommt:

- **Vier Fachrichtungen:** FiSi, FIAE, FIDP und FIDV, mit dem jeweils geltenden Stundenrahmen.
- **Projektakte:** eine Datei, in der Entscheidungen, Zahlen und offene Punkte stehen, damit Antrag und Doku sich nicht widersprechen.
- **Bewiesene Rechnung:** Die Amortisation ist [maschinell bewiesen](#mathematisch-bewiesen), nicht nur getestet.

Was in welcher Variante geht (lokal, Web, Desktop, iPhone), steht in der Tabelle [Betriebsarten](ARCHITECTURE.md#betriebsarten). FiSi GUI ist die Oberfläche für den [Skill `abschlussarbeit`](facharbeit/abschlussarbeit/README.md), der sich auch ohne Oberfläche mit Claude Code nutzen lässt.

## Grenzen

- **Kammer:** Ausgelegt ist das Programm auf die IHK zu Leipzig. Für FiSi kennt die KI-Unterstützung außerdem die öffentlichen Vorgaben von [16 weiteren Kammern](facharbeit/abschlussarbeit/profiles/README.md) (Stand 25.12.2026). KI-Prüfberichte zur Dokumentation gewichten Befunde nach dem Bewertungsraster deiner Kammer, soweit sie eines veröffentlicht, sonst nach dem Muster von BIBB und DIHK. Eine Note sagen sie nicht voraus. Fristen, Checklisten und der geführte Antrag folgen weiter Leipzig. Für alle übrigen Kammern prüft das Programm nur nach der Ausbildungsverordnung.
- **Erfahrungswerte:** Was Prüfer oft bemängeln, ist bisher nur für FiSi belegt.
- **Inhalt:** Das Programm prüft Form, Aufbau, Zahlen und Widersprüche. Ob dein Projekt fachlich trägt, beurteilt es nicht.
- **Export:** PDF, DOCX und HTML gibt es nur mit dem lokalen Server: beim Start aus dem Quelltext und in der Desktop-App, wenn dort Python und die Claude CLI installiert sind. Nötig ist Pandoc, für das PDF zusätzlich Typst. Die reine Web-Version und die App ohne lokalen Server exportieren nicht; einzelne Dateien lassen sich dort herunterladen.

Deine Kammer macht etwas anders? [Sag es mir](https://github.com/arn0ld87/FiSi_GUI/issues/new/choose), am liebsten mit der Fundstelle. Besonders gespannt bin ich auf FIAE, FIDP und FIDV.

## Datenschutz

- **Ohne KI** verlässt nichts dein Gerät. Die lokale Variante legt den Verlauf im Projektordner ab, die Web-Version im Browser.
- **Mit KI in der Web-Version** gehen die gewählte Datei und die Projektakte an den Endpunkt, den du selbst einträgst. Die Zugangsdaten liegen im Browser (`localStorage`) und lassen sich dort löschen.
- **Mit der Claude CLI** (lokale Variante, Desktop-App mit lokalem Server) gehen die Inhalte an den Anbieter, den Claude Code nutzt.

Die Übersicht je Variante steht unter [Betriebsarten](ARCHITECTURE.md#betriebsarten), der genaue Datenfluss in [SECURITY.md](SECURITY.md) und [ADR 0004](docs/adr/0004-claude-api-own-endpoint.md).

## Mathematisch bewiesen

Eine falsche Zahl in der Wirtschaftlichkeitsbetrachtung fällt spätestens im Fachgespräch auf. Deshalb steht die Amortisationsrechnung in [`verified/`](verified/README.md) ein zweites Mal, in der Sprache [Rattle](https://github.com/anthropics/rattle) und mit maschinell geprüftem Beweis: Für jede Eingabe ist das Ergebnis die kleinste Zahl von Perioden, deren Netto-Einsparung die Investition deckt, und die Rechnung läuft nicht über.

Die CI vergleicht bei jeder Änderung die Python-Rechnung mit der bewiesenen Version, an 50.000 Zufallsfällen. Dieser Vergleich hat einen Rundungsfehler gefunden: Fiel die Amortisation genau auf eine Periodengrenze, nannte das Programm oft eine Periode zu viel. Inzwischen rechnet es exakt.

Bewiesen ist nur die Amortisation. Alles andere ist mit normalen Tests abgesichert; die Einzelheiten stehen in [`verified/README.md`](verified/README.md).

## Für Entwickler

Die lokale Variante und die Web-Version teilen sich die Prüfskripte; die CI vergleicht ihre Ergebnisse am Probelauf. Die Tests nutzen ein nachgebautes `claude` und brauchen keinen API-Zugriff.

```bash
python3 facharbeit/gui/tests/test_gui.py
```

| Thema | Wo |
| --- | --- |
| Aufbau und Betriebsarten | [ARCHITECTURE.md](ARCHITECTURE.md) |
| Schnittstelle des lokalen Servers | [API.md](API.md) |
| Entscheidungen (ADR) | [docs/adr](docs/adr/README.md) |
| Begriffe | [CONTEXT.md](CONTEXT.md) |
| Tests | [docs/TESTING.md](docs/TESTING.md) |
| Gestaltung | [DESIGN.md](DESIGN.md) |
| Lokale Bedienung | [facharbeit/gui](facharbeit/gui/README.md) |
| Desktop-App und iPhone bauen | [facharbeit/desktop](facharbeit/desktop/README.md) |
| Änderungen | [CHANGELOG.md](CHANGELOG.md) |
| CI | [GitHub Actions](https://github.com/arn0ld87/FiSi_GUI/actions) |

## Mitmachen

Fehler und Abweichungen deiner Kammer nimmt das [Issue-Formular](https://github.com/arn0ld87/FiSi_GUI/issues/new/choose) auf. Wer Code beitragen will, liest [CONTRIBUTING.md](CONTRIBUTING.md); für den Umgang miteinander gilt der [Verhaltenskodex](CODE_OF_CONDUCT.md). Sicherheitslücken bitte nicht als Issue, sondern wie in [SECURITY.md](SECURITY.md) beschrieben.

## Lizenz

FiSi GUI steht unter der [MIT-Lizenz](LICENSE): Du darfst es nutzen, verändern und weitergeben, solange der Copyright-Vermerk erhalten bleibt. Der eingebundene [Skill steht ebenfalls unter MIT](facharbeit/abschlussarbeit/LICENSE); die mitgelieferten Schriften Archivo und Geist Mono unter SIL OFL 1.1, der Editor CodeMirror unter MIT. Alle fremden Komponenten, auch Pyodide und pdf.js in der Web-Version, stehen mit Lizenz in [THIRD_PARTY.md](THIRD_PARTY.md).
