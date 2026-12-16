# Dokumentationsarten

Inhalt: [Erkennung](#erkennung) · [A Schulische Facharbeit](#a-schulische-facharbeit) · [B IHK-Abschlussprojekt](#b-ihk-abschlussprojekt-fisi) · [C Technische Dokumentationen](#c-technische-dokumentationen) · [D Ausbildungsbezogene Arbeiten](#d-ausbildungsbezogene-arbeiten)

## Erkennung

| Signal im Auftrag | Art |
|---|---|
| Lehrkraft/Berufsschule, Leitfrage, Lernfeld, Note durch Schule | A oder D |
| IHK, Projektantrag, Abschlussprüfung Teil 2, Prüfungsausschuss, Fachgespräch | B |
| Für Betrieb/Kunden, Betriebshandbuch, Anleitung, Konzept ohne Prüfungsbezug | C |
| Praxisbericht, Laborbericht, Vergleichsarbeit, Präsentation, Prüfungsvorbereitung | D |

Unterschied A vs. B: Die schulische Facharbeit beantwortet eine **Fragestellung** (Erkenntnisinteresse, Grundlagen, Untersuchung, Antwort). Die IHK-Projektarbeit dokumentiert einen **betrieblichen Auftrag** (Kundenproblem → Planung → Entscheidung → Umsetzung → Abnahme) mit Wirtschaftlichkeit und Eigenleistung. Vorgaben der Schule kommen von der Lehrkraft – erfragen, nicht annehmen.

---

## A Schulische Facharbeit

**Struktur (Vorlage `templates/facharbeit-schule.md`):** Deckblatt · Inhaltsverzeichnis · 1 Einleitung (Ausgangslage, Leitfrage, Ziel, Vorgehen) · 2 Fachliche Grundlagen (nur was für die Leitfrage nötig ist) · 3 Praxisteil/Untersuchung (Aufbau, Durchführung) · 4 Technische Umsetzung · 5 Auswertung (Ergebnisse, Bezug zur Leitfrage) · 6 Fazit und Ausblick · Quellenverzeichnis · Anhang · Erklärung (falls gefordert).

**Qualitätsregeln:**
- Leitfrage ist beantwortbar, eingegrenzt und im Fazit tatsächlich beantwortet.
- Grundlagen sind Mittel zum Zweck, kein Selbstzweck.
- Praxisteil mit nachvollziehbarem, reproduzierbarem Aufbau (Versionen, Topologie).
- Ergebnisse werden von Interpretation getrennt.
- Quellen nach einer einheitlichen Zitierweise.

**Gute Leitfragen (Muster):** „Eignet sich X für Y unter Bedingung Z?“, „Welche Auswirkungen hat A auf B im Testaufbau C?“, „Wie lässt sich D mit den Mitteln E absichern?“ – Nicht: „Was ist Docker?“ (reine Beschreibung).

---

## B IHK-Abschlussprojekt FISI

Formale Rahmendaten (Stunden, Seitenumfang, Fristen, Präsentationsdauer) stehen **ausschließlich** in `ihk-anforderungen.md` mit Status – hier nicht duplizieren.

### B.1 Projektfähigkeit – Prüfraster (Ampel)

| Kriterium | Grün, wenn … |
|---|---|
| Berufsbezug FISI | Schwerpunkt Systeme/Netze/Infrastruktur/Sicherheit, nicht Softwareentwicklung |
| Realer Auftrag | Echtes betriebliches Problem mit Auftraggeber (intern/extern) |
| Eigenverantwortung | Prüfling plant, entscheidet und setzt selbst um; Abgrenzung zu Kollegen klar |
| Entscheidungsspielraum | Mindestens zwei echte Lösungsalternativen werden bewertet |
| Umfang | Passt zum vorgeschriebenen Stundenrahmen, inkl. Planung, Test, Doku |
| Vollständiger Handlungszyklus | Analyse → Planung → Entscheidung → Umsetzung → Test → Übergabe |
| Wirtschaftlichkeit | Kosten/Nutzen lassen sich sinnvoll betrachten |
| Prüfbarkeit | Ergebnis ist mess-/testbar, Soll-Ist-Vergleich möglich |
| Machbarkeit | Ressourcen, Zugriffe, Genehmigungen sind vorhanden |
| Vertraulichkeit | Darstellung ohne Geheimnisverletzung möglich (ggf. Anonymisierung) |

### B.2 Typische Schwächen von Anträgen (Erfahrungswerte, keine IHK-Vorgabe)

Die Leipziger Beanstandungen (Hinweis/Ablehnung je Antragsfeld, Status P) stehen in `antragspruefung-leipzig.md`; die Liste unten ergänzt sie um Erfahrungswerte.

- Reine Installation/Routinetätigkeit ohne Konzeption („Installation von 20 Clients“).
- Lösung steht schon im Titel fest, keine Alternativen.
- Ist-Zustand vage („Das Netzwerk ist veraltet“).
- Ziel nicht messbar, Abgrenzung fehlt.
- Zeitplan: Umsetzung riesig, Planung/Test/Doku minimal oder Summe falsch.
- Projekt zu groß (Vollmigration Rechenzentrum) oder zu klein.
- Projekt überwiegend Softwareentwicklung (eher Anwendungsentwicklung).

### B.2a Schwache Themen umbauen – Muster

Ein Umbau macht aus derselben betrieblichen Situation ein Projekt mit Analyse, Entscheidung und Test. Nur vorschlagen, was im Betrieb tatsächlich ansteht – als Frage an den Prüfling formulieren („Gibt es bei euch …?“), nie als fertiges Thema unterschieben.

| Schwach | Umgebaut (Beispielrichtung) | Was dazukommt |
|---|---|---|
| Installation von Windows 11 auf 25 Rechnern | Konzeption und Einführung einer automatisierten Client-Bereitstellung (z. B. Vergleich WDS/MDT vs. Intune Autopilot vs. Image-Klonen) inkl. Pilot-Rollout | Ist-Analyse Rolloutaufwand, Alternativen + NWA, Amortisation über eingesparte Stunden, Tests am Pilotgerät |
| Einrichten eines NAS | Datensicherungskonzept für Abteilung X mit RPO/RTO, 3-2-1, Restore-Test | Schutzbedarf, Alternativen, Restore-Nachweis |
| Firewall tauschen | Segmentierung und Regelwerk nach Schutzbedarf | Netzplan, Negativtests, Risikoanalyse |
| Benutzer anlegen | Automatisierte Benutzer-Lebenszyklusverwaltung (On-/Offboarding) mit PowerShell/AD | Prozessanalyse, Skriptkonzept, Tests, Berechtigungskonzept |
| Monitoring installieren | Überwachungskonzept mit Schwellwerten, Alarmierung und Eskalation für Dienste X | Anforderungen aus Ausfällen der Vergangenheit, Toolvergleich |

### B.3 Struktur Projektdokumentation (Vorlage `templates/ihk-projektdokumentation.md`)

1 Einleitung (Projektumfeld, Projektziel, Begründung, Schnittstellen, Abgrenzung) · 2 Projektplanung (Phasen, Ressourcen, Entwicklungs-/Vorgehensmodell) · 3 Analysephase (Ist-Analyse, Wirtschaftlichkeit/Amortisation, Anforderungen) · 4 Entwurf/Soll-Konzept (Alternativen, Nutzwertanalyse, Zielplattform, Architektur/Netzplan) · 5 Umsetzung · 6 Test/Qualitätssicherung · 7 Einführung/Übergabe (inkl. Schulung, Doku) · 8 Fazit (Soll-Ist-Vergleich, Lessons Learned, Ausblick) · danach Quellenverzeichnis mit Hilfsmitteln · Glossar und Abkürzungen · Anlagen (Konfigurationsauszüge, Testprotokolle) · Kundendokumentation · Administratordokumentation (eigene Teile, keine Anlagen). Reihenfolge der gesamten PDF und der Ort der persönlichen Erklärung (Nachweisformular, vorn) stehen in `ihk-anforderungen.md` §4 und §5.

### B.4 Qualitätsregeln

- Antrag und Doku passen zusammen; Abweichungen werden begründet.
- Zeitplan im Fazit als Soll-Ist-Vergleich mit Erklärung der Abweichungen.
- Wirtschaftlichkeitsrechnung nachvollziehbar (Formeln, Annahmen, Quellen der Preise).
- Jede Muss-Anforderung hat einen Test; jeder Test hat ein dokumentiertes Ergebnis.
- Kundendokumentation ist für die Zielgruppe verständlich (anderer Ton als Fachteil).

### B.5 Präsentation und Fachgespräch

Präsentation: Projekt erzählen, nicht vorlesen – Problem, Entscheidung, Umsetzung (Highlights), Ergebnis, Fazit. Vorlage `templates/praesentation.md`. Fachgespräch: `fachgespraech.md`.

---

## C Technische Dokumentationen

Gemeinsame Regeln: Zielgruppe nennen, Versionsstand/Änderungshistorie, Geltungsbereich, Voraussetzungen, eindeutige Schritte, Prüfschritt nach jeder relevanten Änderung, Rollback, Verantwortliche, Sicherheitshinweise. Geheimnisse nie im Dokument – Verweis auf Passwortmanager.

| Art | Pflichtinhalte | Vorlage |
|---|---|---|
| Administrationsdokumentation | Systemübersicht, Zugänge (ohne Passwörter), Konfiguration, Betriebsaufgaben, Monitoring, Backup, Wartung, Troubleshooting | `admin-dokumentation.md` |
| Benutzer-/Kundendokumentation | Zweck, Zielgruppe, Schritt-für-Schritt mit Screenshots, FAQ, Ansprechpartner; keine Fachsprache ohne Erklärung | `kunden-dokumentation.md` |
| Installationsanleitung | Voraussetzungen, Version, Schritte, Prüfung, Rollback | `admin-dokumentation.md` (Abschnitt Installation) |
| Konfigurationsdokumentation | Soll-Konfiguration, Abweichungen von Defaults mit Begründung, Versionsstand | `admin-dokumentation.md` |
| Netzwerkdokumentation | Netzplan (physisch/logisch), IP-Plan, VLANs, Routing, Firewallregeln, Geräteliste | `netzplan.md` |
| IT-Sicherheitskonzept | Schutzbedarf, Risiken, Maßnahmen (Bezug BSI-Bausteine), Verantwortliche, Überprüfung | `risikoanalyse.md` + `techcheck.md` |
| Backup-/Recovery-Konzept | Datenarten, RPO/RTO, Strategie (z. B. 3-2-1), Aufbewahrung, Verschlüsselung, Restore-Tests | `admin-dokumentation.md` (Backup) |
| Notfall-/Wiederanlaufplan | Szenarien, Meldewege, Prioritäten, Schritte, Kontakte, Testintervalle | `admin-dokumentation.md` (Notfall) |
| Migrationskonzept | Ist/Soll, Abhängigkeiten, Migrationsweg, Zeitfenster, Tests, Rollback, Kommunikation | `ist-soll-analyse.md` |
| Betriebshandbuch | Regelbetrieb, Verantwortlichkeiten, Wartungsplan, Eskalation | `admin-dokumentation.md` |
| Troubleshooting | Symptom → Ursache → Prüfung → Lösung, Eskalation | `admin-dokumentation.md` |
| Testprotokoll | Testfall, Bezug Anforderung, Vorbedingung, Schritte, Erwartung, Ergebnis, Nachweis, Datum, Tester | `testprotokoll.md` |
| Übergabeprotokoll | Leistungsumfang, übergebene Dokumente/Zugänge, offene Punkte, Abnahme, Unterschriften | `uebergabeprotokoll.md` |

---

## D Ausbildungsbezogene Arbeiten

| Art | Struktur | Bewertungsschwerpunkt |
|---|---|---|
| Praxisbericht | Betrieb/Abteilung, Aufgaben, ausgewählte Tätigkeit im Detail, Reflexion | Konkrete Eigenleistung, Reflexion |
| Projektbericht (Ausbildung) | Wie IHK-Doku, aber kürzer; Vorgaben der Schule | Handlungszyklus, Begründung |
| Lernfeldarbeit | Aufgabenstellung des Lernfelds als Gliederung | Erfüllung der Aufgabenstellung, Fachlichkeit |
| Laborbericht | Ziel, Aufbau (Topologie, Versionen), Durchführung, Messwerte, Auswertung, Fehlerquellen | Reproduzierbarkeit, Trennung Messung/Deutung |
| Technische Ausarbeitung | Thema, Grundlagen, Anwendung, Bewertung | Korrektheit, Verständlichkeit |
| Vergleichsarbeit | Kriterien, Kandidaten, Testmethodik, Ergebnisse, Nutzwertanalyse, Empfehlung | Faire Kriterien, Transparenz |
| Präsentation | `praesentation.md` | Struktur, Visualisierung, Zeit |
| Prüfungsvorbereitung | Themenliste, Lernplan, Übungsfragen | Abdeckung, Verständnis |
