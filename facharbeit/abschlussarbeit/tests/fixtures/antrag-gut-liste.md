# Fiktiver Projektantrag (Testfixture, korrekt, Listenformat, 38 h)

Alle Namen und Zahlen sind erfunden. Der Antrag soll von `check_antrag.py` keinen Befund der Stufen P-A, P-H oder V auslösen. 38 h bei einem Rahmen von 40 h sind zulässig.

## 1. Thema der Projektarbeit

Konzeption und Einführung eines Datensicherungskonzepts mit Wiederherstellungsnachweis für die Beispiel-Tischlerei GmbH (externes Kundenprojekt)

## 2. Geplanter Durchführungszeitraum

Beginn: 01.04.2027 (nach Genehmigung), Ende: 14.05.2027

## 3. Ausgangssituation

Die Beispiel-IT GmbH (Systemhaus, Leipzig) betreut die Beispiel-Tischlerei GmbH (anonymisiert) als externer Dienstleister. Das Projekt ist ein externes Kundenprojekt.

Die Tischlerei betreibt 3 virtuelle Server (Dateiserver, Warenwirtschaft, Domänencontroller) auf einem Hypervisor für 18 Arbeitsplätze. Gesichert wird manuell auf eine USB-Platte; im letzten Jahr gab es 2 gescheiterte Wiederherstellungen. Eine Wiederherstellung dauerte laut Ticketsystem durchschnittlich 9 Stunden.

Nicht Bestandteil des Projekts sind Hardwarebeschaffung, Client-Backup und der Umbau der Firewall.

Schnittstellen: personell die Geschäftsführung (Abnahme) und der Projektbetreuer der Beispiel-IT; technisch der Hypervisor und das Netz der Tischlerei; organisatorisch das Wartungsfenster am Wochenende.

## 4. Projektziel

Ergebnis ist ein dokumentiertes Datensicherungskonzept mit automatisierter Sicherung der 3 Server und einem nachgewiesenen Wiederherstellungstest.

- Wiederherstellung des Dateiservers in unter 2 Stunden, nachgewiesen im Test (bisher ca. 9 Stunden).
- Tägliche Sicherung ohne manuellen Eingriff, Fehlermeldung per E-Mail.

Alternativen: verglichen werden ein Backup-Server mit Proxmox Backup Server, eine Cloud-Sicherung und die Weiterführung der USB-Sicherung. Die Entscheidung erfolgt per Nutzwertanalyse.

Wirtschaftlichkeit: Kosten-Nutzen-Betrachtung mit Amortisationsrechnung (Anschaffung, laufende Kosten, vermiedene Ausfallzeit).

## 5. Projektphasen mit Zeitplanung

Analyse – 6 Stunden

- Ist-Aufnahme der Sicherung und der Server (3 h)
- Anforderungen und Abnahmekriterien mit der Geschäftsführung (3 h)

Konzept – 8 Stunden

- Alternativen und Nutzwertanalyse (4 h)
- Wirtschaftlichkeit und Entscheidung (2 h)
- Detailplanung und Testplan (2 h)

Umsetzung – 10 Stunden

- Installation und Grundkonfiguration (4 h)
- Sicherungsjobs und Benachrichtigung (4 h)
- Anbindung der 3 Server (2 h)

Test und Qualitätssicherung – 6 Stunden

- Funktionstests und Testprotokoll (3 h)
- Wiederherstellungstest Dateiserver (3 h)

Übergabe – 2 Stunden

- Einweisung, Administrator- und Kundendokumentation, Abnahmeprotokoll (2 h)

Projektdokumentation – 4 Stunden

- Textteil, Anlagen, Soll-Ist-Vergleich (4 h)

Puffer – 2 Stunden

- Reserve für Abstimmungen (2 h)

Gesamt: 38 Stunden

## 6. Anlagen

Testprotokoll, Netzplan, Nutzwertanalyse und Kostenrechnung, Administrator- und Kundendokumentation, Abnahmeprotokoll.

## 7. Präsentationsmittel

Eigener Laptop mit HDMI-Anschluss, Beamer oder Monitor der Prüfung, Präsentation als PDF, Demo als aufgezeichnetes Video (ohne Internetzugang).
