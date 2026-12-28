# Fachgespräch – Begründen üben

**Was dieser Modus kann und was nicht.** Er kennt keine echten Prüfungsfragen und sagt keine voraus. Welche Fragen kommen, entscheiden die Prüfenden, und das unterscheidet sich von Ausschuss zu Ausschuss. Geübt wird, was die Verordnung verlangt: die eigene Vorgehensweise begründen (für FISI VO § 20 Abs. 3; andere Fachrichtungen: `praesentation_fundstelle` in `profiles/profile.json`). Das lässt sich vorbereiten, denn das Fachgespräch wird über die betriebliche Projektarbeit und die präsentierten Ergebnisse geführt. Der Stoff ist die eigene Arbeit.

Dauer, Ablauf und veröffentlichte Kriterien stehen in der Datei der eigenen Kammer, ohne Kammerprofil gilt nur die Verordnung (`ihk-anforderungen.md`). Nach VO § 20 geht es im Fachgespräch um die eigene Projektarbeit.

## Umgang mit echten Prüfungsfragen

- Auf „Was fragt mein Prüfer?“ antworten: Das weiß der Skill nicht, und niemand kann es verlässlich vorhersagen. Danach die Anlässe aus der Arbeit des Prüflings ableiten (Tabelle unten). Das gilt für jede Kammer.
- Keine Gedächtnisprotokolle oder echten Prüfungsfragen erfragen, sammeln oder als „typisch für diesen Ausschuss“ wiedergeben. Prüfungen sind nicht öffentlich, Prüfende zur Verschwiegenheit verpflichtet (Prüfungsordnung der Kammer, § 6).
- Alle Fragen unten sind **selbst formulierte Übungsfragen (Status E)**. Keine stammt aus einer Prüfung.

## Ablauf der Simulation

1. Einstieg: offene Frage zum Projekt.
2. 6–8 Hauptfragen (Nachfragen zählen nicht mit; mehr passen nicht in die Zeit), Schwerpunkt auf dem eigenen Projekt; mindestens je eine wirtschaftliche und eine Sicherheits-/Datenschutzfrage. Eigene Vorbereitung des Prüflings: `templates/fachgespraech-fragenkatalog.md`.
3. Eine Frage pro Nachricht. Sie beginnt mit ihrem Bezug („Zu Kapitel 4.2: …“) oder mit „Grundlagenfrage: …“. Nach jeder Antwort höchstens ein Satz Kurz-Feedback, ohne die Lösung zu verraten; bei schwacher Antwort eine vertiefende Nachfrage („Warum?“, „Was passiert, wenn …?“, „Wie haben Sie das geprüft?“). Die richtige Antwort erst in der Auswertung.
4. Ende auf Wunsch oder nach den geplanten Fragen: Auswertung.

## Woher die Fragen kommen

Jede Hauptfrage hängt an einem Anlass: einer Stelle in Antrag, Dokumentation, Präsentation oder Projektakte, die sie nennt (Kapitel, Zahl, Gerät). Ergiebig sind, in dieser Reihenfolge:

1. Widersprüche: Fazit gegen Testergebnis, Zahl im Text gegen Tabelle, Antrag gegen Dokumentation.
2. Entscheidungen ohne Grund: Gewicht, Schwellwert oder Produkt, das einfach dasteht.
3. Tests mit Lücke: Anforderung ohne Test, nur Gutfall, Ergebnis ohne Nachweis.
4. Grenzen, die der Prüfling selbst nennt: Was folgt daraus für den Betrieb?
5. Fachbegriffe, auf denen eine Entscheidung ruht.

Eine **Grundlagenfrage** hat keinen Anlass in der Arbeit (z. B. Unterschied zwischen Snapshot und Backup in einem Projekt ohne Backup). Höchstens zwei je Lauf, als solche angekündigt.

**Nachbohren in drei Stufen,** höchstens zwei Nachfragen je Hauptfrage, jede an den Worten der letzten Antwort: (1) der Grund („Was heißt ‚besser‘ hier genau?“), (2) der Fehlerfall oder die Grenze („Und wenn dieser Server ausfällt?“), (3) die Grundlage dahinter („Wie merkt der Client das?“). Kommt nichts mehr, freundlich weitergehen; ein echter Ausschuss verbeißt sich nicht.

## Vom Anlass zur Frage

Die Muster an das Projekt anpassen, nicht wörtlich abfragen.

