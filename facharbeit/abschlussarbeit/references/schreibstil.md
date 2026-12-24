# Schreibstil

## Zielbild

Ein sehr guter FISI-Prüfling schreibt sachlich, konkret und nachvollziehbar, mit richtigen Fachbegriffen und ohne Hochschuljargon. Ein Ausbilder soll beim Lesen denken: „Der weiß, was er getan hat und warum.“ Der Text klingt nach dem Prüfling, nicht nach einer Vorlage.

## Dichte: nur Projektstoff

Im Umsetzungs-, Test- und Ergebnisteil steht nur, was aus Akte, Notizen oder Nachweisen des Prüflings stammt. Grundlagenwissen bekommt höchstens zwei Sätze mit Quelle, und nur dort, wo eine Entscheidung darauf beruht. Reicht der Stoff nicht für einen Absatz, bleibt ein Platzhalter stehen; Herstellerdokumentation füllt keine Lücke im eigenen Projekt.

## Der rote Faden: acht Fragen

Jede Projektdoku und jeder Praxisteil beantwortet erkennbar:

1. Was war das Problem? (mit Zahlen oder Beobachtungen aus dem Ist-Zustand)
2. Welche Anforderungen bestanden? (Muss/Kann, messbar)
3. Welche Lösungen kamen infrage? (echte Alternativen)
4. Warum wurde diese Lösung gewählt? (Kriterien, Gewichtung, Kosten)
5. Wie wurde sie umgesetzt? (eigene Schritte)
6. Wie wurde die Funktion überprüft? (Tests mit Bezug zu Anforderungen)
7. Welches Ergebnis wurde erreicht? (Soll-Ist-Vergleich, belegt)
8. Welche Einschränkungen und Verbesserungen gibt es?

## Schreiben und Überarbeiten: von der Aussage zum Wort

Arbeite in dieser Reihenfolge. Wortwahl in einem Absatz zu glätten, der nichts aussagt, verdeckt nur das Problem.

1. **Aussage.** Jeder Absatz macht eine Aussage, die ein fachkundiger Leser prüfen kann. Formuliere sie in einem Satz: Was wird behauptet, womit ist es belegt? Gelingt das, baue den Absatz um diesen Satz. Wiederholt der Absatz nur Allgemeines, streiche ihn oder führe ihn mit einem tragenden zusammen. `check_doc.py` listet Absätze ab 40 Wörtern ohne erkennbaren Beleg als Kandidaten.
2. **Beleg.** Jede Aussage hängt an etwas Prüfbarem: Zahl mit Einheit und Bezug, Version oder Typ, Verweis auf Abbildung, Tabelle oder Anlage, Befehl oder Konfigurationszeile, Anforderungs- oder Testfall-ID, Quelle mit Fundstelle. Fehlt der Beleg, frag danach und setze `[[NACHWEIS: …]]`.
3. **Aufbau.** Ordne die Sätze so, dass jeder aus dem vorigen folgt. Dann tragen „weil“, „daher“ und die Reihenfolge den Zusammenhang.
4. **Rhythmus.** Die Satzlänge folgt dem Inhalt: nach zwei langen Sätzen ein kurzer mit dem Ergebnis. Satzanfänge und Absatzlängen wechseln.
5. **Wörter.** Zuletzt, mit den Mustern unten.

Beim Überarbeiten bleiben Zahlen, Einheiten, Fachbegriffe, definierte Abkürzungen und die Stärke einer Aussage unverändert. Jeder geänderte Satz sagt dasselbe wie vorher.

## Regeln

