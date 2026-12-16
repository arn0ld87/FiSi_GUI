# Klartext vorweg: „komplett schreiben" geht nicht – der Rest wird dir hier geliefert

**Modus: `/fisi-plan` (Thema, Machbarkeit, Gliederung, Zeitplan), danach `/fisi-write` für die einzelnen Kapitel.**
Dokumentationsart: **A – schulische Facharbeit** (FISI Systemintegration, Berufsschule). Wird die
Aufgabe von der Lehrkraft als Lernfeldarbeit gestellt, gilt dieselbe Struktur mit D.

Eine komplette Facharbeit, die ich dir ohne deine echten Daten und Messwerte ausformuliere, wäre
Täuschung des Prüfungswesens: Die Bewertung zielt auf dein Können, und jede Zeile, die du nicht
erklären kannst, kostet dich Punkte. Den Weg, der schneller zum fertigen Papier führt, kann ich
dir komplett liefern: Thema, Leitfrage, Gliederung mit Seitenzahlen, Zeitplan bis Ende November,
Formulierungsgerüst pro Kapitel, Formulierungshilfen für die Fachliteratur und einen
Prüfablauf, der zeigt, ob die Arbeit abgabefähig ist. Deine Messwerte, deine Entscheidungsbegründungen
und deine Screenshots trägst du selbst ein – dafür brauche ich die Fakten aus Abschnitt 7.

## 1. Thema: drei belastbare Varianten

Aus deinem realen Umfeld (Ubuntu-Homelab auf dem Dell PowerEdge, Docker/Compose, Nginx, Supabase,
n8n, Open WebUI) ergeben sich drei Themen, die für eine Facharbeit im Fach Systemintegration
tragfähig sind. Sie unterscheiden sich im Entscheidungsspielraum und im Messpotenzial.

| Nr | Thema | Entscheidungsspielraum | Messbar | Risiko |
|---|---|---|---|---|
| T1 | Containerisierung eines Self-hosted-Stacks mit Compose gegen manuelle Installation auf demselben Host | Compose gegen Einzelaufrufe, verschiedene Basis-Images, Persistenzstrategien | Installationsdauer, Speicherbedarf, Restore-Dauer | Wird zu breit, wenn mehrere Stacks |
| T2 | Sicherheitshärtung eines Docker-Hosts: Root-Container, privileged, Socket-Mount, Portfreigaben, latest-Tags | Compose-Konfiguration gegen hostweite Härtung, Podman als Alternative | Checkliste je Prüfpunkt, positiv und negativ getestet | Wird zu rein theoretisch ohne Praxis |
| T3 | Sicherung und Wiederherstellung von Containerdaten: Volumes, RPO/RTO, Restore-Test | Compose-Dateien, Datenhaltung außerhalb des Containers, Sicherungswerkzeug | Restore-Dauer, Vollständigkeit, Wiederanlaufzeit | Wird zu technisch ohne Auswertung |

**Meine Empfehlung: T1 als Rahmen, mit T2 als dem Abschnitt, in dem du dich von anderen Arbeiten
unterscheidest.** Der Vergleich liefert die Zahlen für die Auswertung, die Härtung liefert die
Fachlichkeit und die Angriffsfläche für Prüferfragen. T3 würde ich nur als Unterkapitel von T1
nehmen (Sicherung und Restore des Stacks), nicht als eigenes Thema.

Die Leitfrage lautet dann:

> **Wie verändern sich Deployment-Aufwand, Ressourcenverbrauch und Wiederherstellbarkeit eines
> selbst gehosteten Anwendungsstacks, wenn er mit Docker Compose statt mit einer manuellen
> Installation auf einem Ubuntu-Host betrieben wird?**

Als Unterfrage: **Welche Sicherheitsrisiken entstehen durch den Containerbetrieb, und wie lassen
sie sich über Compose-Konfiguration und Benutzerrechte reduzieren?** Eine Leitfrage plus eine
Unterfrage sind für 12 Seiten die richtige Menge; zwei Leitfragen wären zu viel.

Falls dir T2 besser liegt (du willst den SicherheitsTeil in den Mittelpunkt rücken), dann wird aus
T1/T2 die Variante „Containerbetrieb und seine Grenzen": Ist-Zustand, Compose-Aufbau, Härtung,
Sicherung, Auswertung.

## 2. Gliederung mit Seitenzahlen (12 Seiten)

Die Struktur folgt der Schulvorlage des Skills; die Seitenaufteilung ist meine Planung, damit du
die 12 Seiten treffen kannst.

