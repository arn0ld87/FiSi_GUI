# Fachgespräch: zehn wahrscheinliche Fragen

> **Testfall – frei erfundenes Projekt.** Die Antworten sind Stichpunkte zum Üben und werden nicht abgegeben.

## 1 Warum haben Sie sich für opsi entschieden?

- opsi installiert Windows auch auf eine leere Festplatte. Intune mit Autopilot braucht ein vorhandenes Windows und verfehlt damit die Muss-Anforderung AF1.
- Kosten über 5 Jahre: 7.463,10 € gegen 30.066,00 € bei Intune und 24.480,00 € von Hand.
- Nutzwert 7,90 zu 6,40 zu 4,20. opsi lag auch mit zwei anderen Gewichtungen vorn.
- Nachteil: Wir müssen den Server selbst betreiben und aktuell halten.

**Nachlesen:** Kapitel 4.1 und 4.2

## 2 Die Nutzwertanalyse ist doch subjektiv. Was sagt sie überhaupt aus?

- Stimmt, Gewichte und Punkte sind Einschätzungen.
- Die Gewichte standen fest, bevor ich Punkte vergeben habe, und sind mit der IT-Leiterin abgestimmt.
- Ich habe geprüft, ob das Ergebnis bei anderen Gewichten kippt. Das tut es nicht.
- Die Kosten sind zusätzlich getrennt gerechnet.

**Nachlesen:** Kapitel 4.2

## 3 Was passiert technisch, wenn ein PC über das Netzwerk startet?

- Der PC sucht per Broadcast einen DHCP-Server. Ablauf: Discover, Offer, Request, Acknowledge.
- Mit der IP-Adresse bekommt er Option 66 (Boot-Server) und Option 67 (Startdatei).
- Er lädt die Startdatei per TFTP (UDP-Port 69) von `opsi01`.
- Ein kleines Linux von opsi teilt die Festplatte ein und kopiert Windows, Treiber und Agent darauf.
- Danach startet Windows PE und führt das Setup aus. Zum Schluss installiert der Agent die Programme.

**Nachlesen:** Kapitel 4.4 und 5.3

## 4 Sie schalten Secure Boot aus. Ist das nicht gefährlich?

- Es ist nur während der Installation aus, im internen Netz und unter Aufsicht der IT.
- In dieser Zeit könnte unsignierte Startsoftware laufen. Auf dem PC sind dann aber noch keine Daten.
- Die Lizenz dafür kostet mindestens 899,00 € im Jahr, unser Weg etwa 33,60 € Arbeitszeit.
- Im Test hatte ich das Einschalten einmal vergessen. Jetzt muss der Wert von `Confirm-SecureBootUEFI` eingetragen werden.
- BitLocker wird erst danach eingeschaltet.

**Nachlesen:** Kapitel 4.3 und 6.3, Anlage A6

## 5 Was ist, wenn der Server opsi01 ausfällt?

- Alle können weiterarbeiten. Es gibt nur keine neuen Installationen und Updates.
- Die virtuelle Maschine kommt aus der Datensicherung zurück. Datenbank und Einstellungen werden jede Nacht zusätzlich gesichert.
- Ehrlich dazusagen: Die Wiederherstellung ist noch nicht getestet. Das macht der Administrator bis zum 31.05.2027.
- Ein Prüfpunkt in Hyper-V ist kein Ersatz für die Sicherung, weil er auf demselben Host liegt.

**Nachlesen:** Kapitel 7.1, Administratordokumentation Kapitel 10

## 6 Wie sicher sind Ihre 5,93 Monate Amortisation?

- Rechnung: 1.866,00 € ÷ (318,00 € − 3,29 €).
- Mit der gemessenen Installationszeit sind es 5,72 Monate, bei halber Einsparung 11,98 Monate.
- Kosten die Updates 2 Stunden statt 1 Stunde im Monat, sind es 7,00 Monate.
- Gemessen ist nur die Installation. Die Zeit für Updates ist noch eine Prognose.
- Der Zeitraum beginnt erst, wenn alle 48 PCs eingebunden sind.

**Nachlesen:** Kapitel 3.2.3 und 8.1

## 7 Zwei Tests sind durchgefallen. Warum haben Sie das nicht vorher gemerkt?

- T4: Das alte 7-Zip lag in einem anderen Ordner. opsi zeigt nur die eigenen Pakete, dort sah alles richtig aus.
- T7: Ich habe einen Punkt abgehakt, ohne nachzusehen.
- Genau dafür sind die Tests da. Beide Fehler waren am nächsten Tag behoben und noch einmal getestet.
- Folge: Das Skript entfernt alte Versionen, die Checkliste verlangt einen angezeigten Wert.

**Nachlesen:** Kapitel 6.3, Anlage A3

## 8 Welche Daten speichert opsi und ist das mit dem Datenschutz vereinbar?

- Name des PCs, Hardware und installierte Software mit Version.
- Der PC-Name lässt sich einer Person zuordnen, also ist es ein personenbezogenes Datum.
- Zweck ist nur der Betrieb der PCs. Wer welches Programm wie lange benutzt, wird nicht erfasst.
- Zugriff haben nur 3 Personen mit eigenem Konto. Die Beschäftigten wurden informiert.

**Nachlesen:** Kapitel 4.4, Kundendokumentation Kapitel 4

## 9 Wo haben Sie KI eingesetzt und was war daran Ihre eigene Leistung?

- Für Recherche, Kriterien, Testideen, einen Skriptentwurf, vier Abbildungen und Rechtschreibung. Alles steht mit Datum und Eingabe unter „Hilfsmittel“.
- Zwei wichtige Fehler habe ich gefunden: Die KI hat behauptet, bei opsi sei alles kostenlos. Und ihr Skript hat auch dann Erfolg gemeldet, wenn nichts installiert war.
- Den zweiten Fehler habe ich mit einem absichtlich falschen Dateinamen gefunden.
- Entscheidung, Einrichtung, Messung und Tests sind von mir.

**Nachlesen:** Kapitel 4.3, 5.4 und Hilfsmittel

## 10 Der Betrieb wächst auf 200 PCs. Was ändern Sie?

- Prozessor und RAM von `opsi01` erhöhen. 2 Kerne und 4 GB sind für wenige PCs gleichzeitig geplant.
- Den Agenten vom Server aus verteilen und die Firewall per Gruppenrichtlinie nur für `opsi01` öffnen.
- Neue Pakete weiter erst auf einem Test-PC, dann in Gruppen.
- Secure Boot neu rechnen: Nur nach Arbeitszeit lohnt sich die Lizenz ab etwa 375 Installationen im Jahr.

**Nachlesen:** Kapitel 4.4, 5.5 und 8.3