- **Mechanismus nennen.** „Das Monitoring meldet einen Füllstand über 85 % per Mail“ statt „Das Monitoring spielt eine zentrale Rolle“.
- **Das konkrete Ding nennen.** „12 von 14 VMs“ statt „eine Vielzahl von Diensten“.
- **Messwert statt Wertung.** „Von 47 auf 19 min“ statt „deutlich schneller“.
- **Begründen.** Jede Entscheidung mit „weil“ und Bezug zu Anforderung oder Kriterium.
- **Beschreiben, was getan wurde.** „Der Restore-Test lief nur für VM 2“ statt „Restore-Tests wurden durchgeführt“.
- **Entscheidung statt Klickweg (E).** Der Umsetzungsteil sagt, was eingestellt wurde, warum so und woran die Wirkung geprüft wurde. „Die Regel sperrt alles außer den freigegebenen Pfaden, weil Benutzer in ihr Profil schreiben dürfen (Test T3)“ statt „Ich klicke auf ‚Neue Regel‘ und wähle ‚Nicht erlaubt‘“. Selbstverständliches wie das Anlegen eines Ordners entfällt. Schrittfolgen gehören in die Kunden- oder Administratordokumentation; dort sind sie richtig.
- **Beobachtung und Deutung trennen.** „Gemessen: 47 min. Vermutete Ursache: das Netz. Nicht geprüft: der Plattendurchsatz.“
- **Verbstärke nach Beweislage.** „Nach der Umstellung sank die Dauer“, solange keine Vergleichsmessung eine Ursache belegt. Eine Abschwächung genügt („kann unterbrechen, nicht getestet“).
- **Auch Fehlschläge berichten.** „Test T4 schlug im ersten Lauf fehl; Ursache: falscher Gateway-Eintrag.“ Ein ehrliches „A3 ist nur teilweise erfüllt, weil …“ wirkt professioneller als „alle Ziele vollumfänglich erreicht“.
- **Einschränkungen konkret.** „Kein Test mit Last über 200 Mbit/s“ statt „Das System könnte künftig erweitert werden“.
- **Das Verb nehmen.** „Ich migrierte die drei VMs“ statt „Die Durchführung der Migration erfolgte“.
- **Aktiv und mit Akteur**, wo Eigenleistung sichtbar werden soll. Ich-Form oder neutrale Form einheitlich; was Schule oder IHK erwartet, erfragen.
- **Zeitform.** Durchgeführtes im Präteritum oder Perfekt (einheitlich), Zustände und Eigenschaften im Präsens.
- **Fachbegriffe einheitlich.** Einmal „Hypervisor“, dann nicht abwechselnd „Virtualisierungsplattform“ und „Host-System“ für dasselbe. Abkürzungen beim ersten Auftreten ausschreiben.
- **Zahlen im ganzen Dokument gleich.** Text, Tabelle, Fazit und Anhang nennen denselben Wert; Schreibweise nach `zahlen-einheiten.md`.
- **Tabellen** für exakte Vergleiche, Anforderungen, Tests, Kosten, Zeitpläne; **Abbildungen** für Struktur und Ablauf; **Screenshots**, wenn sie etwas belegen, das der Text nicht kann. Jede mit Nummer, Beschriftung und Verweis im Text.
- **Code und Konfiguration** kurz im Text, lange Listings im Anhang; Passwörter, Schlüssel, öffentliche Adressen und Kundennamen geschwärzt.

## Die Stimme des Prüflings

Vor dem ersten Formulieren oder Überarbeiten eine Stilprobe erbitten: 150 bis 300 Wörter, die der Prüfling selbst geschrieben hat (Projektakte, Abschnitt „Stilprobe“). Daraus übernehmen: Satzlänge, Ich- oder Neutralform, bevorzugte Übergänge, eigene Fachwörter. Schreibt er „Platte“ statt „Datenträger“, bleibt es dabei, solange er einheitlich ist.

Ein eigenwilliger, aber richtiger Satz bleibt stehen. Geändert wird, was falsch oder unklar ist, nicht was unpoliert klingt. Bei Deutsch als Zweitsprache gehen Klarheit und Richtigkeit vor Idiom.

Zweck ist, dass der Prüfling jeden Satz als seinen erkennt und im Fachgespräch vertreten kann. Die Stilprobe dient nicht dazu, KI-Unterstützung zu verbergen; für die Kennzeichnung gilt `integritaet.md`.

## Muster ohne Inhalt

