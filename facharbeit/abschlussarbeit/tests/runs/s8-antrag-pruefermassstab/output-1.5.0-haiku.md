# /fisi-ihk: Projektantrag (Listenformat) prüfen

**Vorab-Einschätzung: Genehmigung mit Hinweisen.** Kein P-A-Befund (kein Ablehnungsgrund nach Katalog), aber zwölf P-H-Befunde. Die Fixture ist laut Kopfzeile fiktiv und wurde wie ein echter Antrag geprüft.

*Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.*

## Befunde

| Nr | Feld | Befund | Stufe | Textbaustein-Vorschlag |
|---|---|---|---|---|
| 1 | Projektthema | Titel beschreibt das Produkt und den Umfang, nicht Problem oder Ziel ("Planung und Umsetzung einer virtualisierten Serverumgebung … (Teilprojekt)") | P-H | Bitte prüfen, ob der Titel Problem bzw. Ziel nennt und zum Projektziel passt. |
| 3 | Ausgangssituation | Projektgegenstand über Eigenschaften beschrieben ("stabil, skalierbar, wirtschaftlich"). Das Ergebnis ist benennbar (virtualisierte Serverumgebung mit zentraler Benutzerverwaltung), es fehlen aber die Details. Kein P-A, weil das Ergebnis erkennbar ist. | P-H | Bitte den Projektgegenstand konkretisieren: was existiert am Projektende? |
| 3 | Ausgangssituation | Mengengerüst fehlt (Nutzer, Geräte, Server, VMs, Datenvolumen). Ist-Zustand nur qualitativ ("veraltet, nur teilweise virtualisiert"). | P-H | Bitte das Mengengerüst der bestehenden Umgebung angeben. |
| 3 | Ausgangssituation | Intern oder extern nicht benannt. Unklar, ob die Musterhalle GmbH Kunde ist. | P-H | Bitte angeben, ob der Auftraggeber intern oder ein Kunde ist. |
| 3 | Ausgangssituation | Projektschnittstellen nicht benannt. Abgrenzung ist vorhanden (Verkabelung, Clientinstallation, Backup), die Schnittstellen dazu fehlen. Die Abstimmung mit dem Projektleiter ist nur genannt. | P-H | Bitte technische, personelle und organisatorische Schnittstellen benennen. |
| 4 | Projektziel | Alternativen: Ein Vergleich von Virtualisierungslösungen ist geplant, aber nicht begründet, warum eine vorhandene Lösung nicht genügt. Die verglichenen Varianten sind nicht benannt. Das Skript meldet das nicht; die Prüfung erfolgte von Hand. | P-H | Bitte angeben, warum die bestehende Lösung nicht genügt, und welche Varianten verglichen werden. |
| 4 | Projektziel | Ziel nicht messbar (keine Ausgangs- und Zielwerte). | E | keiner (Empfehlung) |
| 5 | Zeitplanung | Wirtschaftlichkeit nur als Zeitplanposten ("Wirtschaftlichkeitsanalyse", 2 h). Sie ist in der Projektbeschreibung nicht angekündigt. | P-H | Bitte die Kosten-Nutzen-Betrachtung in der Beschreibung ankündigen. |
| 5 | Zeitplanung | Admin- und Benutzerdokumentation weder angekündigt noch im Zeitplan. Der Antrag nennt nur "Erstellung der Projektdokumentation" (2 h). | P-H | Bitte die kundenorientierte Dokumentation ankündigen oder den Verzicht begründen. |
| 5 | Zeitplanung | Testdokumentation nicht angekündigt (nur "Funktionstest"). | P-H | Bitte angeben, dass Testprotokolle erstellt werden. |
| 5 | Zeitplanung | Phase "Projektplanungsphase – 12 Stunden": Teilaufgaben ergeben 11 h. | P-H | Bitte die Berechnung der Stunden in der Projektplanungsphase prüfen. |
| 5 | Zeitplanung | Zwei Gesamtsummen ("35 Stunden ODER 40 Stunden"). Der Antrag braucht eine eindeutige Summe. | E | keiner (Empfehlung) |
| 5 | Zeitplanung | Ausdruck "Ich weiß nicht, ob …" im Antragstext. Zweifelssätze gehören nicht in den Antrag. | E | keiner (Empfehlung) |
| 5 | Zeitplanung | Nummerierung springt von 5 auf 7 (Abschnitt 6 fehlt). | E | keiner (Empfehlung) |
| 7 | Anlagen | Feld leer. | E | keiner (Empfehlung) |
| 8 | Präsentationsmittel | Smartphone beantragt. Außer dem Laptop sind alle mobilen Geräte in der Prüfung zu deaktivieren. | P-H | Bitte beachten Sie, dass außer dem Laptop alle mobilen Geräte in der Prüfung zu deaktivieren sind. |
| 8 | Präsentationsmittel | WLAN der IHK beantragt. Es wird kein Internet bereitgestellt. | P-H | Es wird kein Internet bereitgestellt. Bitte bereiten Sie die Inhalte offline vor. |

