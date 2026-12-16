# Review des Projektantrags

**Geprüfte Datei:** antrag-s8.md
**Prüfgegenstand:** Projektantrag "Planung und Umstellung einer virtualisierten Serverumgebung mit zentraler Benutzerverwaltung" (Teilprojekt der Musterhalle GmbH)
**Hinweis zur Datenlage:** Der Dokumentkopf weist aus, dass Namen, Zahlen und Firmen fiktiv sind. Alle nachfolgenden Hinweise beziehen sich daher auf Struktur, Logik, Vollständigkeit und Plausibilität, nicht auf reale Gegebenheiten.

---

## 0. Kurzurteil

Der Antrag ist als Rohfassung solide: Thema, Abgrenzung und Phasenstruktur sind erkennbar, die Stundenrechnung geht auf. In der aktuellen Form ist er aber **nicht abgabefähig** — es fehlen fünf Dinge, die erfahrungsgemäß zu den häufigsten Beanstandungen führen:

| Nr. | Befund | Schwere |
|---|---|---|
| 1 | Abschnitt 6 fehlt komplett (Nummerierung springt von 5 auf 7) | Blocker |
| 2 | Stundenumfang unentschieden ("ODER", zwei Gesamtangaben) | Blocker |
| 3 | Projektziel nicht messbar, keine Mengengerüste, keine Abnahmekriterien | Blocker |
| 4 | Widerspruch: Ziel fordert "hohe Ausfallsicherheit", Backup ist ausgeschlossen und es existiert keine HA-/Ausfall-Aufgabe | Blocker |
| 5 | Abschnitt 7 "Anlagen" ist leer, es gibt keine Mengengerüste (Anzahl VMs, Benutzer, Server) und keinen Terminplan | Blocker |

Alles Weitere sind Nachbesserungen (Zweitklassiges: Formulierungen, Aktivitätsverben, Firmennamen-Inkonsistenz, Präsentationsmittel-Risiken).

**Kernproblem:** Der Antrag beschreibt *Tätigkeiten*, aber nicht *Ergebnisse*. Ein Projektantrag muss dem Prüfer in 5 Minuten zeigen: Was ist das Ziel, wie sieht das Ergebnis aus, wie wird es gemessen, und wie viel Aufwand kostet das? Der jetzige Entwurf beantwortet nur die dritte Frage halbwegs.

---

## 1. Die fünf Blocker im Detail

### Blocker 1: Abschnitt 6 fehlt

Die Gliederung springt von "5. Projektphasen" direkt auf "7. Anlagen". Es fehlt ein Abschnitt, der die Rahmenbedingungen des Projekts beschreibt. Üblich und inhaltlich nötig ist hier ein Abschnitt **"Voraussetzungen / Rahmenbedingungen / Ressourcen"** mit:

- **Technische Voraussetzungen:** vorhandene Hardware (Server, Storage, Netz), Virtualisierungshypervisor-Version, vorhandene Lizenzen (Windows Server, CALs), Strom-/Rack-/Uplink-Voraussetzungen
- **Organisatorische Voraussetzungen:** benannte Ansprechpartner beim Kunden (Fachlicher Ansprechpartner, IT-Laien/Keyuser), Zugang/Testkonten, Freigabeprozess, Übergabeprozess
- **Abhängigkeiten:** Abhängigkeit vom Hallenbau der Musterhalle GmbH (Inbetriebnahme des neuen Standorts), Lieferzeit Hardware
- **Abgrenzung:** was das Teilprojekt ausdrücklich **nicht** umfasst (bei dir: Verkabelung, Clientinstallation, Backup)

> Wichtig: Der Abgrenzungsabsatz steht aktuell in Abschnitt 3 (Ausgangssituation). Rahmenbedingungen gehören in einen eigenen Abschnitt, sonst wirkt die Abgrenzung wie eine beiläufige Notiz.

### Blocker 2: Unentschiedener Stundenumfang

Der Antrag bietet zwei sich ausschließende Gesamtzahlen an ("ODER"). Das ist die schwächste Stelle des Dokuments: Ein Projektantrag ist eine verbindliche Planung, kein Optionenmenü. Nach der internen Prüfung (siehe Abschnitt 3) muss **eine** Zahl stehen.

