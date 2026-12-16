Modus: `/fisi-export` (Skill abschlussarbeit). Die Quelldatei habe ich zuerst in den Scratchpad kopiert, weil `export.sh` neben die Quelle schreibt. Der Skill-Ordner blieb unverändert.

**Kopiert**
- von `examples/beispiel-3-ansible-patchmanagement.md`
- nach `/private/tmp/claude-501/-Volumes-T7-Projekte-facharbeit/70e049ae-39be-49f5-845d-dd94bf5bc94d/scratchpad/s12/beispiel-3-ansible-patchmanagement.md`

**Vorab-Prüfung** mit `python3 scripts/check_doc.py` auf der Kopie (Exit 0, das heißt nicht "abgabefertig"):
- Offene Platzhalter: 0. Ein Rückfragen-Stopp war deshalb nicht nötig.
- Geheimnisse, Rechenfehler in Summenzeilen, Floskeln: je 0.
- Abbildungen und Tabellen, 2 Hinweise:
  - Im Text steht ein Verweis auf "Abb. 6", aber es gibt keine Abbildung mit dieser Nummer.
  - Von 3 Tabellen hat nur 1 die Beschriftung "Tabelle N: …". Bei einer echten IHK-Doku wäre das zu ergänzen.
- Das Dokument ist ein **fiktives Lernbeispiel** (so gekennzeichnet) und mit gut einer Seite Fließtext nur ein Auszug. Die Hinweise dienen hier nur zur Information.

**Export** mit `scripts/export.sh <Kopie> docx` (Pandoc, nummerierte Überschriften, Inhaltsverzeichnis). Exit 0. Das Skript meldet: "DOCX erstellt: …/s12/beispiel-3-ansible-patchmanagement.docx (Inhaltsverzeichnis in Word mit F9 aktualisieren)".

**Nachweis, dass die Ausgabedatei existiert**
```
-rw-r--r--  13878  12 Nov. 13:57  .../scratchpad/s12/beispiel-3-ansible-patchmanagement.docx
-rw-r--r--   3771  12 Nov. 13:56  .../scratchpad/s12/beispiel-3-ansible-patchmanagement.md
file: Microsoft Word 2007+
```
Die DOCX ist ein gültiges ZIP mit 16 Teilen. Eine Rückkonvertierung mit `pandoc -t plain` ergibt "Table of Contents" und "1 Beispiel 3: Automatisiertes Patchmanagement …" mit dem erhaltenen Hinweis "FIKTIVES LERNBEISPIEL". Die Umlaute sind korrekt.

Vollständiger Pfad der Ausgabe: `/private/tmp/claude-501/-Volumes-T7-Projekte-facharbeit/70e049ae-39be-49f5-845d-dd94bf5bc94d/scratchpad/s12/beispiel-3-ansible-patchmanagement.docx`

**Hinweise zum Ergebnis (Nachher-Prüfung nach `export.md`)**
- Das Inhaltsverzeichnis ist beim Öffnen in Word mit F9 zu aktualisieren, sonst bleibt es leer oder veraltet.
- Die DOCX habe ich nicht in Word geöffnet. Geprüft habe ich nur Dateityp und Textinhalt. Layout, Seitenumfang und Tabellenbreiten sind ungeprüft.
- Das Dokument hat kein YAML-Front-Matter (Titel, Autor, Datum). Die Titelei der DOCX ist daher minimal. Für eine echte Abgabe das Front-Matter aus `export.md` ergänzen.
- Eine Word-Formatvorlage der Schule oder des Betriebs lässt sich mit `REFERENCE_DOCX=vorlage.docx` setzen. Hier wurde keine verwendet.
- Die Leipziger Abgabe-PDF (Reihenfolge der Teile, Kunden-/Admindoku mit eigener Seitenzählung, höchstens 4 MB) kann der Skill nicht automatisch zusammensetzen. Die Teile einzeln exportieren und selbst zusammenfügen, etwa mit `pdfunite`. Das ist hier nicht relevant, weil es um DOCX und ein Lernbeispiel geht.

**Offene Fragen**
- Soll der Export für eine echte eigene Arbeit statt dieses Lernbeispiels wiederholt werden, dann mit Front-Matter, Abbildungsverweis (Abb. 6) und durchgehend beschrifteten Tabellen?
- Gibt es eine Word-Formatvorlage von Schule oder Betrieb?
