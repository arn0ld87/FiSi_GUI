# Gestaltung

Gilt für alles, was `scripts/export.sh` als PDF setzt (`assets/fisi.typ`). Vorbild ist ein eingereichter Projektantrag: sachlich, eine Schriftfamilie, keine Farbe. Was die IHK verlangt (Schriftgrad, Zeilenabstand, Blocksatz, Format, Seitenzählung, Deckblattangaben, Reihenfolge), steht mit Status in der Kammerdatei; diese Datei sagt, wie der Export setzt und woran man es am PDF prüft. Alles hier ist Voreinstellung des Skills (E), keine Vorgabe. Verlangt die Kammer etwas anderes, vor dem Export anpassen und die Abweichung nennen.

## Regeln und ihre Prüfung

| Regel | Umsetzung im Export | Am PDF prüfen |
|---|---|---|
| Schriftgrad und Zeilenabstand | Carlito 11 pt, Zeilenvorschub 20,14 pt. Das ist „1,5-zeilig“ nach Word-Maß: 1,5 × natürliche Zeilenhöhe der Schrift (1,2207 em). 1,5 × Schriftgrad (16,5 pt) wäre enger als Word und fasst mehr Text je Seite | Abstand zweier Grundlinien im Fließtext messen: 20,1 bis 20,2 pt |
| Blocksatz, A4, einseitig | Blocksatz mit Silbentrennung, Ränder 25 mm ringsum; Wortabstände werden gedehnt, kaum gestaucht | `check_pdf.py`: Format A4 hoch |
| Eine Schriftfamilie, Schwarz | Carlito (metrisch gleich zu Calibri, OFL, liegt in `assets/fonts`) für Text, Überschriften, Tabellen, Kopf und Fuß; einzige zweite Farbe ist das Grau der Linien | `check_pdf.py`: nur Carlito-Schnitte, alle eingebettet |
| Überschriften zurückhaltend | fett, schwarz; Ebene 1 in 13 pt, Ebene 2 und 3 in 11 pt, Ebene 4 kursiv. Die Nummer steht im Markdown (`# 1 Einleitung`), der Satz zählt nicht selbst | keine doppelte Nummer („1 1 Einleitung“) |
| Tabellen nur mit waagerechten Linien | graue Haarlinien (0,4 pt) über und unter jeder Zeile, keine senkrechten Linien, Kopfzeile fett, Zellen linksbündig, einzeilig (13,43 pt). Tabellen ohne Breitenangabe füllen den Satzspiegel | Sichtprüfung einer Tabellenseite |
| Kopf- und Fußzeile | Kopf: Kurztitel links, Name rechts, Linie darunter. Fuß: Linie, rechts „Seite x von y“, links ein freier Text (`FUSSTEXT`). Beides in 9 pt | jede Seite außer dem Deckblatt trägt „Seite x von y“ |
| Deckblatt ist Seite 1 | eigene Seite ohne Kopf und Fuß mit den Angaben aus dem Front-Matter; es zählt als Seite 1, die Zählung wird ab Seite 2 gedruckt | `pdftotext -f 1 -l 1`: die geforderten Angaben, kein „Inhaltsverzeichnis“ |
| Inhaltsverzeichnis auf gesondertem Blatt | eigene Seite nach dem Deckblatt, danach Seitenwechsel; Abbildungs- und Tabellenverzeichnis mit `LOF=1`, `LOT=1` | Seite 2 beginnt mit „Inhaltsverzeichnis“, Kapitel 1 auf einer neuen Seite |
| Kunden- und Administratordokumentation zählen ab 1 | die Überschriften `# Kundendokumentation` und `# Administratordokumentation` beginnen eine neue Seite, setzen die Zählung auf 1 und zeigen im Kopf den Namen des Teils; „von y“ ist der Umfang dieses Teils | `check_pdf.py`: je Teil eine Zeile mit Seitenbereich |
| Antrag und Nachweisblatt vor dem Textteil | `ANTRAG_PDF=…` und `NACHWEIS_PDF=…` binden die PDF-Seiten nach dem Inhaltsverzeichnis ein, verkleinert im Satzspiegel mit Rahmen, damit Kopf, Fuß und Zählung durchlaufen | Seitenzahl = eigene Seiten + Seiten der eingebundenen Dateien |
| Bilder bleiben auf der Seite | höchstens Satzspiegelbreite, höchstens 45 % der Satzspiegelhöhe (`MAXIMGHEIGHT`) | kein Bild läuft über den Rand |
| Beschriftungen stehen im Text | „Abb. 3: …“ im Alt-Text, „Tabelle 2: …“ über der Tabelle; der Satz fügt keine zweite Zählung hinzu | Nummern im PDF = Nummern im Markdown |
| Diagramme druckfest | Mermaid wird vorab als Bild gerendert (Thema `neutral`, weißer Grund); Regeln für Graustufen in `diagramme.md` | Diagramm ist Bild, nicht Code |
| Kein Text geht verloren | – | `check_pdf.py --quelle dokument.md`: 0 fehlende Wörter |