### Blocker 3: Projektziel nicht messbar

Das Ziel ist aktuell eine Wunschliste: "stabil, skalierbar, wirtschaftlich sinnvoll ... hohe Ausfallsicherheit, geringer Administrationsaufwand". Keines dieser Adjektive ist überprüfbar. Es fehlen:

- **Mengengerüste:** wie viele Server/VMs, wie viele Benutzer, wie viele Standorte/Netzsegmente
- **Messbare Zielgrößen:** z. B. Bereitschaftszeit eines VM-Starts, Zeit für Rechteprüfung, Anzahl manueller Zugriffs-/Pflegeeingriffe pro Woche, Verfügbarkeit im Test
- **Abnahmekriterien:** woran merkt der Kunde, dass das Projekt fertig ist
- **Technische Konkretisierung:** "zentrale Benutzerverwaltung" ist als Ziel formuliert, aber die Lösung (z. B. Active Directory-Domäne, Gruppenmodell, zentrale Rechtevergabe über Gruppenrichtlinien) bleibt im Bereich des Lösungswegs — ein Ziel beschreibt den **Zustand**, nicht den **Weg**

### Blocker 4: Widerspruch Ausfallsicherheit vs. Scope

Das Ziel fordert "hohe Ausfallsicherheit", gleichzeitig ist **Backup ausdrücklich nicht Teil des Projekts**, und in der Realisierungsphase gibt es keine einzige Aufgabe zu Failover, Cluster, Redundanz, Notfallkonzept oder Wiederherstellung. Entweder:

- **(a)** Der Scope wird enger gefasst: Ziel auf "Verfügbarkeit der geplanten Instanz" bzw. "kontrollierter Ausfall mit definiertem Wiederanlauf" reduzieren, und Redundanz als **bekannte Lücke mit Begründung** ausweisen (siehe Textbaustein in 4.4), oder
- **(b)** Es wird eine Ausfall-/Ausfallsicherheitsaufgabe in die Realisierungs- und Testphase aufgenommen (z. B. geclusterte VMs, Failover-Test, Wiederanlaufskonzept ohne Backup).

Variante (b) passt besser zu deinem Ziel, verschiebt aber Stunden — das muss dann in Abschnitt 5 sichtbar sein. Wichtig: **Ein Widerspruch zwischen Ziel und Phasenplan fällt in der mündlichen Prüfung sofort auf.** Ich empfehle (b) mit reduziertem Umfang (Failover-Test statt vollständiges HA-Konzept).

### Blocker 5: Leere Anlagen, fehlende Mengengerüste, kein Terminplan

Abschnitt 7 ist leer — das wirkt unfertig. Zugleich fehlt jede Angabe zu den Mengen, die die Stunden plausibilisieren: Wieviele VMs? Wieviele Benutzer? Wieviele Server? Ohne diese Zahlen sind 40 Stunden nicht bewertbar und der Prüfer muss sie im Gespräch selbst schätzen. Das ist vermeidbarer Aufwand in der Prüfung.

---

## 2. Review Abschnitt für Abschnitt

### Abschnitt 1 — Thema der Projektarbeit

**Befund:** "Planung und Umsetzung einer virtualisierten Serverumgebung mit zentraler Benutzerverwaltung für die Musterhalle GmbH (Teilprojekt)" — inhaltlich klar.

**Optimierung:** Der Zusatz "(Teilprojekt)" wirkt wie eine Notiz. Formuliere es als Teil des Satzes: "... für die Musterhalle GmbH als Teilprojekt der Server- und Netzwerkerneuerung der Beispiel-IT GmbH". Dann ist sofort klar, dass das Teilprojekt ein geschlossenes Vorhaben mit eigenem Ergebnis ist — das ist die zentrale Anforderung an ein Teilprojekt.

Der Titel sollte außerdem den **Ergebnischarakter** tragen. Aktuell klingt "Planung und Umsetzung" nach zwei Phasen. Besser:

> **"Virtualisierung der Serverlandschaft der Musterhalle GmbH mit zentraler Benutzerverwaltung und Rollenrechtenkonzept"**

### Abschnitt 2 — Bearbeitungszeitraum