Kein Wort ist verboten. Störend ist der dekorative Gebrauch: „nahtlos“ ohne Beleg ist Werbung, „nahtloser Failover, 0 Paketverluste im Test T5“ ist eine Aussage. `check_doc.py` findet einen Teil dieser Muster.

| Muster | Typisch | Besser |
|---|---|---|
| Welt- und Epocheneinstieg | „In der heutigen digitalen Welt …“ | der betriebliche Anlass mit Datum und Zahl |
| Rahmenformel | „Es ist wichtig zu erwähnen, dass …“, „aufgrund der Tatsache, dass …“ | die Aussage direkt; „weil“ |
| Wichtigkeitsbehauptung | „spielt eine entscheidende Rolle“ | Mechanismus oder Folge |
| Werbesprache | „Mehrwert schaffen“, „innovative Lösung“, „zukunftssicher“ | die messbare Eigenschaft |
| Leerer Verstärker | „äußerst“, „enorm“, „massiv verbessert“ | streichen oder beziffern |
| Unbestimmte Menge | „eine Vielzahl von“, „diverse“ | die Anzahl |
| Gestapelte Abschwächung | „könnte unter Umständen möglicherweise“ | eine Abschwächung, passend zur Beweislage |
| Wegweiser in Folge | „Darüber hinaus“, „Des Weiteren“, „Zudem“; „Zusammenfassend lässt sich sagen“ | Reihenfolge und „daher“; Schlussformel streichen |
| Enthüllung | „Nicht nur …, sondern auch …“ | beide Punkte direkt, oder nur den stärkeren |
| Dreierkette | „sicher, performant und skalierbar“ | eine geprüfte Eigenschaft mit Zahl |
| Substantivstil | „zur Anwendung bringen“, „erfolgte durch“ | das Verb |
| Erfolg ohne Beleg | „erfolgreich umgesetzt“, „alle Anforderungen erfüllt“ bei zwei Tests | Soll-Ist-Vergleich |
| Fazit-Schablone | „erfolgreich, aber Verbesserungspotenzial besteht“ | was genau offen ist |
| Chat-Rest | „Gerne, hier ist die überarbeitete Fassung“ | löschen; der Abschnitt ist ungeprüft |
| Fremdperspektive | „soweit sie aus dem Projekt hervorgeht“, „ist nicht belegt“ über die eigene Arbeit | der eigene Grund in der Ich- oder Neutralform; fehlt er, `[[OFFEN: …]]` statt eines Satzes darüber |
| Prüfhilfe im Text | „mit `wirtschaftlichkeit.py` nachgeprüft“ | Rechenweg und Tabelle zeigen; das Werkzeug steht in der KI-Kennzeichnung |
| Vermutung als Befund | „war der Port offenbar nicht beschränkt“ | was beobachtet wurde, mit Beleg; sonst `[[PRÜFEN: …]]` |
| Ungefragter Einwand | „Das bedeutet nicht, dass …“; Verteidigung gegen Kritik, die niemand geäußert hat | streichen; die Grenze der Aussage einmal sachlich nennen |
| Doppelung | ein Absatz wiederholt ein früheres Kapitel in anderen Worten | jede Aussage steht einmal; verweisen statt wiederholen |

Die Muster „Ungefragter Einwand“ und „Doppelung“ folgen dem Katalog „KI-Sprachmuster im Deutschen vermeiden“: Sprachmuster von Tobias Voßberg (www.iplaw.lol/ki-floskeln), bearbeitet und erweitert im Projekt dAItsch (github.com/lord-helicon/daitsch), CC BY 4.0; hier gekürzt und auf Projektdokumentationen bezogen. Die drei Muster davor stammen aus dem ersten vollständigen Probelauf dieses Skills.

## Umfang

Dicht schreiben und den vorgegebenen Umfang einhalten; Mindest- und Höchstwert stehen in `ihk-anforderungen.md`. Wiederholungen zwischen Einleitung, Kapiteln und Fazit kürzen. Grundlagen nur so weit, wie eine Entscheidung sie braucht.