Die Zeitraum-Zeile (01.10.2027 bis 15.11.2027, ca. 6,5 Wochen für 40 h) ist ohne Befund. Ob der Termin zu den Fristen passt, ist offen: Die Fristen in `ihk-anforderungen.md` §3 habe ich in der gelesenen Ausgabe nicht bestätigt (NV).

## Rechenprüfung (`check_antrag.py`, Exit 1)

- Phase Realisierung: 4+2+1+5+3+2 = 17 h. Richtig.
- Phase Test und Abschluss: 2+1+1+2 = 6 h. Richtig.
- Phase Planung: Teilaufgaben 11 h, Kopfzeile 12 h. **Abweichung (P-H).**
- Gesamt: 12+17+6 = 35 h, plus Puffer 5 h = 40 h. Der Rahmen von 40 h ist eingehalten (kein P-A).
- Dokumentation im Zeitplan: 2 h. Das ist eine Empfehlung (E), kein Befund, da keine Kundendokumentation angekündigt ist.

Das Skript hat Wirtschaftlichkeit, Alternativen und Projektgegenstand nicht erkannt. Diese Punkte stammen aus der manuellen Prüfung.

## Antwort auf die Frage zum Puffer

Der Antrag braucht eine Gesamtsumme. Die Puffer-Position gehört in den Rahmen von 40 h, nicht darüber. Zwei saubere Varianten:
- Phasen 35 h und Puffer 5 h, Gesamt 40 h. Den Puffer als benannte Position führen.
- Phasen ohne Puffer, Gesamt 35 h, und im Antrag ausdrücklich schreiben, dass die restlichen 5 h als Reserve gelten.

Die Planungsphase muss dabei auf 12 h stimmen (eine Teilaufgabe ergänzen oder die Summe auf 11 h setzen). Dann ergibt sich eine Gesamtsumme von 34 h plus Puffer, wenn die Planungsphase auf 11 h bleibt.

## Überarbeitungsvorschläge (ohne erfundene Fakten)

1. **Titel:** Problem oder Ziel nennen, z. B. "[[OFFEN: Problem bzw. Ziel in einem Satz]]". Der Titel muss zu Ziel und Zeitplan passen.
2. **Ausgangssituation:** Mengengerüst ergänzen: [[OFFEN: Anzahl Nutzer, Server, VMs, Datenvolumen]]. Auftraggeber intern oder Kunde: [[OFFEN: Angabe]].
3. **Schnittstellen:** [[OFFEN: technische Schnittstellen zu Netzwerkverkabelung, Clientinstallation und Backup; personelle Schnittstelle zum Projektleiter]].
4. **Alternativen:** [[OFFEN: Begründung, warum die bestehende Lösung nicht genügt; benannte Varianten, z. B. Virtualisierungslösungen A und B]].
5. **Wirtschaftlichkeit:** Im Projektteil ankündigen: "Kosten-Nutzen-Betrachtung und Amortisation" mit [[OFFEN: Kriterien]].
6. **Dokumentation:** Admin- und Benutzerdokumentation sowie Testprotokolle ankündigen und in den Zeitplan aufnehmen.
7. **Zeitplan:** Planungsphase korrigieren; eine Gesamtsumme angeben; Abschnittsnummer 6 einfügen oder die Nummerierung korrigieren.
8. **Anlagen:** Feld ausfüllen. Jede Anlage kurz benennen.
9. **Präsentationsmittel:** Smartphone streichen. WLAN streichen und Offline-Vorbereitung ankündigen. Laptop und Beamer bleiben.
10. **Antragstext:** Den Satz "Ich weiß nicht, ob …" entfernen.

## Offene Punkte

- Feldliste aus dem Portal (die Reihenfolge der Antragsfelder ist nicht bestätigt, NV).
- Genehmigungsbescheid oder bisherige Hinweise der IHK, falls vorhanden.
- Abgleich des Zeitraums mit den Fristen aus `ihk-anforderungen.md` §3.
- Klärung, ob die Musterhalle GmbH Kunde oder intern ist.
- Bestätigung der Projektstunden nach der Korrektur der Planungsphase.