**Befund:** 01.10.2027 bis 15.11.2027 (Freitag bis Montag) — formal schlüssig, ca. sechs Kalenderwochen.

**Punkte, die du prüfen musst:**

1. **Teilprojekt vs. Gesamtprojekt:** Ist dieser Zeitraum der Zeitraum *dieses Teilprojekts* oder der des Gesamtprojekts? Das muss eindeutig sein und im Text benannt werden.
2. **Belastbarkeit:** 35–40 h in sechs Wochen sind rechnerisch gut machbar (ca. 6–7 h/Woche), aber du bist Umschüler mit schulischer Belastung. Wenn das Projekt parallel zum laufenden Schulbetrieb läuft, gehört ein Satz dazu, dass Berufsschul- und betriebliche Zeiten berücksichtigt sind. Das ist ein Standard-Hinweis, den Prüfer positiv bewerten.
3. **Anschluss:** Gibt es einen Puffer bis zur Abnahme/Präsentation nach dem 15.11.? Der Antrag sollte den Bearbeitungszeitraum des Projekts vom Prüfungstermin trennen — sonst wirkt der Zeitraum abhängig vom Prüfungstermin.

**Rückfrage an die Lehrkraft (nicht an mich):** Bis wann muss der Projektantrag abgegeben sein, und wie lang ist der Bearbeitungszeitraum laut Prüfungsvorgabe? Ich nenne hier bewusst keine IHK-Zahlen, weil die im Antrag geltende Vorgabe von der zuständigen Stelle stammt und ich sie nicht kenne.

### Abschnitt 3 — Ausgangssituation

**Befund:** sachlich, aber zu dünn und mit einer Inkonsistenz.

**Probleme im Detail:**

| Problem | Erläuterung |
|---|---|
| **Firmen-Inkonsistenz** | "Die Beispiel-IT GmbH ist ein Systemhaus mit Sitz in Leipzig" taucht danach nicht mehr auf, während die Musterhalle GmbH die Rolle des Kunden hat. Rolle beider Unternehmen klären: Beispiel-IT GmbH = Ausbildungsbetrieb/Projektträger, Musterhalle GmbH = Kunde. Sonst bleibt unklar, wer den Antrag stellt und wer das Ziel hat. |
| **"Ich stimme mich mit dem Projektleiter ab"** | Inhaltlich richtig, aber ohne Angabe, *wie* (Abstimmungstermin, Abstimmungskanal, Ergebnisdokumentation) und *wie oft*. Ergänze einen kurzen Satz zu Abstimmungsintervallen — das ist bei einem Teilprojekt der entscheidende Punkt (Schnittstelle zum Gesamtprojekt). |
| **Fehlende Bestandsaufnahme** | "veraltet und nur teilweise virtualisiert" ist zu pauschal. Der Prüfer will wissen: Welche Server gibt es (Anzahl, Modell, Auslastung)? Wie wird heute virtualisiert? Wie werden Benutzer heute verwaltet (lokale Konten, Roaming, einzelne AD-Domäne)? |
| **Fehlende Mengengerüste** | Anzahl Benutzer, Server, VMs, Netze — ohne diese Angaben ist der gesamte Aufwand nicht prüfbar. |
| **Fehlende Zielkonflikte** | Welche Zielsetzung kollidiert mit welcher? (z. B. "Ausfallsicherheit" vs. "geringer Administrationsaufwand" vs. "Wirtschaftlichkeit" vs. "Budget des Kunden"). Das ist genau die Abwägung, die im Fachgespräch verlangt wird. Ein Satz genügt. |
| **Auslöser fehlt** | Warum jetzt? Der Hallenneubau ist der Anlass — sag das explizit: Termin, Inbetriebnahme der neuen Halle, damit die IT-Umgebung zum Start bereitsteht. |

**Textbaustein Ausgangssituation (Rohfassung, Platzhalter in eckigen Klammern):**

