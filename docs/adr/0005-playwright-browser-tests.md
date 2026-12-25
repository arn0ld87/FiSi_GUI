# ADR 0005: Playwright für Browser-Tests, nur als Dev-Abhängigkeit

- Status: angenommen
- Datum: 2026-12-20
- Ergänzt: [ADR 0002](0002-web-core-no-build-own-origin.md)

## Kontext

Die bisherigen Tests prüfen Module unter Node und Python. Mehrere Fehler aus dem Gutachten (F01, F06, F07, #44, #45, #46) zeigten sich erst im Zusammenspiel von Oberfläche, Zeitverhalten und Browser-Speicher: ein Dateiwechsel im Editor, ein Klick, ein Dialog, ein Export. Ein Modultest sieht solche Fehler nicht. Gebraucht wird ein kleiner Satz echter Abläufe im Browser, der danach den gespeicherten Endstand (IndexedDB, Projektordner) mit festen Sollwerten vergleicht.

ADR 0002 verlangt, dass der Web-Kern ohne Build-Schritt auskommt. Das Repo hatte bisher keine npm-Abhängigkeit.

## Entscheidung

1. **Playwright mit Chromium und WebKit**, nur für Tests. `@playwright/test` steht in `facharbeit/gui/package.json` als `devDependency` in einer festen Version (ohne `^`), `package-lock.json` liegt im Repo, die CI installiert mit `npm ci`.
2. **Nichts davon wird ausgeliefert.** `build_web.py` kopiert nur den Ordner `static/`. `node_modules/`, Berichte und Testergebnisse stehen in `.gitignore`. Der Web-Kern bleibt ohne Build-Schritt.
3. **Sollwerte stehen als Literale im Test**, nie berechnet vom geprüften Code. Der Test liest nach jedem Ablauf, was wirklich gespeichert ist.
4. **Keine KI-Aufrufe.** Gespräche im Verlauf werden direkt in IndexedDB angelegt.
5. Die CI führt die Tests in einer Matrix mit getrennten Jobs und harten Zeitlimits aus und lädt den Bericht nur bei einem Fehlschlag hoch.

## Folgen

- Es gibt die erste npm-Abhängigkeit im Repo. Sie ist nur für Entwickler und CI nötig; wer die Oberfläche nur nutzt, braucht weder Node noch npm.
- Playwright und der Browser müssen gelegentlich aktualisiert werden. Das geschieht bewusst per Pull Request mit neuer Lockfile, nicht automatisch.
- Die Tests brauchen Zeit für Pyodide beim ersten Rechnen; ihre Wartezeiten sind großzügig, aber begrenzt.
- Chromium und Playwright-WebKit werden geprüft. WebKit ist kein Test auf einem echten iPhone oder in Safari; Firefox und echte Apple-Geräte bleiben ungeprüft.

## Verworfen

- **Eigenes CDP-Skript** (Chrome DevTools Protocol ohne Framework): keine Abhängigkeit, aber Warteregeln, Selektoren, Fehlersuche und Berichte müssten wir selbst pflegen. Genau das nimmt uns Playwright ab.
- **`npx playwright` mit fester Version, aber ohne Lockfile:** zieht die Abhängigkeiten von Playwright bei jedem Lauf neu und unterschiedlich auf; ein Lauf ist dadurch nicht reproduzierbar.
