---
name: FISI Abschlussarbeit
description: Lokale Oberfläche des Skills abschlussarbeit – ein Mac-Fenster in Kammerblau, das prüft, ohne zu bescheinigen.
colors:
  accent: "#0b3a6f"
  accent-hover: "#0a3260"
  accent-text: "#0b3a6f"
  on-accent: "#ffffff"
  accent-soft: "#dfe8f4"
  focus: "#2f6fc0"
  window: "#ffffff"
  side: "#ececee"
  side-text: "#1c1d21"
  side-muted: "#5a5f68"
  side-hover: "#e0e1e4"
  side-selected: "#d6d8dd"
  bar: "#f4f6f9"
  pane: "#f7f8fa"
  line: "#d5d9e0"
  line-soft: "#e6e9ee"
  text: "#1c1d21"
  text-2: "#565c66"
  field: "#ffffff"
  field-line: "#c3c8d1"
  input-line: "#8b93a1"
  row-hover: "#eef1f6"
  always: "#a3261f"
  always-soft: "#fbe9e7"
  strict: "#8a5200"
  strict-soft: "#fbf0db"
  note: "#44546b"
  note-soft: "#e9edf3"
  ok: "#2c6b49"
  marker: "#fff2b8"
  marker-text: "#4a3a00"
typography:
  headline:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI Variable Text', 'Segoe UI', system-ui, sans-serif"
    fontSize: "1.375rem"
    fontWeight: 650
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  title:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI Variable Text', 'Segoe UI', system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 650
    letterSpacing: "-0.01em"
  subhead:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI Variable Text', 'Segoe UI', system-ui, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 650
    lineHeight: 1.2
    letterSpacing: "-0.01em"
  body:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI Variable Text', 'Segoe UI', system-ui, sans-serif"
    fontSize: "0.8125rem"
    fontWeight: 400
    lineHeight: 1.45
    fontFeature: "tabular-nums"
  label:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI Variable Text', 'Segoe UI', system-ui, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 550
  caption:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI Variable Text', 'Segoe UI', system-ui, sans-serif"
    fontSize: "0.6875rem"
    fontWeight: 400
  mono:
    fontFamily: "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"
    fontSize: "0.75rem"
    fontWeight: 400
    lineHeight: 1.55
rounded:
  radius: "6px"
  radius-l: "10px"
spacing:
  s-1: "4px"
  s-2: "8px"
  s-3: "12px"
  s-4: "16px"
  s-5: "24px"
  s-6: "32px"
components:
  button:
    backgroundColor: "{colors.field}"
    textColor: "{colors.text}"
    rounded: "{rounded.radius}"
    padding: "3px 12px"
    height: "28px"
  button-hover:
    backgroundColor: "{colors.row-hover}"
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
    rounded: "{rounded.radius}"
    padding: "3px 12px"
    height: "28px"
  button-primary-hover:
    backgroundColor: "{colors.accent-hover}"
  toolbar-button:
    textColor: "{colors.text-2}"
    rounded: "{rounded.radius}"
    padding: "0 7px"
    height: "28px"
  toolbar-button-hover:
    backgroundColor: "{colors.row-hover}"
    textColor: "{colors.text}"
  toolbar-button-pressed:
    backgroundColor: "{colors.accent-soft}"
    textColor: "{colors.accent-text}"
  input:
    backgroundColor: "{colors.field}"
    textColor: "{colors.text}"
    rounded: "{rounded.radius}"
    padding: "3px 8px"
    height: "28px"
  segmented:
    backgroundColor: "{colors.row-hover}"
    rounded: "8px"
    padding: "2px"
  segmented-selected:
    backgroundColor: "{colors.window}"
    rounded: "{rounded.radius}"
    padding: "3px 12px"
  sidebar-item:
    textColor: "{colors.side-text}"
    rounded: "{rounded.radius}"
    padding: "4px 8px"
    height: "30px"
  sidebar-item-hover:
    backgroundColor: "{colors.side-hover}"
  sidebar-item-selected:
    backgroundColor: "{colors.side-selected}"
    textColor: "{colors.side-text}"
  row:
    textColor: "{colors.text}"
    rounded: "{rounded.radius}"
    padding: "7px 8px"
  row-hover:
    backgroundColor: "{colors.row-hover}"
  row-selected:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-accent}"
  notice:
    backgroundColor: "{colors.pane}"
    textColor: "{colors.text}"
    rounded: "{rounded.radius-l}"
    padding: "12px"
  notice-error:
    backgroundColor: "{colors.always-soft}"
  findings:
    backgroundColor: "{colors.window}"
    rounded: "{rounded.radius-l}"
    padding: "12px"
  tag:
    typography: "{typography.caption}"
    rounded: "4px"
    padding: "0 5px"
  vermerk:
    textColor: "{colors.text}"
    typography: "{typography.label}"
    rounded: "2px"
    padding: "6px 8px 7px"
  marker:
    backgroundColor: "{colors.marker}"
    textColor: "{colors.marker-text}"
    rounded: "3px"
    padding: "0 4px"
  toast:
    backgroundColor: "{colors.text}"
    textColor: "{colors.window}"
    rounded: "999px"
    padding: "8px 16px"
