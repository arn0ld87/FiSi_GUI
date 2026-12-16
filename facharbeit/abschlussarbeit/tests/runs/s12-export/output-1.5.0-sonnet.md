Modus: `/fisi-export`, Eingabe `examples/beispiel-3-ansible-patchmanagement.md`, Format DOCX.

**Ergebnis**

DOCX erstellt: `examples/beispiel-3-ansible-patchmanagement.docx` (13,7 KB, neben der Quelldatei; die Markdown-Quelle ist unverändert). Pandoc war vorhanden, der Export lief mit Exit 0.

**Stichprobe der Ausgabedatei**

- Alle 3 Tabellen sind enthalten.
- Der YAML-Codeblock ist enthalten.
- Umlaute und Sonderzeichen (Ø, €, ×, −) sind korrekt.
- Das Inhaltsverzeichnis musst du in Word mit F9 aktualisieren.
- Die DOCX hat nicht die Gestaltung des PDF (Deckblatt, Kopf-/Fußzeile). Eine Schul- oder Betriebsvorlage setzt du mit `REFERENCE_DOCX=vorlage.docx`.

**Vorprüfung mit `check_doc.py` (Exit 0, keine Befunde bei Platzhaltern, Geheimnissen, Rechnung, Floskeln)**

- Offene Platzhalter: 0. Es stehen also keine `[[OFFEN …]]`-Marker in der DOCX.
- Summen: 600 € + 165 € = 765 € stimmt. Einsparung 6 h × 55 € = 330 €/Monat stimmt. Amortisation 765 / 330 ≈ 2,3 Monate stimmt.
- Zwei Hinweise zu Abbildungen und Tabellen:
  - Der Text verweist auf Abb. 6, es gibt aber keine Abbildung mit dieser Nummer.
  - Von 3 Tabellen hat nur eine die Beschriftung `Tabelle N: …`. Bei einer IHK-Doku ist das empfohlen.
- Exit 0 heißt nicht "abgabefertig". Es ist eine mechanische Prüfung.

**Einordnung**

- Die Datei ist ein fiktives Lernbeispiel aus `examples/`, keine Prüfungsleistung. Ihre Zahlen und Formulierungen dürfen nicht in eine echte Arbeit wandern (der Kasten "FIKTIVES LERNBEISPIEL" steht im Dokument).
- Es gibt keine `projektakte.md` im Arbeitsverzeichnis und damit keinen protokollierten KI-Einsatz. Deshalb habe ich nicht nach der KI-Kennzeichnung gefragt. Sollte daraus eine echte Abgabe werden, gilt für die IHK zu Leipzig: KI-Einsatz an jeder Einsatzstelle mit Werkzeug, Modell und Datum kennzeichnen.

**Offene Punkte**

- Typst und `mmdc` sind auf diesem Rechner nicht installiert. Für DOCX ist das ohne Folgen. Für ein PDF bräuchte es Typst (ab 0.14), und für Mermaid-Diagramme `mmdc`.
- Die Abgabe-PDF für Leipzig (Deckblatt, Antrag, Nachweisblatt, `check_pdf.py`) war nicht gefragt und wurde nicht erzeugt.

**Nächster Schritt**

Willst du das PDF? Dann nenne ich den Weg dorthin, sobald Typst installiert ist.