> Die Musterhalle GmbH betreibt eine neue Produktions- und Lagerhalle in [Ort]. Zum Inbetriebnahmetermin [Datum] benötigt sie eine stabile Serverumgebung, da die bisherige, teilweise virtualisierte Infrastruktur [Anzahl] Server umfasst, von denen [Anzahl] bereits aus dem Support sind. Die vorhandene Benutzerverwaltung erfolgt heute dezentral je Server; dadurch entstehen [konkreter Effekt: zusätzlicher Pflegeaufwand / Fehlerquellen bei Rechtenvergabe / keine einheitliche Authentifizierung].
>
> Das Teilprojekt umfasst die Virtualisierung der Serverlandschaft sowie den Aufbau einer zentralen Benutzer- und Rechteverwaltung mit [Anzahl] Gruppen und [Anzahl] Benutzerkonten. Nicht Bestandteil sind Netzwerkverkabelung, Clientinstallation und Backup (Begründung: [Umfang des Gesamtprojekts / Budget / getrenntes Teilprojekt]).
>
> Zielkonflikte: Die Anforderung "hohe Ausfallsicherheit" steht dem Anspruch "geringer Administrationsaufwand" und dem Kostenrahmen des Kunden gegenüber. Für dieses Teilprojekt wird die Priorität auf einer zentral steuerbaren, gut dokumentierten und erweiterbaren Umgebung gelegt; Ausfallsicherheit wird über [Redundanzkonzept] mit definiertem Wiederanlauf sichergestellt, ein Backup-Konzept ist gesonderter Projektbestandteil.

### Abschnitt 4 — Projektziel

**Befund:** Die Hauptursache der Kritik. Aktuell rein qualitativ.

**Anforderungen an ein belastbares Ziel:**
1. **Zustandsbeschreibung** (nicht Tätigkeit): Was ist nach Projektende vorhanden?
2. **Messbar**: mit Zahlen, die du selbst belegen kannst (Testprotokoll, Messwerte, Vergleich vor/nach)
3. **Machbar im Zeitraum** und **im Budget des Kunden**
4. **Abgrenzbar**: was ausdrücklich nicht zugesagt wird

**Textbaustein (Ziel):**

> Im Rahmen dieses Teilprojekts wird die Serverumgebung der Musterhalle GmbH auf eine zentrale Virtualisierungslösung umgestellt und eine zentrale Benutzer- und Rechteverwaltung aufgebaut.
>
> Ziele:
> - Reduzierung der physisch zu betreibenden Server von [Anzahl] auf [Anzahl] VMs auf [Anzahl] Hosts.
> - Zentrale, gruppenbasierte Rechtevergabe für [Anzahl] Benutzerkonten; Entfall der individuellen Einzelrechtevergabe (bisher [Anzahl] Einzelvergaben).
> - Senkung des monatlichen Administrationsaufwands für Server und Konten von [Schätzung] auf [Schätzung] Stunden.
> - Erfüllung definierter Verfügbarkeitsanforderungen im Testbetrieb von [Wert] % sowie definierter Wiederanlaufzeiten von [Wert].
>
> Nicht Bestandteil des Projekts: [Netzwerkverkabelung, Clientinstallation, Backup] sowie [ggf. weiteres].
>
> Abnahme: Die Abnahme erfolgt durch [Name/Funktion] anhand von [Testprotokoll / Demonstrationsdurchgang / Checkliste mit [Anzahl] Prüfpunkten] sowie der Projektdokumentation.

Die Abnahmekriterien sind der stärkste Hebel: Sie machen das Ziel prüfbar und zeigen dem Prüfer, dass du den whole cycle verstanden hast.

### Abschnitt 5 — Projektphasen mit Zeitplanung

**Befund:** Gliederung in drei Phasen ist richtig. Stundenrechnung stimmt: 12 + 17 + 6 = 35 h. Inhaltlich fehlen mehrere Aufgaben, die für ein Serverprojekt erwartet werden.

**Was fehlt:**