---

# Design System: FISI Abschlussarbeit

## Overview

**Creative North Star: "Das Mac-Fenster mit Prüfvermerk"**

Die Oberfläche ist ein einzelnes Fenster nach macOS-Konvention: Quellenliste links, durchgehende Werkzeugleiste oben, Liste und Detail in der Mitte, Inspektor rechts. Sie ist dicht gesetzt (Grundschrift 13 px, Bedienelemente 28 px hoch), nutzt ausschließlich die Systemschrift und folgt dem hellen oder dunklen Erscheinungsbild des Systems. Die vom Nutzer festgelegte Richtung lautet wörtlich: „Es soll schon nach einer Nativen Mac App aussehen aber auch seriös nach IHK“. Der Modus der Oberfläche ist Operate: Wer sie öffnet, will eine Datei prüfen und verstehen, was offen ist.

Das Seriöse entsteht aus Zurückhaltung. Es gibt einen einzigen Akzent, ein dunkles Kammerblau, und neutrale Fenstergrautöne. Farbe mit Bedeutung tragen nur Befunde. Jedes Ergebnis endet mit dem Prüfvermerk, einem linierten Formularblock, der Datei, Profil, Prüfskript, Regelstand, Zeitpunkt, Ergebnis und „Nicht geprüft“ nennt. Die Oberfläche behauptet nie mehr, als geprüft wurde.

Technisch ist das System eng geführt: kein Build-Schritt, eine Stylesheet-Datei, eine strenge Content-Security-Policy (`default-src 'self'; style-src 'self'; script-src 'self'; img-src 'self' data:`). Daraus folgt, dass es keine Inline-Styles, keine Inline-Skripte, keine Webfonts und keine fremden Quellen gibt. Icons liegen als SVG-Sprite in `index.html`.

**Key Characteristics:**
- Mac-Fensteraufbau: Seitenleiste 232 px, Werkzeugleiste 52 px, Liste 272 px, Inspektor 400 px.
- Ein Akzent (Kammerblau) für Auswahl, Hauptaktion, Links und Fokus-Umfeld; sonst Fenstergrau.
- Drei Befundgewichte mit je eigenem Icon, eigener Beschriftung und eigener Farbe.
- Prüfvermerk unter jedem Ergebnis; Exit-Code 0 heißt nie „bestanden“.
- Systemschrift, Tabellenziffern, 13 px Grundschrift, keine externen Assets.
- Hell und dunkel über `prefers-color-scheme`, Bewegung nur als Zustandsrückmeldung.

## Colors

Fenstergrau mit einem dunklen Kammerblau; Rot, Ocker und Schiefer erscheinen nur an Befunden. Die Werte im Frontmatter gelten für das helle Erscheinungsbild. Die dunklen Gegenstücke stehen in der Tabelle unten und in `.impeccable/design.json`.

