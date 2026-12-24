---
name: FISI-GUI – Systemwerk
description: Oberfläche im Designsystem „Systemwerk" von alex-schneider.dev – dunkel, technisch, eckig; prüft, ohne zu bescheinigen.
source: arn0ld87/alexle135.de, src/styles/systemwerk.css und src/styles/v2-theme.css
---

# Design

Die Oberfläche übernimmt das Designsystem **Systemwerk** von alex-schneider.dev, damit Tool und Homepage wie ein Produkt wirken. Quelle der Werte ist `src/styles/systemwerk.css` im Repo der Homepage; bei Abweichung gewinnt die Homepage.

## Haltung

- Dunkel, ruhig, technisch. Keine Verzierung, kein Verlauf als Schmuck, keine Schatten auf Flächen.
- Der Akzent (Eisblau) steht **nur** für Aktion, Link und Fokus.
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
| Titel | Archivo (variabel) | Breite 118 %, Gewicht 500–650, Laufweite −0,02 em |
| Text, UI | Archivo | 400 / 600, Ziffern `tabular-nums` |
| Code, Pfade, Befehle, Regel-IDs | Geist Mono | 400 |

Selbst gehostet als WOFF2 (`static/fonts/`, SIL OFL 1.1). Keine Schriften von Drittservern.

Größen der UI: 11, 12, 13, 15, 17, 22 px (dichte Werkzeugoberfläche). Die Homepage nutzt größere Stufen; Marketing-Flächen der Homepage richten sich nach deren Skala.

## Abstände und Raster

4, 8, 12, 16, 24, 32 px. Layout: Seitenleiste – Liste – Detail – Inspektor (Dateivorschau). Unter 900 px fällt der Inspektor über das Detail, unter 680 px wird die Seitenleiste zum Overlay.

## Komponenten

- **Primärknopf:** Akzentfläche, Text `--on-accent`, 3 px Radius, Druck `scale(0.97)`. Höchstens einer je Bereich.
- **Sekundärknopf:** Rahmen `--line`, transparent.
- **Link:** Text `--ink`, Unterstrich im Akzent.
- **Ausgewählte Zeile:** Akzentfläche mit dunklem Text.
- **Fahrplan-Kopf:** nächster Schritt als größte Schrift der Seite, darunter die Strecke: ein Abschnitt je Schritt, erledigt gefüllt in `--ink`, offen nur umrandet. Akzent nur am Knopf und an der Nummer der aktuellen Etappe. Unter 780 px stehen die Etappen untereinander.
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
