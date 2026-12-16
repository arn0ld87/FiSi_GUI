# Projektakte

> Arbeitsgrundlage für den Skill und den Prüfling. Jede Information mit Status:
> **BELEGT** (Nachweis vorhanden, Ort angeben) · **ANGABE** (vom Prüfling gesagt, noch ohne Nachweis) · **OFFEN** (fehlt)
> Diese Datei wird nicht abgegeben.

## Rahmen

| Feld | Wert | Status |
|---|---|---|
| Art der Arbeit (A/B/C/D) | A – schulische Facharbeit (Fachinformatiker Systemintegration). Falls die Lehrkraft sie als Lernfeldarbeit anlegt: D | ANGABE |
| Titel / Thema | Containerisierung eines selbst gehosteten Anwendungsstacks mit Docker Compose – Vergleich mit manueller Installation auf einem Ubuntu-Host | OFFEN (Titelvorschlag, noch nicht abgestimmt) |
| Prüfling, Ausbildungsform (Ausbildung/Umschulung), Ausbildungsjahr | Alex Schneider, Umschüler Fachinformatiker Systemintegration, BFW Leipzig, Abschluss 2027 | ANGABE |
| Zuständige Stelle (IHK zu Leipzig / Schule / Bildungsträger) | Berufsschule (Lehrkraft und Klasse noch offen) | OFFEN |
| Prüfungstermin / Abgabefrist | Ende November 2026, angenommen 30.11.2026 | ANGABE |
| Umfang (Stunden, Seiten) laut Vorgabe | 12 Seiten (Zählweise von Deckblatt, Inhaltsverzeichnis, Anhang und Quellen noch zu klären) | ANGABE |
| Spezielle Vorgaben (Merkblatt, Lehrkraft, Formatvorlage) | keine bekannt | OFFEN |
| Regeln zur KI-Nutzung (Quelle) | keine belastbare Vorgabe gefunden (Schulvorgaben nicht öffentlich); bei der Lehrkraft erfragen, im Zweifel transparent offenlegen | OFFEN |
| Ausgabeformat | vermutlich PDF; Formatvorlage der Schule abwarten | OFFEN |

## Betrieb und Auftrag

| Feld | Wert | Status |
|---|---|---|
| Betrieb / Abteilung (ggf. anonymisiert) | eigener Homelab-Server (Ubuntu, Dell PowerEdge), Nutzung privat und für das Lernspiel „Terminal-Missionen" | ANGABE |
| Auftraggeber (Rolle) | selbstständige Durchführung als Teil der Facharbeit, betreut durch die Lehrkraft | ANGABE |
| Ausgangsproblem (mit Zahlen) | Dienste eines Self-hosted-Stacks waren manuell auf dem Host installiert; Update- und Neuaufbauaufwand sowie Wiederherstellbarkeit waren nicht dokumentiert | OFFEN (Zahlen fehlen) |
| Ziel (messbar) | Vergleich von Deployment-Aufwand, Ressourcenverbrauch und Wiederherstellbarkeit zwischen manueller Installation und Compose-Betrieb auf demselben Host | ANGABE (aus dem Leitfragenvorschlag) |
| Abgrenzung | ein Anwendungsstack, ein Host, Linux; keine Windows-Container, keine集群-Orchestrierung, keine Verteilung über mehrere Hosts | ANGABE (Vorschlag) |

## Systeme und Umgebung

| System | Version | Rolle | Status |
|---|---|---|---|
| Ubuntu Server (Homelab, ssh gns3) | 26.04 (26.04 LTS laut Angabe) | Testhost für beide Varianten | ANGABE |
| Docker Engine | offen | Containerlaufzeit | OFFEN |
| Docker Compose | offen | Beschreibung des Stacks | OFFEN |
| Self-hosted-Anwendungsstack | offen | Gegenstand der Containerisierung | OFFEN |

## Entscheidungen

| Nr | Entscheidung | Alternativen | Kriterien/Begründung | Wer hat entschieden | Status |
|---|---|---|---|---|---|
| E1 | manueller Betrieb als Vergleichsfall auf demselben Host | Vergleich mit einer anderen Maschine | Nur so sind Speicher-, Zeit- und Wiederherstellungswerte vergleichbar | Verfasser | ANGABE |
| E2 | Compose statt Einzelaufrufe je Container | einzelne docker run-Kommandos; Podman | Reproduzierbarkeit des Stacks über eine Datei | Verfasser | ANGABE |
| E3 | Versionierung statt "latest"-Tag | latest-Tag | Nachvollziehbarkeit und Rückrollbarkeit | Verfasser | ANGABE |

## Durchgeführte Tätigkeiten

| Datum | Tätigkeit | Stunden | Selbst / mit wem | Nachweis (Datei, Screenshot, Log) | Status |
|---|---|---|---|---|---|
| [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | OFFEN |

## Tests und Ergebnisse

| Test-ID | Anforderung | Ergebnis | Nachweis | Status |
|---|---|---|---|---|
| T1 bis T7 | A1 bis A6 (siehe Gerüst, Abschnitt 3.3) | [[OFFEN]] | [[OFFEN]] | OFFEN |

## Zahlen für Wirtschaftlichkeit

| Wert | Betrag | Quelle | Status |
|---|---|---|---|
| Stundensatz Prüfling | | | OFFEN |
| Stundensatz Mitarbeitende | | | OFFEN |
| Hardware/Lizenzen | | | OFFEN |
| Einsparung je Periode | | | OFFEN |

Hinweis: Für eine schulische Facharbeit ist eine Nutzwertanalyse in der Regel nicht gefordert.
Falls die Lehrkraft eine Aufwandsbetrachtung verlangt, gehört sie als eigener Abschnitt in die
Arbeit, nicht in diese Akte.

## Offene Punkte / Nachweise

- [ ] Vorgaben der Lehrkraft: Umfang, Zählweise der Seiten, Zitierweise, Abgabeformat, Termin
- [ ] Lernfeld und Aufgabenstellung der Schule für dieses Thema
- [ ] Bestätigung des Testsystems: erreichbar, freie Ressourcen, Zeitfenster für die Messungen
- [ ] Erlaubnis, Messwerte und Screenshots des privaten Servers zu veröffentlichen (Anonymisierung)
- [ ] Welcher Anwendungsstack wird containerisiert (Version, Datenzufälle, Datenschutz)
- [ ] Docker Engine und Compose auf dem Testhost: Ist-Version, Installationsweg
- [ ] Regeln der Schule zu KI-Nutzung und Erklärung/Eigenständigkeitserklärung
- [ ] Messterminplan: Bestandsaufnahme, Referenzlauf, Compose-Aufbau, Wiederherstellungstest