### Primary
- **Kammerblau** (`accent`): Fläche der ausgewählten Zeile in der Werkzeugliste, Hauptschaltfläche, aktive Phasennummer in der Seitenleiste, Checkbox, Textauswahl.
- **Kammerblau gedrückt** (`accent-hover`): Hover der Hauptschaltfläche.
- **Kammerblau als Text** (`accent-text`): Links, Zeilenverweis „Zeile n“ an anklickbaren Befunden, Einfügemarke, Laufbalken in der Werkzeugleiste, aktives Icon in der Seitenleiste. Hell identisch mit `accent`, dunkel deutlich aufgehellt, damit Text auf dunklem Grund lesbar bleibt.
- **Kammerblau-Schleier** (`accent-soft`): gedrückter Werkzeugleistenknopf, angesprungene Zeile in der Dateivorschau, eigene Nachricht im Gespräch.
- **Fokusblau** (`focus`): Fokusring, 3 px, überall.

### Secondary
- **Befundrot** (`always`, `always-soft`): Gewicht „zählt immer“, Fehlerhinweis, ungültiges Feld.
- **Befundocker** (`strict`, `strict-soft`): Gewicht „zählt bei ‚streng‘“.
- **Schiefer** (`note`, `note-soft`): Gewicht „Hinweis“ und der Ergebniskopf eines Laufs ohne zählenden Befund.

### Tertiary
- **Werkzeuggrün** (`ok`): ausschließlich in der Einrichtung für „Werkzeug gefunden“.
- **Platzhaltergelb** (`marker`, `marker-text`): Platzhalter `[[OFFEN|NACHWEIS|QUELLE|PRÜFEN: …]]` im gerenderten Markdown.

### Neutral
- **Fensterweiß** (`window`): Arbeitsfläche und gewähltes Segment.
- **Seitenleistengrau** (`side`, `side-hover`, `side-selected`, `side-text`, `side-muted`): Quellenliste und ihre Zustände.
- **Leistengrau** (`bar`): Werkzeugleiste.
- **Inspektorgrau** (`pane`): Inspektor, Hinweisblock, Codeblock, Tabellenkopf.
- **Linie** (`line`, `line-soft`): Trennlinien zwischen Fensterbereichen und innerhalb von Listen.
- **Text** (`text`, `text-2`): Fließtext und Nebentext.
- **Feld** (`field`, `field-line`, `input-line`): Feldfläche, Rand von Schaltflächen, kräftigerer Rand von Eingabefeldern.
- **Zeilen-Hover** (`row-hover`): Hover in Listen und Befunden, Bahn der Segmentauswahl, Inline-Code.

### Dunkles Erscheinungsbild

| Token | Wert | Token | Wert |
| --- | --- | --- | --- |
| `accent` | `#2f65a8` | `text` | `#e9eaee` |
| `accent-hover` | `#3a72b8` | `text-2` | `#a4a9b3` |
| `accent-text` | `#9cc3f2` | `field` | `#161618` |
| `accent-soft` | `#1f3350` | `field-line` | `#454a54` |
| `focus` | `#8ab8f5` | `input-line` | `#6b7280` |
| `window` | `#1e1e20` | `row-hover` | `#2a2a2e` |
| `side` | `#27282c` | `always` / `always-soft` | `#ff9a90` / `#3b1d1b` |
| `side-text` | `#e9eaee` | `strict` / `strict-soft` | `#f0b55a` / `#382a12` |
| `side-muted` | `#a4a9b3` | `note` / `note-soft` | `#a9b8cf` / `#252c38` |
| `side-hover` | `#303136` | `ok` | `#7fc79f` |
| `side-selected` | `#3a3c42` | `marker` / `marker-text` | `#4a3f12` / `#f5e6a3` |
| `bar` | `#28282b` | `line` / `line-soft` | `#38383c` / `#2c2c30` |
| `pane` | `#1b1b1d` | `on-accent` | unverändert |

### Named Rules
**The Kammerblau Rule.** Es gibt einen Akzent. Er markiert Auswahl, die eine Hauptaktion einer Ansicht, Links und den Fortschritt. Er färbt keine Überschriften, keine Flächen zur Zierde und keine Befunde.

**The Gewicht Rule.** Ein Befundgewicht erscheint immer als Dreiklang aus Icon, Beschriftung und Farbe: „zählt immer“ mit Dreieck in Befundrot, „zählt bei ‚streng‘“ mit Raute in Befundocker, „Hinweis“ mit Kreis-i in Schiefer. Farbe allein trägt nie eine Stufe oder einen Zustand.

