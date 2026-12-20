## Was ändert sich und warum

<!-- Kurz und konkret: was ist neu oder behoben, und welches Problem löst das? -->

## Issue

Closes #

## Geprüft

<!-- Pfade relativ zu `facharbeit/`. Nicht Zutreffendes streichen. -->

- [ ] `python3 gui/tests/test_gui.py`
- [ ] `python3 gui/build_web.py`, danach die `gui/tests/test_*.mjs`
- [ ] `npx --yes eslint@10.17.0 --config gui/eslint.config.mjs gui/fisi_gui/static`
- [ ] Bei Änderungen an `gui/fisi_gui/static/`: `npx playwright test` in `facharbeit/gui`, Ansicht im Browser angesehen (auch bei 680 px Breite)
- [ ] Bei Änderungen an Skripten: `python3 abschlussarbeit/tests/test_scripts.py`
- [ ] `CHANGELOG.md` ergänzt
- [ ] Keine Daten Dritter und keine Secrets im Diff; Tests und Beispiele nur mit fiktiven Daten
- [ ] Commits als Conventional Commits auf Englisch

## Screenshots

<!-- Nur bei Änderungen an der Oberfläche: vorher und nachher. -->