## Zählen und Drucken sind zweierlei

- **Zählbeginn:** Welche Seite als Seite 1 zählt, gibt die Kammer vor, falls sie es regelt (Kammerdatei). Leipzig zählt ab dem Deckblatt (V, MB 04-149).
- **Sichtbare Zahl:** Ob die Zahl auch auf dem Deckblatt stehen muss, ist für Leipzig nicht belegt (NV). Der Export druckt sie ab Seite 2 (E). Eine fehlende Zahl auf dem Deckblatt ist kein Pflichtfehler.
- **Eigene Bereiche:** Die eingebundene Antragskopie und das Nachweisblatt laufen in der Seitenzählung des Hauptteils mit, behalten aber ihre eigenen Abbildungs- und Tabellennummern. „Abb. 1“ darf deshalb im Antrag und im Textteil stehen. Doppelt ist eine Nummer nur innerhalb desselben Teils.
- **Verzeichnisse:** Abbildungs- und Tabellenverzeichnis erfassen nur die Markdown-Quelle, nicht die eingebundenen PDF-Seiten.

## Was der Nutzer selbst entscheidet

- **Kurztitel und Fußtext** (`KURZTITEL`, `FUSSTEXT`): Ohne Angabe steht im Kopf der Untertitel aus dem Front-Matter. Ob die Prüflingsnummer in den Fuß gehört, ist nicht vorgegeben (NV).
- **Andere Schrift** (`FONT`, `FONTPATH`): möglich, dann stimmt der Zeilenvorschub von 20,14 pt nicht mehr automatisch; er gilt für Carlito und Calibri bei 11 pt. Wert mit `ZEILENVORSCHUB` anpassen und die Seitenzahl neu prüfen.
- **Zeilenabstand in Tabellen**: einzeilig. Verlangt jemand anderthalbzeilig auch dort, `TABELLENZEILE=20.14pt`.
- **Ränder**: 25 mm sind eine Annahme; gibt die Kammer in ihrer Datei andere vor, gelten diese.

## Grenzen

- Der Export setzt die Form, nicht den Inhalt: Ob der Textteil im vorgegebenen Umfang liegt, zeigt `check_pdf.py --quelle … --min-pages … --max-pages …` mit den Werten der eigenen Kammer. Die Zählung ist vorsichtig (die Übergangsseite zum Quellenverzeichnis zählt mit).
- Eingebundene PDF-Seiten werden verkleinert. Verlangt der Prüfungsausschuss den Antrag in Originalgröße, die Teile einzeln exportieren und mit `pdfunite` zusammenfügen; dann stimmt „Seite x von y“ nicht über alle Teile.
- DOCX und HTML bekommen diese Gestaltung nicht. Für Word braucht es eine Formatvorlage (`REFERENCE_DOCX`).