**The Kein-Haken Rule.** Ein Lauf ohne zählenden Befund bekommt den Schiefer-Hinweis, nie Grün und nie einen Haken. Grün und Haken gehören allein der Aussage „Werkzeug gefunden“ in der Einrichtung.

## Typography

**Display Font:** keine eigene; die Systemschrift trägt auch die Überschriften.
**Body Font:** Systemschrift (`-apple-system`, `BlinkMacSystemFont`, „SF Pro Text“, dann Segoe UI Variable Text, Segoe UI, `system-ui`).
**Label/Mono Font:** `ui-monospace`, „SF Mono“, Menlo, Consolas.

**Character:** Schrift wie in einer Mac-App: klein, ruhig, mit Tabellenziffern. Hierarchie entsteht über Gewicht (400, 500, 550, 600, 650) und sechs Größen, nicht über Schriftwechsel.

### Hierarchy
- **Headline** (650, 22 px, 1.2, -0.02em): Titel des gewählten Werkzeugs im Detailbereich, einmal je Ansicht.
- **Title** (650, 17 px, -0.01em): Ergebniskopf („3 Befunde“, „Kein Befund der geprüften Art“) und Überschrift zweiter Ordnung im gerenderten Markdown.
- **Subhead** (650, 15 px, 1.2, -0.01em): Ansichtstitel in der Werkzeugleiste, Produktname in der Seitenleiste, Abschnittsüberschriften im Detail. In 15 px ohne Fettung steht der Vorspann unter der Headline (höchstens 68ch), in 600 die Kennzahlen.
- **Body** (400, 13 px, 1.45): alles Übrige. Zeilentitel in Listen 550, gewählte Seitenleistenzeile 600, Schaltflächen 500, Hauptschaltfläche 600. Gerendertes Markdown läuft mit 1.55 und höchstens 74ch.
- **Label** (550, 12 px): Feldbeschriftungen. In 12 px ohne Fettung: Unterzeilen, Nebenangaben, Tabellen, Werte im Prüfvermerk, Segmentbeschriftungen.
- **Caption** (400 oder 600, 11 px): Metazeile eines Befunds, Feldhinweise, Legende, Bezeichner im Prüfvermerk. In 600: Gruppenüberschriften in Seitenleiste und Liste („Weg zur Prüfung“, „Ohne KI“), Stufen-Etikett, Phasennummer.
- **Mono** (400, 12 px, 1.55): Dateivorschau mit Zeilennummern, Codeblöcke, technische Details, Regel-ID in der Metazeile.

### Named Rules
**The Systemschrift Rule.** Keine geladenen Schriften. Die CSP lässt nur eigene Dateien zu, und das Paket liefert keine Schriftdateien aus.

**The Satzschreibung Rule.** Beschriftungen und Gruppenüberschriften stehen in normaler Groß- und Kleinschreibung, ohne Versalien und ohne Sperrung.

## Layout

Das Fenster ist ein Raster über die volle Höhe (`100dvh`): Seitenleiste 232 px, Arbeitsbereich flexibel, Inspektor 0 oder 400 px; darüber die Werkzeugleiste mit 52 px. Der Arbeitsbereich teilt sich in eine Liste (272 px) und ein Detail mit höchstens 860 px Inhaltsbreite (1040 px für Leseansichten), Innenabstand 24 px, unten 64 px. Nur Liste, Detail, Seitenleistennavigation und Inspektor scrollen; das Fenster selbst nicht.

Abstände folgen einer Sechserreihe (4, 8, 12, 16, 24, 32 px). 8 px trennen Icon und Text, 12 bis 16 px Felder, 24 px Formular und Titel, 32 px Ergebnis und Formular. Formularfelder stehen in einem selbstfüllenden Raster mit mindestens 220 px Spaltenbreite.

Verhalten bei schmaleren Fenstern:
- **bis 1240 px**, Inspektor offen: Inspektor `minmax(320px, 38vw)`, Liste und Detail untereinander.
- **bis 900 px**: Liste und Detail immer untereinander; der Inspektor liegt als Überlagerung rechts (`min(520px, 92vw)`); die Hauptaktion wandert aus der Werkzeugleiste zurück ins Formular; Beschriftungen in der Leiste entfallen.
- **bis 680 px**: die Seitenleiste wird zur Schublade (264 px) mit abdunkelnder Fläche dahinter, der Inspektor füllt die Breite, der Prüfvermerk bricht auf zwei Spalten.

