# FISI-GUI für den Mac: Kurzbrief

**Ein Satz:** Eine native Mac-App führt Prüflinge ohne Vorwissen durch Antrag, Dokumentation, Abgabe und Fachgespräch.

**Für wen:** Auszubildende und Umzuschulende (FISI und verwandte Berufe), die zum ersten Mal eine Abschlussarbeit schreiben.

**Warum nativ:** Menüs, Tastenkürzel, Ordnerauswahl, Rechtschreibprüfung und Fenster verhalten sich wie in jeder anderen Mac-App.

## Umfang

- Alle Ansichten aus `screens/INDEX.md`.
- Prüfskripte, Claude-Läufe, Verlauf und Fortschritt kommen vom vorhandenen Python-Server.
- Regeln für Fahrplan, Aufgaben, Prompts und Rechner kommen aus den vorhandenen JavaScript-Modulen (JavaScriptCore). Neu sind nur die Ansichten.

## Nicht im Umfang

- Ersatz der Tauri-App. Sie bleibt als Download für ältere macOS-Versionen und für Macs ohne Python.
- Eigener API-Schlüssel (BYOK), iPhone, Synchronisierung.
- Notarisierung und automatische Updates.

## Voraussetzungen

macOS 26, Python ab 3.10. Claude Code, pandoc und typst sind freiwillig; was fehlt, steht unter „Einrichtung“.

## Aussehen

Systemwerk aus `DESIGN.md`: dunkel, eckig, Eisblau nur für Aktion, Auswahl, Link und Fokus, Archivo und Geist Mono. Fensterrahmen, Seitenleiste, Menüs und Dialoge bleiben die von macOS. Einen hellen Modus gibt es wie in der Web-Version nicht.
