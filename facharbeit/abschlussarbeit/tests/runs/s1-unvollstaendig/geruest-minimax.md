---
title: "[[OFFEN: Titel der Facharbeit]]"
subtitle: "Facharbeit im Lernfeld [[OFFEN: Lernfeld]] – [[OFFEN: Schule, Klasse]]"
author: "[[OFFEN: Name]]"
date: "[[OFFEN: Abgabedatum]]"
lang: de-DE
---

<!-- Arbeitsfassung nach Vorlage templates/facharbeit-schule.md des Skills abschlussarbeit.
     Dieses Gerüst ist bewusst mit Platzhaltern gefüllt: Ergebnisse, Messwerte und
     Entscheidungen stammen aus der praktischen Arbeit und werden vom Verfasser eingetragen.
     Umfangsangaben folgen der Vorgabe "12 Seiten" (Zählweise bei der Lehrkraft erfragen). -->

# 1 Einleitung

*Umfang: ca. 1,5 Seiten. Ziel: Problem, Leitfrage und Vorgehen so klar, dass der Leser ohne
Weiteres prüfen kann, worum es geht und wie die Antwort zustande kommt.*

## 1.1 Ausgangslage und Problemstellung

[[OFFEN: Worum geht es konkret? Welcher Dienst oder Anwendungsstack soll betrieben werden,
und warum ist die bisherige manuelle Installation problematisch? Erst der Betriebszustand,
dann das Werkzeug Docker – nicht umgekehrt.]]

[[NACHWEIS: Beleg für den Ist-Zustand einfügen (Screenshot, Übersicht der laufenden Dienste,
Notiz zur bisherigen Update-Routine).]]

## 1.2 Leitfrage und Zielsetzung

**Leitfrage:** [[OFFEN: Wie verändern sich Deployment-Aufwand, Ressourcenverbrauch und
Wiederherstellbarkeit eines selbst gehosteten Anwendungsstacks, wenn er mit Docker Compose
statt mit einer manuellen Installation auf einem Ubuntu-Host betrieben wird?]]

**Unterfrage:** [[OFFEN: Welche Sicherheitsrisiken entstehen durch den Containerbetrieb, und
wie lassen sie sich über Compose-Konfiguration und Benutzerrechte reduzieren?]]

Zielsetzung: Die Leitfrage wird auf einem realen System beantwortet. Gemessen wird an
[[OFFEN: drei messbaren Größen, z. B. Dauer der Neuinstallation, Arbeitsspeicher- und
Festplattenbedarf, Dauer der Wiederherstellung]]. Die Vergleichsgröße bildet die manuelle
Installation desselben Stacks auf demselben Host.

## 1.3 Vorgehensweise und Methodik

Vorgehen in fünf Schritten: Bestandsaufnahme des Hosts, Aufbau des Referenzsystems, Containerisierung
mit Compose, Härtung, Sicherung und Wiederherstellung, anschließend Messung und Vergleich.
Jeder Messwert wird unter identischen Bedingungen wiederholt ([[OFFEN: Anzahl Wiederholungen]])
und mit Screenshot oder Log im Anhang belegt. Angaben zu Versionen, Kernel und Hardware stehen
in Tabelle 1.

# 2 Fachliche Grundlagen

*Umfang: ca. 2 Seiten. Nur das, was zum Verstehen der Entscheidungen nötig ist – kein Lehrbuchkapitel.*

## 2.1 Container gegenüber virtueller Maschine

Unterschied in der Isolierung: Container teilen den Kernel des Wirts, virtuelle Maschinen bringen
eigenen Kernel mit. Daraus folgen Startzeit, Speicherbedarf und Isolationsgrad. Diese drei
Eigenschaften bilden die Messgrößen aus Abschnitt 1.2. Die Abgrenzung gilt nur unter der
Voraussetzung, dass die Anwendung im Container keinen Zugriff auf Kernel-Schnittstellen benötigt
([[QUELLE: Herstellerdokumentation zur Container-Architektur, mit Version und Abrufdatum]]).

## 2.2 Aufbau von Docker: Image, Container, Registry, Daemon

Ein Image ist eine schreibgeschützte Vorlage, ein Container eine daraus gestartete, veränderbare
Instanz. Das Image entsteht aus einem Dockerfile, die Registry ist die Ablage. Angaben zu
Versionen und Funktionsumfang der eingesetzten Engine: [[PRÜFEN: Docker Engine 29.x und
Compose v5.x zum Bearbeitungsstand prüfen und die konkreten Versionsnummern eintragen]].

