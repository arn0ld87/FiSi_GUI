---
name: FISI-GUI – Systemwerk
description: Oberfläche im Designsystem „Systemwerk" von alex-schneider.dev – dunkel, technisch, eckig; prüft, ohne zu bescheinigen.
source: arn0ld87/alexle135.de, src/styles/systemwerk.css und src/styles/v2-theme.css
---

# Design

Die Oberfläche übernimmt das Designsystem **Systemwerk** von alex-schneider.dev, damit Tool und Homepage wie ein Produkt wirken. Quelle der Werte ist `src/styles/systemwerk.css` im Repo der Homepage; bei Abweichung gewinnt die Homepage.

## Haltung

- Dunkel, ruhig, technisch. Keine Verzierung, kein Verlauf als Schmuck, keine Schatten auf Flächen.
- Der Akzent (Eisblau) steht **nur** für Aktion, Auswahl, Link und Fokus, nie für Diagramme oder Rahmen.
- Eckig: Flächen ohne Radius, Bedienelemente mit 3 px.
- Bewegung nur über `transform` und `opacity`; mit `prefers-reduced-motion` keine Bewegung.

## Farben

| Token | Wert | Verwendung |
|---|---|---|
| `--paper` | `#08090a` | Fensterfläche |
| `--panel` | `#121416` | Seitenleiste, Inspektor, Codeblöcke |
| `--ink` | `#eceeef` | Text |
| `--muted` | `#a9b0b6` | Sekundärtext |
| `--line` | `#2a2e32` | Linien, Rahmen |
| `--panel-edge` | `#626b75` | Rahmen von Eingabefeldern |
| `--accent` | `#b9dcee` | Primäraktion, Auswahl, Link-Unterstrich |
| `--accent-strong` | `#d9eef8` | Hover der Primäraktion |
| `--accent-press` | `#8fbdd4` | gedrückt |
| `--on-accent` | `#08090a` | Text auf Akzentfläche |
| `--focus-ring` | Akzent 45 % | Fokusrahmen |
| `--danger` | `#ff9d8f` | Gewicht „immer", Fehler |

Befundgewichte (aus dem Skill, auf dunklen Grund abgestimmt; Kontrast ≥ 4,5:1 auf `--paper` prüfen):

| Gewicht | Farbe | Bedeutung |
|---|---|---|
| `immer` | `--danger` | zählt in jeder Prüfung |
| `strict` | `#f0b55a` | nur bei strenger Prüfung |
| `hinweis` | `--muted` | Anregung |
| ok | `#7fc79f` | Lauf ohne Befund der geprüften Art (nie „bestanden") |

## Typografie

| Rolle | Schrift | Einstellungen |
|---|---|---|
| Titel | Archivo (variabel) | Breite 118 %, Gewicht 500–700, Laufweite −0,02 em |
| Text, UI | Archivo | 400 / 600, Ziffern `tabular-nums` |
| Code, Pfade, Befehle, Regel-IDs | Geist Mono | 400 |

Selbst gehostet als WOFF2 (`static/fonts/`, SIL OFL 1.1). Keine Schriften von Drittservern.

Der Grundtext nutzt 15 px, Hilfen an Eingaben 13 px. Für Metadaten und kompakte Listen stehen 11 und 12 px zur Verfügung. Einleitungen wachsen auf 17 px, Zwischenüberschriften nutzen 15 oder 22 px. Der Titel der Ansicht wächst mit dem verfügbaren Platz von 28 auf maximal 40 px.

## Abstände und Raster

4, 8, 12, 16, 24, 32 und 40 px. Blöcke einer Ansicht haben 16 px Abstand, Abschnitte 32 px (`.detail-inner`, `.stack`). Layout: Seitenleiste – Liste – Detail – Inspektor (Dateivorschau). Unter 900 px fällt der Inspektor über das Detail, unter 680 px wird die Seitenleiste zum Overlay und die Dateiauswahl bekommt eine eigene Zeile. Der Inhalt richtet sich nach der Breite seines Bereichs (`@container detail`), nicht nach der des Fensters: Die Vorschau kann offen sein.

Die Dateivorschau startet geschlossen. Ein Zeilensprung öffnet sie am Befund. Bis 900 px liegt sie über der Arbeit und sperrt die verdeckten Eingaben bis zum Schließen. Beim Wechsel der Ansicht geht der Platz zurück an die Aufgabe. Die Gliederung gehört zum Editor und bleibt unabhängig von der Dateivorschau. Ab 800 px Detailbreite steht sie rechts neben dem Text, darunter lässt sie sich oberhalb des Textes aufklappen.

## Komponenten

- **Primärknopf:** Akzentfläche, Text `--on-accent`, 3 px Radius, Druck `scale(0.97)`. Höchstens einer je Bereich.
- **Sekundärknopf:** Rahmen `--line`, transparent.
- **Link:** Text `--ink`, Unterstrich im Akzent.
- **Ausgewählte Zeile:** aufgehellte Fläche (`--side-selected`), Symbol oder Nummer im Akzent.
- **Rahmen:** Es gibt genau einen: Linie `--line`, Fläche `--panel`, ohne Radius (`.frame` und die Listen für Befunde, Programme, Checkliste, Schritte, Termine). Zeilen darin trennt eine Linie, sie bekommen keinen eigenen Rahmen.
- **Marke (`.tag`):** Rahmen `--field-line`, Text gedämpft; in Checklisten rechts in der Zeile.
- **Nächster Schritt:** hervorgehobene Schrift, links Titel und Grund, rechts der Primärknopf; im Fahrplan und in jeder Phase gleich.
- **Diagramm:** Balken neutral; nur der Saldo der Amortisation ist ab null grün (`--ok`).
- **Fahrplan-Kopf:** ein Rahmen, oben der nächste Schritt, darunter die Strecke mit einer Zelle je Etappe: ein Abschnitt je Schritt, erledigt gefüllt in `--ink`, offen nur umrandet. Die aktuelle Etappe ist aufgehellt. Unter 740 px Breite stehen die Etappen untereinander.
- **Befund:** Symbol in Gewichtsfarbe, Regel-ID in Geist Mono, Zeilennummer springt in die Vorschau.
- **Prüfvermerk:** Tabelle aus Datei, Profil, Werkzeug, Zeitpunkt, „nicht geprüft".
- **Bildmarke:** `as-mark.svg` der Homepage in der Seitenleiste; App-Symbol dunkel mit Eisblau.

## Sprache in der Oberfläche

Deutsch, Du-Form, kurz. Verben auf Knöpfen („Antrag nachrechnen"). Nie „bestanden", „fehlerfrei", „abgabefertig". Unsicherheit benennen statt verschweigen.

## Barrierefreiheit

- Kontrast ≥ 4,5:1 für Text, ≥ 3:1 für Bedienelemente.
- Sichtbarer Fokus überall, Tastaturbedienung vollständig.
- Zielgrößen mindestens 30 px in dichten Listen, 44 px auf Touch (iOS).
- Status nie nur über Farbe: Symbol und Text zu jedem Gewicht.
