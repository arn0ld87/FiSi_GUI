# FiSi GUI

**Projektantrag und Projektdokumentation prüfen, ohne die Arbeit an eine KI abzugeben.**

FiSi GUI ist eine Oberfläche für den Skill [`abschlussarbeit`](facharbeit/abschlussarbeit/README.md). Sie richtet sich an angehende Fachinformatiker:innen für Systemintegration, mit der IHK zu Leipzig als erstem Schwerpunkt. Die Anwendung führt vom Antrag über Dokumentation und Abgabe bis zum Fachgespräch. Sie ist kein Angebot der IHK und ersetzt weder deren Vorgaben noch eine fachliche Prüfung.

> „Kein Befund“ heißt nicht „bestanden“. Die Oberfläche zeigt, welche Regeln geprüft wurden und was offenbleibt.

## In zwei Minuten ausprobieren

Im Stammordner des Repos. Du brauchst Python 3.11 oder neuer, aber **keinen API-Key und kein Claude Code** für den ersten Prüflauf:

```bash
demo="$(mktemp -d)"
cp -R facharbeit/probelauf-8021x/. "$demo/"
python3 facharbeit/gui/fisi-gui.py --project "$demo"
```

Der Browser öffnet sich automatisch. Wähle den Projektantrag aus dem **fiktiven Probelauf** und starte „Antrag prüfen“. Der Probelauf enthält absichtlich offene Stellen. Du arbeitest an einer Kopie, nicht an den Beispieldateien im Repo. Beenden mit Strg+C.

## Was die Oberfläche macht

- **Antrag und Doku prüfen:** Beim Antrag etwa Platzhalter und Stundenrahmen, bei der Doku formale Vorgaben. Die Befunde führen zur passenden Textstelle, wenn eine Zeile zugeordnet werden kann.
- **Projektakte führen:** Aufgaben, offene Punkte und Fortschritt entlang der Projektphasen festhalten.
- **Wirtschaftlichkeit rechnen:** Amortisation, Kosten, Nutzwert, TCO und Stromverbrauch nachvollziehen.
- **Vorlagen nutzen und Fachgespräch üben:** Vorlagen in das eigene Projekt übernehmen und optionale KI-Modi für Feedback oder Gesprächstraining nutzen. Lokaler Export benötigt je nach Format zusätzliche Programme wie Pandoc oder Typst.

## Was bereits im Repo steckt

| Variante | Stand |
| --- | --- |
| **Lokal** | Python-Server und Browser-Oberfläche. Die Grundfunktionen laufen ohne Zusatzpakete. KI-Modi setzen ein installiertes und angemeldetes Claude Code voraus. |
| **Web** | Statisch baubar. Die Prüfskripte laufen mit Pyodide im Browser. Optional lässt sich ein eigener HTTPS-Endpunkt für eine OpenAI-kompatible API oder die Anthropic Messages API eintragen. |
| **Desktop** | Tauri-Projekt und Build-Workflow für macOS, Windows und Linux vorhanden. [Build-Anleitung](facharbeit/desktop/README.md) und [öffentliche Downloads, sofern veröffentlicht](https://github.com/arn0ld87/FiSi_GUI/releases). |
| **iPhone** | Anleitung für Installation und Test auf dem eigenen Gerät vorhanden; keine App-Store-Veröffentlichung. |

Web-Build lokal ansehen:

```bash
python3 facharbeit/gui/build_web.py --serve 8080
```

## Wo die Daten bleiben

Ohne KI laufen die Prüfungen lokal auf deinem Rechner bzw. im Browser. Die lokale Oberfläche legt den Verlauf im Projektordner ab. In der Web-Version bleiben Dateien und Verlauf im Browser. **Wenn du Web-KI nutzt, gehen die ausgewählte Datei und die Projektakte an den von dir eingetragenen Anbieter.** Die Web-Version speichert dessen API-Einstellungen im Browser (`localStorage`); sie lassen sich wieder löschen. Für die genaue Anbieterwahl und den Datenfluss siehe [ADR 0004](docs/adr/0004-claude-api-own-endpoint.md).

## Technik und Tests

Die lokale Python-Variante und die Web-Version teilen sich die Prüfskripte. Die CI vergleicht ihre Ergebnisse am fiktiven Probelauf. Lokale GUI-Tests nutzen ein Fake-`claude` und brauchen keinen echten API-Zugriff.

```bash
python3 facharbeit/gui/tests/test_gui.py
```

[GitHub Actions](https://github.com/arn0ld87/FiSi_GUI/actions) · [Architektur](ARCHITECTURE.md) · [API](API.md) · [Design](DESIGN.md) · [Sicherheit](SECURITY.md) · [Änderungen](CHANGELOG.md) · [Mitwirken](CONTRIBUTING.md)

Weitere Anleitungen: [Lokale Bedienung](facharbeit/gui/README.md) · [Web-Deployment](deploy/web/README.md) · [Tauri und iPhone](facharbeit/desktop/README.md)

## Lizenz

Für die Oberfläche ist noch keine Lizenz festgelegt. Der eingebundene [Skill steht unter MIT](facharbeit/abschlussarbeit/LICENSE); die mitgelieferten Schriften Archivo und Geist Mono unter SIL OFL 1.1.
