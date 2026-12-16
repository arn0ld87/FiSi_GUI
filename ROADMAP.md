# Roadmap

Reihenfolge, keine Termine. Eine Phase gilt als fertig, wenn Tests laufen und die Oberfläche im Browser geprüft ist.

## Phase 1 – Design wie alex-schneider.dev

- [ ] Tokens auf Systemwerk umstellen (dunkel, Eisblau, eckig), siehe [DESIGN.md](DESIGN.md)
- [ ] Archivo und Geist Mono selbst gehostet
- [ ] Bildmarke und App-Symbol
- [ ] Kontraste der Befundfarben prüfen
- [ ] `facharbeit/DESIGN.md` ablösen

## Phase 2 – Auftritt auf alex-schneider.dev

- [ ] Abschnitt auf der Startseite (prominent, unter dem Hero)
- [ ] Projektseite mit Screenshots, Grenzen, Status
- [ ] Bilder: Key Visual, Open-Graph-Bild, App-Symbol
- [ ] Ehrlicher Status: Was gibt es schon, was folgt

## Phase 3 – Browser-Kern

- [x] `Backend`-Interface in der UI, `HttpBackend` für die lokale Variante ([API.md](API.md))
- [x] Skill-Inhalte als statische Assets bündeln
- [x] Prüfskripte in Pyodide (Web Worker), Ergebnisformat unverändert
- [x] Verlauf in IndexedDB
- [x] KI-Funktionen im Web ausgeblendet, ein Hinweis „KI-Funktionen folgen“
- [ ] Beta ohne KI auf eigener Subdomain, vorgesehen `fisi.alex-schneider.dev` ([ADR 0002](docs/adr/0002-web-core-no-build-own-origin.md)); Konfiguration in [`deploy/web/`](deploy/web/README.md), Ausrollen offen
- [x] DOCX und PDF im Browser lesen: DOCX mit eigenem Umwandler in Pyodide, PDF mit pdf.js ([Issue #11](https://github.com/arn0ld87/FiSi_GUI/issues/11))
- [x] Führung für Prüflinge ohne Vorwissen: Fahrplan, nächster Schritt, Befunde als Aufgaben ([Issue #7](https://github.com/arn0ld87/FiSi_GUI/issues/7))

## Phase 4 – Online mit BYOK

- [ ] Schlüsselverwaltung im Browser (nur Sitzung oder bewusst speichern, löschbar)
- [ ] Messages API mit Streaming und Tool Use statt Claude Code
- [ ] Datei öffnen per Auswahl oder Drag & Drop, nichts wird hochgeladen
- [ ] Kostenhinweis je Lauf (Tokens), Abbrechen
- [ ] CSP und Datenschutzhinweis; Fehlermeldung bei gesperrtem Browser-Zugriff der Organisation
- [ ] KI-Funktionen in der Web-Version freischalten

## Phase 5 – Desktop-Apps

- [ ] Tauri 2: macOS, Windows, Linux aus demselben Kern
- [ ] Optional lokales Claude Code und pandoc/typst als Sidecar
- [ ] Signierung (macOS Notarisierung, Windows), Builds in CI
- [ ] Downloads auf der Projektseite

## Phase 6 – iPhone-App

- [ ] Tauri 2 iOS-Build
- [ ] Touch-Layout (Zielgrößen 44 px, eine Spalte)
- [ ] Dateien über die Dokumentenauswahl
- [ ] App-Store-Regeln zu BYOK prüfen; Verteilung zuerst über TestFlight

## Später

- Weitere Berufe und Kammern über Profile des Skills
- Android (fällt bei Tauri 2 mit ab)
- Offline-Modus der Prüfskripte über Service Worker