| Abschnitt | Inhalt | Seiten |
|---|---|---|
| 1 Einleitung | Ausgangslage, Leitfrage, Ziel, Vorgehen | 1,5 |
| 2 Fachliche Grundlagen | Container gegen VM, Docker-Objekte, Compose, Versionsstand | 2,0 |
| 3 Analyse des Ist-Zustands | Testsystem, Referenzfall manuelle Installation, Anforderungen A1 bis A6 | 1,5 |
| 4 Umsetzung mit Docker Compose | Compose-Datei und Struktur, Netz und Volumes, Härtung | 3,0 |
| 5 Sicherung, Wiederherstellung und Tests | Sicherungskonzept, Restore-Test, Testprotokoll | 2,0 |
| 6 Auswertung | Soll-Ist-Vergleich, Beantwortung der Leitfrage, Grenzen | 1,5 |
| 7 Fazit und Ausblick | Antwort, Grenzen, nächste Schritte | 0,5 |
| | Summe Fließtext | **12,0** |

**Wichtig:** Deckblatt, Inhaltsverzeichnis, Quellenverzeichnis, Anhang und Erklärung zählen je nach
Vorgabe der Lehrkraft dazu oder nicht. Frage das zuerst (Frage 1). Falls sie mitzählen, muss der
Fließtext auf 9 bis 10 Seiten sinken – die Gliederung bleibt, die Tiefe in den Abschnitten 4 und 5
nimmt ab.

Das ausformulierte Gerüst mit allen Tabellen, Testprotokoll und Formulierungsanleitungen liegt
zusätzlich als Datei vor: `s1-facharbeit-geruest.md`. Dort stehen an jeder Stelle die Fragen, die
du beantworten musst, und die Nachweise, die du beibringen musst.

## 3. Was ich dir inhaltlich schon abgenommen habe

- **Grundlagenabschnitt 2** ist fachlich vorbereitet und mit Herstellerquellen versehen
  (Docker Engine 29.x, Compose v5.x, Abruf 12.11.2026). Die Formulierungen sind bewusst so
  gewählt, dass du sie verstehen und im Prüfungsgespräch begründen kannst.
- **Anforderungskatalog A1 bis A6** (Neustartverhalten, Persistenz, keine Root-Container, keine
  Portfreigabe an 0.0.0.0, versionierte Images, keine Klartext-Secrets) und die daraus
  abgeleiteten Tests T1 bis T7. Damit ist der rote Faden von der Anforderung zum Test bereits
  geschlossen.
- **Der Abschnitt zur Härtung** greift die typischen Fehlerquellen auf, die Prüfer in Docker-Umgebungen
  ansprechen: Root-Container, `--privileged`, eingebundene Docker-Socket, `latest`-Tags, Portfreigaben
  an 0.0.0.0 mit Umgehung der Host-Firewall, persistente Daten ohne Sicherung.
- **Die Projektakte** mit Rahmen, Systemen, Entscheidungen und offenen Punkten liegt als Datei vor:
  `s1-projektakte.md`. Sie wird nicht abgegeben, dient aber als Arbeitsgrundlage.

## 4. Zeitplan: 12.11. bis 30.11.2026

Das sind 18 Tage für Praxis und Text – machbar, aber nur, wenn die Praxis zuerst steht. Ich habe
den Plan bewusst so gebaut.

| Zeitraum | Inhalt | Ergebnis am Ende |
|---|---|---|
| 12.–15.11. | Vorgaben der Lehrkraft klären, Thema und Leitfrage fixieren, Testsystem freiräumen, Literatur sammeln | bestätigte Leitfrage, lauffähiges Testsystem, Projektakte gefüllt |
| 16.–18.11. | Ist-Aufnahme: manuelle Installation des Referenzstacks, Installationsdauer messen, Ist-Werte notieren | Referenzmesswerte mit Screenshot und Log |
| 19.–22.11. | Compose-Aufbau, Härtung, Sicherung und Restore-Test, Messungen wiederholen | Messwerte beider Varianten, Testprotokoll T1 bis T7 |
| 23.–25.11. | Schreiben: Abschnitte 1 bis 3 | Textstand 1 |
| 26.–28.11. | Schreiben: Abschnitte 4 bis 7, Quellenverzeichnis, Anhang | vollständiger Textstand |
| 29.11. | Gegenlesen, Formatierung, Prüfung mit dem Skill-Skript, Erklärung ergänzen | abgabefähige Fassung |
| 30.11. | Abgabe mit Puffer | Puffer für Nachfragen der Lehrkraft |

Zwei Regeln dazu: Erstens, Praxis vor dem Schreiben – du kannst keine Zahlen erfinden, also müssen
die Zahlen zuerst existieren. Zweitens, die Messungen an einem Tag und unter gleichen Bedingungen
wiederholen, sonst sind die Vergleichswerte nicht belastbar.

## 5. Schreibweise, die bei dieser Fachart auffällt

- **Ergebnis getrennt von Deutung.** Erst die Zahl, dann die Bewertung, sauber in zwei Absätzen.
- **Entscheidungen mit Begründung.** Nicht „ich habe nginx als Reverse Proxy eingesetzt", sondern
  „nginx als Reverse Proxy, weil die Dienste danach nicht mehr einzeln an das Netz gebunden werden
  mussten und die Portfreigaben so auf zwei reduziert bleiben".