## 2.3 Docker Compose: Mehrcontainer-Anwendungen

Eine Compose-Datei fasst mehrere Dienste mit ihren Abhängigkeiten zusammen und startet sie
gemeinsam. Abgrenzung zur reinen Einzelanwendung: Compose organisiert Netzwerk, Volumes und
Startreihenfolge mehrerer Container in einer deklarativen Datei. Für die Arbeit relevant ist
insbesondere, dass Compose die Reihenfolge der Dienste und die Abhängigkeiten zentral beschreibt,
statt sie je Dienst aufzurufen.

## 2.4 Werkzeug- und Versionsstand

Alle im Praxisteil genannten Softwareversionen werden mit Hersteller und Abrufdatum im
Quellenverzeichnis geführt. Herstellerdokumentation hat Vorrang vor Sekundärquellen, weil sich
Standardwerte zwischen Versionen ändern. Für jede versionsabhängige Aussage im Text ist die
Quelle mit Fundstelle angegeben.

# 3 Analyse des Ist-Zustands

*Umfang: ca. 1,5 Seiten. Hier entsteht die Vergleichsgrundlage. Ohne belastbaren Ist-Zustand ist
der Soll-Ist-Vergleich in Abschnitt 6 wertlos.*

## 3.1 Zielsystem und Rahmenbedingungen

Tabelle 1: Hardware- und Softwareausstattung des Testsystems

| Komponente | Wert | Quelle des Werts |
|---|---|---|
| Betriebssystem | [[OFFEN: z. B. Ubuntu Server, Version]] | [[OFFEN:]] |
| Kernel | [[OFFEN:]] | [[OFFEN:]] |
| CPU | [[OFFEN: Modell, Kerne]] | [[OFFEN:]] |
| Arbeitsspeicher | [[OFFEN: GB]] | [[OFFEN:]] |
| Datenträger | [[OFFEN: Typ, Größe]] | [[OFFEN:]] |
| Docker Engine | [[OFFEN: Version]] | [[OFFEN:]] |
| Docker Compose | [[OFFEN: Version]] | [[OFFEN:]] |
| Betroffene Anwendung | [[OFFEN: Version]] | [[OFFEN:]] |

Das Testsystem war zum Zeitpunkt der Messung mit keinen weiteren Diensten belastet
([[NACHWEIS: Screenshot der Prozessliste oder Containerliste]]), damit die Vergleichswerte
nicht durch Fremdlast verfälscht werden.

## 3.2 Manuelle Installation als Vergleichsfall

Beschreibung des Ausgangszustands: [[OFFEN: Welche Dienste waren manuell installiert, in welcher
Reihenfolge, mit welchen Schritten? Welche Arbeiten entstanden bei jedem Update?]].
Die Dauer der vollständigen Neuinstallation dient als Vergleichsmaßstab für den
Compose-basierten Aufbau.

Tab. 2: Vergleichsdimensionen zwischen manueller Installation und Compose-Betrieb

| Dimension | Manuelle Installation | Compose-Betrieb | Messmethode |
|---|---|---|---|
| Dauer Neuinstallation | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| Arbeitsspeicherbedarf zur Laufzeit | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| Festplattenbedarf | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| Dauer Wiederherstellung | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| Aufwand pro Update | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |

## 3.3 Anforderungen an die Containerisierung

Tab. 3: Anforderungen an den Containerbetrieb

| ID | Anforderung | Art | Prüfung |
|---|---|---|---|
| A1 | Dienst startet nach Neustart des Hosts automatisch | Muss | [[OFFEN: Testfall]] |
| A2 | Daten liegen außerhalb des Container-Dateisystems | Muss | [[OFFEN: Testfall]] |
| A3 | Kein Dienst läuft ohne Notwendigkeit mit Root-Rechten | Muss | [[OFFEN: Testfall]] |
| A4 | Keine Portfreigabe an 0.0.0.0 ohne Notwendigkeit | Muss | [[OFFEN: Testfall]] |
| A5 | Images sind versioniert, kein "latest"-Tag im Produktivbetrieb | Kann | [[OFFEN: Testfall]] |
| A6 | Konfiguration und Zugangsdaten stehen nicht im Klartext im Repository | Muss | [[OFFEN: Testfall]] |

