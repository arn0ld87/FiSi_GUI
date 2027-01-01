# Changelog

Format nach [Keep a Changelog](https://keepachangelog.com/de/1.1.0/), Versionen nach [SemVer](https://semver.org/lang/de/).

## [Unveröffentlicht]

- **Mehr Platz für die Projektarbeit.** Die Dateivorschau öffnet sich bei Bedarf. Unter „Schreiben“ springst Du über „Im Dokument“ zu Markdown-Überschriften. Auf kleinen Bildschirmen führen Vorlagen und Nachschlagen nach der Auswahl direkt zum Inhalt. Die Regler im Rechner zeigen das Ergebnis auch oberhalb der Eingaben.

- **Gespräche kennen ihre Fassung:** Hat sich die Dokumentation oder die Foliendatei seit dem Start eines Gesprächs geändert, sagt das der Verlauf und bietet ein neues Gespräch mit der aktuellen Fassung an. Das alte Gespräch bleibt unverändert. Bei älteren Einträgen steht, dass die Fassung nicht festgehalten ist.
- **Fachgespräch: Was ist noch offen?** Die Auswertung zeigt, welche Themen Deiner Arbeit geübt, nur angesprochen oder offen sind. Mit „Offene Themen“ übst Du gezielt weiter; die neue Runde wird getrennt ausgewertet. Statt einer Datei reicht auch eine kurze Beschreibung ohne Namen.
- **Nachschlagen: IT-Berufe-Podcast.** Eine neue Seite verlinkt Folgen zu Antrag, Präsentation, Fachgespräch und Technik. Sie sind eine Lernhilfe, keine Vorgabe.

## [0.5.1] – 2026-12-28

- **Sicherheit:** Läufe mit Claude bleiben im Projektordner, auch mit „Dateien ändern“. Unter macOS und Linux setzt das zusätzlich das Betriebssystem durch; wo das nicht geht, sagt es die App unter „Mit Claude“. Aktualisiere dafür auch Claude Code (ab 2.1.314).
- **Sicherheit:** Der Export schreibt nicht mehr durch Verknüpfungen und ersetzt die Zieldatei in einem Schritt.
- **Sicherheit:** Programme wie Python, Pandoc oder Claude Code startet die App nie aus dem Projektordner. Einstellungen, die dort für solche Programme liegen, wirken nicht mehr.
- Windows: Export und Claude-Läufe funktionieren auch, wenn Git nicht ganz im `PATH` steht oder Claude Code über npm installiert ist. Umlaute aus den Prüfungen stimmen.
- Export: Fehlende Bilder in der Schreibweise `![Text][name]` werden jetzt vorher gemeldet.
- PDF-Prüfung: Ein Scan ohne Text gilt als „nichts geprüft“. Der Textteil endet am Anhang, auch wenn dort die Nummern neu beginnen.
- Release-Workflow: Nur der Schritt, der die Dateien hochlädt, darf in das Repository schreiben.

- **Quellen prüfen:** Die Dokumentprüfung meldet Quellen, die im Text nie vorkommen, Verweise wie [7] ohne Eintrag und Internetquellen ohne Abrufdatum. Andere Zitierstile beanstandet sie nicht.
- **Kurzrunde Wirtschaftlichkeit:** Im Fachgespräch gibt es eine Kurzrunde mit höchstens fünf Fragen. Du hakst vorher ab, was auf Deine Rechnung zutrifft.
- **Technikprüfung und Review genauer:** Sie halten geplante Verbindungen gegen die Freigaben je Richtung, fragen bei Überwachung nach gemeinsamen Ausfallursachen, prüfen Rechte, Datenarten und Wiederherstellung und suchen Aufgaben, die in den laufenden Kosten fehlen. Der Folienplan zeigt Gewichte und den Weg vom Zeitwert zum Nettonutzen.
- **Mac: Antwortfeld immer erreichbar:** Im Gespräch mit Claude bleiben Feld, „Senden“ und der Zustand der Runde am unteren Rand stehen. Nach einem Fehler oder Abbruch ist Deine Antwort wieder da. Neu sind „Runde auswerten“ und „Neue Runde“, dazu die Prüferrollen „Grundlagen“ und „Kurzrunde Wirtschaftlichkeit“.
- **Mac: zwei Fassungen einer Datei:** Hat sich die Datei außerhalb geändert, zeigt die App die Unterschiede zu Deinem Text. Beide Fassungen lassen sich als Kopie sichern, bevor Du wählst. Sind sie gleich, gibt es keine Nachfrage.
- **Mac: Zeitplan mit VoiceOver:** Jede Zeile nennt ihre Nummer und Phase, bisher hießen alle Felder gleich.
- **Abgabe-PDF: Teile und Aktualität:** Vor dem Export zeigt die App die Teile in ihrer Reihenfolge, was fehlt und die Zieldatei. Danach nennt sie die Seiten je Teil und öffnet die PDF. Ändert sich später die Quelle, ein Bild oder eine eingebundene PDF, heißt die Datei „veraltet“. Wurde sie nicht in der App gebaut, heißt sie „Aktualität unbekannt“.
- **Export mit Claude:** Optionen wie „ohne Inhaltsverzeichnis“ stehen jetzt hinter dem Skriptaufruf, den die Freigabe des Laufs abdeckt. Wird ein Export trotzdem nicht zugelassen, sagt die App das und führt mit „Lokal exportieren“ zum Export ohne KI, mit Datei und Einstellungen des Laufs. „Vorhandene Ausgabedatei ersetzen“ bleibt dabei aus.
- **Kammer festlegen:** Jedes Projekt braucht eine von Hand gewählte Kammer: eine der 17 IHKs oder „Andere Kammer“. Nichts ist vorausgewählt, auch Leipzig nicht. Prüfungen und KI-Läufe starten erst danach; Sprachprüfung und Export gehen ohne. Bestehende Projekte fragen einmal nach. Steht im Text eine andere Kammer, meldet die App den Widerspruch und stellt nichts um.
- **Kammern getrennt:** Jede Prüfung und jeder KI-Lauf bekommt nur die Vorgaben der gewählten Kammer. Fristen, Checklisten und Beanstandungen aus Leipzig erscheinen nur noch bei Leipzig. Berichte und Verlauf nennen die Kammer, für die sie gelten.
- **Prüfungsordnungen:** Für alle 17 Kammern sind Fassung und Link hinterlegt. Die Antragsprüfung zeigt unter dem Ergebnis, worauf sie sich stützt.
- **Keine Prognose:** Berichte sagen nicht mehr „Genehmigung wahrscheinlich“ und nennen keinen Prozentwert. Jeder Befund nennt seine Grundlage. Im Fachgespräch hängt jede Übungsfrage an einer Stelle der eigenen Arbeit, dazu gibt es die Prüferrolle „Grundlagen“.
- Antragsprüfung: meldet, wenn die Stunden unter der Untergrenze der Kammer liegen (Nord Westfalen, Nürnberg, Stuttgart). Fehlende Präsentationsmittel meldet sie nur noch, wo die Kammer die Angabe verlangt.
- „Antrag geführt“ öffnet jetzt auch Anträge mit eigener Kopfzeile und mit Stunden wie „4 h“. Bisher hielt das Formular solche Dateien für nicht sicher bearbeitbar.

## [0.5.0] – 2026-12-25

- Mac-App: Fehlt Python, verweist die Startmeldung auch auf die Web-Version. Der Selbsttest prüft jetzt den Start ohne Python und die PDF-Prüfung.
- Entfernt: die iPhone-App samt Build-Skripten und Offline-Modus. Auf dem iPhone läuft die Web-Version im Browser ([ADR 0010](docs/adr/0010-three-products.md)).
- Doku: README, Hilfe und Architektur beschreiben drei Produkte (Web-Version, App für Windows und Linux, App für den Mac). Der Start aus dem Quelltext steht unter „Für Entwickler“. Neu in der Hilfe: Mac ohne Python, ältere Macs, Umstieg von der alten Mac-App. Mindestversion ist überall Python 3.10.
- KI-Prüfberichte zur Projektdokumentation gewichten Befunde nach dem Bewertungsraster der eigenen Kammer (Dortmund, Frankfurt am Main, Hannover, Koblenz, Nord Westfalen) statt immer nach dem Leipziger und nennen das benutzte Raster. Für Dortmund zeigt die App jetzt auch die Seitenvorgabe.
- Der lokale Server startet auch dann sofort, wenn die Namensauflösung (DNS) des Rechners hängt. Bisher konnte die Mac-App deshalb mit „Der lokale Server ist nicht gestartet“ abbrechen.
- Release der Mac-App: Der Selbsttest läuft mit der App aus dem fertigen DMG, bevor es in den Entwurf kommt.
- Breite Tabellen und der Textbereich neben einer Liste lassen sich jetzt auch per Tastatur erreichen und scrollen.
- „Dokument prüfen“ meldet ein fehlendes Fazit und ein fehlendes Quellenverzeichnis und erkennt Behauptungen wie „Studien zeigen …“ ohne Quelle. Fehlende Kapitel stehen als Aufgabe im Fahrplan.
- Prüfungen und Fahrplan speichern den geprüften Dateistand mit Prüfart, Profil, Optionen und Regelstand. Ändert sich einer dieser Punkte, ist eine neue Prüfung nötig. Ältere Prüfberichte ohne Nachweis bleiben im Verlauf, gelten aber nicht als aktueller Prüfnachweis.
- Web-Version: Änderungen aus zwei Fenstern werden auf Konflikte geprüft. Unabhängige Fortschrittsänderungen bleiben erhalten. Projektwechsel und Verlaufslöschung sind gegen verspätete Ergebnisse abgesichert.
- Web-Version: Projekt-Sicherungen bis 100 MB lassen sich wieder laden. Vor einem Export oberhalb der Wiederherstellungsgrenze und vor dem Verlust von Verlaufseinträgen gibt es einen Hinweis.
- KI-Gespräche: Bei einem geänderten oder nicht eindeutig zuordenbaren Zugang wird vor dem erneuten Senden des Gesprächskontexts gefragt. Lade- und Verbindungsfehler werden zeitlich begrenzt.
- Unklare Berufe und Kammern werden nicht als bekannte Profile behandelt. Fristen und Hinweise gelten nur im belegten Geltungsbereich.
- Rechner und Prüfskripte: Ungültige Nutzwert-Punkte, negative/mehrdeutige Stunden und fehlerhafte Zahlenformate werden gemeldet statt ungeprüft verrechnet. Die angezeigte Rechnung behält den tatsächlichen Einheitspreis.
- PDF und Word: Konvertierungshinweise bleiben an der gespeicherten Textfassung erhalten; die PDF-Prüfung verdeutlicht die Grenzen der Texterkennung.
- CI: WebKit und Chromium, auch in schmaler Ansicht, sowie native macOS-Kern- und Servertests.

- „Dokument prüfen“ erkennt Beschriftungen mit Strich („Abbildung 1 - Netzplan“) und meldet dafür keinen Verweis ohne Ziel mehr. Eine Beschriftung ab Nummer 10 zählt nicht mehr als Verweis auf Abbildung oder Tabelle 1. Aufzählungen wie „Abbildungen 8, 9 und 10“ gelten als Verweis auf jede genannte Abbildung.
- „Dokument prüfen“ sagt bei einer PDF ohne erkennbare Überschriften, dass Gliederung sowie Kunden- und Administratordokumentation nicht geprüft wurden. Bisher blieb das still.
- KI-Unterstützung: Sie achtet jetzt auf Stundensätze, die nur aus dem Bruttogehalt gerechnet sind, und auf Umsetzungskapitel, die sich wie eine Klickanleitung lesen.

- Neue Kammerprofile für FISI: 16 weitere IHKs, von München bis Essen, mit Fundstelle zu jeder Vorgabe. Steht Deine Kammer in der Projektakte, rechnet die KI-Unterstützung mit deren Seitenzahlen, Abgaberegeln und KI-Regeln statt mit den Leipziger. „Dokument prüfen“ und „PDF prüfen“ zeigen die Seitenvorgabe Deiner Kammer am Eingabefeld. Fristen schlägt das Programm weiter nur für Leipzig vor.
- Die Kammer wird auch an gängigen Kurzformen erkannt, zum Beispiel „IHK München“ oder „IHK Münster“. Eine Handwerkskammer gilt nicht mehr als die IHK derselben Stadt.

- Mac-App: „Fahrplan“ in der Seitenleiste lässt sich wieder anklicken.
- Mac-App und Desktop-App: Der lokale Server endet sauber. Bisher konnte er beim Schließen der App abstürzen, und macOS meldete „Python quit unexpectedly“.

- Neue native Mac-App (SwiftUI) unter `facharbeit/mac`, als empfohlener Mac-Download ab macOS 26 und mit Python ab 3.10. Die bisherige Desktop-App bleibt für ältere Macs. Alle Ansichten sind echte Mac-Ansichten; Regeln, Prüfskripte und Verlauf sind dieselben wie in der lokalen Version (ADR 0009).

- Oberfläche überarbeitet, der dunkle, eckige Look bleibt. Alle Ansichten nutzen jetzt dieselben Abstände, dieselbe Schrifthierarchie und einen einzigen Rahmen für Befunde, Checklisten, Schritte, Termine und Tabellen. Am größten steht überall der nächste Schritt, auch in den Phasen. Im Fahrplan stehen Termine und KI-Hilfe auf breiten Fenstern neben der Checkliste.
- Rechner: Das wichtigste Ergebnis (Amortisationsdauer, Kosten gesamt, Kosten im Jahr) steht groß über dem Diagramm. Bei Amortisation und Stromkosten liegen Regler und Ergebnis nebeneinander, wenn das Fenster breit genug ist.
- Handy: Die Dateiauswahl hat eine eigene Zeile und verdeckt den Titel nicht mehr. Knöpfe und Felder sind auf Touch-Geräten mindestens 44 px hoch. Eine neue Ansicht beginnt oben.

- Fahrplan: Der Kopf zeigt jetzt den nächsten Schritt groß und darunter den ganzen Weg zur Prüfung, mit einem Abschnitt je Schritt und den Fristen an ihrer Etappe. Die nächste Frist nennt die verbleibenden Tage. Die Liste „Alle Phasen“ am Ende der Seite entfällt dafür.

- Fahrplan: KI-Befunde ohne Zitat, zum Beispiel zu einem fehlenden Kapitel, melden nicht mehr „Textstelle nicht mehr eindeutig auffindbar“.

- Lokale Version und Desktop-App: „IHK-Vorgaben prüfen“, „Technik prüfen“, „Review“, „Kritischer Prüfer“, „Abschlusskontrolle“ und „Quellen prüfen“ schreiben ihre Ergebnisse jetzt auch als KI-Befunde in den Fahrplan, wie bisher schon die Web-Version. Das gilt mit gewählter Datei und „Nur lesen“; mit „Dateien ändern“ nicht, weil Claude eine Stelle dann schon selbst behoben haben kann. Bei PDF und Word stehen Kapitel und Zitat dabei, einen Sprung zur Textstelle gibt es dort nicht (#203).

- Alle Versionen mit KI bauen den Prompt eines Laufs jetzt an derselben Stelle (ADR 0008). Sind in „Präsentation“ die Folien dieselbe Datei wie die Dokumentation oder die Projektakte, startet der Lauf nicht mehr, sondern bittet um eine andere Datei. Bisher ließ die Web-Version solche Folien still weg. Der Endpunkt `/api/prompt` des lokalen Servers entfällt, `/api/prompts` liefert die Vorlagen (#202).

- Lokale Version und Desktop-App (macOS, Linux): Bricht ein Export oder eine Prüfung wegen Zeitüberschreitung ab, enden auch die gestarteten Programme wie Pandoc, Typst oder mermaid-cli. Bisher liefen sie im Hintergrund weiter. Dasselbe gilt, wenn Du das Programm währenddessen beendest.

- Lokale Version und Desktop-App: Eine beschädigte Zeile im Verlauf (`.fisi-verlauf/verlauf.jsonl`) legt nicht mehr den ganzen Verlauf und jede Prüfung lahm, die übrigen Einträge bleiben erhalten. Lässt sich die Datei gerade nicht lesen, überschreibt das Programm sie nicht mehr.

- „Antrag prüfen“ und „Dokument prüfen“ lesen Tabellenzeilen mit einem „|“ im Text (`\|`) richtig. Bisher verrutschten dort die Spalten: Aus „RAID 1|5“ in „Antrag geführt“ wurden 5 statt 10 Stunden, und die Prüfung meldete eine falsche Summe.

- Web-Version: Wiederholt ein Endpunkt Deinen API-Key in einer Fehlermeldung oder Antwort, steht dort jetzt „[API-Key]“. Bisher konnte der Key so im Verlauf und in der exportierten Projektdatei landen.
- „Deine Angaben“ ersetzt die Projektakte nicht mehr durch eine leere Vorlage, wenn sie sich gerade nicht lesen lässt. Das Programm nennt den Grund und schreibt nichts. Gespeichert werden nur die Antworten, die Du geändert hast; was Claude oder Du inzwischen in die Akte geschrieben habt, bleibt stehen.
- Lokale Version und Desktop-App: Eine Projektakte, die nicht als UTF-8 gespeichert ist, verliert beim Speichern der Angaben keine Umlaute mehr. Das Programm lehnt sie mit einem Hinweis ab. Der Endpunkt `/api/akte` entfällt, geschrieben wird über `/api/text`.

- „Antrag geführt“, „Schreiben“ und „Rechner“ gibt es jetzt auch in der lokalen Version und in der Desktop-App mit lokalem Server. Gespeichert wird im Projektordner. Hat Claude oder ein anderer Editor die Datei inzwischen geändert, überschreibt das Programm nichts, sondern fragt, welche Fassung gelten soll.
- „Antrag geführt“ speichert sofort, wenn Du die Ansicht wechselst. Bisher wartete es kurz, sodass die letzten Buchstaben fehlen konnten.

- Doku: [Hilfe bei Problemen](docs/HILFE.md) mit den häufigsten Meldungen, Übersicht der [Tests](docs/TESTING.md), der [fremden Komponenten](THIRD_PARTY.md) und der [Architekturentscheidungen](docs/adr/README.md), Einstieg für Coding-Agenten (`AGENTS.md`) und ein größeres Glossar (`CONTEXT.md`).

- KI-Läufe (lokale Version und Desktop-App) bekommen die genauen Aufrufe der Prüfskripte genannt und können sie so auch mit „nur lesen“ starten. Bisher rief die KI sie oft mit einem Pfad auf, der nicht freigegeben ist („nicht erlaubt: Bash“), und „IHK-Vorgaben prüfen“ lief ohne die mechanische Prüfung. Liegt die App in einem Ordner mit Leerzeichen im Namen, war der Aufruf immer gesperrt. Freigegeben sind weiterhin nur die fünf Skripte des Skills.

- Export (lokale Version und Desktop-App): Ließ sich ein Mermaid-Diagramm nicht zeichnen, steht das jetzt sichtbar im Ergebnis und im Verlauf, mit Grund und Abhilfe. Bisher hieß es nur „Export erstellt“, und im PDF stand Mermaid-Code. „Einrichtung“ probiert mermaid-cli beim Öffnen aus und unterscheidet „Gefunden und funktioniert“ von „Gefunden, funktioniert aber nicht“.

- „Dokument prüfen“ vergleicht Deine Seitengrenzen nur mit dem Textteil, also den nummerierten Hauptkapiteln, und zeigt dessen Umfang an. Bisher zählten Anlagen, Verzeichnisse sowie Kunden- und Administratordokumentation mit, sodass eine passende Arbeit als zu lang galt.

- PDF-Export: Eine Beschriftung wie „Tabelle 16: Gefundene Fehler“ steht jetzt immer auf der Seite, auf der ihre Tabelle beginnt. Bisher konnte sie allein am Seitenende stehen bleiben. Die Seitenzahl kann sich dadurch leicht ändern.

- Die PDF-Prüfung meldet offene Platzhalter wie `[[QUELLE: …]]` auch dann, wenn ein Seitenumbruch mitten hindurchgeht oder das Schlüsselwort am Zeilenende getrennt ist („QUEL-LE“). Bisher blieben sie unerwähnt und konnten so in die Abgabe geraten.

- „Dokument prüfen“ meldet keinen Nummerierungssprung mehr, wenn Kunden- und Administratordokumentation wieder bei 1 beginnen. Bisher standen dafür Aufgaben im Fahrplan, die sich nicht erledigen ließen.

- KI-Antworten, Vorlagen und Nachschlagetexte zeigen eingerückte Unterpunkte als Unterliste. Bisher bekamen sie eigene Nummern, sodass Verweise wie „Nr. 3“ auf den falschen Punkt zeigten.
- Nummerierte Listen in KI-Antworten, Vorlagen und Nachschlagetexten zählen nach einer Leerzeile oder einem Absatz weiter. Bisher begann die Nummerierung dort wieder bei 1.
- Steht ein Aufzählungspunkt ohne Einrückung direkt unter einem nummerierten Punkt, erscheint er dort als Unterpunkt. Bisher bekam er eine eigene Nummer.
- Checkboxen in KI-Antworten, Vorlagen und Nachschlagetexten haben keinen Rahmen mehr, und Unterpunkte darunter sind eingerückt.

- Der Fahrplan hakt „Gefundene Aufgaben erledigen“ erst ab, wenn die Datei geprüft ist und keine Aufgabe offen bleibt. Bisher galt der Schritt schon vor der ersten Prüfung als erledigt.

## [0.4.0] – 2026-12-22

- „Fachgespräch üben“ hat eine Uhr zum Einblenden. Sie zählt nur Deine Antwortzeit und steht, solange die KI schreibt.

- Neuer Modus „Präsentation vorbereiten“ in der Phase „Fachgespräch“: Gerüst aus der eigenen Dokumentation planen oder vorhandene Folien prüfen lassen, samt Zahlenabgleich.
- Der Fahrplan erinnert in der Phase „Durchführung“ daran, Ausgangswerte vor dem Umbau zu messen. Wer die Durchführung schon abgehakt hat, bekommt den Schritt nicht nachträglich.

- „Dokument prüfen“ meldet, wenn einer Projektdokumentation die Kunden- oder Administratordokumentation fehlt oder unter der Überschrift nichts steht. Der Fahrplan führt das als Aufgabe in der Phase „Dokumentation“. „Abschnitt schreiben“ bekommt in der Web-Version jetzt die Vorlagen für beide Teile und das Testprotokoll mit.

- Wer direkt nach „Schreiben“ oder „Antrag geführt“ eine andere Ansicht öffnet, sieht jetzt auch deren Inhalt. Bisher konnte die noch ladende Ansicht den neuen Inhalt überschreiben.

- Rechner und KI-Anbindung: Ein Posten „Summe Lizenzen“ oder ein Kriterium „Nutzwert Alt“ verschwindet nicht mehr aus dem Diagramm. Zeichenfolgen wie `$$` und `$&` im Anliegen kommen unverändert beim KI-Dienst an (#147).

- Word-Import (Web-Version): Über Spalten verbundene Zellen verschieben die folgenden Spalten nicht mehr, die Stunden eines Zeitplans landen also in der Stundenspalte. Unterlisten beginnen nach jedem Oberpunkt wieder bei 1 (#144).

- Bei schneller Auswahl im Verlauf bleibt der zuletzt gewählte Eintrag sichtbar. Lesefehler erscheinen als Fehlermeldung. Nach Import, Löschen oder Ordnerwechsel meldet die Oberfläche getrennt, falls sie Dateiliste oder Verlauf nicht neu laden konnte.

- In der Web-Version übernehmen sechs KI-Prüfmodi Befunde zur ausgewählten Datei als Aufgaben in den Fahrplan. Du kannst zur Textstelle springen, Hinweise aufklappen und Aufgaben erledigen oder verwerfen. Die Projektsicherung enthält den Bearbeitungsstand. Unter „Deine Dateien“ kannst Du die KI ausschalten und den Zugang behalten. „Abgabe-PDF vorbereiten“ berät zum lokalen Export (#90).

- Word-Import (Web-Version): Eigene Formatvorlagen, die auf einer Überschrift beruhen oder eine Gliederungsebene haben, werden als Überschriften gelesen. Nicht übernommene Formeln und Textfelder nennt der Hinweis mit Anzahl; bisher verschwanden Formeln ohne Meldung (#145).

- Web-Version, KI-Anbindung: Jeder Lauf schickt nur noch den Teil des Skills mit, den der gewählte Modus braucht: `SKILL.md`, `references/integritaet.md`, das Profil, den Modus und die Referenzen, die er nennt. Der Systemtext sinkt je nach Modus von rund 160.000 auf 32.000 bis 87.000 Zeichen. Bei der Messages-API greift das Caching für den gemeinsamen Teil über alle Modi hinweg (#88, ADR 0006).
- Web-Version, KI-Anbindung: Nennt ein Modus eine Vorlage aus `templates/`, geht sie jetzt mit. „Antrag schreiben“ und „Planen“ bekommen damit `templates/ihk-projektantrag.md`; bisher kündigte der Modus die Vorlage an, und das Modell sah sie nicht (#126).

- Export (lokale Version und Desktop-App): Bei Dateien ohne Rolle im Fahrplan zählt die Rückfrage ausgeblendete Hinweise nicht mehr als offen. „Erst prüfen“ öffnet „Antrag nachrechnen“ auch für einen Antrag ohne Rolle: nach der zuletzt gelaufenen Prüfung, sonst nach Dateiname oder der Überschrift „Projektantrag“.

- Lokale Version und Desktop-App: Projektakte und Fortschritt werden in einem Schritt ersetzt. Bricht das Speichern ab, etwa bei voller Platte, bleibt die alte Datei vollständig erhalten, und eine Fehlermeldung erscheint (#148).

- Logo und Icons: Seitenleiste, Favicon und die Icons der Desktop-App zeigen jetzt die Bildmarke von alex-schneider.dev (Bogen mit orangem Keil) statt des bisherigen „A“.
- Seitenleiste: Links zu Impressum und Datenschutzerklärung auf alex-schneider.dev.
- Name: Das Programm heißt überall FISI-GUI. Bisher hieß es in der Oberfläche „FISI Abschlussarbeit“, als Desktop-App „FISI Skill Tool“ und in der Doku „FISI-Oberfläche“. Die Desktop-App behält ihre Kennung `dev.alex-schneider.fisi`, gespeicherte Daten bleiben erhalten.

- Export (lokale Version und Desktop-App): Die Rückfrage vor dem Export kennt jetzt auch Dateien, die geprüft wurden, aber im Fahrplan keine Rolle haben. Bisher galten sie als „kein Prüfergebnis“. „Erst prüfen“ öffnet beim Projektantrag „Antrag nachrechnen“ statt „Dokument prüfen“.
- Web-Version, KI-Anbindung: Das Feld für den Schlüssel zeigte als Beispiel `sk-ant-…`, obwohl „OpenAI-kompatibel“ vorbelegt ist. Dort steht jetzt ein neutraler Hinweis.

- Web-Version: Unter dem Startknopf eines KI-Modus steht jetzt, was an welchen Host geht, zum Beispiel „Gesendet werden Dein Anliegen, antrag.md und die Projektakte an api.example.com.“ Bisher ging die Projektakte ohne Hinweis an dieser Stelle mit (#149).

## [0.3.0] – 2026-12-21

- Export (lokale Version und Desktop-App): Vor dem Export zeigt die Oberfläche, was die letzte Prüfung der Datei sagt: wie viele Befunde noch offen sind, ob die Datei seither geändert wurde oder ob kein Prüfergebnis vorliegt. Exportiert wird dann erst nach „Trotzdem exportieren“; „Erst prüfen“ führt zur Dokumentprüfung. Ohne offene Befunde läuft der Export wie bisher (#93).
- PDF-Prüfung: `[[NACHWEIS …]]`, `[[QUELLE …]]`, `[[PRÜFEN …]]` und `[[OFFEN]]` ohne Doppelpunkt gelten im PDF jetzt als offener Platzhalter; bisher fiel nur `[[OFFEN: …]]` auf. Schwärzungen wie `XXX` meldet die PDF-Prüfung nicht mehr, passend zur Dokumentprüfung (#93).
- Platzhalter: `[[TODO]]` und `[[TODO: …]]` in doppelten Klammern zählen jetzt als offene Stelle und werden in der Vorschau markiert. Die Befunde nennen offene Stellen in dieser Schreibweise, erkannt wurde sie bisher nicht.
- Web-Version: Die Seite sendet jetzt `Cache-Control: private, no-cache, no-transform`. Ohne `private` gab Cloudflare Skripten und Stylesheets vier Stunden Lebensdauer im Browser, der dann nach einem Rollout alte und neue Module mischte (#12).
- Web-Version: Nach einer vollständigen KI-Antwort erkennt die App mehrere Überschriften für „In die Projektakte übernehmen“. Die Übernahme ist pro Antwort einmal möglich, auch nach dem erneuten Öffnen des Verlaufs oder einer Projektsicherung. Der Text lässt sich vorher bearbeiten und kommt nach Bestätigung als datierter Abschnitt ans Ende der Akte; die KI schreibt weiterhin nichts selbst (#84).
- Web-Version: läuft jetzt unter `https://fisi.alex-schneider.dev`. Die Seite sendet `Cache-Control: no-transform`, damit ein vorgeschalteter Proxy sie nicht verändert; Cloudflare fügte sonst ein eigenes Skript ein. `deploy/web/compose.yml` trägt die Namen des Produktionshosts (#12).
- Web-Version: Der Verbindungstest erkennt HTML-Seiten und unpassende API-Antworten. Leere oder abgerissene KI-Antworten erscheinen als Fehler im Verlauf und gehen nicht als abgeschlossene Antwort in Rückfragen ein (B06).
- Fahrplan: Der Prüfungstermin füllt die vorhandene Zeile „Prüfungstermin / Abgabefrist“ der Projektakte. Bei doppelten Einträgen gilt die erste passende Zeile (#89).
- Web-Version: Endet eine KI-Antwort mit dem Abschnitt „Zum Übernehmen in projektakte.md“, steht darunter „In die Projektakte übernehmen“. Der Text lässt sich vorher bearbeiten und kommt nach Bestätigung als datierter Abschnitt ans Ende der Akte; die KI schreibt weiterhin nichts selbst (#84).
- Fachgespräch üben: Prüferrolle steht jetzt auf „Gemischt“ statt „Vorschlagen lassen“, und die Rolle des Ausschusses in der Präsentation wird vor dem Start abgefragt (Vorgabe „Keine besondere Rolle“). Beides geht in den Auftrag, damit das Gespräch nicht mit zwei Rückfragen beginnt. Auf schmalen Bildschirmen bricht die Auswahl jetzt um; bisher ragte sie über den Rand und die letzte Option war nicht erreichbar (#85).
- Web-Version, Verlauf: Jeder KI-Eintrag hält jetzt das Modell und den Host des Endpunkts fest (nie den Key) und zeigt beides im Verlauf an. Sicherung und Import behalten die Angaben; ältere Einträge ohne sie laden wie bisher (#87).
- Antrag nachrechnen: Überschriften, Platzhalter und offene Tabellenzeilen zählen nicht mehr als Beleg. Vorbelegte Tätigkeiten der Zeitplan-Tabelle zählen weiterhin nicht, auch wenn Stunden daneben stehen. Ohne Befund verweist die Ergebniszeile auf die inhaltliche Prüfung mit KI. Als Empfehlung (Stufe E, ohne Einfluss auf das Ergebnis von „Streng prüfen“) meldet die Prüfung jetzt quantitative Ziele ohne Zahl und eine Wirtschaftlichkeit ohne Betrag, Vergleich oder angekündigte Betrachtung (#81).
- Dokument prüfen: Bei einer Nutzwertanalyse mit Gewichtsspalte rechnet die Summenprüfung jetzt Gewicht mal Punkte; bisher addierte sie ungewichtet und meldete falsche Abweichungen. Als offener Platzhalter zählen jetzt auch `[TODO …]`, `TODO:`, `XXX` und `???` außerhalb von Code, nicht nur `[[OFFEN: …]]` (#82, #83).
- Web-Version, Verlauf: Jede Antwort zeigt das vom Endpunkt gemeldete Modell und den Host, auch nach einem Wechsel bei Rückfragen. Fehlt der Modellname in der Antwort, gilt der angefragte Name. Sicherung und Import behalten die Angaben, ältere Einträge bleiben lesbar. Die Aufgaben heißen im Web „Mit KI“, bei Claude Code weiter „Mit Claude“ (#87).
- Antrag nachrechnen: Die vorbelegten Tätigkeiten der Zeitplan-Tabelle zählen nicht mehr als Beleg für Stichworte wie Test- oder Kundendokumentation. Als Empfehlung (Stufe E, ohne Einfluss auf das Ergebnis von „Streng prüfen“) meldet die Prüfung jetzt quantitative Ziele ohne Zahl und eine Wirtschaftlichkeit ohne Betrag, Vergleich oder angekündigte Betrachtung (#81).
- Dokument prüfen: Bei einer Nutzwertanalyse mit Gewichtsspalte rechnet die Summenprüfung jetzt Gewicht mal Punkte; bisher addierte sie ungewichtet und meldete falsche Abweichungen. (#82).
- Antrag und Dokumentation erkennen `[TODO …]` auch in Code. `TODO:` und `???` zählen nur im Fließtext. X-Folgen wie `XXX` gelten als mögliche Schwärzungen und lösen keinen Befund aus. Der Fahrplan zeigt die Fundstelle, die Vorschau hebt `[TODO …]` hervor (#83).
- Export: Hat eine Dokumentation kein Front-Matter oder fehlt darin `pruefnummer:`, sagt `export.sh` beim PDF jetzt, dass Deckblatt und Kopfzeile fehlen werden, und nennt die Vorlage. „Dokument prüfen“ meldet dasselbe als Hinweis (`kopf.ohne_frontmatter`), wenn die Datei nach Titel oder Kapiteln eine Projektdokumentation ist (#91).
- PDF-Prüfung: `check_pdf.py` meldet offene Platzhalter mit Seitenzahl und liefert auch ohne `--strict` Exit-Code 1. (#93)
- PDF-Prüfung: Bei vielen ungeschlossenen Platzhaltern durchsucht `check_pdf.py` den restlichen Seitentext nur noch einmal. (#93)
- Abgabe: Ohne lokalen Export zeigt der Fahrplan, wo Du das Projekt sichern kannst. Die KI-Aufgabe „Abgabe-PDF bauen“ entfällt in dieser Betriebsart (#86).
- Web-Version, KI-Anbindung: „Speichern und testen“ scheiterte bei aktuellen OpenAI-Modellen mit „Unsupported parameter: max_tokens“, obwohl die Einrichtung stimmte; der Test schickt bei der Schnittstelle „OpenAI-kompatibel“ jetzt kein Limit mehr mit. Ein falscher Modellname (HTTP 404 mit Hinweis auf das Modell) wird als solcher gemeldet und nicht mehr als falsche Adresse (#79, #80).
- PDF-Export: Bei gleich breiten Tabellenspalten bemisst der Export die Breite jetzt nach dem Inhalt. Eine lange Zeile macht die Nummernspalte dadurch nicht mehr so breit wie die Textspalten. Unterschiedliche Breiten, die Pandoc vorgibt, bleiben erhalten (#92).
- Release-Text der Desktop-App: Der Hinweis für macOS nannte „Rechtsklick, Öffnen“. Das geht seit macOS 15 nicht mehr. Dort steht jetzt der Weg über die Systemeinstellungen, „Datenschutz & Sicherheit“, „Dennoch öffnen“; der Text des schon veröffentlichten Release 0.2.0 ist von Hand berichtigt.
- Dokumentation: `README.md` neu aufgebaut. Vorn steht jetzt, was das Programm ist und dass es ohne KI läuft, danach drei Wege zum Start (App herunterladen, aus dem Quelltext, Web-Version bauen), Funktionen, Grenzen und Datenschutz. Neu ist der Hinweis, dass der Export als PDF, DOCX und HTML den lokalen Server braucht (Start aus dem Quelltext oder Desktop-App mit Python und Claude CLI) und in der reinen Web-Version fehlt. Drei Bildschirmfotos der Web-Version mit dem fiktiven Probelauf zeigen Fahrplan, Dokumentprüfung und Amortisationsrechner (`docs/readme/`).

## [0.2.0] – 2026-12-20

- Web-Version, Schreiben: Wer eine Datei änderte und sofort eine andere öffnete, konnte die erste mit dem Text der zweiten überschreiben (Gutachten-Befund F01). Jede Datei speichert jetzt fest unter ihrem eigenen Namen und mit ihrem eigenen Text, Schreibvorgänge laufen nacheinander. Vor dem Wechsel zu einer anderen Datei oder Ansicht wird gespeichert; schlägt das fehl, bleibt die Datei mit dem Text geöffnet.
- Führung: Die als Antrag oder Dokumentation festgelegte Datei ist jetzt in der Leiste oben vorausgewählt, sobald man die passende Phase öffnet (Antrag in „Antrag“, Dokumentation in „Dokumentation“, „Prüfen“ und „Abgabe“); „Übernehmen“ setzt sie sofort. Bisher blieb dort „Datei wählen …“ stehen und „Dokument prüfen“ verlangte eine zweite Auswahl. Eine von Hand gewählte andere Datei bleibt, bis man die Phase verlässt. Eine automatisch gewählte Dokumentation bleibt nicht in der Antragsphase stehen, wenn dort noch kein Antrag festgelegt ist (#50).
- Wirtschaftlichkeit: Die Amortisation nannte oft eine Periode zu viel, wenn sie genau auf eine Periodengrenze fiel (z. B. 439,10 € bei 43,91 € Netto-Einsparung: „ab Monat 11“ statt 10). Grund war Gleitkomma in `math.ceil`. `cmd_amort` rechnet jetzt exakt mit `fractions.Fraction`, auch die Tabelle; damit verschwindet auch das „-0,00 €“ beim Break-even. Gefunden hat den Fehler der neue Differenztest.
- Rechner: Eingaben wie `0.30` wurden als 30 gelesen (Faktor 100 bei den Stromkosten); jetzt gelten `0,30`, `0.30` und `1.890,50` einheitlich, ungültige Eingaben werden am Feld gemeldet und sperren „Kopieren“ und „Speichern“ (Gutachten-Befund F07). Gesamtkosten: Schlüssel mit Leerzeichen gingen verloren, unbekannte und doppelte Schlüssel werden jetzt abgelehnt (F08). Nutzwertanalyse: Gewichte müssen größer als 0 sein und zusammen 100 % ergeben, sonst gibt es keine Rangfolge (F09). Alle Zahlen der Rechner erscheinen im deutschen Format (z. B. „9,64 Monate“ statt „9.64“).
- Rechner: „Als Datei speichern“ ersetzte eine vorhandene Datei gleichen Namens still (z. B. eigene Notizen in `amortisation.md`); jetzt fragt die Web-Version: ersetzen, unter anderem Namen speichern oder abbrechen (Gutachten-Befund F04).
- Web-Version, Schreiben: `projektakte.md` stand als „Dokumentation“ in der Liste und wurde beim Öffnen wie eine Projektdokumentation geprüft; die Befunde dazu führten in die Irre. Sie heißt jetzt „Projektakte“ und wird nicht von selbst geprüft. Eine in der Führung festgelegte Datei gilt als Antrag oder Dokumentation, auch wenn ihr Name etwas anderes nahelegt. Neu im Auswahlfeld „Prüfen“: „nicht prüfen“. Ein Wechsel der Prüfart wirkt sofort, bisher erst nach dem nächsten Tastendruck (#51).
- Neu: `verified/` mit der Amortisation in Rattle, mathematisch bewiesen (kleinste deckende Periodenzahl, ohne Überlauf). Der Workflow `verified.yml` prüft die Beweise und vergleicht `wirtschaftlichkeit.py` an 50.000 Zufallsfällen mit der bewiesenen Version.
- Barrierefreiheit: In den Rechnern „Amortisation“ und „Stromkosten“ hatten die Zahlenfelder neben den Reglern keinen Namen für Screenreader; sie heißen jetzt nach Feld und Einheit („Investition in €“), der Regler daneben „Investition (Regler)“. Die Listen links (Phasen, „Antrag geführt“, „Schreiben“, Rechner, Vorlagen, Nachschlagen, Verlauf) enthalten als Tabliste nur noch Tabs; Überschriften, Hinweise und Knöpfe wie „Neue Datei“ stehen daneben. Pos1 und Ende springen zum ersten und letzten Eintrag. Lange Abschnittstitel im geführten Antrag brechen um, statt abgeschnitten zu werden (Gutachten-Befund F22, #53).
- Fahrplan: „Anforderungen aus dem Antrag holen“ brach mit einem Programmfehler ab (Gutachten-Befund F06). Die Anforderungen kommen jetzt auch aus Tabellen und nur noch aus Abschnitten zu Zielen und Anforderungen, nicht mehr aus „Alternativen“ oder „Wirtschaftlichkeit“; ein zweiter Klick legt nichts doppelt an. CI: neue Prüfung auf nicht definierte Namen in der Web-Oberfläche (ESLint, nur `no-undef`).
- Export: Fehlt eine Abbildung, auf die das Dokument verweist, nennt `export.sh` jetzt jede fehlende Datei einzeln mit Zeile und Pfad und schreibt nichts, in keinem Format. Bisher brach der PDF-Export ohne Namen ab, DOCX und HTML entstanden mit Lücken (aus Gutachten-Befund F12, #57). Verweise im Referenzstil (`![Text][marke]`) prüft der Vorablauf noch nicht.
- Probelauf: Abbildung 1 (Netzplan) und Abbildung 2 (Anmeldeablauf) liegen jetzt als Zeichnungen unter `probelauf-8021x/anlagen/`, mit SVG-Quelle. Abbildung 3 bis 8 sind schematische, KI-erzeugte Illustrationen, wie es ihre Bildunterschriften sagen. Damit liegen alle acht Abbildungen vor, und der Probelauf lässt sich aus einem frischen Klon wieder als PDF, DOCX und HTML exportieren (Gutachten-Befund F12, #52).

- Sicherheit (Red-Team-Befunde M1, M2): Projektakte, Fortschritt und Verlauf schreiben nicht mehr durch Verknüpfungen (Symlinks) aus dem Projektordner heraus; ein präparierter Ordner konnte damit Dateien anderswo überschreiben oder löschen. Claude-Läufe dürfen den Skill-Ordner nicht mehr ändern (`--disallowedTools Edit/Write` auf den Skill), damit eine Prompt-Injection aus Projektunterlagen die Prüfskripte nicht umschreiben kann.
- Prüfungen: Das Profil (Beruf und Kammer) kommt jetzt in jeder Ansicht aus der Projektakte: im geführten Antrag, unter „Schreiben“ und in der Einzelprüfung „Antrag nachrechnen“ (dort vorbelegt und änderbar). Bisher zeigte das Formular für FIAE „höchstens 80 h“, während die Prüfung daneben mit dem Standard FISI rechnete und 70 Stunden als Überschreitung meldete (Gutachten-Befund F05, #49). Jedes Ergebnis nennt das benutzte Profil („Geprüft als: …“). Ohne Angabe gilt der Standard FISI, IHK zu Leipzig. Eine Kammer ohne eigenes Profil wird nur nach der Verordnung geprüft; die Liste „Woran die Prüfer Anträge hier oft beanstanden“ ist dann als Anhaltspunkt der IHK zu Leipzig gekennzeichnet.
- Lokale Version und Desktop-App: Claude-Läufe lesen keine Einstellungsdateien mehr (`--setting-sources ""`): weder die globalen (`~/.claude/settings.json`) noch die des Projektordners, deren Hooks sonst beim ersten Claude-Klick Code aus einem fremden Ordner ausführen konnten, ohne Rückfrage. Läufe nutzen immer den gespeicherten claude.ai-Login. Ein veralteter `apiKeyHelper` in den globalen Einstellungen ließ jeden Lauf endlos hängen. Neu: Anzeige „Mit Deinem Claude verbunden“ bzw. Hinweis zum Anmelden im Block „Mit Claude“, in jedem Modus und unter „Einrichtung“ (Endpunkt `/api/claude/status`, ohne Kosten).
- Dokumentation: `ARCHITECTURE.md` hat jetzt eine Tabelle „Betriebsarten“ (Web, lokaler Server, Desktop-App, iPhone) mit KI-Weg, Datenfluss, Speicherort, Führung, Schreiben und Rechner, Export und Gerätewechsel. `API.md`, `README.md`, `SECURITY.md`, die Anleitungen für Desktop und Bereitstellung und der Text der Release-Notizen verweisen darauf oder stimmen damit überein. Vorher nannten mehrere Dokumente die Web-Version und die Desktop-App „ohne KI“ und die Führung „nur im Web“; beides stimmte nicht mehr (Gutachten-Befund F21, #54).
- CI/CD: Der Release-Workflow `desktop-release.yml` brach auf allen Plattformen mit „GITHUB_TOKEN is required“ ab; `tauri-action` bekommt das Token jetzt. Neuer CI-Job „Desktop app“: `cargo fmt --check` und `cargo clippy -D warnings` für `facharbeit/desktop/src-tauri` bei jedem PR, damit Desktop-Fehler nicht erst beim Release auffallen. `lib.rs` einmal mit `cargo fmt` formatiert.
- Projekt: Verhaltenskodex (`CODE_OF_CONDUCT.md`, Contributor Covenant 2.1 auf Deutsch) und eine Vorlage für Pull Requests mit den Prüfungen aus `CONTRIBUTING.md`. Dependabot schlägt montags Aktualisierungen vor, je ein gebündelter Pull Request für GitHub Actions, npm (`gui`, `desktop`), Cargo (Desktop-App) und das Docker-Image der Web-Version. Das CodeMirror-Bündel unter `vendor-src` bleibt ausgenommen, weil es nach jeder Aktualisierung neu gebaut werden muss.
- Web-Version und iPhone-App: Claude über einen eigenen Endpunkt mit API-Key, einzutragen unter „Deine Dateien“, wahlweise OpenAI-kompatibel (Chat Completions) oder Anthropic (Messages-API). Endpunkt, Key und Modell bleiben auf dem Gerät. Alle Modi und „Mit Claude“ im Fahrplan laufen damit; Claude antwortet nur und ändert keine Dateien. CSP erlaubt dafür `https:` als Verbindungsziel.
- Lokale Version und Desktop-App: Fahrplan wie in der Web-Version, Fortschritt in `.fisi-verlauf/fortschritt.json`, Fakten in `projektakte.md` (neue Endpunkte `/api/guide`, `/api/progress`, `/api/akte`). Beim aktuellen Schritt und in jeder Phase führt ein Block „Mit Claude“ direkt in die passenden Modi.
- Claude-Läufe: Abgelehnte API-Anfragen (z. B. 401) erscheinen als Fehler, stille Wiederholungen der CLI als Statuszeile, statt dass die Oberfläche hängt.
- Desktop-App: `research/quellen.md` fehlte im Paket, der Fahrplan brach mit „Interner Fehler (FileNotFoundError)“ ab.

- Repo verschlankt: Auf GitHub liegen nur noch App-Code, Skill, Tests, CI und die Doku zur App. Arbeitsnotizen, Agenten-Konfiguration (`CLAUDE.md`, `docs/agents/`, `.impeccable/`), `PROJECT.md`, `ROADMAP.md`, `GLOSSARY.md` und vom Probelauf alles außer den Testdaten (Werbevideos, Abbildungen, Prüfergebnisse) sind nur noch lokal; `.gitignore` hält sie draußen.

- Anleitung zum Bauen der iPhone-App mit kostenlosem Apple-Account (`facharbeit/desktop/README.md`, #6).

- Red-Team-Nachprüfung der neuen Teile (Web-Version, Desktop, Bereitstellung): Überschriften-Erkennung im Fahrplan und Editor war bei langen Leerzeichen-Zeilen kubisch (3000 Zeichen: 5 s) und ist jetzt linear; Regel-Kennungen wie `constructor` führen nicht mehr zum Absturz; importierte Verläufe werden gekappt und auf Text geprüft; PDF-Text ist begrenzt; DOCX: Gesamtgrenze für entpackte XML-Teile, tief verschachtelte Dateien ergeben eine Meldung statt eines Absturzes; Skriptausgabe in der Web-Version auf 1 MB je Strom begrenzt; Downloads beim Bauen auf 64 MB begrenzt; nginx mit COOP und Permissions-Policy, fehlende Laufzeitdateien ergeben 404; Compose mit Speicher-, Prozess-Grenze und Healthcheck.

- Fachgespräch üben (#5): Prüferrolle in der lokalen und der Desktop-Version wählbar (fachlich-technisch, wirtschaftlich, kritisch nachhakend, gemischt oder vorschlagen lassen). Nur Texteingabe. Am Ende Punkte und Note nach dem 100-Punkte-Schlüssel der IHK zu Leipzig, ausdrücklich als unverbindliche Übungseinschätzung.

- Web-Version: Ansicht „Antrag geführt“ (#9). Der Projektantrag entsteht Feld für Feld in der Gliederung der Skill-Vorlage; je Feld steht, was hinein gehört, woran die Leipziger Prüfer oft beanstanden und ein ausdrücklich fiktives Beispiel. Zeitplanung als Tabelle mit Live-Summe gegen den Stundenrahmen des Berufs aus der Projektakte. Gespeichert wird als `projektantrag.md`, geprüft mit `check_antrag` nach jeder Pause im Tippen, Download als Markdown. Die Felder liest `antrag_data.py` beim Bauen aus Vorlage, Prüfkatalog und Beispiel 4.
- Fahrplan und Editor: Leere Platzhalter `[[OFFEN]]` landeten alle auf der ersten Fundstelle; jede Fundstelle zählt jetzt einzeln.

- Web-Version: Ansicht „Schreiben“ mit CodeMirror 6 (#9). Befunde von `check_antrag`/`check_doc` erscheinen nach einer Pause im Tippen am Zeilenrand, der Text wird automatisch gespeichert. CodeMirror liegt als vorgebündelte Datei unter `static/vendor/` und läuft im Shadow DOM, damit die strenge CSP bleibt ([ADR 0003](docs/adr/0003-codemirror-vendored-shadow-dom.md)).

- Web-Version: Rechner für Amortisation, Projektkosten, Nutzwertanalyse und Stromkosten mit Reglern und Diagramm (#9). Die Zahlen rechnet weiter `wirtschaftlichkeit.py`; Ergebnis als Tabelle kopier- oder als Datei speicherbar, ohne Verlaufseintrag je Reglerbewegung.

- Desktop-App: KI über die installierte Claude CLI des Nutzers (#8). Fehlt `python3` oder `claude`, bleibt die Web-Version ohne KI. Neuer Server-Schalter `--exit-on-eof`.

### Hinzugefügt
- Desktop-App mit Tauri 2 (`facharbeit/desktop/`): packt die Web-Version für macOS, Windows und Linux, ohne KI. Workflow `desktop-release.yml` baut auf Tag `desktop-v*` unsignierte Installer in einen Release-Entwurf.
- Projektdokumentation: README, PROJECT, ARCHITECTURE, API, DESIGN, ROADMAP, SECURITY, CONTRIBUTING, GLOSSARY, ADR 0001.
- ADR 0002: Web-Kern ohne Build-Schritt, auf eigener Subdomain, neben dem lokalen Server.
- Web-Version ohne KI (noch nicht veröffentlicht): Antrag und Dokumentation prüfen, Wirtschaftlichkeit rechnen, Vorlagen und Nachschlagen laufen ganz im Browser. Dateien und Verlauf bleiben dort und lassen sich löschen. Bauen mit `facharbeit/gui/build_web.py`.
- Führung in der Web-Version: Einstieg „Wo stehst Du?“, Fahrplan mit genau einem nächsten Schritt, neue Phase „Durchführung“, Fristen der IHK zu Leipzig mit Quelle, Checklisten aus `references/checklisten.md`, Befunde gebündelt als Aufgaben mit Vergleich „behoben / noch offen / neu“, Abgleich Antrag gegen Dokumentation zum Selbstabhaken, Projekt als eine Datei herunterladen und laden. Fakten stehen in `projektakte.md`, der Fortschritt getrennt davon.

- Web-Version liest Word (.docx) und PDF: Umwandlung beim Hinzufügen, ganz im Browser. DOCX mit eigenem Umwandler (Standardbibliothek, Pyodide), PDF mit pdf.js 6.5.438 (Download mit Prüfsumme in `build_web.py`). Ein Hinweis nennt, was dabei nicht geprüft wird.

- Bereitstellung der Web-Version vorbereitet (`deploy/web/`): Container mit nginx ohne root, Sicherheits-Header passend zu `build_web.py`, Traefik-Beispiel für `fisi.alex-schneider.dev`. Noch nicht gebaut und nicht ausgerollt.
- Lizenz: FiSi GUI steht jetzt unter der MIT-Lizenz (`LICENSE` im Stammordner). Nutzen, Verändern und Weitergeben sind erlaubt, der Copyright-Vermerk muss erhalten bleiben.
- Tests: Browser-Abläufe mit Playwright (Chromium) unter `facharbeit/gui/tests/browser/`, in der CI als eigener Job. Sie bedienen die Oberfläche wie ein Lernender und vergleichen danach den gespeicherten Endstand mit festen Sollwerten (Editor-Dateiwechsel, Rechner mit `0,30` und `0.30`, Fahrplan-Abgleich, Rechner-Speichern bei vergebenem Namen, Projekt-Sicherung, Projektwechsel in der lokalen Version). Playwright ist nur Dev-Abhängigkeit ([ADR 0005](docs/adr/0005-playwright-browser-tests.md)).

### Geändert
- Checklisten im Fahrplan in einfacher Sprache: Stufen heißen „Pflicht“, „Empfehlung“, „Prüfer achten darauf“ oder „Ablehnungsgrund“, Kürzel wie `[P-A]`, `L-FISI`, `VO § 20` und Dateinamen des Skills werden umschrieben. Der Wortlaut des Skills bleibt die Quelle und steht im Tooltip; ein Test meldet neue Kürzel.
- Die Oberfläche spricht über eine gemeinsame Schnittstelle mit dem lokalen Server oder dem Browser-Kern; die lokale Variante verhält sich wie bisher.
- Design wird auf „Systemwerk" von alex-schneider.dev umgestellt (in Arbeit).

### Sicherheit
- Claude-Zugang (Web und iPhone): Wer nur den Endpunkt änderte und das Key-Feld leer ließ, schickte den gespeicherten API-Key an den neuen Server (Gutachten-Befund F11). Der Key gilt jetzt nur für den Server, für den er eingegeben wurde: Bei einem anderen Server verlangt die App eine neue Eingabe, speichert nichts und sendet nichts. Ändern sich nur Pfad, Schnittstelle oder Modell, bleibt der Key. Weiterleitungen des Endpunkts folgt die App nicht mehr, weil der Key sonst an die neue Adresse mitginge.
- Läufe von Claude Code: nur noch namentlich erlaubte Skripte, Zeitlimit von 60 Minuten, begrenzte Puffer. Abbrechen und Beenden der Oberfläche beenden auch die gestarteten Werkzeuge.
- Unerwartete Ausgaben von Claude Code lassen einen Lauf nicht mehr endlos hängen.
- Verlauf: wird in einem Schritt ersetzt (ein Abbruch beim Schreiben zerstört ihn nicht) und ist nur für den eigenen Benutzer lesbar.
- Server: jede Anfrage bekommt eine Antwort, auch bei kaputtem `Content-Length` oder Token; hängende Verbindungen enden nach 30 Sekunden; strengere Content-Security-Policy.
- Prüfskripte und Markdown-Anzeige: präparierte oder sehr lange Eingaben führen nicht mehr zu Hängern (Details im Changelog des Skills).

### Behoben
- Lokale Version, Projektwechsel: Abgehakte Punkte des Fahrplans aus dem bisherigen Projekt erschienen im neuen Projektordner und wurden dort gespeichert (Gutachten-Befund F03). Nach dem Wechsel kommt der Fortschritt jetzt aus dem neuen Ordner; ein Speichern oder ein Prüfergebnis, das noch zum alten Projekt gehört, wird nicht übernommen und als nicht gespeichert gemeldet.
- Antrag geführt: Das Formular schrieb fremde Anträge um und verlor dabei Text (z. B. den Hinweis auf das fiktive Projekt) und zeigte falsche Stunden (78,5 statt 40 h im Probelauf). Jetzt speichert es nur, wenn es die Datei ohne Verlust wieder aufbauen kann. Sonst bleibt die Datei unverändert, das Formular erklärt es und bietet eine neue Datei an. Die Summe erscheint nur, wenn die Prüfung dieselbe nennt.
- Zahlenfelder: `0.325` wurde als `0325` weitergegeben, die Stromkosten rechneten dann mit 325 €/kWh. Auch `14,025` kam als 14025 an. Oberfläche und Skripte lesen Zahlen jetzt nach derselben Regel.
- Stunden, Seiten und Jahre nehmen die deutsche Schreibweise (`15,5`) an; unmögliche Werte ergeben eine deutsche Meldung statt einer englischen.
- Befunde zeigen den Hinweis im Wortlaut statt interner Kennungen wie `nicht_uebertragbar`.
- Verlauf: Gleichzeitige Läufe überschreiben sich nicht mehr, und ein Prüfergebnis landet auch dann im richtigen Projektordner, wenn der Ordner währenddessen gewechselt wird.
- Verlauf: Sehr große Einträge und Einträge mit Unicode-Zeilentrennern gehen nicht mehr still verloren.
- Schon der erste Klick auf einen Befund springt in der Dateivorschau zur richtigen Zeile.
- Eine Antwort im Gespräch, die mit einem Bindestrich beginnt („- Punkt 1“), wird als Text übergeben und nicht als Option.
- Web-Version: Die Projektsicherung behält auch die Gespräche mit Claude. Einträge, die sich nicht lesen lassen, werden vor dem Ersetzen gezählt; Abbrechen ändert nichts.

## [0.1.0] – 2026-12-16

### Hinzugefügt
- Erster Import der lokalen Oberfläche und des Skills `abschlussarbeit`.