| Fehlend | Warum nötig |
|---|---|
| **Beschaffung / Hardware-Übernahme** | Wenn die Hardware noch nicht vorhanden ist, ist die Lieferzeit ein reales Projektrisiko und eine Projektaufgabe mit Dauer. |
| **Abhängigkeit Hallenneubau / Standort** | Steht in keiner Phase. Der Baufortschritt ist eine externe Abhängigkeit, die den Zeitplan gefährdet. |
| **Sicherheitsbasis / Härtung** | Ziel "Ausfallsicherheit" und "zentrale Rechteverwaltung" verlangen mindestens einen Härtungsschritt (Baseline, Admin-Rechte, Protokollierung). |
| **Übergabe an den Kunden / Betrieb** | "Test- und Abschlussphase" endet mit Dokumentation. Es fehlt die Übergabe (Übergabeprotokoll, Aufbau der Betriebsunterlagen, Schulung/Einweisung des Ansprechpartners). |
| **Abnahme** | Siehe Ziel — die Abnahme braucht eine eigene Position in der Testphase. |
| **Projektmanagement / Qualitätssicherung** | Statusbericht, Documentation Review, Abgleich mit Soll-Konzept. Bei 40 h ist ein 1-h-Posten "Projektcontrolling/Statusbericht" angemessen. |
| **Risikomanagement** | Mindest eine kurze Risiko-Aufstellung als Anlage, nicht zwingend als Phase. |

**Außerdem:** Die Überschrift lautet "Projektphasen mit **Zeitplanung**", geliefert wird nur eine Aufwandsplanung (Stunden ohne Kalenderbezug). Entweder:
- Überschrift ändern in "Projektphasen und Aufwandsverteilung", **oder**
- je Phase einen Zeitraum ergänzen (Tabelle), z. B. Planung KW 40–42, Realisierung KW 43–46, Test KW 47–48.

Die zweite Variante ist stärker, weil sie den Bearbeitungszeitraum aus Abschnitt 2 mit der Phasenplanung verknüpft.

**Vorschlag für die überarbeitete Phasenstruktur (Richtwerte, an das echte Projekt anpassen):**

| Phase | Position | h | Inhalt / Ergebnis |
|---|---|---|---|
| **1 Projektplanung** | Kick-off und Abstimmung mit Projektleiter und Kundenansprechpartner | 2 | Abstimmungsprotokoll, Projektauftrag |
| | Ist-Analyse Server, Storage, Netz, Benutzerverwaltung | 4 | Ist-Analyse mit Mengengerüsten |
| | Zieldefinition und Anforderungskatalog | 2 | Anforderungskatalog, Abnahmekriterien |
| | Soll-Konzept Virtualisierung und Verzeichnisdienst | 3 | Soll-Konzept |
| | Vergleich Virtualisierungslösungen, Wirtschaftlichkeit, Entscheidungsvorlage | 3 | Vergleichsmatrix, Entscheidung |
| **2 Realisierung** | Beschaffung/Übernahme Hardware und Lizenzen | 2 | Inventarliste, Lizenznachweis |
| | Aufbau Hostsystem und Virtualisierungsumgebung | 4 | Hypervisor, Storage, Netz-Grundlagen |
| | Storage- und Netz-Grundlagen für Ausfallszenarien | 2 | Storage-/Netzkonzept |
| | Erstellung virtueller Maschinen und Serverrollen | 4 | VM-Übersicht, Rollenkonzept |
| | Implementierung Verzeichnisstruktur, Gruppen, Rechte | 3 | Gruppen-/Rechtekonzept umgesetzt |
| | Benutzerübernahme und Migration | 3 | Migrationsprotokoll |
| **3 Test und Abschluss** | Funktionstest (inkl. Ausfallszenario) | 2 | Testprotokoll |
| | Überprüfung der Rechtevergabe | 1 | Rechteprüfprotokoll |
| | Fehlerananalysise, Optimierung, Härtung | 1 | Fehlerliste, Optimierungsprotokoll |
| | Dokumentation, Übergabe und Abnahme | 2 | Projektdokumentation, Übergabeprotokoll |
| | Projektcontrolling/Statusbericht | 1 | Statusbericht, Abgleich Soll/Ist |
| **Reserve** | Zeitlicher Puffer | 4 | — |
| | **Gesamt** | **40** | |

Der Puffer ist hier als **eigene, benannte Position** geführt und nicht versteckt — das ist die sauberste Lösung (siehe Abschnitt 3).

### Abschnitt 7 — Anlagen

**Befund:** leer. Muss gefüllt und im Fließtext referenziert werden ("siehe Anlage 3").

**Empfohlener Anlagenkatalog (mit Zuordnung zu den Phasen):**

