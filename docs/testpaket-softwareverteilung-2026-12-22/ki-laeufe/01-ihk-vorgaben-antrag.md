> Unveränderte Antwort der App, Modus „IHK-Vorgaben prüfen“, 22.12.2026, erste Fassung des Antrags. Testfall, frei erfunden.

# Antragsprüfung `projektantrag.md` (Modus `/fisi-ihk`, Zweig Antrag)

## 1. Vorab-Einschätzung

**Genehmigung mit Hinweisen:** kein Ablehnungsgrund (P-A), ein Hinweis (P-H), acht Empfehlungen (E).

*Simulation zur Vorbereitung, keine Entscheidung der IHK. Als erfundenes Projekt wäre der Antrag nicht einreichbar, weil die IHK ein reales Projekt verlangt (V). Das ist hier nicht als Befund gewertet.*

## 2. Befunde

P-A und P-H stammen aus der Leipziger Prüfer-Checkliste. Was dort nicht steht, ist E und bekommt keinen Textbaustein. Die Reihenfolge entspricht der Wichtigkeit.

| Nr. | Feld | Befund | Stufe | Textbaustein-Vorschlag |
|---|---|---|---|---|
| 1 | 1 Thema | Der Titel verspricht die Einführung für „die PC-Arbeitsplätze“, also alle 48. Das Projekt bindet nur 8 Pilot-PCs ein (3.3, 4.1). | **P-H** | „Bitte überdenken Sie Ihren Projekttitel, um eine bessere Assoziation zu Ihrem Projektziel herzustellen.“ |
| 2 | 4.1, 4.4, 5 | Das Ergebnis des Vergleichs steht schon fest: 4.1 und der Zeitplan setzen Verteilserver, DHCP und Netzwerkstart voraus. Intune ist ein Clouddienst ohne eigenen Verteilserver und installiert Windows nicht über das Netzwerk. | E | – |
| 3 | 5 Zeitplanung, 4.5 | Für 8 Pilot-PCs ist 1 h geplant, also 7,5 min je PC. Die 480 € für die übrigen 40 PCs beruhen laut Projektakte auf 15 min je PC. Damit wären es 2 h. | E | – |
| 4 | 3.4, 4.4, 4.6 | Secure Boot fehlt, obwohl die Projektakte es als offene Entscheidung E3 führt. Auch bei den Vergleichskriterien fehlt die Sicherheit. | E | – |
| 5 | 4.5 Wirtschaftlichkeit | Die 1.866 € enthalten keine Lizenzkosten; das steht nur indirekt da. Der Zweck der SSD und der erwartete Nutzen fehlen. | E | – |
| 6 | 5 Zeitplanung | 2 h für Kunden- **und** Administratordokumentation sind knapp. Beide sind eigene Teile, die Kundendokumentation zählt 10 von 60 Punkten. Unklar ist auch, für wen welche gedacht ist, da nur die IT-Abteilung die Lösung nutzt. | E | – |
| 7 | 4.6 Sicherheit | „Die Verbindung ist verschlüsselt“ ist zu pauschal. Beim klassischen Netzwerkstart läuft die Übertragung per TFTP unverschlüsselt. | E | – |
| 8 | 4.3, 5 | „Gleich eingerichtet“ und die Rückkehr zur vorherigen Version haben kein Prüfkriterium. Unklar ist auch, wo die 3 gemessenen Installationen im Zeitplan liegen. | E | – |
| 9 | 3.3, 3.4 | 8 Pilot-PCs, aber nur 5 Beschäftigte: Das wirkt wie ein Fehler. Laut Projektakte sind es 3 Neuinstallationen und 5 bestehende PCs. | E | – |

**Kein Befund:**
- **2 Zeitraum:** liegt in der Leipziger Spanne 01.04. bis 15.05. und passt zu 40 h. Der Antragsstand 12.02. liegt vor der Frist am 01.03.
- **3.1, 3.2:** internes Projekt, Nutzer, Mengengerüst und Problem sind mit Zahlen benannt.
- **6 Anlagen, 7 Präsentationsmittel, 8 Eigenleistung:** Testprotokoll ist angekündigt, kein Internet, Smartphone oder Tablet, KI-Kennzeichnung ist vorgesehen.
- **Rechtschreibung:** beim Lesen nichts aufgefallen.

## 3. Rechenprüfung

