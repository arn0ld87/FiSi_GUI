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

FiSi GUI gibt es in drei Formen. Zum Ausprobieren reicht die Web-Version.

| | Web-Version | App für Windows und Linux | App für den Mac |
| --- | --- | --- | --- |
| **Start** | [fisi.alex-schneider.dev](https://fisi.alex-schneider.dev) im Browser öffnen | [Release-Seite](https://github.com/arn0ld87/FiSi_GUI/releases) | [Release-Seite](https://github.com/arn0ld87/FiSi_GUI/releases) |
| **Du brauchst** | nur einen Browser | nichts weiter; für KI mit Claude Code und Export: Python ab 3.10 und Claude Code | macOS 26, Apple Silicon, Python ab 3.10 |
| **Prüfen, Schreiben, Rechnen** | ja | ja | ja |
| **KI (freiwillig)** | eigener Endpunkt mit API-Key | Claude Code, sonst eigener Endpunkt | Claude Code |
| **Export als PDF, DOCX, HTML** | nein | nur mit Python und Claude Code | ja |

Der Export braucht immer [Pandoc](https://pandoc.org/installing.html), für PDF zusätzlich [Typst](https://typst.app). Hast du einen älteren Mac oder kein Python, nimm die Web-Version.

Die Apps sind **nicht signiert**, deshalb warnt das Betriebssystem beim ersten Start:

- **Windows:** „Weitere Informationen“, dann „Trotzdem ausführen“.
- **macOS:** App einmal starten, die Meldung schließen, dann in den Systemeinstellungen unter „Datenschutz & Sicherheit“ auf „Dennoch öffnen“.
- **Linux:** `.deb` installieren oder das AppImage ausführbar machen und starten.

Klappt etwas nicht? Die häufigsten Meldungen und was dann hilft, stehen in der [Hilfe](docs/HILFE.md).

## Was es kann

| Phase | Das machst du damit |
| --- | --- |
| **Antrag** | Projektantrag anlegen, geführt ausfüllen und auf offene Stellen, Stundenrahmen und Aufbau prüfen. |
| **Dokumentation** | Formale Vorgaben prüfen, zur betroffenen Textstelle springen, Aufgaben in der Projektakte festhalten. |
| **Abgabe** | Wirtschaftlichkeit belegen (Kosten, Nutzwert, Amortisation, TCO, Stromverbrauch). Der Export als PDF, DOCX oder HTML läuft in den Apps, nicht in der Web-Version. |
| **Fachgespräch** | Mit optionaler KI Rückfragen üben. Vorlagen und Nachschlagetexte gibt es auch ohne KI. |

Dazu kommt:

- **Vier Fachrichtungen:** FiSi, FIAE, FIDP und FIDV, mit dem jeweils geltenden Stundenrahmen.
- **Projektakte:** eine Datei, in der Entscheidungen, Zahlen und offene Punkte stehen, damit Antrag und Doku sich nicht widersprechen.
- **Gegengeprüfte Rechnung:** Ab welcher Periode sich das Projekt rechnet, vergleicht die CI mit einer [maschinell bewiesenen](#mathematisch-bewiesen) zweiten Fassung.

Was in welcher Form geht, steht genau in der Tabelle [Betriebsarten](ARCHITECTURE.md#betriebsarten). FiSi GUI ist die Oberfläche für den [Skill `abschlussarbeit`](facharbeit/abschlussarbeit/README.md), der sich auch ohne Oberfläche mit Claude Code nutzen lässt.

## Grenzen

- **Kammer:** Du legst sie selbst fest, das Programm rät sie nicht. Für FiSi kennt es die öffentlichen Vorgaben und Prüfungsordnungen von [17 Kammern](facharbeit/abschlussarbeit/profiles/README.md) (Stand 26.12.2026) und benutzt nur die deiner Kammer. KI-Prüfberichte zur Dokumentation gewichten Befunde nach dem Bewertungsraster deiner Kammer, soweit sie eines veröffentlicht, sonst nach dem Muster von BIBB und DIHK. Eine Note sagen sie nicht voraus. Termine im Fahrplan und ein Katalog häufiger Beanstandungen sind nur für Leipzig hinterlegt. Mit „Andere Kammer“ ist nur die Ausbildungsverordnung verbindlich; alle übrigen Hinweise sind dann eigene Empfehlungen des Programms.
- **Erfahrungswerte:** Was Prüfer oft bemängeln, ist bisher nur für FiSi in Leipzig belegt. Ob ein Antrag genehmigt wird, entscheidet der Ausschuss.
- **Form:** Geprüft wird nur ein Teil der Vorgaben. Schriftgröße, Zeilenabstand, Angaben auf dem Deckblatt, Glossar, Zahl und Nummern der Anlagen und die KI-Kennzeichnung musst du selbst abhaken. Die Seitenzahl schätzt „Dokument prüfen“ aus den Wörtern, meist zu niedrig, und vergleicht sie nur mit Grenzen, die du einträgst. Es zählt die exportierte PDF.
- **Inhalt:** Das Programm prüft Aufbau, Zahlen und Widersprüche. Ob dein Projekt fachlich trägt, beurteilt es nicht.
- **Export:** PDF, DOCX und HTML gibt es in der Mac-App und in der App für Windows und Linux, dort nur mit Python und Claude Code. Die Web-Version exportiert nicht; einzelne Dateien lassen sich dort herunterladen.

Deine Kammer macht etwas anders? [Sag es mir](https://github.com/arn0ld87/FiSi_GUI/issues/new/choose), am liebsten mit der Fundstelle. Besonders gespannt bin ich auf FIAE, FIDP und FIDV.

## Datenschutz

- **Ohne KI** verlässt nichts dein Gerät. Die Mac-App legt den Verlauf im Projektordner ab, die Web-Version im Browser. Die App für Windows und Linux nutzt mit Claude Code den Projektordner, sonst ihren eigenen Browser-Speicher.
- **Mit KI über einen eigenen Endpunkt** gehen die gewählte Datei und die Projektakte an den Endpunkt, den du selbst einträgst. Die Zugangsdaten liegen im Browser (`localStorage`) und lassen sich dort löschen.
- **Mit Claude Code** (in den Apps) gehen die Inhalte an den Anbieter, den Claude Code nutzt.

Die Übersicht je Form steht unter [Betriebsarten](ARCHITECTURE.md#betriebsarten), der genaue Datenfluss in [SECURITY.md](SECURITY.md) und [ADR 0004](docs/adr/0004-claude-api-own-endpoint.md).

## Mathematisch bewiesen

Eine falsche Zahl in der Wirtschaftlichkeitsbetrachtung fällt spätestens im Fachgespräch auf. Deshalb steht die Amortisationsrechnung in [`verified/`](verified/README.md) ein zweites Mal, in der Sprache [Rattle](https://github.com/anthropics/rattle) und mit maschinell geprüftem Beweis: Für jede Eingabe ist das Ergebnis die kleinste Zahl von Perioden, deren Netto-Einsparung die Investition deckt, und die Rechnung läuft nicht über.

Die CI vergleicht bei jeder Änderung die Python-Rechnung mit der bewiesenen Version, an 50.000 Zufallsfällen. Dieser Vergleich hat einen Rundungsfehler gefunden: Fiel die Amortisation genau auf eine Periodengrenze, nannte das Programm oft eine Periode zu viel. Inzwischen rechnet es exakt.

Bewiesen ist nur die Regel für die Periode, und zwar in der Rattle-Fassung. Das Programm rechnet in Python und wird dagegen getestet. Die angezeigte Dauer („9,64 Monate“) gehört nicht zum Vergleich. Alles andere ist mit normalen Tests abgesichert; die Einzelheiten stehen in [`verified/README.md`](verified/README.md).

## Für Entwickler

### Aus dem Quelltext starten

Die beiden Apps starten im Hintergrund einen lokalen Python-Server. Zum Entwickeln startest du ihn direkt; die Oberfläche öffnet sich dann im Browser. Du brauchst Python 3.10 oder neuer, sonst nichts. Im Stammordner des Repos:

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

Der Probelauf enthält absichtlich offene Stellen, und du arbeitest an einer Kopie. Beenden mit Strg+C. Optionen stehen in [facharbeit/gui](facharbeit/gui/README.md).

### Web-Version bauen

```bash
python3 facharbeit/gui/build_web.py --serve 8080
```

Danach `http://localhost:8080` öffnen. Wie du sie auf einem eigenen Server bereitstellst, steht in [deploy/web](deploy/web/README.md).

### Tests und Dokumente

Der lokale Server und die Web-Version teilen sich die Prüfskripte; die CI vergleicht ihre Ergebnisse am Probelauf. Die Tests nutzen ein nachgebautes `claude` und brauchen keinen API-Zugriff.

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
| Lokaler Server und Oberfläche | [facharbeit/gui](facharbeit/gui/README.md) |
| App für Windows und Linux bauen | [facharbeit/desktop](facharbeit/desktop/README.md) |
| Mac-App bauen | [facharbeit/mac](facharbeit/mac/README.md) |
| Änderungen | [CHANGELOG.md](CHANGELOG.md) |
| CI | [GitHub Actions](https://github.com/arn0ld87/FiSi_GUI/actions) |

## Mitmachen

Fehler und Abweichungen deiner Kammer nimmt das [Issue-Formular](https://github.com/arn0ld87/FiSi_GUI/issues/new/choose) auf. Wer Code beitragen will, liest [CONTRIBUTING.md](CONTRIBUTING.md); für den Umgang miteinander gilt der [Verhaltenskodex](CODE_OF_CONDUCT.md). Sicherheitslücken bitte nicht als Issue, sondern wie in [SECURITY.md](SECURITY.md) beschrieben.

## Lizenz

FiSi GUI steht unter der [MIT-Lizenz](LICENSE): Du darfst es nutzen, verändern und weitergeben, solange der Copyright-Vermerk erhalten bleibt. Der eingebundene [Skill steht ebenfalls unter MIT](facharbeit/abschlussarbeit/LICENSE); die mitgelieferten Schriften Archivo und Geist Mono unter SIL OFL 1.1, der Editor CodeMirror unter MIT. Alle fremden Komponenten, auch Pyodide und pdf.js in der Web-Version, stehen mit Lizenz in [THIRD_PARTY.md](THIRD_PARTY.md).
