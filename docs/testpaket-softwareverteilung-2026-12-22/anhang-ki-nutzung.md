# Anhang: KI-Nutzung

> **Testfall – frei erfundenes Projekt.** Teil 1 gehört zur erfundenen Geschichte. Teil 2 sagt, wie dieses Paket wirklich entstanden ist.

## 1 In der Geschichte: So hat Lukas Brenner KI benutzt

Werkzeug: Claude (Anthropic), Modell Claude Sonnet 5.5, https://claude.ai

| Datum und Stelle | Eingabe | Ergebnis | Was ich geändert habe | Wie ich geprüft habe |
|----------------|------------------------------|--------------------|------------------|------------------|
| 08.02.2027, Antrag, Alternativen | „Welche Lösungen gibt es, um Windows 11 über das Netzwerk zu installieren und Programme auf 48 PCs zu verteilen? Nenne Vor- und Nachteile und die Lizenzkosten.“ | opsi und Intune; falsche Aussage, bei opsi sei alles kostenlos | Aussage zu den Kosten gestrichen | Dokumentation von opsi gelesen [2] |
| 11.02.2027, Antrag | „Prüfe nur Rechtschreibung und Grammatik, ändere den Inhalt nicht.“ | kleine Korrekturen | übernommen | Zahlen mit der alten Fassung verglichen |
| 11.02.2027, Antrag | Prüfung mit FISI-GUI, „IHK-Vorgaben prüfen“ | 1 Hinweis, 8 Empfehlungen | Titel, Stunden und Kosten angepasst | jeden Punkt im Antrag nachgelesen |
| 08.04.2027, Kapitel 4.2 | „Nenne mir zehn Kriterien, mit denen man Lösungen zur Softwareverteilung in einem Betrieb mit 48 PCs vergleichen kann.“ | zehn Kriterien | sechs ausgewählt, Gewichte und Punkte selbst festgelegt | mit den Anforderungen in Tabelle 8 verglichen |
| 12.04.2027, Kapitel 4.5 | „Das sind meine Anforderungen und Testfälle. Welche wichtigen Testfälle fehlen?“ | vier Vorschläge, darunter ein Zugriff ohne Berechtigung | einen übernommen (T6), drei weggelassen, weil sie nicht zum Projekt gehören | mit den Anforderungen in Tabelle 8 verglichen |
| 19.04.2027, Kapitel 5.4 | „Schreibe ein opsi-Skript, das 7-Zip aus einer MSI-Datei ohne Rückfragen installiert.“ | lauffähiger Entwurf, aber ohne Prüfung des Rückgabewerts | Prüfung und Entfernen der alten Version ergänzt | absichtlich falsche Datei angegeben, Vorlage des Herstellers gelesen [13] |
| 26.04.2027, Kundendokumentation | „Markiere Wörter, die jemand ohne IT-Kenntnisse nicht versteht. Schreibe den Text nicht um.“ | drei Wörter: Client, Reboot, Deployment | selbst ersetzt | Text noch einmal gelesen, Rückfragen der Pilotgruppe ausgewertet |
| 28.04.2027, Abb. 2 bis 5 | Beschreibung von Inhalt, Beschriftung und Farben, zum Beispiel „Erstelle einen flachen, sachlichen Netzplan …“ | fünf Bilder | vier zugeschnitten, der Zeitplan ist verworfen, weil Balken an falschen Tagen begannen | jede Beschriftung und Zahl mit dem Text verglichen, Balken nachgemessen |
| 29.04.2027, ganzer Textteil | „Prüfe nur Rechtschreibung und Grammatik, ändere den Inhalt nicht.“ | Tippfehler und Kommas | übernommen | Zahlen danach mit den Rechnungen verglichen |
| 03.05.2027, Vorbereitung auf das Fachgespräch (nach dem Projekt) | „Stelle mir als strenger Prüfer Fragen zu meiner Dokumentation, immer eine nach der anderen.“ | zehn Fragen mit Rückmeldung | Antworten selbst formuliert | jede Antwort in der Dokumentation nachgelesen |

**Fehler der KI, die Lukas gefunden hat:**

1. „Bei opsi ist alles kostenlos.“ Falsch: Secure Boot ist eine kostenpflichtige Erweiterung, die kostenlose Basic-Lizenz gilt nur bis 30 Clients. Gefunden durch Nachlesen beim Hersteller.
2. Das Paketskript hat den Rückgabewert nicht geprüft und immer Erfolg gemeldet. Gefunden durch einen absichtlich falschen Dateinamen.
3. Im erzeugten Zeitplan beginnen vier von sechs Balken einen Tag zu früh. Gefunden durch Nachmessen, das Bild ist nicht verwendet.

## 2 In Wirklichkeit: So ist das Testpaket entstanden

- Alle Texte, Zahlen, Diagramme, Prompts und Drehbücher hat Claude (Modell `claude-opus-5-6`) in Claude Code geschrieben.
- Die acht Bilder in `bilder/` hat der Auftraggeber des Testpakets mit Nano Banana (Google Gemini) aus den Prompts im Bildplan erzeugt. Claude hat sie geprüft und zugeschnitten.
- Gerechnet und geprüft wurde mit den Rechnern und Prüfskripten von FISI-GUI.
- Die Angaben zu opsi, Intune und Autopilot stammen aus den Quellen im Quellenverzeichnis. Die Befehle wurden nicht auf einem echten Server ausgeführt.
- Die KI-Prüfung „IHK-Vorgaben prüfen“ lief am 22.12.2026 in der lokalen App über den Projektantrag (`ki-laeufe/01-ihk-vorgaben-antrag.md`) und über die Dokumentation (`ki-laeufe/02-ihk-vorgaben-dokumentation.md`, 20 Befunde). Die überarbeitete Fassung wurde nicht noch einmal von einer KI geprüft.
- Das Paket ist keine Prüfungsleistung und darf nicht eingereicht werden.
