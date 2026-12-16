# Changelog

Format nach [Keep a Changelog](https://keepachangelog.com/de/1.1.0/), Versionen nach [SemVer](https://semver.org/lang/de/).

## [Unveröffentlicht]

### Hinzugefügt
- Projektdokumentation: README, PROJECT, ARCHITECTURE, API, DESIGN, ROADMAP, SECURITY, CONTRIBUTING, GLOSSARY, ADR 0001.
- ADR 0002: Web-Kern ohne Build-Schritt, auf eigener Subdomain, neben dem lokalen Server.

### Geändert
- Design wird auf „Systemwerk" von alex-schneider.dev umgestellt (in Arbeit).

### Behoben
- Zahlenfelder: `0.325` wurde als `0325` weitergegeben, die Stromkosten rechneten dann mit 325 €/kWh. Auch `14,025` kam als 14025 an. Oberfläche und Skripte lesen Zahlen jetzt nach derselben Regel.
- Stunden, Seiten und Jahre nehmen die deutsche Schreibweise (`15,5`) an; unmögliche Werte ergeben eine deutsche Meldung statt einer englischen.
- Befunde zeigen den Hinweis im Wortlaut statt interner Kennungen wie `nicht_uebertragbar`.
- Verlauf: Gleichzeitige Läufe überschreiben sich nicht mehr, und ein Prüfergebnis landet auch dann im richtigen Projektordner, wenn der Ordner währenddessen gewechselt wird.
- Verlauf: Sehr große Einträge und Einträge mit Unicode-Zeilentrennern gehen nicht mehr still verloren.

## [0.1.0] – 2026-12-16

### Hinzugefügt
- Erster Import der lokalen Oberfläche und des Skills `abschlussarbeit`.
