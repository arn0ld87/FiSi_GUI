# FiSi GUI

![FiSi GUI im Systemwerk-Design: Projektantrag und Doku prüfen. Die Arbeit bleibt deine.](docs/readme/fisi-gui-hero.svg)

Ich baue ein Programm, das Fachinformatikern in der Ausbildung beim Abschlussprojekt hilft. Es prüft Antrag und Doku, rechnet die Wirtschaftlichkeit durch und übt mit dir das Fachgespräch. Läuft lokal, nur fürs Üben brauchst du eine KI. Die Kernfunktionen laufen **ohne API-Key und ohne Claude Code**.

Gebaut für FiSi, inzwischen sind alle vier Fachrichtungen drin: FiSi, FIAE, FIDP und FIDV. Die Formalien sind bisher auf die IHK Leipzig ausgelegt, und was Prüfer oft bemängeln, ist bisher nur für FiSi belegt. Andere Kammer? Schreib mir, was bei euch abweicht. Besonders gespannt bin ich auf FIAE, FIDP und FIDV. Das Projekt ist kein Angebot der IHK.

[Probelauf starten](#schnellstart) · [Funktionen ansehen](#projektablauf) · [Datenfluss prüfen](SECURITY.md) · [CI-Status](https://github.com/arn0ld87/FiSi_GUI/actions/workflows/ci.yml)

> [!WARNING]
> **Sehr frühes Stadium.** Das Ding wird Fehler haben, und genau die suche ich. Fehler bitte als Issue melden. Verlass dich bei deiner echten Abgabe noch nicht drauf.
>
> **Kein Befund heißt nicht bestanden.** FiSi GUI zeigt, was geprüft wurde und was offenbleibt. Die fachliche Bewertung bleibt bei dir und der prüfenden Stelle.

## Schnellstart

**Erster Test: der fiktive 802.1X-Probelauf.** Im Stammordner des Repos mit Python 3.11 oder neuer:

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

Der Browser öffnet sich automatisch. Wähle den Projektantrag aus dem **fiktiven Probelauf** und starte „Antrag prüfen“. Der Probelauf enthält absichtlich offene Stellen. Du arbeitest an einer Kopie, nicht an den Beispieldateien im Repo. Beenden mit Strg+C.

## Projektablauf

| Phase | Das kannst du damit machen |
| --- | --- |
| **01 · Antrag** | Projektantrag anlegen und offene Stellen, Stundenrahmen und Aufbau prüfen. |
| **02 · Dokumentation** | Formale Vorgaben prüfen, zur betroffenen Textstelle springen und Aufgaben in der Projektakte festhalten. |
| **03 · Abgabe** | Wirtschaftlichkeit mit Kosten, Nutzwert, Amortisation, TCO und Stromverbrauch belegen; die Amortisation ist [mathematisch bewiesen](#mathematisch-bewiesen). Lokal je nach Format mit Pandoc oder Typst exportieren. |
| **04 · Fachgespräch** | Mit optionaler KI Rückfragen üben. Vorlagen und Referenzen gibt’s auch ohne KI. |

FiSi GUI ist die Oberfläche für den [Skill `abschlussarbeit`](facharbeit/abschlussarbeit/README.md). Die Projektunterlagen bleiben deine Arbeit; das Werkzeug markiert Befunde und offene Aufgaben.

## Plattformen

| Variante | Stand |
| --- | --- |
| **Lokal** | Python-Server und Browser-Oberfläche. Die Grundfunktionen laufen ohne Zusatzpakete. KI-Modi setzen ein installiertes und angemeldetes Claude Code voraus. |
| **Web** | Statisch baubar. Die Prüfskripte laufen mit Pyodide im Browser. Optional lässt sich ein eigener HTTPS-Endpunkt für eine OpenAI-kompatible API oder die Anthropic Messages API eintragen. |
| **Desktop** | Tauri-Projekt und Build-Workflow für macOS, Windows und Linux vorhanden. [Build-Anleitung](facharbeit/desktop/README.md) und [öffentliche Downloads, sofern veröffentlicht](https://github.com/arn0ld87/FiSi_GUI/releases). |
| **iPhone** | Anleitung für Installation und Test auf dem eigenen Gerät vorhanden; keine App-Store-Veröffentlichung. |

Was in welcher Variante geht (KI, Führung, Schreiben, Export, Speicherort), steht in der Tabelle [Betriebsarten](ARCHITECTURE.md#betriebsarten).

Web-Build lokal ansehen:

```bash
python3 facharbeit/gui/build_web.py --serve 8080
```

## Mathematisch bewiesen

Eine falsche Zahl in der Wirtschaftlichkeitsbetrachtung fällt spätestens im Fachgespräch auf. Deshalb steht die Amortisationsrechnung in [`verified/`](verified/README.md) ein zweites Mal, in der Sprache [Rattle](https://github.com/anthropics/rattle) mit **maschinell geprüftem Beweis**. Der Beweis zeigt: Für jede Eingabe ist das Ergebnis die kleinste Zahl von Perioden, deren Netto-Einsparung die Investition deckt, und die Rechnung läuft nicht über.

Die CI vergleicht bei jeder Änderung die Python-Rechnung des Tools mit der bewiesenen Version, jeweils an 50.000 Zufallsfällen. Dieser Vergleich hat einen Rundungsfehler gefunden: Fiel die Amortisation genau auf eine Periodengrenze, nannte das Tool oft eine Periode zu viel. Inzwischen rechnet es exakt.

Bewiesen ist nur die Amortisation. Die übrigen Rechnungen und alle Prüfungen von Antrag und Doku sind mit normalen Tests abgesichert. Was genau bewiesen ist und was nicht, steht in [`verified/README.md`](verified/README.md).

## Datenschutz

Ohne KI laufen die Prüfungen lokal auf deinem Rechner bzw. im Browser. Die lokale Oberfläche legt den Verlauf im Projektordner ab. In der Web-Version bleiben Dateien und Verlauf im Browser. **Wenn du Web-KI nutzt, gehen die ausgewählte Datei und die Projektakte an den von dir eingetragenen Endpunkt.** Mit der Claude CLI (lokale Oberfläche, Desktop-App mit lokalem Server) gehen die Inhalte an den Anbieter, den Claude Code nutzt. Die Web-Version speichert die API-Einstellungen im Browser (`localStorage`); sie lassen sich wieder löschen. Die Übersicht je Variante steht in der Tabelle [Betriebsarten](ARCHITECTURE.md#betriebsarten). Für die genaue Anbieterwahl und den Datenfluss siehe [ADR 0004](docs/adr/0004-claude-api-own-endpoint.md).

## Technik und CI

Die lokale Python-Variante und die Web-Version teilen sich die Prüfskripte. Die CI vergleicht ihre Ergebnisse am fiktiven Probelauf. Der Workflow [`verified.yml`](.github/workflows/verified.yml) prüft die Beweise in `verified/` und vergleicht die Amortisation mit der bewiesenen Version. Lokale GUI-Tests nutzen ein Fake-`claude` und brauchen keinen echten API-Zugriff.

```bash
python3 facharbeit/gui/tests/test_gui.py
```

[GitHub Actions](https://github.com/arn0ld87/FiSi_GUI/actions) · [Architektur](ARCHITECTURE.md) · [API](API.md) · [Design](DESIGN.md) · [Sicherheit](SECURITY.md) · [Änderungen](CHANGELOG.md) · [Mitwirken](CONTRIBUTING.md)

Weitere Anleitungen: [Lokale Bedienung](facharbeit/gui/README.md) · [Web-Deployment](deploy/web/README.md) · [Tauri und iPhone](facharbeit/desktop/README.md)

## Lizenz

FiSi GUI steht unter der [MIT-Lizenz](LICENSE): Du darfst es nutzen, verändern und weitergeben, solange der Copyright-Vermerk erhalten bleibt. Der eingebundene [Skill steht ebenfalls unter MIT](facharbeit/abschlussarbeit/LICENSE); die mitgelieferten Schriften Archivo und Geist Mono unter SIL OFL 1.1, der Editor CodeMirror unter MIT. Deren Lizenztexte liegen bei den jeweiligen Dateien.
