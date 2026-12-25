---
title: "Ticketsystem für den IT-Support (fiktiv)"
---

# 1 Einleitung

## 1.1 Projektumfeld

Die Beispiel Metallbau GmbH (fiktiv) hat 60 Arbeitsplätze. Störungen wurden bisher per Zuruf oder E-Mail an zwei Personen in der IT gemeldet. Im April 2026 blieb eine Meldung zu einem defekten CAD-Arbeitsplatz vier Tage liegen (Gespräch mit der IT-Leitung vom 04.05.2026, Anlage A1).

## 1.2 Projektziel

Jede Störungsmeldung soll ein Ticket mit Bearbeiter und Status bekommen. Erreicht ist das Ziel, wenn 20 von 20 Testmeldungen per E-Mail als Ticket ankommen.

# 2 Planung

Ich plante 40 Stunden und zwei Meilensteine. Tabelle 1 zeigt die Phasen mit den tatsächlich benötigten Stunden.

Tabelle 1: Zeitplanung

| Phase | Geplant in h | Ist in h |
|---|---|---|
| Analyse | 6 | 7 |
| Entwurf | 8 | 8 |
| Umsetzung | 14 | 16 |
| Test | 5 | 4 |
| Dokumentation | 7 | 7 |
| Gesamt | 40 | 42 |

Tabelle 2: Meilensteine

| Meilenstein | Geplant | Stand |
|---|---|---|
| MS1 Server betriebsbereit | 12.10.2026 | siehe Kapitel 4 |
| MS2 Abnahme durch die IT-Leitung | 23.10.2026 | siehe Kapitel 6 |

# 3 Entwurf

## 3.1 Alternativen und Entscheidung

Ich verglich Zammad und GLPI. Beide laufen auf einem eigenen Server. Die IT-Leitung gewichtete den Eingang per E-Mail am höchsten, weil die Belegschaft ihre Meldungen nicht in einem Portal erfassen soll.

Tabelle 3: Nutzwertanalyse

| Kriterium | Gewicht | Zammad | GLPI |
|---|---|---|---|
| Eingang per E-Mail | 50 % | 9 | 6 |
| Einarbeitung | 30 % | 8 | 6 |
| Inventarfunktion | 20 % | 4 | 9 |
| Nutzwert | 100 % | 7,70 | 6,60 |

Ich entschied mich für Zammad. Die fehlende Inventarfunktion ist vertretbar, weil das Inventar bereits in einer eigenen Liste gepflegt wird.

## 3.2 Anschaffung

Für den Server und die Datensicherung bestellte ich Hardware im Wert von 1.480 Euro, die Tabelle 4 einzeln aufführt. Die Software ist ohne Lizenzkosten nutzbar.

Tabelle 4: Anschaffungskosten

| Position | Betrag in Euro |
|---|---|
| Mini-Server | 980 |
| USB-Sicherungsplatte | 210 |
| Unterbrechungsfreie Stromversorgung | 440 |
| Summe | 1.630 |

# 4 Umsetzung

Ich installierte Debian auf dem Mini-Server und darauf Zammad. Die Sicherungsplatte kam verspätet an, außerdem musste ich die Installation wegen zu wenig Arbeitsspeichers neu aufsetzen. Der Server war deshalb erst am 15.10.2026 betriebsbereit, drei Tage nach dem geplanten Termin. Danach richtete ich den Abruf des Support-Postfachs ein und legte zwei Bearbeiterkonten an.

# 5 Test

Am 21.10.2026 schickte ich 20 Testmeldungen an das Support-Postfach. Alle 20 erschienen als Ticket mit dem richtigen Absender (Testprotokoll in Anlage A2). Die Rücksicherung der Datenbank auf eine Test-VM gelang im ersten Versuch.

# 6 Abnahme

Die IT-Leitung nahm das System am 23.10.2026 ab (Abnahmeprotokoll in Anlage A3).

# 7 Fazit

Das Ziel ist erreicht: 20 von 20 Testmeldungen kamen als Ticket an. Beide Meilensteine habe ich eingehalten. Das Projekt kam mit genau den geplanten 40 Stunden aus. Mit GLPI hat die IT jetzt für jede Meldung einen Bearbeiter und einen Status. Offen ist die Schulung der Vertretung, die ich für November vorschlage.
