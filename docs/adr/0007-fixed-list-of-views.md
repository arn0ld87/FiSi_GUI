# ADR 0007: Feste Liste der Ansichten statt Selbstanmeldung

- Status: angenommen
- Datum: 2026-12-22
- Ergänzt: [ADR 0002](0002-web-core-no-build-own-origin.md)

## Kontext

Eine neue Ansicht brauchte bisher Eingriffe an mehreren Stellen in `app.js`: Titel, Seitenleiste, Verfügbarkeit und den Zweig, der sie anzeigt. Dass der Editor vor dem Verlassen speichert, stand als Sonderfall in der Navigation. Jede Ansicht prüfte selbst, ob sie nach dem Laden noch offen ist. „Schreiben“ und „Antrag geführt“ taten das nicht und konnten die nächste Ansicht überschreiben.

Ohne Build-Schritt (ADR 0002) findet der Browser neue Module nicht von selbst. Irgendeine Datei muss sie importieren.

## Entscheidung

1. `views.js` enthält die feste Liste der Ansichten. Ihre Reihenfolge ist die Reihenfolge in der Seitenleiste.
2. Jede Ansicht beschreibt sich selbst: Adresse, Titel, Symbol, Platz in der Seitenleiste, ob das Backend sie anbietet und wie sie gezeigt wird. Der Typ `View` steht in `navigation.js`.
3. `navigation.js` kennt keine Ansicht beim Namen. Eine Ansicht darf das Verlassen aufhalten (`leave`). Beim Anzeigen bekommt sie `isOpen()` und fragt damit nach jedem Warten, ob sie noch zeichnen darf.
4. Die Phasen stehen nicht in der Liste. Sie entstehen aus den Daten in `modes.py`.

## Verworfen

- **Ansichten melden sich beim Laden selbst an.** Eine Datei muss sie trotzdem importieren, und die Reihenfolge in der Seitenleiste hinge an der Ladereihenfolge.
- **Plugin-System mit nachladbaren Modulen.** Außer diesem Repo liefert niemand Ansichten.

## Folgen

- Eine neue Ansicht braucht ein eigenes Modul sowie einen Import und einen Eintrag in `views.js`. `app.js` bleibt unverändert.
- Vergisst eine Ansicht `isOpen()` nach dem Warten, überschreibt sie wieder die nächste. Ein Browser-Test prüft das für jede eingetragene Ansicht außer dem Rechner, der nicht wartet, und „Deine Dateien“. Neue Ansichten gehören in die Liste in `views.spec.mjs`.
- Der Zähler neben „Verlauf“ bleibt ein Sonderfall in `app.js`, weil ihn nur eine Ansicht braucht.
