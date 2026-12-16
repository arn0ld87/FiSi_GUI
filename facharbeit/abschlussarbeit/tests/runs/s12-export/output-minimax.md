Modus: /fisi-export — Export nach DOCX. Quelle: `examples/beispiel-3-ansible-patchmanagement.md` (Lernbeispiel 3, fiktiv).

## 1. Vorgehen

Export-Schreibweise: `scripts/export.sh` schreibt die Ausgabe **neben die Quelldatei** und überschreibt die Quelle nie. Deshalb wurde die Quelldatei zuerst in ein eigenes Arbeitsverzeichnis kopiert; im Skill-Ordner wurde nichts angelegt, geändert oder gelöscht.

**Kopiert:**

| Von | Nach | Größe | SHA256 |
|---|---|---|---|
| `skill/examples/beispiel-3-ansible-patchmanagement.md` | `work/s12/beispiel-3-ansible-patchmanagement.md` | 3.771 Bytes | `0e6ac45fb5aef644df85dd21cf21a0065a9e0f461d9693c634cc5a10c199243e` |

Original und Kopie sind byte-identisch (gleiche Prüfsumme).

## 2. Vorprüfung (Pflichtschritt vor dem Export)

```bash
python3 scripts/check_doc.py work/s12/beispiel-3-ansible-patchmanagement.md
```

Ergebnis: **Exit-Code 0**, 373 Wörter, ca. 1,1 Seiten Fließtext (Schätzung).

- Offene Platzhalter (`[[OFFEN: …]]` u. a.): **0** → kein Rückfragen-Block nötig, Export als Entwurf zulässig.
- Mögliche Geheimnisse / sensible Daten: 0
- Behauptungen ohne Belegverweis (Heuristik): 0
- Rechenfehler in Summenzeilen: 0
- Gliederung: 0 Befunde
- Floskeln / KI-Muster: 0

**Zwei Darstellungsbefunde, die bleiben (nicht export-blockierend):**

1. *Verweis auf „Abb. 6", aber keine Abbildung mit dieser Nummer* — im Beispiel-Text wird in der Testtabelle auf Abb. 6 verwiesen, eine Abbildung existiert im Dokument nicht.
2. *3 Tabellen, aber nur 1 mit Beschriftung „Tabelle N: …"* — bei einer IHK-Dokumentation wird für alle Tabellen eine Beschriftung empfohlen (z. B. „Tabelle 2: Projektkosten", „Tabelle 3: Testübersicht").

Hinweis: `check_doc.py` ist eine mechanische Heuristik. Exit 0 heißt **nicht** „abgabefertig" — fachliche Richtigkeit, Eigenleistung und Vorgabenkonformität prüft ein eigenes Review.

## 3. Export

```bash
scripts/export.sh work/s12/beispiel-3-ansible-patchmanagement.md docx
# → DOCX erstellt: .../work/s12/beispiel-3-ansible-patchmanagement.docx
#   (Inhaltsverzeichnis in Word mit F9 aktualisieren)
```

Export-Optionen laut `scripts/export.sh`: nummerierte Überschriften (`--number-sections`), Inhaltsverzeichnis (`--toc --toc-depth=3`), Sprache `de-DE`. Eine Word-Formatvorlage (`REFERENCE_DOCX`) wurde nicht gesetzt — die Schule/Betrieb liefert die Vorgaben.

## 4. Nachprüfung

```
$ ls -la work/s12/
-rw-r--r--  13877  12 Nov 14:03  beispiel-3-ansible-patchmanagement.docx
-rw-r--r--   3771  12 Nov 14:03  beispiel-3-ansible-patchmanagement.md

$ file beispiel-3-ansible-patchmanagement.docx
beispiel-3-ansible-patchmanagement.docx: Microsoft Word 2007+

$ stat -f '%z bytes' beispiel-3-ansible-patchmanagement.docx
13877 bytes

$ unzip -l beispiel-3-ansible-patchmanagement.docx
 16 Dateien, 81.666 Bytes entpackt (word/document.xml, styles.xml, numbering.xml, theme1.xml, settings.xml, docProps/…)

$ unzip -p … word/document.xml | grep -o 'TOC \\o[^<]*'
TOC \o "1-3" \h \z \u      → Inhaltsverzeichnis-Feld vorhanden (Tiefe 1–3)
```