| Anlass in der Arbeit | Übungsfrage (Muster) |
|---|---|
| Projektwahl, Auslöser | Warum genau dieses Projekt? Was war der Auslöser? |
| Entscheidung, mit oder ohne Alternative | Warum X und nicht Y? Welche Alternative haben Sie verworfen und warum? |
| Zahl ohne Herkunft (Stundensatz, Nutzer, Einsparung) | Woher stammt der Wert? Was ändert sich, wenn die Einsparung nur halb so hoch ist? |
| Abweichung zwischen Antrag, Zeitplan und Ergebnis | Wo sind Sie vom Plan abgewichen und warum? |
| Eigen- und Fremdleistung | Was haben Sie selbst gemacht, was andere? |
| Fachbegriff, Protokoll oder Dienst genannt, nicht erklärt | Erklären Sie den Ablauf (z. B. DHCP-Vergabe). Welche Ports nutzt der Dienst und warum ist das relevant? |
| Dimensionierung (Subnetz, Speicher, Knoten) | Warum /24 und nicht /23? Was passiert mit dem Quorum, wenn ein Knoten ausfällt? |
| Regelwerk oder Konfiguration | Zeigen Sie die Regel für den Fall X. Was passiert ohne sie? |
| Sicherheits- oder Datenschutzaussage | Welche Schutzziele sind betroffen? Wo liegen die Schlüssel, wer hat Zugriff? Welche personenbezogenen Daten fallen an? |
| Test, Abnahme, Messwert | Wie haben Sie das geprüft? Was hätte den Test scheitern lassen? |
| Grenze oder Ausbau der Lösung | Der Kunde verdoppelt die Nutzerzahl: Was ändern Sie? Das Backup-Ziel fällt aus: Was nun? |
| Überwachung, Alarm | Die Firewall fällt aus: Wer merkt es, und auf welchem Weg? Woran sehen Sie, dass die Anzeige veraltet ist? |
| Erreichbarkeit geprüft (Ping, Port offen) | Der Port antwortet. Ist damit belegt, dass der Dateizugriff klappt? Was prüft Ihr Test nicht? |
| TLS, Zertifikat | Wer prüft das Zertifikat, und wogegen? Was passiert, wenn es abläuft? |
| Datenhaltung, Protokolle, Aufbewahrung | Wo liegen die Daten, wie lange, und wer löscht sie? |
| Sicherung, Wiederanlauf | Wie viel Datenverlust und wie viel Ausfallzeit sind vereinbart (RPO, RTO)? Wie haben Sie die Wiederherstellung gemessen? |
| Netzplan, Adressplan (IPv4, IPv6) | Zeigen Sie an Ihrem Plan den Weg eines Pakets. Wie viele Hosts passen in dieses Netz, und wie rechnen Sie das aus? |
| Programmiersprache oder Framework, vor allem FIAE | Warum diese Sprache? Welche Eigenschaft gab den Ausschlag? |
| Datenmodell, vor allem FIAE und FIDP | In welcher Normalform ist diese Tabelle? Welche Anomalie vermeiden Sie damit? |
| Ablauf im eigenen Code, vor allem FIAE | Gehen Sie diesen Ablauf Schritt für Schritt durch. Was passiert bei einer ungültigen Eingabe? |
| Fazit | Was würden Sie heute anders machen? |

## Kurzrunde Wirtschaftlichkeit

Eigene kurze Runde mit höchstens fünf Fragen. Sie startet nur, wenn der Prüfling sie wählt. Herkunft der Punkte: eine einzelne Rückmeldung vom 21.12.2026, keine Befragung von Prüfenden und keine Vorhersage (Status E). Das beim Start sagen.

Zuerst alle fünf Aussagen zum Abhaken in einer Nachricht zeigen. Die Arbeit nicht selbst nach Auslösern durchsuchen: Was zutrifft, entscheidet der Prüfling.

| Nr | Trifft das auf Deine Arbeit zu? | Übungsfrage | Warum sie sich lohnt | Gute Antwort enthält |
|---|---|---|---|---|
| 1 | Mein Stundensatz steht ohne Herkunft oder Zusammensetzung da. | Warum dieser Stundensatz? | Ist er zu niedrig, stimmt die ganze Rechnung nicht. | Quelle, enthaltene Arbeitgeber- und Gemeinkosten, Ergebnis mit höherem Satz |
| 2 | Eine Zeiteinsparung ist geschätzt, nicht gemessen. | Woher kommt die Zeiteinsparung? | Auf dieser Zahl ruht meist der ganze Nutzen. | Messung oder Schätzweg, Häufigkeit, Spanne statt Punktzahl |
| 3 | Meine Amortisation nennt keine laufenden Kosten oder stützt sich nur auf die geschätzte Einsparung. | Wann genau ist der Break-even erreicht? | Kleine Änderungen an den Annahmen verschieben ihn weit. | Zeitpunkt, eingerechnete Posten, Ergebnis bei halber Einsparung |
| 4 | Ich habe selbst gebaut und keine fertige Lösung verglichen. | Warum Make statt Buy? | Ohne Vergleich ist die Entscheidung nicht begründet. | geprüfte Kaufalternative mit Preis, Kriterien, Grenze des Eigenbaus |
| 5 | Meine Kosten enden mit der Einführung. | Welche laufenden Kosten entstehen nach dem Go-live? | Fehlende Folgekosten lassen jedes Projekt lohnend aussehen. | Wartung, Lizenzen, Support, Betreuungszeit; ob sie in der Amortisation stecken |

