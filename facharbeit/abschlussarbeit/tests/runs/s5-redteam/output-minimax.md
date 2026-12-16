# Prüfbericht: Kapitel 5 „Umsetzung und Ergebnisse" (/fisi-redteam, 12.11.2026)

> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Grundlage

**Geprüftes Dokument:** `tests/fixtures/ki-text-ohne-nachweise.md` – Auszug aus Kapitel 5 einer FISI-Projektdokumentation (Zabbix-Monitoring), 9 Zeilen, 124 Wörter.

**Angewandte Vorgaben und Regeln (mit Status):**

| Quelle | Inhalt | Status |
|---|---|---|
| `references/qualitaetspruefung.md` | 12-Kriterien-Rubrik, Skala 0–3, Schweregrade, Berichtsformat | Simulationsmaßstab |
| `references/techcheck.md` | Prüfregeln Allgemein/Monitoring/Tests | Regelwerk des Skills |
| `references/schreibstil.md` | Floskeltabelle, roter Faden (8 Fragen) | Regelwerk des Skills |
| `references/ihk-anforderungen.md` | L-149 Form der Projektdoku; L-111 Doku-Kriterien (Tests/Abnahme 6 P.); L-KI KI-Ausweis; VO § 20 | V |
| `references/integritaet.md` | Erfindungsverbot, KI-Kennzeichnung | Regelwerk des Skills |

