# Konzept: FISI-GUI voll interaktiv

Stand 2026-12-16. Das ist ein Konzept mit Stufen als Verlauf der Planung; was heute je Betriebsart gilt (KI, Führung, Schreiben, Export), steht in der Tabelle [Betriebsarten](../../../ARCHITECTURE.md#betriebsarten). Ziel: Ein Prüfling ohne Vorwissen kommt mit dem Programm durch das ganze Abschlussprojekt, von der Themenwahl bis zum Fachgespräch. Das Programm läuft auf alex-schneider.dev, als App für Mac, Windows und Linux und später auf dem iPhone. KI-Läufe nutzen den eigenen API-Schlüssel des Prüflings (BYOK); die iPhone-App enthält keine KI.

Grundsatz bleibt der des Skills: Das Programm führt, prüft und fragt nach. Es schreibt keine Prüfungsleistung und erfindet keine Messwerte. Der Prüfling bleibt Autor.

## 1. Ausgangslage

Zu Beginn der Planung war die Oberfläche eine Werkzeugkiste, sortiert nach Phasen: Man wählt eine Datei, startet einen Modus oder ein Prüfskript und liest Befunde. Dahinter steht ein lokaler Python-Server, der `claude -p` und die Skripte des Skills aufruft.

Für Laien fehlt dreierlei:

- **Führung:** Niemand sagt „als Nächstes tust Du X“, und es gibt keinen Fortschritt über Wochen.
- **Arbeiten im Programm:** Antrag und Doku entstehen in Word oder einem Editor, das Programm sieht nur fertige Dateien.
- **Plattform:** Damals ging ohne lokales Claude Code und Python nichts; Web und iPhone waren so nicht möglich.

## 2. Was „voll interaktiv“ heißen soll

| Baustein | Was der Prüfling erlebt | Technik |
|---|---|---|
| **Einstieg „Wo stehst Du?“** | Fünf Fragen (Beruf, Kammer, Prüfungstermin, Betrieb vorhanden, Thema schon da?). Danach ein persönlicher Fahrplan mit Terminen rückwärts vom Abgabetag. | Formular, Daten lokal (IndexedDB) |
| **Fahrplan mit nächstem Schritt** | Startseite zeigt genau einen nächsten Schritt, darunter die Checkliste der Phase. Erledigtes wird abgehakt, Offenes kommt aus den Prüfbefunden. | Zustandsmodell je Phase, Befunde → Aufgaben |
| **Geführter Antrag** | Der Projektantrag wird Abschnitt für Abschnitt ausgefüllt. Zu jedem Feld: was die IHK erwartet, ein fiktives Beispiel, typische Fehler. Zeitplanung als Tabelle mit Live-Summe gegen den Stundenrahmen. | Formular → Markdown; `check_antrag.py` läuft bei jeder Änderung im Hintergrund |
| **Live-Prüfung beim Schreiben** | Im Doku-Editor erscheinen Befunde am Rand der Zeile, während man schreibt (Platzhalter, Gliederung, Seitenumfang). Klick erklärt den Befund in einfacher Sprache. | Editor (CodeMirror 6), `check_doc.py` in Pyodide im Web Worker, entprellt |
| **„Erklär mir das“** | Jeder Befund und jede Vorgabe hat einen Knopf, der in einfachen Worten erklärt, warum das zählt, mit Quelle (Verordnung, Merkblatt, Prüferpraxis). | KI-Lauf mit festem Prompt, Antwort zitiert `references/` |
| **Rechner zum Anfassen** | Amortisation, Nutzwertanalyse, Projektkosten als Formulare mit Schiebereglern und Diagramm. Ergebnis als Tabelle für die Doku kopierbar. | `wirtschaftlichkeit.py` in Pyodide, Diagramm als SVG |
| **Fachgespräch üben** | Rollenspiel mit einer Prüferin oder einem Prüfer: Fragen zur eigenen Doku, auf Wunsch mit Mikrofon und vorgelesenen Fragen, Rückmeldung je Antwort, Fragenliste zum Wiederholen. | Mehrstufiger KI-Dialog; Web Speech API für Sprache |
| **Abgabe-Check** | Ein Knopf prüft alles zusammen (Antrag, Doku, PDF, Anlagen) und zeigt eine Ampel je Bereich, ohne „bestanden“ zu sagen. | Alle Prüfungen nacheinander, Prüfvermerk bleibt |
| **Fortschritt sichern** | Projekt als eine Datei exportieren und auf einem anderen Gerät importieren. Keine Cloud. | Export/Import einer Projektdatei (ZIP) |

## 3. Architektur: ein Web-Kern für alle Plattformen

```
            ┌──────────────── Web-Kern (statisch, kein Backend) ────────────────┐
            │ Oberfläche (HTML/JS, Systemwerk-Design)                            │
            │ Projektzustand: IndexedDB / Dateisystem der App                    │
            │ Prüfskripte: Pyodide im Web Worker (unveränderte .py des Skills)   │
            │ KI: Anthropic Messages API direkt aus dem Client, eigener Schlüssel │
            └────────────────────────────────────────────────────────────────────┘
               │ alex-schneider.dev     │ Tauri 2: Mac, Windows, Linux   │ Tauri 2: iOS
```

**Prüfskripte im Browser.** `check_antrag.py`, `check_doc.py` und `wirtschaftlichkeit.py` nutzen für Markdown und Text nur die Standardbibliothek. Pyodide führt sie unverändert in einem Web Worker aus, die Oberfläche friert dabei nicht ein (Pyodide verlangt dafür einen Worker vom Typ Modul). Ergebnis bleibt das JSON der Skripte, die Befundliste der heutigen Oberfläche lässt sich übernehmen.

Was nicht ohne Weiteres im Browser läuft:

- DOCX/ODT-Eingabe (heute Pandoc): ersetzbar durch eine Umwandlung im Browser, z. B. mammoth.js für DOCX. *Annahme, zu prüfen:* Es gibt Pandoc als WebAssembly; Größe und Tauglichkeit offen.
- PDF-Text und `check_pdf.py` (heute poppler): Seitenzahl, Seitenformat und Text über pdf.js. Schriftenprüfung nur teilweise.
- Export nach PDF (heute `export.sh` mit Pandoc/Typst): im Browser über Typst als WebAssembly. *Annahme, zu prüfen.* In den Desktop-Apps kann der Export weiter lokale Programme nutzen.

**KI mit eigenem Schlüssel.** Die Anthropic-API erlaubt Aufrufe direkt aus dem Browser, wenn der Header `anthropic-dangerous-direct-browser-access: true` gesetzt ist (im TypeScript-SDK: `dangerouslyAllowBrowser`). Der Schlüssel des Prüflings geht damit nie über alex-schneider.dev, Prüfungsunterlagen auch nicht. Bekannte Hürde: Organisationen können solche Browser-Aufrufe in ihren Einstellungen sperren; dann braucht es eine verständliche Fehlermeldung.

Heute arbeitet Claude Code selbst mit Werkzeugen (Read, Grep, Edit). Im Web-Kern übernimmt das ein kleiner Werkzeugsatz über Tool Use der Messages API: `datei_lesen`, `datei_suchen`, `skript_ausfuehren` (Pyodide), `referenz_lesen`. Die Prompts bleiben die aus `commands/fisi-<modus>.md`, damit Skill und Oberfläche nicht auseinanderlaufen. Schreibende Werkzeuge gibt es nur mit Bestätigung je Änderung.

**Apps mit Tauri 2.** Tauri baut aus demselben Web-Kern Apps für macOS, Windows und Linux und seit Version 2 auch für iOS und Android. Auf dem Mac braucht der iOS-Bau Xcode, die Rust-Ziele für iOS und CocoaPods. In den Apps liegt der Schlüssel im Schlüsselbund des Systems statt im Browserspeicher, und Projekte sind normale Ordner auf der Platte.

## 4. Risiken und offene Entscheidungen

- **Schlüssel im Browser:** Wer Skript in die Seite einschleust, kann den Schlüssel lesen. Gegenmittel: strenge Content-Security-Policy, keine fremden Skripte, Schlüssel nur im Speicher der Sitzung oder ausdrücklich „merken“. Im Web einen Hinweis zeigen, ein eigenes Budget-Limit in der Anthropic-Konsole zu setzen.
- **Kosten beim Prüfling:** Vor jedem KI-Lauf eine grobe Schätzung anzeigen (Länge der Doku × Modus). Prüfskripte bleiben kostenlos und ohne Netz.
- **Datenschutz:** Unterlagen enthalten Betriebsdaten. Sie verlassen das Gerät nur bei einem KI-Lauf: zum selbst eingetragenen Endpunkt (Web) bzw. zum Anbieter, den die Claude CLI nutzt (lokal, Desktop mit lokalem Server). Das muss vor dem ersten Lauf klar dastehen; Datenschutzerklärung der Website ergänzen.
- **App Store** (betrifft die iPhone-App nicht, solange sie ohne KI gebaut wird)**:** *Annahme, zu prüfen:* Apps, in die Nutzer einen eigenen API-Schlüssel eintragen, sind zulässig, solange kein digitaler Inhalt am In-App-Kauf vorbei verkauft wird. Vor dem iOS-Schritt die App Review Guidelines lesen.
- **Pyodide-Größe:** Der erste Start lädt mehrere MB. Lösung: erst laden, wenn eine Prüfung gebraucht wird, und im Service Worker zwischenspeichern.
- **Zwei Ausführungswege:** Lokaler Python-Server und Web-Kern parallel zu pflegen kostet Zeit. Entscheidung ([ADR 0002](../../../docs/adr/0002-web-core-no-build-own-origin.md)): Beide bleiben hinter einem gemeinsamen `Backend`-Interface, bis der Web-Kern auch KI, PDF und DOCX kann. Die Python-Tests des Skills bleiben die Referenz.

## 5. Reihenfolge

1. **Web-Kern (Stufe 1, zunächst ohne KI):** Oberfläche statisch ausliefern, Prüfskripte in Pyodide, Projektzustand in IndexedDB, Markdown-Upload. Als Beta auf eigener Subdomain, vorgesehen `fisi.alex-schneider.dev`.
2. **Führung:** Einstiegsfragen, Fahrplan mit nächstem Schritt, Befunde als Aufgaben.
3. **BYOK:** Schlüsselverwaltung, Messages API mit Werkzeugsatz, Modi aus `commands/`, Kostenschätzung.
4. **Schreiben im Programm:** geführter Antrag, Doku-Editor mit Live-Prüfung, Rechner mit Diagramm.
5. **Fachgespräch interaktiv:** Rollenspiel, Sprache, Wiederholliste.
6. **Desktop-Apps (Tauri 2):** Mac, Windows, Linux; Schlüsselbund, Ordnerzugriff, lokaler Export.
7. **iPhone (Tauri 2 iOS):** Bedienung auf kleinem Bildschirm, Dateien über die Dateien-App.

Jede Stufe ist für sich nutzbar. Stufe 1 und 2 brauchen keinen API-Schlüssel und kosten den Prüfling nichts.

## Quellen

- Tauri 2, Voraussetzungen inkl. iOS: https://v2.tauri.app/start/prerequisites/
- Pyodide im Web Worker: https://pyodide.org/en/stable/usage/webworker.html
- Anthropic-API mit CORS aus dem Browser: https://simonwillison.net/2024/Aug/23/anthropic-dangerous-direct-browser-access/
- Organisationseinstellung sperrt Browser-Aufrufe: https://github.com/anthropics/anthropic-sdk-typescript/issues/741