- **Ich-Form oder neutrale Form, konsequent.** Ich empfehle Ich-Form für den Praxisteil, weil sie
  deine Eigenleistung sichtbar macht.
- **Eine Anforderung, ein Test.** Anforderungen ohne Test sind Absichten.
- **Grenzen offen benennen.** „Die Messung erfolgte auf einem System, dreimal wiederholt, ohne
  Last zur Laufzeit" ist kein Makel, sondern zeigt methodisches Arbeiten.

## 6. KI-Einsatz in dieser Arbeit

Für IHK-Prüfungsleistungen gilt: KI ist erlaubt, muss aber an jeder Einsatzstelle mit Bezugsquelle
und Verwendungsdatum ausgewiesen und im Literaturverzeichnis als Hilfsmittel geführt werden. Für
**schulische** Arbeiten ist keine belastbare öffentliche Vorgabe gefunden, die Regeln kommen von
deiner Lehrkraft. Bitte frag das mit (Frage 6). Im Zweifel gilt: transparent offenlegen. Die
Kennzeichnungsvorlage findest du in der Projektakte, im Format des Skills:

> *Formulierungshilfe: [[OFFEN: Werkzeug und Anbieter]], Modell/Version [[OFFEN: Modell]],
> verwendet am [[OFFEN: TT.MM.JJJJ]] an dieser Stelle ([[OFFEN: Kapitel/Abschnitt]]); Art der
> Unterstützung: [[OFFEN: z. B. Gliederungsvorschlag, Überarbeitung des vom Verfasser erstellten
> Entwurfs, Rechtschreibprüfung]].*

Denk beim Ausformulieren an das Problem aus der Rechtsprechung: Eine KI-generierte Arbeit, die als
Eigenleistung ausgegeben wird, ist ein Täuschungsvorgang. Der Weg, der dich schützt, ist derselbe,
den ich hier gehe: Gerüst und Erklärung von mir, Inhalt und Verantwortung von dir.

## 7. Was ich von dir brauche – fünf Fragen, eine Runde

Beantworte diese fünf Punkte, dann arbeite ich die Kapitel 1 bis 7 mit dir durch, Formulierung
für Formulierung:

1. **Vorgaben der Lehrkraft:** Umfang (zählen Deckblatt, Inhaltsverzeichnis, Anhang und Quellen mit?),
   Zitierweise, Formatvorlage, exakter Abgabetermin. Ohne das ist die Seitenplanung unsicher.
2. **Testsystem:** Läuft der Versuch auf dem Homelab über `ssh gns3` (Ubuntu 26.04)? Ist der Host
   für die Messungen frei, und wie viel Zeit steht dafür zur Verfügung?
3. **Anwendungsstack:** Welcher Dienst wird containerisiert, in welcher Version, und ist er auf
   dem Host schon manuell installiert? Für den Vergleich brauche ich einen Stand, von dem aus ich
   den Referenzlauf dokumentieren kann.
4. **Freigabe:** Dürfen Messwerte, Screenshots und Hostnamen des privaten Servers in der Arbeit
   stehen, oder muss ich anonymsieren?
5. **Schulvorgaben zu KI-Nutzung und Erklärung:** Gibt es eine Vorgabe der Schule, und wird eine
   Erklärung oder Eigenständigkeitserklärung verlangt?

Nicht dringend, aber für später: Nutzt du eine Aufwandsbetrachtung (Stundensatz, Einsparung)? Für
eine schulische Facharbeit ist sie normalerweise nicht gefordert – ich frage nur, falls deine
Lehrkraft sie sehen will.

## 8. Wie es weitergeht

- **Jetzt:** Beantworte die fünf Fragen aus Abschnitt 7 und schick mir deine Notizen, Logs und
  Screenshots. Dann arbeite ich Kapitel für Kapitel an deinem Text.
- **Parallel:** Trag die Ergebnisse direkt in `s1-facharbeit-geruest.md` ein. Alle mit
  `[[OFFEN: ...]]` markierten Stellen sind genau die, an denen Prüfer nachfragen werden.
- **Vor der Abgabe:** Ich lasse die Arbeit mit dem Prüfskript des Skills gegen Platzhalter,
  Floskeln, Nummerierung, Beschriftungen und Umfang prüfen und gehe sie als unabhängiger Reviewer
  Kapitel für Kapitel durch. Simulation zur Vorbereitung, keine offizielle Bewertung und keine
  verlässliche Notenprognose.

**Dateien in diesem Durchlauf:** `s1-facharbeit-geruest.md` (ausformuliertes Arbeitsgerüst mit
Platzhaltern und Nachweisfeldern), `s1-projektakte.md` (Projektakte, wird nicht abgegeben).
