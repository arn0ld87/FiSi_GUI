# Mitarbeit

## Ablauf

1. Issue anlegen oder vorhandenes nehmen.
2. Branch von `main`: `feat/…`, `fix/…`, `docs/…`, `chore/…`.
3. Pull Request mit kurzer Beschreibung, Screenshot bei UI-Änderungen.
4. Kein direkter Push auf `main`.

## Commits

[Conventional Commits](https://www.conventionalcommits.org/), auf Englisch:

```
feat(gui): show unchecked aspects under every result
fix(server): reject host headers other than localhost
docs: describe BYOK data flow
```

## Sprache

- Code, Kommentare, Commits: Englisch.
- Oberfläche und Dokumentation: Deutsch, Du-Form.

## Regeln

- Lokale Variante ohne Build-Schritt und ohne Python-Abhängigkeiten halten.
- Prompts kommen aus `commands/fisi-<modus>.md` des Skills, nicht aus der Oberfläche.
- Nie „bestanden" oder gleichwertige Urteile in Texten der Oberfläche.
- Keine echten Unterlagen in Tests oder Beispielen; nur fiktive Daten.
- Farben und Schriften nur über die Tokens aus [DESIGN.md](DESIGN.md).

## Prüfen vor dem Pull Request

Welche Tests zu welcher Änderung gehören, steht in [docs/TESTING.md](docs/TESTING.md). Immer:

```bash
python3 facharbeit/gui/tests/test_gui.py
```

Browser-Abläufe (Playwright, einmalig `npm ci` und `npx playwright install chromium` in `facharbeit/gui`; dann `npx playwright test` ebenda): nötig, wenn Du Editor, Rechner, Fahrplan oder die Projekt-Sicherung der Web-Version änderst.

Dazu die Oberfläche starten und die geänderte Ansicht im Browser ansehen, auch bei 680 px Breite.