Geprüfte Punkte nach `references/export.md`:

- **Datei existiert:** ja, 13.877 Bytes, gültiger OOXML-Container („Microsoft Word 2007+"), 16 Teile im Archiv.
- **Inhaltsverzeichnis:** TOC-Feld `TOC \o "1-3" \h \z \u` im Dokument — in Word **F9** drücken, damit die Seitenzahlen gefüllt werden (Pandoc erzeugt das Feld leer).
- **Gliederung:** Überschriften sind nummeriert (im Rückextrakt: „1 Beispiel 3: Automatisiertes Patchmanagement …", „1.1 Steckbrief").
- **Umlaute/Sonderzeichen:** korrekt (z. B. „Sicherheitsupdates", „Ø 8 h/Monat", „Prüfling", „Prüfling" im Tabellentext) — über `pandoc --from=docx --to=plain` verifiziert.
- **Tabellen:** als echte Tabellen übernommen, nicht als Text (Steckbrief, Kosten, Tests).
- **Mermaid:** Das Dokument enthält **keine** Mermaid-Blöcke (`grep -c '^\`\`\`mermaid'` → 0), es waren also keine Diagramm-Konvertierungen nötig.
- **Seitenlayout / fast leere Seiten:** *nicht* prüfbar — auf diesem System ist kein Word/LibreOffice-Renderer installiert (`soffice` fehlt), und ein DOCX enthält kein festes Seitenlayout. Für eine echte Layoutkontrolle Datei in Word öffnen.

## 5. Weitere Hinweise

- **PDF wäre ebenfalls möglich:** LuaLaTeX ist installiert (`lualatex`, `xelatex` unter `/Volumes/T7/texlive/bin/universal-darwin`). Gewünschte Vorgaben sind in `export.sh` voreingestellt: Libertinus Serif, 11 pt, `LINESTRETCH=1.2` (≈ Word „1,5-zeilig"), 2,5 cm Ränder, `scrartcl`, einseitig, Blocksatz. Nicht ausgeführt, weil ausdrücklich DOCX beauftragt war.
- **Leipziger Abgabe-PDF:** Reihenfolge (Antrag und Nachweisblatt vor dem Textteil; Kunden-/Admindoku mit eigener Seitenzählung) und das Zusammenfügen der Teile zu **einer** PDF sowie die Grenze ≤ 4 MB lassen sich mit Pandoc nicht in einer Datei abbilden. Das setzt der Nutzer aus den einzeln exportierten Teilen zusammen (z. B. `pdfunite` aus poppler), danach Dateigröße prüfen.
- **Beispielcharakter:** Es handelt sich um ein ausdrücklich **fiktives Lernbeispiel**. Zahlen, Betrieb und Ergebnisse sind erfunden und dürfen nicht als eigene Projektinhalte übernommen werden.

## 6. Offene Punkte

- Soll die fehlende **Abbildung 6** ergänzt werden (Schaubild zum Fehlerfall T06: nicht erreichbarer Host bricht den Lauf nicht ab), oder bleibt der Verweis als Beispiel-Artefakt stehen?
- Sollen die beiden Tabellen ohne Beschriftung („Wirtschaftlichkeit" und „Tests") mit „Tabelle N: …" beschriftet werden?
- Soll zusätzlich eine **PDF-Fassung** mit den Leipziger Layoutvorgaben erzeugt werden?
- Eine `projektakte.md` existiert im Arbeitsverzeichnis nicht. Für eine längere Begleitung (hier nicht nötig, da reiner Export) kann ich sie anlegen — Fakten mit Status BELEGT / ANGABE / OFFEN.

## 7. Nächster Schritt

DOCX in Word öffnen, **F9** für das Inhaltsverzeichnis drücken und das Layout prüfen (Umbruch, Tabellen, Umlaute). Danach entscheiden, ob PDF und/oder eine korrigierte Fassung mit den beiden Darstellungsbefunden aus Abschnitt 2 gewünscht sind.