| Anlage | Inhalt | Phase |
|---|---|---|
| Anlage 1 | Ist-Zustand: Server-/Hardwareinventar (auch als Tabelle im Anhang) | 1 |
| Anlage 2 | Soll-Konzept: Zielarchitektur der virtualisierten Umgebung | 1 |
| Anlage 3 | Vergleichsmatrix Virtualisierungslösungen (Auswahlkriterien, Bewertung, Begründung) | 1 |
| Anlage 4 | Wirtschaftlichkeits-/Kostenbetrachtung (Hardware alt vs. neu, Lizenzen, Betriebsaufwand) | 1 |
| Anlage 5 | Terminplan/Gantt (optional, ersetzt die Kalenderangaben in Abschnitt 5) | 1 |
| Anlage 6 | Anforderungs- und Abnahmekriterien | 1 |
| Anlage 7 | Testprotokolle und Screenshots der fertigen Umgebung | 3 |
| Anlage 8 | Risikoanalyse | 1 |

Zwei Anlagen sind für dich besonders wertvoll, weil sie Prüfgesprächs-Tresor sind: die **Vergleichsmatrix** (Anlage 3) und die **Wirtschaftlichkeitsbetrachtung** (Anlage 4). Beide sind Aufgaben aus deiner Phase 1 und beweisen, dass du die Entscheidungsgrundlage erarbeitet hast. Wenn die Matrix fehlt, ist die Phase "Vergleich geeigneter Virtualisierungslösungen (2 h)" im Antrag nicht belegbar.

### Abschnitt 8 — Präsentationsmittel

**Befund:** sachlich, aber mit zwei Realitätsrisiken.

**Risiko 1 — WLAN der IHK:** Gastnetze sind unzuverlässig (Captive Portal, Firewall, fehlende Ports). Eine Präsentation, die eine Netzverbindung voraussetzt, ist ein Single Point of Failure. Ersatz: Offline-Demo (Screenshot-Video, lokale Kopie der Konsole, exportierte Daten), zusätzlich Mobilfunk-Hotspot als Rückfallebene.

**Risiko 2 — Smartphone als Präsentationsmedium:** Eine Verwaltungs-App auf dem Smartphone ist für ein Serverprojekt ein untypischer Vorführweg (kleines Display, Bedienung am Publikum, fehlende Tastatur für Administrationsbefehle). Sinnvoller: ein **zweites Gerät oder ein vorbereiteter Demo-Endpunkt**, oder – wenn beim Kunden live demonstriert wird – eine **vorher getestete Demoumgebung**, die nicht die Produktionsumgebung ist.

**Risiko 3 — Kabel/Adapter:** HDMI-Adapter, Ersatzkabel, Stromversorgung, Presenter-Notfallplan.

**Textbaustein:**

> Präsentationsmittel: Notebook (Windows 11, 1920x1080) zur Vorführung der Administrationskonsole, Beamergerät mit HDMI-Eingang inkl. HDMI-Adapter (USB-C/DisplayPort) und Ersatzkabel, Netzwerkanbindung über den Gast-WLAN-Zugang der IHK sowie als Rückfallebene über Mobilfunk-Hotspot. Die Vorführung erfolgt auf einer vorbereiteten Demoumgebung (keine Produktionsdaten); als weitere Rückfallebene sind eine lokale Offline-Kopie der Oberfläche und ein vorab erstelltes Screen-Recording des Vorführablaufs vorhanden. Mobiles Endgerät nur ergänzend für die Anzeige der Zugriffsrechte in der Übersicht.

---

## 3. Die Puffer-Frage: klare Entscheidung

**Frage im Dokument:** "Ich weiß nicht, ob man den Puffer mit einplant oder ob man 35 Stunden schreibt."

**Antwort:** Beides ist üblich und zulässig — entscheidend ist, dass **eine** Gesamtzangabe dasteht und die Pufferlogik eindeutig ist. Der Fehler im aktuellen Entwurf ist nicht der Puffer selbst, sondern das "ODER" und die doppelte Gesamtangabe.

**Empfehlung: Führe den Puffer als sichtbare, benannte Reserveposition.**

- Im Phasenplan steht der Puffer als eigene Zeile mit Stunden.
- Der Text nennt **eine** Gesamtzahl, die den Puffer **einschließt**.
- Der Antragstext sagt einmal explizit, dass der Puffer die Risikoreserve für die genannten Risiken (Lieferzeit Hardware, Abhängigkeit Hallenbau, unvorhergesehene Fehler in der Realisierung) abdeckt.