Ab 901 px zeigt die Werkzeugleiste die Hauptaktion des gewählten Werkzeugs; der gleichlautende Knopf im Formular ist dann ausgeblendet.

## Elevation & Depth

Flach mit Tonstufen. Tiefe entsteht durch drei Grautöne (Seitenleiste, Leiste, Inspektor) gegen die weiße Arbeitsfläche und durch 1-px-Linien. Schatten sind die Ausnahme und immer an eine Funktion gebunden.

### Shadow Vocabulary
- **Knopfkante** (`box-shadow: 0 1px 1.5px rgb(20 30 50 / 0.12)`, dunkel `0 1px 1.5px rgb(0 0 0 / 0.4)`): Schaltflächen und das gewählte Segment, als feine Unterkante wie bei Mac-Bedienelementen.
- **Feldmulde** (`box-shadow: inset 0 1px 1px rgb(0 0 0 / 0.04)`): Eingabefelder und Auswahllisten.
- **Überlagerung** (`box-shadow: 0 10px 30px rgb(20 30 50 / 0.18), 0 2px 6px rgb(20 30 50 / 0.1)`, dunkel `0 12px 34px rgb(0 0 0 / 0.5), 0 2px 6px rgb(0 0 0 / 0.35)`): nur was über dem Fenster liegt, also Toast, Seitenleiste als Schublade, Inspektor als Überlagerung.

### Named Rules
**The Flach-im-Fenster Rule.** Was im Fenster verankert ist, trennt sich durch Linie und Tonstufe. Ein weicher Schatten heißt: Dieses Element liegt vorübergehend darüber.

## Shapes

Zwei Radien tragen das System: 6 px für alles Bedienbare (Schaltflächen, Felder, Listenzeilen, Codeblöcke) und 10 px für umschließende Blöcke (Befundliste, Hinweis, Werkzeugtabelle, eigene Gesprächsnachricht). Die Bahn der Segmentauswahl hat 8 px, damit das 6-px-Segment mit 2 px Abstand konzentrisch sitzt. Kleine Marken sind eckiger (Stufen-Etikett 4 px, Platzhalter 3 px), der Toast ist eine Pille.

Der Prüfvermerk bricht bewusst aus: 2 px Radius, Außenrand in Textfarbe, innen ein Linienraster. Er soll wie ein Formularfeld auf Papier wirken, nicht wie eine Karte.

Icons sind 16 px groß, gezeichnet als Linie mit 1.4 px Strichstärke, runden Enden und ohne Füllung; sie erben die Textfarbe. Listen haben keine Karten: Zeilen liegen direkt auf der Fläche und trennen sich durch Abstand oder eine weiche Linie.

## Components

Die Bedienelemente sind zurückhaltend und dicht wie in einer Mac-App: 28 px hoch, mit Standardzeiger statt Hand. Die Hand erscheint nur bei Links, aufklappbaren Zeilen und anklickbaren Befunden. Zustandswechsel blenden die Hintergrundfarbe in 140 bis 160 ms mit `cubic-bezier(0.16, 1, 0.3, 1)`.

### Buttons
- **Shape:** leicht gerundet (6 px), 28 px hoch, 3 px / 12 px Innenabstand.
- **Standard:** Feldfläche, Rand `field-line`, Knopfkante, Schrift 500.
- **Primary:** Kammerblau mit weißer Schrift 600; eine je Ansicht, ab 901 px in der Werkzeugleiste.
- **Hover / Focus:** Hover auf `row-hover` (Primary auf `accent-hover`); gedrückt 0.5 px nach unten; Fokusring 3 px `focus` mit 2 px Abstand.
- **Busy / Disabled:** beschäftigt verschwindet die Beschriftung zugunsten eines 12-px-Drehrings; gesperrt 50 % Deckkraft ohne Schatten.
- **Toolbar-Knopf:** randlos, 28 px, Icon in `text-2`; gedrückt (`aria-pressed`) Kammerblau-Schleier.
- **Link-Knopf:** unterstrichener Text in `accent-text` für Nebenaktionen wie „Löschen“ im Verlauf.