`check_antrag.py` meldet 0 Befunde. Alle Phasensummen stimmen: 4 + 7 + 13 + 4 + 3 + 8 + 1 = **40 h**, Puffer eingeschlossen. Der Rahmen ist damit genau ausgeschöpft; jede Erhöhung braucht eine Kürzung an anderer Stelle. Das Skript prüft nur Rechnung und Rahmen, nicht die Genehmigungsfähigkeit.

Auch die 1.866 € gehen mit den Werten der Projektakte auf: 1.146 € Personal + 240 € + 480 €.

## 4. Konkrete Verbesserungsvorschläge

Zu P-A gibt es nichts zu überarbeiten. Vorschläge zu den Befunden:

1. **Titel:** „Einführung einer automatisierten Windows-Installation und Softwareverteilung **mit einer Pilotgruppe** bei der Elsterwerk Metallbau GmbH“
2. **Ergebnisoffenheit:**
   - In 4.1: „Am Ende gibt es eine **zentrale Lösung**, die Windows 11 automatisiert installiert und fünf Standardprogramme verteilt.“ In 3.3 „Installation des Verteilservers“ entsprechend anpassen.
   - Unter dem Zeitplan: „Die Stunden der Umsetzung sind für eine Lösung mit eigenem Server geplant. Fällt die Entscheidung anders aus, passe ich die Teilaufgaben an und begründe das in der Dokumentation.“
3. **Pilotgruppe:** auf 2 h erhöhen und die Projektdokumentation von 8 h auf 7 h senken. Die Summe bleibt 40 h, die Umsetzung steigt auf 14 h.
4. **Secure Boot:**
   - In 4.4 das Kriterium „Sicherheit“ ergänzen.
   - In 4.6: „Im Konzept kläre ich, ob die Netzwerkinstallation mit aktivem Secure Boot möglich ist und welche Kosten dadurch entstehen.“
5. **Wirtschaftlichkeit:**
   - „Geplant sind 1.866 € **ohne Lizenzkosten**. Darin sind 240 € für eine SSD für [[OFFEN: Einsatzzweck]] enthalten …“
   - Nutzen: „Erwartet wird eine Zeitersparnis von rund 79,5 Stunden im Jahr, sobald alle 48 PCs eingebunden sind.“ Das ergibt sich aus 14 × 2,25 h + 12 × 4 h.
   - Laut Projektakte kostet opsi Enterprise mit Secure Boot mindestens 899 € netto im Jahr. Damit stiege die Amortisation von 5,9 auf etwa 7,8 Monate. Den Preis habe ich nicht neu geprüft.
6. **Dokumentationen:** Zielgruppen nennen, etwa „Kundendokumentation: Bedienung für die IT-Abteilung; Administratordokumentation: Aufbau, Betrieb, Sicherung und Fehlerbehebung“. Wenn möglich 3 h einplanen; woher die Stunde kommt, entscheidet der Prüfling.
7. **Verschlüsselung:** „Die Verwaltungsoberfläche ist nur für die IT-Abteilung und nur verschlüsselt erreichbar. Wie der Netzwerkstart abgesichert wird, lege ich im Konzept fest.“
8. **Prüfkriterien:** Testfälle ankündigen: „Vergleich der 8 PCs mit einer Soll-Liste, Zeitmessung an 3 PCs, Rückkehr zur vorherigen Version bei einem Paket“.
9. **Pilotgruppe erklären (3.3):** „Pilotgruppe mit 8 PCs, davon 3 Neuinstallationen und 5 bereits genutzte PCs“

**Zuerst ändern:** Nr. 1 bis 3. Nr. 2 und 4 eignen sich außerdem gut für Fragen im Fachgespräch.

## 5. Offene Punkte

- **Portal-Feldliste:** Die Pflichtfelder sind nicht verifiziert (NV). Bitte mit dem Online-Formular abgleichen.
- **Neuere Unterlagen:** Gibt es ein aktuelleres Merkblatt oder frühere Hinweise der IHK? Sie hätten Vorrang. Der Maßstab hier hat den Stand 02.12.2026.
- **Projektakte:** Ich wollte die offenen Punkte in `projektakte.md` nachtragen, die Schreibfreigabe fehlte aber. Es wurde keine Datei geändert.

**Nächster Schritt:** Nr. 1 bis 3 entscheiden und den Antrag mit `/fisi-antrag` überarbeiten.