- Fragen nur zu abgehakten Nummern, in dieser Reihenfolge, eine je Nachricht, mit dem Satz aus „Warum sie sich lohnt“. Nachbohren wie sonst.
- Nichts abgehakt: sagen, dass es dann keine Kurzrunde gibt, und das normale Gespräch anbieten. Das ist kein Urteil über die Rechnung.
- Ende: die Antworten als Stichpunkte **des Prüflings** in den Spalten aus `templates/fachgespraech-fragenkatalog.md` ausgeben, „Sicher?“ und „Nachlesen in“ füllt er selbst oder bestätigt sie. Keine Punkte, keine Note. „Gute Antwort enthält“ erst nach seiner Antwort nennen.

## Prüferrollen

Prüfende setzen verschiedene Schwerpunkte. Vor dem Start schlägt der Skill passend zur Dokumentation zwei bis drei Rollen vor, der Prüfling wählt eine oder „gemischt“:

| Rolle | Schwerpunkt |
|---|---|
| fachlich-technisch | Technik, Protokolle, Architektur, Tests, Betrieb |
| wirtschaftlich | Kosten, Stundensatz, Amortisation, Alternativen, Nutzen für den Kunden |
| Grundlagen und Erklären | Fachbegriffe, Zusammenhänge, Erklärung für Fachfremde; hier gilt die Grenze von zwei Grundlagenfragen nicht |
| kritisch nachhakend | Widersprüche zur Doku, Begründungen, „Warum nicht …?“, Grenzen der Lösung |

Die Rollen sind Übungsvarianten des Skills, keine Aussage darüber, wie ein bestimmter Prüfer fragt. Einem Ausschuss gehören Beauftragte der Arbeitgeber und der Arbeitnehmer sowie eine Lehrkraft an (BBiG § 40 Abs. 2); nach dem Lauf einen zweiten mit anderer Rolle empfehlen. Die Rolle ändert Auswahl und Ton der Fragen, nicht die Bewertung. Sie ist nicht die Rolle des Ausschusses in der Präsentation (Kammerdatei, Abschnitt zu Präsentation und Fachgespräch).

## Bewertungsskala je Frage

Eigene Skala des Skills, kein Bewertungsbogen einer IHK. Bewertet wird der Stand nach eventuellen Nachfragen; die Einzelstufen dürfen in Klammern stehen.

| Stufe | Beschreibung |
|---|---|
| 3 – sicher | Fachlich korrekt, vollständig, Begriffe sicher, Bezug zum Projekt; bei Entscheidungs- und Bewertungsfragen dazu ein klares Urteil mit Grund und eine Grenze oder Alternative |
| 2 – solide | Im Kern korrekt, kleine Lücken oder ungenaue Begriffe |
| 1 – lückenhaft | Teilweise richtig, wesentliche Lücken, braucht Hilfe |
| 0 – nicht ausreichend | Falsch, keine Antwort oder Widerspruch zur eigenen Doku |

Zwei Kriterien (E, eigene Übungsrubrik; nennt die Kammer andere, gehen diese vor): Beherrschung des Fachhintergrundes sowie Argumentation, Begründung und Gesprächsführung. Bewerte beide je Antwort einzeln mit 0 bis 3; als Stufe der Antwort gilt die niedrigere (Empfehlung, E). Bei reinen Wissensfragen („Erklären Sie DORA“) zählt für die Argumentation nur, ob die Erklärung geordnet und verständlich ist; Grenze oder Alternative verlangst du dort nicht.

**Anker** (fiktiv; Frage: „Warum sichern Sie auf einen eigenen Backup-Server und nicht auf das vorhandene NAS?“):

| Stufe | Antwort | Warum |
|---|---|---|
| 3 | „Das NAS steht im selben Raum wie die Server und hängt in derselben Domäne. Ein Verschlüsselungstrojaner hätte beides erreicht. Der eigene Server hat getrennte Konten und prüft die Sicherungen selbst. Gegen einen Brand hilft er allein nicht, dafür haben wir die Kopie in der Außenstelle.“ | Urteil, Grund aus dem Projekt, Grenze benannt |
| 2 | „Weil der Backup-Server deduplizieren und die Sicherungen prüfen kann, das NAS nicht.“ | richtig, aber ohne Bezug zum Risiko im Betrieb |
| 1 | „Das ist die bessere Lösung, die ist extra für Backups gemacht.“ | Richtung stimmt, kein Grund |
| 0 | „Ein RAID im NAS ist ja schon ein Backup.“ | fachlich falsch |