### Chips
- **Stufen-Etikett:** umrandete Marke (1 px in Textfarbe, 4 px Radius, 11 px / 600) vor dem Befundtext, mit ausgeschriebener Stufe („verbindlich“, „Prüferpraxis: Hinweis“).
- **Platzhalter-Marke:** Platzhaltergelb mit dunkler Schrift für `[[OFFEN: …]]` und Verwandte im gerenderten Markdown.

### Cards / Containers
- **Corner Style:** 10 px für Befundliste, Hinweis und Werkzeugtabelle; 6 px für Codeblöcke.
- **Background:** Fensterfläche oder `pane`; nie eine Akzentfläche.
- **Shadow Strategy:** keine, siehe Elevation.
- **Border:** 1 px `line`, innen `line-soft` zwischen Zeilen.
- **Internal Padding:** 12 px.
- **Hinweis:** Icon links, Text rechts; als Fehler mit Befundrot-Rand, `always-soft`-Fläche, Dreieck-Icon und `role="alert"`.

### Inputs / Fields
- **Style:** Feldfläche, 1 px `input-line`, 6 px Radius, 28 px hoch, Feldmulde. Beschriftung darüber (12 px / 550), Hinweis darunter (11 px).
- **Auswahlliste:** eigene Doppelpfeil-Marke rechts als eingebettetes SVG.
- **Focus:** Fokusring 3 px ohne Abstand, Rand in `accent-text`.
- **Error:** Rand in Befundrot (`aria-invalid`), dazu der Fehlerhinweis im Ergebnisbereich.
- **Segmentauswahl:** Bahn in `row-hover`, gewähltes Segment in Fensterweiß mit Knopfkante und Schrift 600. Für zwei bis vier gleichrangige Optionen (Format, Berechtigung, Befundfilter).
- **Weitere Optionen:** aufklappbare Zeile mit weicher Linie darüber; seltene Einstellungen bleiben zugeklappt.

### Navigation
- **Seitenleiste:** zwei Gruppen mit 11-px-Überschrift („Weg zur Prüfung“, „Material“). Phasen tragen eine nummerierte Kreismarke (18 px), Materialzeilen ein Icon. Zeilen 30 px hoch; Hover `side-hover`, gewählt `side-selected` mit Schrift 600 und kammerblauer Nummer. Am Fuß der Projektordner als zweizeiliger Knopf.
- **Werkzeugleiste:** Ansichtstitel mit Unterzeile, Dateiauswahl, Hauptaktion, Vorschau-Schalter. Ein 2-px-Laufbalken an der Unterkante zeigt laufende Anfragen.
- **Werkzeugliste:** Zeilen mit Icon, Titel und zweizeiliger Unterzeile, gruppiert („Ohne KI“, „Mit Claude“). Die gewählte Zeile ist vollflächig kammerblau mit weißer Schrift.
- **Schmal:** Seitenleiste als Schublade, siehe Layout.

### Ergebnis und Befundliste
Der Ergebniskopf zeigt ein 20-px-Icon, einen Titel (17 px / 650) und einen Satz darunter. Darunter Kennzahlen als Paare aus Bezeichner (11 px) und Wert (15 px / 600), dann Filter und Legende, dann die Befunde in einem umrandeten Block. Ein Befund besteht aus Gewichts-Icon, Text mit optionalem Stufen-Etikett, „Zeile n“ rechts, Hinweisen und einer Metazeile aus Stelle, Gewicht in Worten und Regel-ID in Mono. Befunde sind nach Gewicht, dann nach Zeile sortiert. Lässt sich die Zeile zeigen, ist der ganze Befund ein Knopf und öffnet die Dateivorschau an der Stelle.

### Prüfvermerk
Der Kennzeichen-Baustein. Ein linierter Block in vier Spalten unter jedem Ergebnis, mit Kopfzeile „Prüfvermerk – Was geprüft wurde, womit, und was nicht.“ und den Zellen Datei, Profil, Prüfskript, Regelstand, Zeitpunkt, Befunde, Ergebnis (fett) und Nicht geprüft. Bezeichner 11 px in `text-2`, Werte 12 px. Darunter „Technische Details“ als zugeklappte Zeile mit Befehl, Exit-Code und Rohausgabe.