Ergebnis sieht dann so aus:

> Die Projektphasen umfassen einen Gesamtaufwand von 36 Stunden. Zusätzlich wird eine zeitliche Reserve von 4 Stunden für unvorhergesehene Arbeiten eingeplant. Der Gesamtaufwand des Teilprojekts beträgt damit **40 Stunden**.

**Was du nicht tun solltest:**
- Nicht "35 h oder 40 h" / "ODER" stehen lassen.
- Nicht zwei Gesamtzeilen ("Gesamt: 35 Stunden" und "Gesamt: 40 Stunden") im selben Dokument führen.
- Den Puffer nicht versteckt in einer Aufgabe verstecken (z. B. "Fehleranalyse und Optimierung (1 h)" real 5 h) — das fällt bei der Nachfrage im Prüfungsgespräch auf.
- Keine frei gewählte Zahl nehmen: **Der Stundenumfang muss mit dem im Betrieb bzw. von der Lehrkraft vorgegebenen Korridor übereinstimmen.** Diese Zahl kann ich dir nicht nennen, weil sie nicht aus dem Antrag hervorgeht — bitte verbindlich klären, bevor du den Antrag abschickst.

**Anmerkung zum Volumen:** 36 h Inhalt sind für Virtualisierung inkl. Migration plausibel, wenn Hardware vorhanden ist und der Kunde/Testzugang zeitnah bereitsteht. Fehlt die Hardware (Lieferzeit) oder steht die Testumgebung nicht zur Verfügung, sind die Realisierungsstunden zu niedrig. Rechne das einmal gegen die Realität durch und passe die Phasenstunden an — besser 40 h Inhalt mit ehrlichen Puffern als 36 h mit leerem Puffer.

---

## 4. Weitere Formulierungshinweise

| Stelle | Aktuell | Empfehlung |
|---|---|---|
| Abschnitt 3 | "Die Beispiel-IT GmbH ist ein Systemhaus mit Sitz in Leipzig." | Rolle beider Firmen benennen (Ausbildungsbetrieb vs. Kunde) — sonst wirkt der Satz wie ein Fremdkörper. |
| Abschnitt 3 | "Ich stimme mich mit dem Projektleiter ab" | "Ich stimme mich regelmäßig (wöchentlich) mit dem Projektleiter ab; die Ergebnisse dokumentiere ich in Statusberichten." |
| Abschnitt 4 | "Es erfolgt ein Vergleich geeigneter Virtualisierungslösungen." | Aktiv und Ergebnisbezug: "Ich erarbeite eine Vergleichsmatrix anhand der Kriterien X, Y, Z und lege eine begründete Entscheidungsvorlage vor (Anlage 3)." Passiv ("es erfolgt") ist in Prüfungsanträgen ein vermeidbarer Punktabzug, weil die eigene Leistung verschwindet. |
| Abschnitt 4 | "Ziel ist eine stabile, skalierbare und wirtschaftlich sinnvolle Serverumgebung." | Ersetzen durch messbare Ziele (siehe Textbaustein Abschnitt 4). |
| Abschnitt 5 | "Implementierung der Verzeichnisstruktur" | Konkretisieren: "Aufbau der Verzeichnisdienste-Domäne, Gruppenstruktur und Gruppenrichtlinien". "Verzeichnisstruktur" ist missverständlich (Dateisystem oder AD?). |
| Abschnitt 5 | "Benutzerübernahme und Rechtekonfiguration" | "Migration von [Anzahl] Benutzerkonten in die zentrale Verzeichnisdienst-Domäne und Abbildung der bisherigen Einzelrechte auf ein Gruppenrollenmodell". |
| Abschnitt 8 | "Smartphone für die Vorführung der Verwaltungs-App" | Siehe oben — Rolle klären oder streichen. |
| Gesamtdokument | keine Angabe zu Name, Betrieb, Datum, Unterschrift | Die im Formular vorgesehenen Felder ausfüllen. |

