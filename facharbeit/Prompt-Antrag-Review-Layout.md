# Prompt: Projektantrag Hyper-V prüfen und sachlich setzen

Arbeitsverzeichnis: `/Volumes/T7/Projekte/facharbeit`. Antworte auf Deutsch.

## Auftrag

Prüfe meinen Projektantrag `Projekt/Projektantrag-Hyper-V.pdf` (FISI-Umschulung, IHK zu Leipzig, schulischer Übungsantrag) fachlich und formal und baue daraus eine **Abgabefassung**: ein sachliches Dokument, dessen Gestaltung sich aus den Anforderungen ergibt. Die jetzige Fassung ist eine Markenfassung (Geist 9,5 pt, orange Abschnittsnummern, Mono-Kicker in Versalien, 40 mm Nummernrand, farbige Hinweiskästen). Genau dieser Look lässt sie nach KI-Entwurf aussehen.

## Ausgangslage

- Das PDF ist ein Bauprodukt. Text: `Projekt/projektantrag-hyperv.md`. Gestaltung: `Projekt/layout/antrag.latex` (Pandoc-Template) und `Projekt/layout/antrag.lua` (Filter, ändert keinen Wortlaut, enthält die Rechenprobe der Stunden). Bau: `Projekt/layout/build.sh`. Wortabgleich Quelle gegen PDF: `Projekt/layout/check.py`.
- Hintergrund zum Projekt: `Projekt/projektakte.md`, letzte Sprachüberarbeitung: `Projekt/aenderungsbericht-stil.md`.
- So sehen echte Anträge aus: `Projektantrag_Bsp1.pdf`, `Projektantrag_Bsp2.pdf` (Word, Calibri/Aptos, schwarz).
- Der echte Antrag wird im Online-Portal der IHK erfasst. Für das Antrags-PDF gibt es deshalb keine eigene Layoutvorgabe; maßgeblich sind die Vorgaben für schriftliche Unterlagen in `abschlussarbeit/references/ihk-anforderungen.md` (Tabelle „Layout“) als übertragene Richtschnur.

## Skills

1. Lade den Skill `abschlussarbeit`. Inhaltsprüfung im Modus `/fisi-ihk` (Antragsprüfung nach `references/antragspruefung-leipzig.md`, mechanisch mit `scripts/check_antrag.py`), Formatvorgaben über `/fisi-export`.
2. Sichte die Workspace-Skills in `.claude/skills/` (rund 220, überwiegend Forschung) anhand ihrer Beschreibungen und lade nur, was einem deutschen IHK-Antrag dient. Kandidat: `unslop-academic-writing` für Sprachmuster.
3. Ergänzend aus den globalen Skills: `texlive-expert` für das Template, `humanizer-de` als reines Audit auf KI-Sprachmuster.
4. Nenne im Bericht jeden geladenen Skill mit einem Satz, wofür er gebraucht wurde.

Gestaltungsquelle sind ausschließlich die Anforderungen und die beiden Beispielanträge.

## Teil 1: Prüfung (nur lesen)

Prüfe die Markdown-Quelle, nicht das PDF. Ergebnis ist `Projekt/pruefbericht-hyperv.md`:

- Befundtabelle mit Stufe (P-A / P-H / E), Fundstelle, Befund, Formulierungsvorschlag
- Rechenprüfung: Zeitplan (40 h, Teilsummen je Phase), Kenngrößen in 3.2, Einsparung in 4.4
- Sprachbefunde getrennt: Stellen, die nach KI klingen, mit Vorschlag

Fertig, wenn jeder Prüfpunkt der Leipziger Checkliste einen Status hat (erfüllt / Befund / nicht prüfbar).

Der Wortlaut der Quelle bleibt in diesem Lauf, wie er ist. Textänderungen setze ich nach Durchsicht des Berichts selbst frei.

## Teil 2: Abgabefassung (umsetzen)

Lege die neue Gestaltung als zweite Variante neben die bestehende: `Projekt/layout/antrag-sachlich.latex` (bei Bedarf eigener Filter), `build.sh` bekommt das Template als optionalen Parameter mit dem bisherigen als Standard, Ausgabe nach `Projekt/Projektantrag-Hyper-V-sachlich.pdf`. Markenfassung und bisheriges PDF bleiben unverändert bestehen.

Zielbild:

- Schrift: eine Grotesk-Familie für alles, 11 pt, Zeilenabstand 1,5, Blocksatz mit Silbentrennung, DIN A4. Schriftart ist nicht vorgegeben; nimm eine aus TeX Live, die den Beispielanträgen nahekommt (Carlito oder TeX Gyre Heros), und prüfe vorher, dass sie installiert ist.
- Ränder 2,5 cm; Abschnittsnummern stehen im Textfluss direkt vor der Überschrift.
- Farbe: Schwarz, für Linien Grau.
- Überschriften fett, zwei Stufen, höchstens 14 pt.
- Kopf: Titel, darunter die Angaben des Kopfblocks der Quelle als schlichte zweispaltige Tabelle.
- Änderungsvermerk und Übungshinweis als normale Absätze mit fettem Leitwort.
- Tabellen: Spaltenköpfe fett in normaler Groß-/Kleinschreibung, dünne durchgehende Linien, Stundenwerte rechtsbündig, Kopfzeile wiederholt sich bei Seitenumbruch.
- Kopfzeile mit Kurztitel und Name, Fußzeile mit Übungshinweis und „Seite x von y“, alles in der Textschrift.

Der Umfang wächst dadurch von 5 auf voraussichtlich 8 bis 9 Seiten. Das ist gewollt; der Text wird dafür nicht gekürzt.

Stolperstein: `check.py` filtert Kopf- und Fußzeile über feste Muster der Markenfassung (`FURNITURE`). Die Muster müssen zur neuen Kopf-/Fußzeile passen, sonst meldet der Abgleich Scheinfehler.

Fertig, wenn alle Punkte zutreffen:

- `build.sh` läuft ohne Fehler und ohne Warnung der Rechenprobe
- `check.py` endet für das neue PDF mit Exit 0 in beiden Modi
- `pdffonts` zeigt nur die gewählte Schriftfamilie
- du hast jede Seite gerendert (`pdftoppm -png`) und angesehen: Überschriften stehen mit Folgetext zusammen, Tabellenzeilen sind ungeteilt, nichts ragt in den Rand
- jede Gestaltungsentscheidung ist im Bericht einer Quelle zugeordnet oder als „Empfehlung, nicht vorgegeben“ gekennzeichnet

## Ausgabe

Kurzer Abschluss im Chat: Pfade der neuen Dateien, Seitenzahl, Ergebnis von `check.py`, Zahl der Befunde je Stufe, die drei wichtigsten Befunde, offene Punkte. Vorgaben, die du in den Quellen nicht belegen konntest, markierst du als ungeprüft. Wo eine Vorgabe der Schule fehlt (Schrift, Ränder, Seitenlimit), fragst du am Ende gesammelt nach.