### Dateivorschau
Inspektor mit Mono-Text und Zeilennummern (52 px Spalte). Zeilen mit Befund tragen in der Nummernspalte die weiche Fläche und die Farbe des höchsten Gewichts; die angesprungene Zeile liegt auf Kammerblau-Schleier.

### Gespräch
Eigene Nachrichten als Kammerblau-Schleier-Block in Inhaltsbreite, Antworten als gerendertes Markdown ohne Rahmen, darüber jeweils eine 11-px-Absenderzeile. Arbeitsschritte stehen zugeklappt in Mono.

### Toast
Dunkle Pille unten in der Mitte für kurze Bestätigungen („Prompt kopiert“), verschwindet nach 2,6 s, angekündigt über `role="status"`.

### Named Rules
**The Prüfvermerk Rule.** Jedes Ergebnis eines Prüf-, Rechen- oder Exportlaufs endet mit dem Prüfvermerk, auch wenn nichts geprüft wurde. Die Zelle „Nicht geprüft“ fehlt nie.

**The Wortlaut Rule.** Exit-Code 0 heißt „Kein Befund der geprüften Art“, nie „bestanden“, „in Ordnung“ oder „erfolgreich geprüft“. Exit-Code 2 heißt „Nichts geprüft“. Die Oberfläche fällt kein Urteil über die Abgabe.

## Do's and Don'ts

### Do:
- **Do** jede neue Ansicht in das Fensterraster setzen: Eintrag in der Seitenleiste, Titel in der Werkzeugleiste, Liste und Detail in der Mitte.
- **Do** Farben, Abstände und Radien ausschließlich über die Tokens aus `style.css` beziehen und für jedes neue Farbtoken den dunklen Wert mitliefern.
- **Do** jedes Befundgewicht mit Icon, Beschriftung und Farbe zeigen (`i-alert`, `i-strict`, `i-note`) und die Legende neben die Befundliste stellen.
- **Do** unter jedes Ergebnis den Prüfvermerk setzen und die technische Ebene (Befehl, Exit-Code, Rohausgabe) zugeklappt darunter anbieten.
- **Do** neue Icons als `symbol` mit `viewBox="0 0 16 16"` in den Sprite legen, als Linie mit 1.4 px ohne Füllung.
- **Do** Zustände über Attribute steuern (`aria-selected`, `aria-current`, `aria-pressed`, `data-weight`, `data-state`) und die Klasse im Stylesheet daran hängen.
- **Do** den Fokusring (3 px `focus`) an jedem bedienbaren Element sichtbar lassen und `prefers-reduced-motion` respektieren.
- **Do** in der Du-Form und in den Begriffen des Skills schreiben: Befund, Stufe, Gewicht, Herkunft, Platzhalter.

### Don't:
- **Don't** einen Lauf mit Exit-Code 0 „bestanden“ nennen oder mit Grün oder Haken auszeichnen.
- **Don't** eine Stufe, ein Gewicht oder einen Zustand allein über Farbe ausdrücken.
- **Don't** Inline-Styles, Inline-Skripte, Webfonts, CDN-Dateien oder fremde Bilder verwenden; die CSP blockiert sie. Erlaubt sind eigene Dateien und eingebettete `data:`-Bilder im Stylesheet.
- **Don't** einen Build-Schritt, ein Framework oder eine Abhängigkeit voraussetzen; die Oberfläche besteht aus statischen Dateien.
- **Don't** Kammerblau als Schmuckfläche, für Überschriften oder für Befunde einsetzen.
- **Don't** einen zweiten Akzent einführen; Rot, Ocker und Schiefer bleiben den Befunden vorbehalten, Grün der Einrichtung.
- **Don't** verankerte Bereiche mit weichen Schatten abheben; Schatten gehören Schaltflächen (Knopfkante) und Überlagerungen.
- **Don't** Rohausgabe, Exit-Codes oder Regel-IDs in den Vordergrund stellen; sie stehen in der Metazeile oder unter „Technische Details“.