**Zur Tabelle/Listform:** Der Antrag ist als Listenformat ausformuliert. Für die Phasenplanung ist eine Tabelle (Phase | Inhalt | h | Ergebnis) klarer und prüfbarer als Fließtext-Bullets — der Prüfer kann Zeilen abhaken und den Aufwand nachvollziehen. Fließtext für Ausgangssituation und Ziel, Tabellen für Phasen und Anlagen.

---

## 5. Checkliste vor der Abgabe

- [ ] Abschnitt 6 ergänzt (Voraussetzungen, Abhängigkeiten, Abgrenzung)
- [ ] Nummerierung lückenlos (1–8, kein Sprung)
- [ ] Genau **eine** Gesamtzahl Stunden; Puffer als benannte Reserveposition
- [ ] Stundenumfang mit Vorgabe der Lehrkraft/Prüfungskommission abgeglichen
- [ ] Ziel messbar: Mengengerüste + Abnahmekriterien
- [ ] Mengengerüste im Antrag selbst (Server, VMs, Benutzer, Gruppen)
- [ ] Widerspruch Ausfallsicherheit/Backup aufgelöst (Ziel oder Phasen angepasst)
- [ ] Beschaffung, Übergabe und Abnahme als Positionen enthalten
- [ ] Terminplan je Phase oder Gantt als Anlage
- [ ] Anlagen 1–8 gefüllt und im Fließtext referenziert
- [ ] Vergleichsmatrix und Wirtschaftlichkeitsbetrachtung liegen vor
- [ ] Rollen von Beispiel-IT GmbH und Musterhalle GmbH geklärt
- [ ] Kundenansprechpartner benannt (Fachlich/IT)
- [ ] Aktiv statt Passiv formuliert, "es erfolgt"/"es wird" entfernt
- [ ] Präsentationsmittel: Offline-Fallback + Adapter + Hotspot eingeplant
- [ ] Stammdaten und Unterschriftsfeld ausgefüllt

---

## 6. Offene Punkte, die du selbst klären musst

Diese Punkte kann ich aus dem Dokument heraus nicht beantworten, ohne Vorgaben zu erfinden:

1. **Vorgegebener Stundenumfang** für dieses Teilprojekt (Quelle: Betrieb/Lehrkraft/Prüfungskommission).
2. **Abgabefrist des Projektantrags** und Verhältnis zum Bearbeitungszeitraum 01.10.–15.11.2027.
3. **Ob der Bearbeitungszeitraum nur dieses Teilprojekt oder das Gesamtprojekt beschreibt.**
4. **Hardware-Verfügbarkeit** für die Musterhalle GmbH (Liefertermin, Rechenzentrum, Rack, Strom) — steuert die Realisierungsstunden und das Lieferzeitrisiko.
5. **Termin des Hallenneubaus** und damit der verbindliche Zieltermin für die IT-Umgebung.
6. **Auszug/Einbindung in das Gesamtprojekt**: Wer macht die Serverrollen-/Netzwerkschnittstelle, wer die Clientanbindung?

---

## Fazit

Der Antrag trägt, ist aber noch kein Antrag: Es fehlen die verbindliche Stundenzahl, ein messbares Ziel mit Abnahmekriterien, der Abschnitt zu Rahmenbedingungen, und die Erkenntnis, dass Ziel ("hohe Ausfallsicherheit") und Scope (kein Backup) derzeit im Widerspruch stehen. Die Phasen sind grundsätzlich richtig geschnitten — es fehlen Beschaffung, Übergabe, Abnahme und Controlling.

Mit den oben gelieferten Textbausteinen und der Tabelle in Abschnitt 3 ist der Antrag in einem Durchgang auf ein prüfbares Niveau zu bringen. Der Aufwand dafür ist überschaubar: ein halber Tag Textarbeit plus ein Termin beim Kunden für die fehlenden Mengengerüste.

---

*Alle Empfehlungen sind allgemeine gute Praxis im Projektantrag und stützen sich ausschließlich auf den Inhalt der geprüften Datei. Konkrete formale Vorgaben der IHK zu Leipzig wurden bewusst nicht herangezogen bzw. nicht unterstellt — diese bitte mit der zuständigen Stelle (Lehrkraft, Ausbildungsbetrieb, Prüfungskommission) abgleichen.*