Jede Muss-Anforderung erhält in Abschnitt 5.3 einen Testfall. Anforderungen ohne Prüfung sind
keine Anforderungen, sondern Absichten.

# 4 Umsetzung mit Docker Compose

*Umfang: ca. 3 Seiten. Hier zeigt sich die Eigenleistung. Schritt für Schritt, mit den eigenen
Entscheidungen und deren Begründung – nicht die Herstelleranleitung nacherzählt.*

## 4.1 Compose-Datei und Projektstruktur

Verzeichnisstruktur des Projekts: [[OFFEN: Abbildung oder Baum]]. Die Compose-Datei bildet die
in Abschnitt 3.3 beschriebenen Anforderungen ab. Abb. 1 zeigt den Aufbau.

[[OFFEN: Abbildung selbst erstellen (z. B. draw.io oder Excalidraw) und unter anhang/abb-1-containerstack.png ablegen. Das Bild muss im Anhang liegen, nicht im Textverzeichnis.]]

![Abb. 1: Aufbau des Containerstacks mit Docker Compose](anhang/abb-1-containerstack.png)

*Abb. 1: Aufbau des Containerstacks mit Docker Compose. Quelle: eigene Darstellung.*

Tab. 4: Dienste im Stack

| Dienst | Image und Version | Rolle | Port im Netz |
|---|---|---|---|
| [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |

Begründung der Auswahl je Dienst: [[OFFEN: warum dieses Image, warum diese Version, warum kein
"latest"-Tag, welche Alternativen gab es und nach welchen Kriterien wurde entschieden?]].
Erläuterung an einem konkreten Dienst:
[[OFFEN: Compose-Datei-Auszug mit Kommentar; Erklärung, was die Angabe bewirkt und welche
Anforderung sie abdeckt]].

## 4.2 Netzwerk, Volumes und Persistenz

Container erreichen sich über das von Compose angelegte Netzwerk; die Portfreigabe auf dem Host
erfolgt bewusst nur für die nach außen benötigten Dienste. Begründung: [[OFFEN]]. Datenspeicherung
erfolgt in Volumes, damit die Daten ein Neustart oder Neuaufbau des Containers überstehen.
Tab. 5 zeigt, welches Volumen welcher Datenart dient.

Tab. 5: Verzeichnisse und Datenarten im Projekt

| Pfad auf dem Host | Datenart | Zugriffsrecht des Containers | Schutzbedarf |
|---|---|---|---|
| [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |

## 4.3 Härtung: Rechte, Konfiguration, Netz

An dieser Stelle die Maßnahmen, die den Betrieb von einer Demo zu einem vertretbaren Betrieb
verschieben. Begründung jeweils mit Verweis auf die Anforderung aus Abschnitt 3.3.

- Container laufen nicht mit Root-Rechten, sondern mit einem eigens angelegten Benutzer
  ([[OFFEN: Benutzername, UID/GID]]), um die Rechte im Container zu begrenzen.
- Der Docker-Socket wird nicht in Container eingebunden, da ein Zugriff darauf faktisch
  Root-Rechte auf dem Host bedeutet.
- Kein Container läuft mit "--privileged"; die Option wird nicht verwendet.
- Images sind versioniert, damit ein Update nachvollziehbar und rückrollbar bleibt.
- Der Zugriff auf den Host erfolgt über einen Reverse Proxy; die Dienste selbst binden nicht
  an alle Schnittstellen ([[OFFEN: Umsetzung]]).
- Zugangsdaten und Konfigurationswerte stehen nicht im Klartext in der Compose-Datei,
  sondern werden über [[OFFEN: gewähltes Verfahren]] bereitgestellt.

# 5 Sicherung, Wiederherstellung und Tests

*Umfang: ca. 2 Seiten. Der Restore-Test ist der Teil, der eine Datensicherung belegt – ohne ihn
ist kein Sicherungserfolg nachgewiesen.*

## 5.1 Sicherungskonzept der Containerdaten

Gesichert werden die Datenverzeichnisse aus Tabelle 5, nicht die Container selbst: ein Container
ist eine flüchtige Instanz. Ausgangspunkt ist der Schutzbedarf der Datenarten aus Tabelle 5.
Vorgehen: [[OFFEN: Welche Daten werden wie gesichert, wohin, wie lange aufbewahrt, wie
verschlüsselt?]].

## 5.2 Wiederherstellungstest

Der Wiederherstellungstest läuft in einer getrennten Umgebung, damit die Originaldaten unberührt
bleiben. Ablauf mit Zeitangaben: [[OFFEN: Schrittfolge mit Uhrzeit]]. Ergebnis:
[[NACHWEIS: Screenshot oder Log der Wiederherstellung]].

## 5.3 Testprotokoll

Tab. 6: Testprotokoll

| Test-ID | Anforderung | Erwartetes Ergebnis | Ergebnis | Nachweis | Datum |
|---|---|---|---|---|---|
| T1 | A1 | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| T2 | A2 | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| T3 | A3 | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| T4 | A4 | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| T5 | A5 | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| T6 | A6 | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| T7 | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |

Negativtests sind mit aufzunehmen: Ein Test, der nur den Erfolgsfall prüft, bestätigt wenig.
Beispiel: T4 prüft nicht nur, dass der Port erreichbar ist, sondern auch, dass er von außen
nicht erreichbar ist.

# 6 Auswertung

*Umfang: ca. 1,5 Seiten. Ergebnisse und Interpretation getrennt: erst die Messwerte, dann die
Bewertung.*

## 6.1 Soll-Ist-Vergleich

Tab. 7: Gegenüberstellung der Messwerte

| Messgröße | Manuelle Installation | Docker Compose | Differenz |
|---|---|---|---|
| Dauer Neuinstallation | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| Arbeitsspeicher zur Laufzeit | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| Festplattenbedarf | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |
| Dauer Wiederherstellung | [[OFFEN]] | [[OFFEN]] | [[OFFEN]] |

Die Gegenüberstellung zeigt [[OFFEN: was sich verändert hat, mit Zahlen]]. Zu jeder Differenz
gehört die Bedingung, unter der sie gemessen wurde, sonst ist der Wert nicht übertragbar.

## 6.2 Beantwortung der Leitfrage

Die Leitfrage aus Abschnitt 1.2 lässt sich auf Grundlage der Messwerte so beantworten:
[[OFFEN: Antwort]]. Nennt die Antwort nur Vorteile, ist sie unvollständig – die Grenzen des
Versuchs gehören in Abschnitt 6.3 und in das Fazit.

## 6.3 Grenzen der Untersuchung

[[OFFEN: Messungen auf einem System, Anzahl der Wiederholungen, Messzeitpunkt, nicht
berücksichtigte Faktoren wie Backup der Host-Virtualisierung, Last zur Laufzeit, Verhalten
bei Ausfall des Hosts]]. Diese Punkte begrenzen die Übertragbarkeit der Ergebnisse.

# 7 Fazit und Ausblick

*Umfang: ca. 1 Seite. Die Leitfrage aus 1.2 wird ausdrücklich beantwortet.*

## 7.1 Fazit

Beantwortung der Leitfrage: [[OFFEN]]. Kurze Zusammenfassung der gemessenen Wirkung, ohne
Floskeln und ohne Wiederholung der Einleitung.

## 7.2 Ausblick und weiterer Bedarf

[[OFFEN: Welche Schritte sind als Nächstes sinnvoll – etwa Überwachung der Dienste, Verschlüsselung
der gesicherten Daten, Versionsstrategie, Erweiterung auf weitere Dienste?]]

# Anhang

- Anhang A: vollständige Compose-Datei
- Anhang B: Testprotokolle und Messwerte im Detail
- Anhang C: Screenshots mit Beschriftung
- Anhang D: verwendete Befehle mit Zweck

# Quellenverzeichnis

Webquellen nach einheitlicher Kurzbelegweise: Herausgeber (Jahr): Titel. URL (Abruf: TT.MM.JJJJ).
Herstellerdokumentation mit Produktversion. KI-Ausgaben sind keine Quelle und gehören nicht in
dieses Verzeichnis.

- Docker Inc. (2026): Docker Engine version 29 release notes. https://docs.docker.com/engine/release-notes/29/ (Abruf: 12.11.2026)
- Docker Inc. (2026): Compose release notes, Version 5. https://github.com/docker/compose/releases (Abruf: 12.11.2026)
- [[OFFEN: weitere Quellen aus der eigenen Recherche eintragen]]

# Erklärung

<!-- Nur falls von der Schule gefordert. Wortlaut der Schule verwenden, nicht selbst formulieren. -->