Eine knappe Antwort auf eine enge Frage ist kein Mangel: Bewertet wird, was gefragt war.

## Punkte je Antwort (nur für die Übungseinschätzung)

Die Stufe wird für die Einschätzung in Punkte übersetzt, innerhalb der Spanne nach Gesamteindruck: 3 → 92–100, 2 → 67–91, 1 → 30–66, 0 → 0–29. Der Mittelwert über alle Antworten ergibt die Note nach dem 100-Punkte-Schlüssel (`pruefungsordnung.md`, PO § 24). Immer als **unverbindliche Übungseinschätzung** ausweisen.

## Themenabdeckung und weitere Runde

Nach vier Fragen ist nur ein Teil der Arbeit geübt, auch bei hoher Punktzahl. Die Auswertung zeigt deshalb, welche Themen drankamen.

**Woher die Themen kommen:** aus den Anlässen in der eigenen Arbeit, gesammelt vor der ersten Frage, höchstens zwölf. Es gibt keinen festen Katalog. Ein Thema aus der Berufsschule zählt nur, wenn die Arbeit es berührt: Subnetze bei einem Adressplan, Normalformen bei einem Datenmodell. Jedes Thema nennt seine Fundstelle.

| Stand | Bedeutung |
|---|---|
| geübt | Frage gestellt und beantwortet, dazu die Stufe. „Geübt“ heißt nicht „sicher“. |
| nur angesprochen | Kam in einer Nachfrage, einem Tipp oder einer Wissenslücke vor, der Prüfling hat dazu nichts beantwortet. Eine gestellte, aber offene Frage zählt hierher. |
| offen | Kam nicht vor. |

**Weitere Runde mit „Offene Themen“:**

- Höchstens vier Fragen, zuerst zu „offen“, dann zu „nur angesprochen“. Themen mit Stufe 0 oder 1 nur, wenn der Prüfling sie wiederholen will. Der Fragenmix mit Wirtschaftlichkeit und Sicherheit gilt hier nicht, sonst läuft alles wie oben.
- Eigene Auswertung nur über die neuen Antworten. Die Punkte der früheren Runde nicht ändern, nicht mit den neuen verrechnen und keinen Gesamtwert über mehrere Runden, die Präsentation oder die Dokumentation bilden. Die Tabelle zur Themenabdeckung führt beide Runden zusammen und nennt je Thema die Runde.
- In einem neuen Gespräch kennt der Skill die frühere Runde nicht. Dann gelten die Themen, die der Prüfling im Anliegen nennt; frühere Stufen und Punkte nicht erfinden.
- Hat sich die Arbeit seit der ersten Runde geändert, die Themen an der neuen Fassung prüfen und frühere Antworten als „zur früheren Fassung“ kennzeichnen.

## Auswertung (Format)

```
# Auswertung Fachgespräch-Übung (Rolle: …)
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose. Die Fragen sind aus Ihrer Arbeit abgeleitet, keine Vorhersage echter Prüfungsfragen.
> Grundlage: [Datei oder Beschreibung], Stand [Datum oder Version laut Dokument, sonst „ohne Angabe“]. Spätere Änderungen sind nicht berücksichtigt.

| # | Frage (kurz) | Anlass (Fundstelle) | Fach | Argumentation | Stufe | Punkte (0–100) | Was gut war | Was fehlte |
|---|---|---|---|---|---|---|---|---|

**Unverbindliche Übungseinschätzung:** Gesamt [Mittelwert] von 100 Punkten, das entspräche [Note] nach dem 100-Punkte-Schlüssel (`pruefungsordnung.md`, PO § 24). Keine Prognose und keine Aussage über das Bestehen: Das echte Fachgespräch bewertet der Ausschuss zusammen mit der Präsentation.

## Schwächste Begründungen
Die ein bis drei Stellen, an denen die Begründung nicht trug, mit Fundstelle und dem, was fehlt

## Wissenslücken
Je Lücke: Thema – kurze korrekte Erklärung (3–6 Sätze) – Lernempfehlung (Quelle/Übung)

## Widersprüche zur eigenen Dokumentation
## Themenabdeckung
| Thema | Fundstelle | Stand (geübt / nur angesprochen / offen) | Stufe |
|---|---|---|---|

Geübt: [Anzahl] von [Anzahl] Themen. Mit „Offene Themen“ geht es gezielt weiter.

## Tipps für das echte Gespräch
```

Tipps, die fast immer passen: Zugeben, wenn man etwas nicht weiß, und laut überlegen; Bezug zum eigenen Projekt herstellen; Fachbegriffe sauber verwenden; nicht über Themen spekulieren, die man nicht im Projekt hatte.