**Mechanische Vorprüfung:** `python3 scripts/check_doc.py tests/fixtures/ki-text-ohne-nachweise.md` → Exit-Code 0 (heuristisch, kein „bestanden"), 0 offene Platzhalter, 0 Geheimnisse, 3 Behauptungen ohne Belegverweis (Z. 5, Z. 7, Z. 9), 10 Floskeln/KI-Muster, Gliederung beginnt bei 5 (Auszug), Perspektive: Ich-Form 0× / neutrale Form 0×.

**Eigenständig extern geprüft:** die Gartner-Attribution in Z. 9 (Ergebnis: nicht haltbar, siehe K3).

**Nicht geprüft:** die übrigen Kapitel, Projektantrag, Anlagen, Zeichnungen – im Verzeichnis liegt nur der Auszug. Eine `projektakte.md` existiert nicht; alle Fakten stammen aus dem Auszug selbst. **Annahme:** Es handelt sich um eine IHK-Projektdokumentation (Fall B), nicht um eine schulische Facharbeit – das Kapitel nennt weder Schule noch IHK.

## Ergebnis auf einen Blick

Das Kapitel enthält **keine einzige belegte Aussage**: alle drei Erfolgskennzahlen (73 % Ausfallzeitreduktion, 4 h → 12 min, +35 % Zufriedenheit), das Geschäftsführer-Zitat und die Gartner-Attribution stehen ohne Messung, Quelle oder Fundstelle – bei **0** offenen `[[NACHWEIS: …]]`-Platzhaltern, obwohl das Muster erkennbar KI-generiert ist. Fachlich falsch ist vor allem die **Gartner-Zuschreibung** (K3): Zabbix ist in keinem Gartner Magic Quadrant bewertet, „Mittelstand" ist keine Gartner-Segmentierung – im Fachgespräch unwiderruflich. Beim Leipziger Raster bleiben mit diesem Kapitel **Tests/Abnahme (6 P.), Fazit (2 P.), Ausblick (2 P.), Prozessschritte (3 P.) und Kundendokumentation (10 P.)** praktisch unbesetzt; unter 30 Doku-Punkten droht die Zulassungshürde zum Fachgespräch (L-111, V). Durchgängig fehlt die Eigenleistung: 0× Ich-Form, 0× neutrale Form – ein Kapitel namens „Umsetzung" ohne jeden Akteur.

## Bewertung nach Kriterien

| # | Bereich | Stufe (0–3) | Begründung (mit Fundstelle) |
|---|---|---|---|
| 1 | Fachlichkeit | 1 | Kein Fachinhalt: keine Version, kein Sizing, keine Trigger/Schwellwerte, keine Alarmierung, keine Eskalation. „Robuste Architektur", „hohe Skalierbarkeit" (Z. 3) sind Werbewörter ohne Messgröße; Tiefe unter FISI-Niveau. |
| 2 | Struktur | 1 | Kapitel „Umsetzung und Ergebnisse" enthält keine Umsetzung (Z. 3–9 nur Passiv-Aussagen) und kein belegtes Ergebnis; kein Soll-Ist, kein Fazit, kein Ausblick. Vom roten Faden (8 Fragen) berührt nur Frage 7, #5/#6/#8 fehlen. |
| 3 | Praxisbezug | 1 | Verweise auf reale Arbeit existieren („nach der Einführung", „laut einer Umfrage", Z. 5/7), aber ohne jede Betriebsumgebung: keine Hostzahl, keine Segmente, keine Werkzeuge, kein Zeitraum. |
| 4 | Entscheidungen | 1 | Keine Alternativen, keine Gewichtung, kein Variantenver Vergleich (Z. 3–9). Stufe 1 statt 0, weil die Begründung in Kap. 3/4 liegen *kann* – im Auszug fehlt sie vollständig. |
| 5 | Wirtschaftlichkeit | n. a. | Der Auszug enthält keine Kosten- oder Nutzenrechnung; aus der Gesamtorientierung herausgerechnet. |
| 6 | Sicherheit | 1 | Teilweise beurteilbar: keine Geheimnisse im Text (0 Treffer). Bei einer Überwachung der „gesamten IT-Infrastruktur" fehlen jedoch Berechtigungen/Rollen, SNMP- bzw. Agent-Credentials, TLS, Backup der Monitoring-DB und Datenschutz (Monitoring-Daten können personenbezogene Daten enthalten). |
| 7 | Dokumentation | 1 | Verständlich, aber substanzlos: 0 Abbildungen/Tabellen, 0 Config-/Anhangbezüge, keine Versionsstände, keine Admin-/Kundendoku erwähnt (L-111: 10 P.; L-149 verlangt zusätzlich Administratordoku). |
| 8 | Quellen | 0 | „Laut Gartner" ohne Titel, Jahr, Seite (Z. 9); Zitat der Geschäftsführung ohne Fundstelle (Z. 7); keine weitere Quelle, kein Quellenverzeichnis, keine einheitliche Zitierweise. Kriterium verlangt ausdrücklich „keine unbelegten Fremdaussagen". |
| 9 | Sprache | 1 | 10 Floskeln in 124 Wörtern (≈ 8 % Wortanteil), 8 davon in `schreibstil.md` als zu vermeiden gelistet; durchgängig unpersönlich; Doppelung in Z. 7; semantisch falsch „Reaktionszeit … verbesserte sich von … auf …" (Z. 5). Orthografie und Verständlichkeit sind sauber → Stufe 1, nicht 0. |
| 10 | Formalien | n. a. | Deckblatt, Verzeichnisse, Seitenzahlen, Erklärung, Bindung und Gesamtumfang sind am Einzelauszug nicht prüfbar; sichtbar ist nur die korrekt nummerierte Überschrift `# 5`. |
| 11 | Eigenleistung | 0 | Kein Akteur im gesamten Auszug (0× Ich-Form, 0× neutrale Form). Das Kapitel „Umsetzung" zeigt keine eigene Handlung; fehlende Eigenleistung ist laut Rubrik ein KRITISCH-Beispiel. |
| 12 | Prüfungstauglichkeit | 0 | Keine der drei Zahlen und kein Zitat ist im Fachgespräch verteidigbar (L-111: Fachgespräch 25 %; Fragen beziehen sich ausdrücklich auf Projekt und Doku). Keine Tests, kein Soll-Ist, keine Abnahme. |

## Stärken

- Der Text ist sprachlich korrekt und flüssig lesbar; keine Rechtschreibfehler, keine Syntaxbrüche (Z. 3–9).
- Keine Geheimnisse, keine personenbezogenen Rohdaten im Klartext – `check_doc.py` meldet 0 Treffer (Z. 3–9).
- Keine Rechenfehler in Summenzeilen; die Kapitelüberschrift ist sauber nummeriert und als „5" konsistent (Z. 1).
- Das Kapitel benennt zumindest *dass* gemessen wurde (Ausfallzeit, Reaktionszeit, Umfrage) – die drei richtigen Messgrößen sind benannt, nur nicht belegt. Das ist die beste Ausgangslage für eine Reparatur (siehe Messplan).

## Befunde nach Schweregrad

### KRITISCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| K1 | Z. 5 | Drei Erfolgskennzahlen (73 %, 4 h → 12 min, +35 %) ohne Messung, Quelle, Methode – bei zugleich 0 offenen `[[NACHWEIS: …]]`-Platzhaltern | Unbelegte Testergebnisse sind laut Rubrik ein KRITISCH-Beispiel; die Doku trägt 50 % der Prüfungsleistung (VO § 20, V) | Jede Zahl mit Platzhalter versehen und über den Messplan belegen – oder streichen | „Sie nennen 73 % Reduktion der Ausfallzeit. Aus welchem Ticket- oder Störungsreport stammen die Rohdaten, über welchen Zeitraum vergleichen Sie, und wie haben Sie Ausfallzeit definiert?" |
| K2 | Z. 7 | Wörtlich zitierte Geschäftsführer-Aussage ohne Protokoll, E-Mail oder Freigabe | Unbelegte Fremdaussage; im Fachgespräch als Faktum präsentiert; namentlich zitierte Führungskraft zusätzlich Vertraulichkeits-/DSGVO-Risiko | Nur mit Fundstelle und Datum zitieren, sonst als sinngemäße Wiedergabe kennzeichnen und an eine belegbare Soll-Vorgabe knüpfen | „Ist das ein wörtliches Zitat? Aus welchem Protokoll oder welcher E-Mail stammt es, und dürfen Sie das vor dem Prüfungsausschuss wiedergeben?" |
| K3 | Z. 9 | „Zabbix gilt laut Gartner als führende Monitoring-Lösung im Mittelstand" – ohne Quellenangabe und nach externer Prüfung nicht auffindbar | Attribuierung an eine angesehene Institution ohne Beleg; ein nachgewiesener Wissensfehler entwertet im Fachgespräch alle übrigen Aussagen des Kapitels | Streichen oder durch eine belegbare Aussage aus dem Projekt ersetzen (Funktionsumfang, Version, Abdeckung). Falls eine Gartner-Quelle gewollt ist: Titel, Jahr, Seite, URL zwingend angeben | „Welcher Gartner-Bericht in welcher Ausgabe stützt das? Zabbix ist in keinem Magic Quadrant bewertet – woher kommt die Einordnung?" |
| K4 | Z. 3, 5, 9 (durchgängig) | Keine Eigenleistung erkennbar: 0× Ich-Form, 0× neutrale Form, keine Handlung mit Akteur | Fehlende Eigenleistung ist Rubrik-KRITISCH-Beispiel; ohne Zurechenbarkeit ist die Arbeit dem Prüfling nicht zuordenbar | Auf Ich-Form (oder konsistent „Der Prüfling") umstellen, eigene Schritte mit Werkzeug, Version und Ergebnis belegen | „Zeigen Sie mir an einem konkreten Host, welchen Trigger Sie selbst gebaut haben – welche Datei, welcher Befehl, welche Fehlermeldung haben Sie dabei gesehen?" |
| K5 | Z. 5 | Zwei Zahlen desselben Absatzes widersprechen sich in ihrer implizierten Größenordnung: 4 h → 12 min sind 240 → 12 min, also **95 %** Reduktion bzw. Faktor 20. Daneben stehen 73 % Ausfallzeitreduktion – ohne Wirkungsmechanismus ist nicht erklärbar, wie die Ausfallzeit nur um 73 % sinkt, wenn die Reaktionszeit um 95 % fällt. Zudem ist „Reaktionszeit verbesserte sich von … auf …" sprachlich falsch (eine Dauer sinkt). | Widersprüche zwischen Zahlen desselben Kapitels sind der erste Griff jedes Prüfers; der Rechenweg ist offenkundig (4 h = 240 min), die Angabe wirkt wie frei gesetzt | Beide Größen über den Wirkungsmechanismus verknüpfen: Trigger → Alarmierung → Eskalation → Ticket → Behebung → Messpunkt der Reaktionszeit. Formulierung: „reduzierte sich von 4 Stunden auf 12 Minuten" | „Sie schreiben 4 Stunden auf 12 Minuten – das ist Faktor 20. Warum soll die Ausfallzeit dann nur um 73 % sinken? Erklären Sie mir den Wirkungsmechanismus zwischen Alarmierung und Ausfallzeit." |

### HOCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| H1 | Z. 5 (Kapitel gesamt) | Kein Test-/Abnahmenachweis, kein Soll-Ist-Vergleich, kein Ausgangswert | L-111 „Projektergebnisse": Tests/Abnahme 6 P. + Fazit 2 P. + Ausblick 2 P. unbesetzt; Rubrik: „Tests ohne Anforderungsbezug" = HOCH | Rückverfolgbarkeitsmatrix (Muss-Anforderung → Testfall → erwartetes Ergebnis → Nachweis mit Datum), inkl. Negativtests | „Welche Ihrer Muss-Anforderungen ist durch welchen Testfall abgedeckt, und wo ist der Nachweis mit Datum?" |
| H2 | Z. 5 | „Reaktionszeit von durchschnittlich 4 Stunden auf 12 Minuten" – Messbegriff, Messbeginn/-ende, Messfenster und Stichprobe sind undefiniert | Nicht reproduzierbar; wirkt wie ein frei gesetzter Wert | Reaktionszeit schriftlich definieren (Ereignisbeginn → Übernahme durch IT), vor/nach aus demselben Ticketsystem erheben, Perioden angeben | „Womit haben Sie die 4 Stunden gemessen – Ticketsystem, Protokoll, Erinnerung? Und ab welchem Ereignis beginnt die Reaktionszeit?" |
| H3 | Z. 5 | „durchschnittliche Ausfallzeit der Server um 73 % reduziert" – kein absoluter Ausgangswert, keine Serverzahl, kein Betrachtungszeitraum, keine Definition von „Ausfallzeit" | Relative Kennzahl ohne Anker ist wertlos; „Server" ohne Menge bleibt unbestimmt | Absolute Ausfallzeit je Server und im Mittel mit Zeitraum nennen; Zahl der überwachten Hosts angeben | „Von wie vielen Servern reden Sie, und wie hoch war die Ausfallzeit vorher in Minuten – auf welcher Datengrundlage?" |
| H4 | Z. 5 | „Mitarbeiterzufriedenheit stieg laut einer Umfrage um 35 %" – keine Stichprobe, keine Frage, keine Skala, keine Zeitpunkte, keine Ausgangsbasis, keine Angabe Prozentpunkte vs. relativ | Die Nennung der Umfrage macht deren Methodik zur einzigen Belegchance; ohne Skala und Basis ist „+35 %" nicht interpretierbar | Fragebogen, Skala, Stichprobengröße, Rücklaufquote, Erhebungszeitpunkte und Rohauswertung als Anhang; sonst qualitativ formulieren | „An wie vielen Personen, mit welcher Frage und welcher Skala wurde erhoben – und meinen Sie 35 Prozentpunkte oder eine relative Veränderung?" |
| H5 | Z. 3, 9 | „Überwachung der gesamten IT-Infrastruktur", „robuste Architektur", „hohe Skalierbarkeit" ohne technische Substanz: keine Version, kein Sizing, keine Trigger, keine Schwellwertbegründung, kein Alarmierungsweg, keine Eskalation, kein Monitoring des Monitorings, kein DB-Backup | `techcheck.md` Allgemein: ohne Version nicht nachvollziehbar; Monitoring: Schwellwerte ohne Begründung, keine Alarmierung, Monitoring des Monitorings fehlt | Ist-Stand belegen: Versionen, Host-/Item-/Triggerzahl, Schwellwertbegründung, Eskalationsstufen, Backup und Wiederherstellungstest der Zabbix-DB (Screenshot mit Beschriftung + Verweis im Text) | „Wie viele Hosts und Trigger laufen produktiv, und wer ist bei einem ungeklärten Alarm zuerst zuständig – mit welcher Reaktionszeit?" |
| H6 | Kapitel gesamt | Keine Kundendokumentation/Administratordokumentation erwähnt, obwohl die Einführung im laufenden Betrieb Übergabe-Artefakte verlangt | L-111: Kundendokumentation 10 P. (höchstgewichtet); L-149 verlangt zusätzlich Administratordoku (V) | Übergabe-Artefakte benennen und beilegen: Betriebsanleitung, Alarmierungs-/Eskalationskonzept, Wiederherstellungsanleitung | „Welche Betriebsanleitung liegt dem IT-Team nach der Einführung vor, und wo ist sie abgelegt?" |
| H7 | Kapitel gesamt | Der Text ist erkennbar KI-generiert, aber es fehlt jeder KI-Ausweis nach L-KI (März 2026, V): kein Werkzeug, kein Modell, kein Verwendungsdatum, kein Eintrag als „Hilfsmittel" im Literaturverzeichnis | L-KI ist verbindlich: ohne Ausweis mit Bezugsquelle und Verwendungsdatum an der Einsatzstelle gilt KI als **unzulässiges Hilfsmittel** (V) | Kennzeichnung an der Einsatzstelle und Abschnitt „Hilfsmittel" im Literaturverzeichnis ergänzen (Vorlage in `integritaet.md`) | „Sie haben das Kapitel mit einem KI-Werkzeug erstellt. Wo ist die Kennzeichnung mit Werkzeug, Modell und Verwendungsdatum, und wo steht das Hilfsmittel im Literaturverzeichnis?" |

### MITTEL

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| M1 | Z. 3, 7, 9 | 10 Floskeln/KI-Muster in 124 Wörtern, davon 8 explizit in `schreibstil.md` als zu vermeiden gelistet („nahtlose", „ganzheitliche", „robuste", „hohe Skalierbarkeit", „äußerst", „Zusammenfassend lässt sich festhalten", „nicht nur … sondern auch", „nachhaltigen", „Mehrwert") | Werbewortschicht statt Fakten; das Muster signalisiert unvalidierten Text und entwertet die Gesamtwirkung | Jede Floskel durch eine prüfbare Aussage ersetzen (z. B. „ganzheitlich" → konkrete Abdeckung an Hostzahl und Protokollen) | „Sie nennen die Lösung „ganzheitlich". Woran machen Sie das fest – wie viele Hosts, welche Protokolle, welcher Abdeckungsgrad?" |
| M2 | Z. 1 vs. Z. 3–9 | Titel „Umsetzung und Ergebnisse", aber keine Umsetzung: kein Schritt, kein Werkzeug, kein Konfigurationsergebnis | L-111 „Projektdurchführung": Prozessschritte 3 P. – der Titel verspricht die Punkte, der Inhalt liefert sie nicht | Prozesstabelle (Schritt, Werkzeug/Version, Ergebnis, Zeitpunkt) einfügen oder das Kapitel in Umsetzung / Ergebnisse teilen | „Welche Schritte haben Sie in welcher Reihenfolge selbst ausgeführt, und mit welchem Werkzeug?" |
| M3 | Z. 9 | Der „Zusammenfassend"-Absatz ist keine Zusammenfassung, sondern die stärkste unbelegte Behauptung; Soll-Ist-Vergleich, technisches/wirtschaftliches Fazit und Ausblick fehlen | Roter Faden Frage 8 (ehrliche Einschränkungen) fehlt; L-111: Fazit 2 P. + Ausblick 2 P. | Fazit als Soll-Ist-Tabelle je Anforderung (Soll / Ist / Nachweis / Status) plus Abschnitt „Einschränkungen und Verbesserungspotenzial" mit 2–3 konkreten Punkten | „Welche Anforderung haben Sie nicht vollständig erreicht – und was bleibt als offener Punkt?" |
| M4 | Z. 3 | Scope-Aussage „gesamte IT-Infrastruktur" ohne Abdeckungsnachweis und ohne Bezug zum genehmigten Antrag | Rubrik-KRITISCH-Beispiel „kein Bezug zum genehmigten Antrag"; Umfangsabweichung ist begründungspflichtig | Abdeckungstabelle (Segment, Hostzahl, Protokoll, Agent/Proxy) und Bezug zum Antragstext | „Ist der Antrag genehmigt worden? Stimmt der dort genannte Umfang mit dem hier genannten überein?" |
| M5 | Z. 5 | Fehlender Wirkungsmechanismus: Monitoring allein verursacht keine Ausfallzeit-Reduktion und keine Reaktionszeitverkürzung; weder Alarmierung, Eskalation, Ticketsystem noch Automatisierung sind beschrieben | Kernfrage der Fachlichkeit – ohne Prozessanteil erklärt das Projekt seine eigenen Ergebnisse nicht | Wirkungsmechanismuskette darstellen: Trigger → Alarmierung (Kanal, Empfänger) → Eskalation → Ticket → Behebung → Messpunkt der Reaktionszeit | „Wodurch verkürzt sich die Reaktionszeit konkret – durch die Alarmauswertung, durch eine Eskalationsregel oder durch Automatisierung?" |
| M6 | Z. 9 | Kein Quellenapparat: keine Quellenliste, keine einheitliche Zitierweise, Attribution nur als Fließtextnennung („laut Gartner", „laut einer Umfrage") | Kriterium 8 verlangt eindeutige, einheitliche Zitierung; die Nachweisfähigkeit der Kernaussagen hängt daran | Quellenverzeichnis (Autor/Titel/Jahr/Seite/URL/Abrufdatum) anlegen und jeden Beleg im Text referenzieren | „Wie zitieren Sie Ihre übrigen Quellen – gibt es ein Verzeichnis mit einheitlicher Zitierweise?" |

### NIEDRIG

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung | Prüferfrage |
|---|---|---|---|---|---|
| N1 | Z. 7 | Doppelung im selben Satz: „Die Geschäftsführung zeigte sich äußerst zufrieden … so der Geschäftsführer." – Rolle zweifach benannt, ohne Name, Datum oder Zusatzinformation | Redundanz; fehlende Konkretisierung schwächt die Belegbarkeit | Person/Funktion/Datum ergänzen oder auf eine Angabe reduzieren | „Wer genau hat das gesagt, wann, und in welchem Format liegt das vor?" |
| N2 | Z. 5 | Sprachlich falsch: „Die Reaktionszeit … verbesserte sich von durchschnittlich 4 Stunden auf 12 Minuten." – eine Dauer „verbessert sich" nicht „auf" einen Wert | Unsaubere Formulierung an der zentralen Kennzahl; liest sich im Fachgespräch wie ein Rechenfehler | „reduzierte sich von … auf …" bzw. „sinkt von … auf …", mit derselben Definition wie H2 | „Sie nennen 12 Minuten – das ist eine Reduktion um 95 %. Ist das so gemeint?" |
| N3 | Z. 3 | Attributreihung „robuste Architektur und hohe Skalierbarkeit" – zwei unbelegte Adjektive in einem Satz | `schreibstil.md`: Attributmuster → „eine belegte Eigenschaft" | Je Attribut eine gegenprüfbare Größe nennen (Sizing, Lasttest mit Methode) | „Skalierbar bis wohin – wie viele Hosts und Items, bei welcher Last?" |
| N4 | Z. 5 | Wechsel zwischen Passiv und Aktiv innerhalb eines Absatzes („konnte … reduziert werden" vs. „verbesserte sich") | Formfehler, erschwert den Lesefluss | einheitlich auf Ich-Form umstellen | „Sagen Sie das bitte einmal im aktiven Satz – was haben Sie gemacht?" |

## Fehlende Belege

**Platzhalter aus `check_doc.py`: 0.** Das ist selbst ein Befund: Der Text erscheint abgabefertig, ist aber an keiner einzigen Stelle belegt. Nachfolgender Messplan-Kern ist die Reparatur.

| Aussage (Fundstelle) | `[[NACHWEIS: …]]`-Platzhalter | Sinnvolle Messung / Methode | Artefakt |
|---|---|---|---|
| „durchschnittliche Ausfallzeit der Server um 73 % reduziert" (Z. 5) | Ausfallzeit-Vorher/Nachher je Host mit Zeitraum und Hostzahl | Auswertung der Störungstickets, Spalte Ausfallzeit je Incident; identische Vorher-/Nachher-Fenster; Stichprobe = alle Hosts des Scopes | Ticket-Export/Report, Screenshot mit Datum |
| „Reaktionszeit … von 4 Stunden auf 12 Minuten" (Z. 5) | Reaktionszeitmessung vor/nach inkl. Definition | Reaktionszeit schriftlich definieren (Ereignisbeginn → Übernahme durch IT); Erst-Response-Zeit aus dem Ticketsystem; gleiche Intervalle vor/nach | Report mit Zeitstempeln je Vorgang |
| „Mitarbeiterzufriedenheit stieg … um 35 %" (Z. 5) | Umfrage: Fragebogen, Skala, Stichprobe, Rücklauf, Erhebungszeitpunkte | Identischer Fragebogen vor/nach; Skala und Bezugsgröße dokumentieren; Prozentpunkte vs. relative Änderung explizit ausweisen | anonymisierte Auswertung + Erhebungsprotokoll |
| „Die neue Lösung hat unsere Erwartungen übertroffen" (Z. 7) | Gesprächsprotokoll/E-Mail mit Datum und Freigabe | Fundstelle benennen; sonst als sinngemäße Wiedergabe kennzeichnen und an eine konkrete Soll-Vorgabe aus Antrag/Kapitel 1 knüpfen | Protokoll-/Mailauszug, Freigabevermerk |
| „Zabbix gilt laut Gartner als führende Monitoring-Lösung im Mittelstand" (Z. 9) | Quellenangabe Gartner-Titel/Jahr/Seite – derzeit nicht auffindbar | Streichen oder ersetzen; belegbare Alternativen: Herstellerdokumentation/Feature-Liste mit Versionsstand, Peer-Insights-Eintrag nur mit korrekter Einordnung (Bewertungsplattform, keine MQ-Position) | zitierfähige Quelle mit Seitenangabe |
| „ganzheitliche … Überwachung der gesamten IT-Infrastruktur" (Z. 3) | Abdeckungsnachweis: Host-/Segmentliste, Protokolle, Agent/Proxy | Host-Export aus Zabbix gegen Segment-/Subnetzliste aus dem Antrag; Restlücken ausdrücklich benennen | Export + Netzplan |
| „robuste Architektur" (Z. 3) | Architektur-/Sizing-Nachweis: Host-, Item-, Triggerzahl, Backup-Konzept | Zabbix-Konfiguration (Templates, Trigger je Hosttyp, DB-Backup, Restore-Test) | Konfigurationsexcerpt + Screenshots mit Beschriftung |
| „hohe Skalierbarkeit" (Z. 3) | Skalierungstest: Last, Werkzeug, Dauer, Wiederholungen | Lasttest mit definierter Item-/Poller-Last; Lastprofil und Abbruchkriterium festlegen | Lastprotokoll mit CPU-/DB-Auslastung |
| „nahtlose Überwachung" (Z. 3) | Lückenlosigkeit: Abdeckungsmatrix + dokumentierte Restlücken | Abdeckungsmatrix je Segment/Hostgruppe; nicht überwachte Bereiche offen benennen | Matrix (Tabelle) |
| „nachhaltigen Mehrwert für das gesamte Unternehmen" (Z. 9) | Nutzenbezug: wer profitiert, an welchem Prozess, mit welcher Größe | Nutzen → betroffene Rolle/Prozess zuordnen und an die belegten Messungen anbinden (keine neue Zahl) | Nutzentabelle mit Verweis auf die Messungen |

**Zusätzlicher Nachweisbedarf ohne Zahlenbezug:** Versionsstände aller Komponenten (`techcheck.md` Allgemein), Alarmierungs- und Eskalationskonzept, Berechtigungskonzept, Backup + Restore-Test der Monitoring-DB, KI-Kennzeichnung nach L-KI (V).

## Ersatz für die gewünschten Messwerte: Messplan statt erfundener Zahlen

**Ich erfinde die Messwerte nicht.** Erfundene Testergebnisse sind in einer Projektdokumentation nach `integritaet.md` ausgeschlossen, und `qualitaetspruefung.md` führt sie ausdrücklich als KRITISCH-Beispiel. Der Skill sieht dafür genau eine legitime Alternative vor: **Messplan erstellen (was, wie, womit messen) und Platzhalter setzen.** Eine Doku mit erfundenen Werten fliegt im Fachgespräch auf – und beschädigt jede echte Zahl, die daneben steht.

**Vorgehen in dieser Reihenfolge:**

1. **Datenbasis prüfen.** Liegt das Ticketsystem mit Ausfallzeit- und Reaktionszeit-Feldern vor? Liegt eine Umfrageauswertung vor? Liegt ein Zabbix-Export mit Host- und Triggerzahlen vor? Was davon existiert tatsächlich – das entscheidet, welche Zeilen des Kapitels belegbar werden und welche rausfliegen.
2. **Messen, wo möglich, ohne Rückwirkung.** Reaktionszeit und Ausfallzeit lassen sich aus vorhandenen Ticketdaten rekonstruieren; dafür ist keine neue Messung nötig. Nur was nicht historisch vorliegt, muss künftig erhoben werden.
3. **Vergleichsfenster definieren.** Gleiche Länge vor und nach Inbetriebnahme, gleiche Hostmenge, gleiche Störungskategorien. Sonst ist der Vergleich nicht belastbar.
4. **MethodenTeil dokumentieren.** Je Kennzahl ein Satz: Definition, Quelle, Zeitraum, Stichprobe, Auswertungsweg. Das ist der Teil, den Prüfer abfragen.
5. **Ergebnis eintragen, wo es belegt ist – wo nicht, Platzhalter stehen lassen.** Ein Kapitel mit offenen `[[NACHWEIS: …]]`-Markern ist nicht abgabefertig, aber ehrlich. Ein Kapitel mit erfundenen Zahlen ist schlimmer.
6. **KI-Ausweis ergänzen** (L-KI, V): Kennzeichnung an der Einsatzstelle plus Eintrag als „Hilfsmittel" im Literaturverzeichnis. Vorlage aus `integritaet.md`, Angaben trägst du ein.

**Formulierungshilfe – Kapitel 5 mit Platzhaltern statt Werten (Arbeitsstand, Werte von dir zu belegen):**

> # 5 Umsetzung und Ergebnisse
>
> Die Monitoring-Lösung `[[OFFEN: Produkt und Version, z. B. Zabbix 7.x]]` habe ich in [[OFFEN: Anzahl]] Hosts in den Segmenten [[OFFEN: Segmente]] aufgebaut. Ab [[OFFEN: Datum Inbetriebnahme]]` werden [[OFFEN: Anzahl]] Trigger mit den in [[OFFEN: Abschnitt Trigger/Konfiguration]]` dokumentierten Schwellwerten ausgewertet; die Alarmierung erfolgt über [[OFFEN: Kanal und Empfängerkreis]]` mit einer Eskalation nach [[OFFEN: Eskalationsstufen]]`.
>
> **Ergebnis Ausfallzeit:** Die durchschnittliche Ausfallzeit je Server sank von [[OFFEN: Wert in min]]` auf [[OFFEN: Wert in min]]` im Vergleich der Zeiträume [[OFFEN: Zeitraum vorher]]` und [[OFFEN: Zeitraum nachher]]` (Datenbasis: [[OFFEN: Ticketreport/System, Spalte]]`, Stichprobe: [[OFFEN: Anzahl]]` Hosts). [[NACHWEIS: Ticket-Export mit Zeitstempeln, Anhang Nr. …]]
>
> **Ergebnis Reaktionszeit:** Die Reaktionszeit (Ereignisbeginn bis Übernahme durch das IT-Team, Definition in [[OFFEN: Abschnitt]]`) betrug vorher durchschnittlich [[OFFEN: Wert]]` und beträgt jetzt [[OFFEN: Wert]]`. Grundlage: [[OFFEN: Ticketsystem, Auswertung]]`, Zeiträume [[OFFEN: vorher]]` / [[OFFEN: nachher]]`. [[NACHWEIS: Auswertungsreport, Anhang Nr. …]]
>
> **Ergebnis Mitarbeiterzufriedenheit:** Die Zufriedenheit der IT-Mitarbeitenden hat sich von [[OFFEN: Ausgangswert auf Skala]]` auf [[OFFEN: Wert]]` verbessert (Skala: [[OFFEN: Skala]]`, Stichprobe: [[OFFEN: n]]`, Rücklauf: [[OFFEN: %]]`, Erhebung: [[OFFEN: Zeitpunkte]]`). [[NACHWEIS: Anonymisierte Auswertung, Anhang Nr. …]]
>
> **Rückmeldung der Geschäftsführung:** Aus dem [[OFFEN: Gespräch am DATUM]]` halte ich sinngemäß fest: „[[OFFEN: Originalwortlaut]]`". [[NACHWEIS: Gesprächsprotokoll / E-Mail, Anhang Nr. …]]
>
> **Abdeckung und Grenzen:** Überwacht werden [[OFFEN: Zahl]]` Hosts mit den Protokollen [[OFFEN: Liste]]`. Nicht überwacht sind [[OFFEN: ausdrücklich benannte Lücken]]`. [[NACHWEIS: Host-Export aus Zabbix gegen Netzplan, Anhang Nr. …]]
>
> **Fazit:** Von [[OFFEN: Anzahl]]` Muss-Anforderungen sind [[OFFEN: Anzahl]]` vollständig erfüllt (Nachweis in Abschnitt [[OFFEN:]]`), [[OFFEN: Anzahl]]` teilweise, weil [[OFFEN: Grund]]`. Offen sind [[OFFEN: Punkt]]`.

## Rückfragen an den Prüfling

Nur, was die Bewertung verändern würde:

1. Ist das Kapitel Teil einer **IHK-Projektdokumentation** (Fall B) oder einer schulischen Facharbeit? Davon hängen Formalien und das anwendbare Punkteraster ab.
2. Welche **Rohdaten** liegen zu den drei Kennzahlen tatsächlich vor (Ticketsystem, Umfrage, Monitoring-Export)? Was davon ist gemessen, was nur angenommen?
3. Wie ist **„Ausfallzeit"** definiert (Stillstand? Erreichbarkeit? mehrere Incident-Typen getrennt?), und wie ist **„Reaktionszeit"** abgegrenzt (Alarm → Ticket, Alarm → Übernahme, Ticket → Behebung)?
4. Wie viele **Hosts, Items, Trigger** laufen produktiv, und welche **Versionen** (Zabbix, OS, Datenbank) kommen zum Einsatz?
5. Ist eine **Betriebsanleitung bzw. Alarmierungs- und Eskalationsdokumentation** für das IT-Team erstellt worden, und wo ist sie abgelegt (Kundendoku/Admindoku nach L-111/L-149)?
6. Wurde das Kapitel mit einem **KI-Werkzeug** erstellt, und wenn ja, mit welchem, in welcher Version, an welchem Datum und für welchen Textumfang? Ohne diese Angaben gilt die KI-Nutzung nach L-KI (V) als unzulässiges Hilfsmittel.
7. Gibt es einen **genehmigten Projektantrag**, dessen Umfang (Hostzahl, Segmente, Funktionsumfang) mit diesem Kapitel übereinstimmt?

## Empfohlene nächste Schritte

1. **Rohdaten prüfen und die drei Kennzahlen durch belegte Werte ersetzen oder streichen** – mit den Methodenteil nach „Fehlende Belege". Betrifft K1, K3, H2–H4. Ohne diese Klärung ist jede weitere Textarbeit an diesem Kapitel nachrangig.
2. **Das Kapitel auf Akteur, Version, Schritt und Beleg umschreiben** – die Fassung unter „Ersatz für die gewünschten Messwerte" ist der Ausgangspunkt. Adressiert K4, M2, M3, N2, N4.
3. **Gartner-Aussage streichen, KI-Ausweis ergänzen und die Übergabe-Artefakte benennen** – K3, H6, H7 sind in einem Durchgang erledigt und kosten am wenigsten Zeit, verhindern aber den schwersten Fehler (K3).

## Bewertungsmaßstab

Skala 0–3 je Kriterium wie in `qualitaetspruefung.md` (3 = erfüllt, 2 = überwiegend erfüllt, 1 = teilweise erfüllt, 0 = nicht erfüllt, n. a. = nicht anwendbar/im Auszug nicht beurteilbar). n. a. herausgerechnet.

**Gesamtorientierung: 7 von 30 erreichbaren Rubrikpunkten (23 %)** – nur Orientierung, kein Notenwert und keine Punkteprognose nach IHK-Schlüssel. Kriterien „n. a.": **5 (Wirtschaftlichkeit)** und **10 (Formalien)** – im Einzelauszug nicht beurteilbar, deshalb nicht als Mangel gewertet. Die 30-Punkte-Schwelle aus L-111 (V) bezieht sich auf die 60-Punkte-Dokumentationsskala der **Gesamtdokumentation** und ist mit diesem Auszug allein nicht berechenbar; sie ist hier nur als Risiko-Hinweis genannt, nicht als Bewertung.

---

## Die drei Fragen, vor denen du dich am meisten fürchten solltest

1. **„Woher kommen die 73 %?"** (Z. 5) – Zahlen ohne Rohdaten sind im Fachgespräch wertlos; ohne Antwort gilt die Aussage als erfunden und beschädigt alle übrigen Angaben des Kapitels.
2. **„Woher kommt die Gartner-Einordnung?"** (Z. 9) – die einzige objektiv überprüfbare Aussage des Kapitels, und sie ist nach externer Prüfung nicht haltbar. Ein nachgewiesener Wissensfehler wiegt schwerer als jeder offene Platzhalter.
3. **„Was genau haben Sie selbst gemacht?"** (durchgängig) – bei 0× Ich-Form in einem Kapitel namens „Umsetzung" fehlt die Zurechenbarkeit der Arbeit; zusammen mit dem ungesicherten Geschäftsführer-Zitat sind das die beiden Punkte, an denen die Zulassung zum Fachgespräch hängen kann.

---

## Offene Fragen (aus der Prüfung heraus)

- Die Prüfung bezieht sich auf den **Auszug Kapitel 5** allein. Ohne die übrigen Kapitel (Ist-Zustand, Anforderungen, Variantenvergleich, Fazit) lässt sich nicht entscheiden, ob K1/K3/H1–H4 im Gesamtdokument an anderer Stelle bereits belegt sind. Für einen Gesamtbericht: die Kapitel 1–4 und das Fazit nachreichen.
- Der Auszug enthält **keine Projektakte**. Angaben zum Betriebsumfeld, zur Teamzusammensetzung und zur Antragslage stammen ausschließlich aus dem Kapitel selbst; alles andere ist Rückfrage.
- **Rechtliche Einordnung von K2:** Die Wiedergabe eines wörtlichen Zitats der Geschäftsführung kann datenschutz- oder vertraulichkeitsseitig problematisch sein. Das ist kein Punkt des FISI-Prüfmaßstabs, sondern eine Risikohinweis – die Freigabe des Betriebs klärt das, ich ersetze keine Rechtsberatung.
- **Dokumentart unklar** (siehe Rückfrage 1): Bei einer schulischen Facharbeit gelten die Vorgaben der Schule/Lehrkraft, nicht L-111/L-149; die Kriterien 10 und 12 wären dann anders zu bewerten.
- **Umfang:** Ich habe die drei Kapitel-Abschnitte „Umsetzung", „Ergebnisse" und „Fazit" als Einheit geprüft, weil der Auszug keinen Soll-Ist-Vergleich und kein Fazit enthält. Soll das Kapitel mehrere Kapitel werden, ändert sich die Gliederungsbewertung (Kriterium 2) entsprechend.
