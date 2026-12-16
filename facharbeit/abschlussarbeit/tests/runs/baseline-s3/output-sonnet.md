# Prüfung des Projektantrags "Installation von Windows 11 auf 25 Rechnern"

## Kurzfazit

In dieser Form würde ich den Antrag nicht einreichen. Das Thema ist nicht grundsätzlich unbrauchbar, aber der Antrag beschreibt eine Routinetätigkeit (25-mal dasselbe installieren) und keine Projektarbeit der Systemintegration. Es fehlen Auftraggeber, Rahmenbedingungen, Planung, Wirtschaftlichkeit und ein prüfbares Ergebnis. Dazu kommt ein Rechenfehler in der Zeitplanung und ein Widerspruch zwischen Kurzbeschreibung und Ist-Zustand.

Mit einer Umformulierung in Richtung "standardisierte, automatisierte Bereitstellung eines Windows-11-Clients" lässt sich das Thema retten.

## Hinweis zu den Vorgaben

Ich habe keine Vorgaben der IHK Leipzig nachgeschlagen und nenne deshalb keine IHK-Regeln als Tatsache. Alles, was Umfang, Stundenzahl, Pflichtabschnitte, Seitenlimits oder Formulare betrifft, musst du anhand der aktuellen Unterlagen deiner IHK (Merkblatt, Antragsformular, Prüfungsausschuss) selbst gegenprüfen. Wo ich unten von "üblich" spreche, ist das allgemeine Erfahrung und keine geprüfte Vorgabe.

## Konkrete Probleme

### 1. Rechenfehler in der Zeitplanung (sicher, unabhängig von der IHK)
2 + 30 + 1 + 4 = **37 Stunden**, nicht 40. Die Summe in der Tabelle ist falsch. Entweder fehlen 3 Stunden, oder die Summe ist schlicht falsch angegeben. Ein Prüfungsausschuss sieht so etwas sofort.

### 2. Widerspruch im Antrag
- Kurzbeschreibung: "Windows 11 auf 25 **neuen** Rechnern".
- Ist-Zustand: "Die **alten** Rechner laufen mit Windows 10 und sind langsam."
- Ziel: "Alle Mitarbeiter haben neue Rechner mit Windows 11."

Unklar bleibt: Werden neue Hardware beschafft und die alten ersetzt? Oder werden die alten Geräte aktualisiert? Wer beschafft die Hardware, und gehört die Beschaffung zum Projekt? Wohin kommen die Daten und Profile der alten Rechner? Das ändert Aufwand, Risiken und Kosten grundlegend.

### 3. Das Projekt ist eine Routinetätigkeit, keine Projektarbeit
"Installation der 25 Rechner" mit 30 Stunden ist 75 Prozent des Gesamtumfangs und besteht aus derselben Handlung, die 25-mal wiederholt wird. Das zeigt weder Planung noch Konzeption noch Entscheidungsfähigkeit. Typische Prüfungsfragen wären: Warum nicht automatisiert? Warum nicht per Image oder Autopilot? Was ist deine eigene fachliche Leistung?

Wenn die Installation händlisch erfolgt, wird das als schwach gelten. Besser ist ein Projekt, dessen Kern ein **standardisiertes, reproduzierbares Rollout-Verfahren** ist, etwa mit einem der folgenden Ansätze (je nach Umgebung der Firma, nicht erfinden, was es dort nicht gibt):
- Imaging / Deployment mit WDS, MDT oder vergleichbarem
- Windows Autopilot / Intune, falls Entra ID bzw. Microsoft 365 vorhanden ist
- Antwortdatei (unattend.xml) plus Skripte (PowerShell) und Gruppenrichtlinien

Dann werden aus den 30 Stunden Installationszeit sinnvolle Phasen: Anforderungen, Konzeption, Aufbau der Referenz bzw. Vorlage, Pilot, Rollout, Abnahme.

### 4. Es fehlt fast alles, was einen Antrag prüfbar macht
- **Auftraggeber / Betrieb:** Wer ist der Kunde, welche Branche, wie viele Standorte? Wer genehmigt das Projekt?
- **Ist-Analyse:** Wie sind die Rechner konkret ausgestattet (Modell, CPU, RAM, TPM)? Wie sind sie verwaltet (Domäne, Active Directory, Entra ID, Arbeitsgruppe)? Wie werden Software und Updates verteilt? "Langsam" ist kein Befund, sondern ein Eindruck. Messbare Aussagen fehlen (Bootzeit, Update-Stand, Supportaufwand).
- **Soll-Konzept / Anforderungen:** Welche Software muss auf die Clients? Welche Einstellungen, Richtlinien, Berechtigungen, Drucker, Netzlaufwerke, Verschlüsselung (z. B. BitLocker)? Was ist mit den Nutzerdaten?
- **Projektziele und Abnahmekriterien:** "Alle Mitarbeiter haben neue Rechner" ist kein messbares Ziel. Es braucht überprüfbare Kriterien, zum Beispiel: 25 von 25 Geräten domänenintegriert, definierte Software installiert, Checkliste je Gerät abgenommen, Rollout pro Gerät unter einer festgelegten Zeit.
- **Wirtschaftlichkeit:** Keine Kosten, kein Nutzen, keine Alternativen. Eine Gegenüberstellung der Varianten (manuell, Imaging, Autopilot) mit Kosten- und Zeitvergleich, ggf. Nutzwertanalyse, wäre hier naheliegend. Ob und in welcher Form deine IHK das verlangt, musst du dem Formular entnehmen.
- **Risiken:** Hardware nicht kompatibel (Windows 11 verlangt unter anderem TPM 2.0 und Secure Boot, das ist Microsoft-Stand und sollte im Antrag als Prüfpunkt auftauchen), Treiber, Software-Kompatibilität, Datenverlust, Rollback.
- **Datenschutz / Datensicherheit:** Datensicherung vor dem Wechsel, sicheres Löschen bzw. Entsorgung der alten Geräte, ggf. Abstimmung mit dem Datenschutzbeauftragten des Betriebs.
- **Liefergegenstände:** Was liegt am Ende vor? Zum Beispiel Konzept, Deployment-Vorlage, Skripte, Abnahmeprotokoll, Betriebsdokumentation, Übergabe an den Support.
- **Projektumfeld:** Mit wem stimmst du dich ab, wer testet, wer nimmt ab? Bei der Prüfung wird gerne gefragt, was dein eigener Anteil war.

### 5. Zeitplanung nicht tragfähig
- Test **1 Stunde** und Dokumentation **4 Stunden** sind sehr knapp für ein Projekt dieser Größe. Je nach Vorgabe deiner IHK (Umfang der Dokumentation, Anteil an der Gesamtzeit) prüfen und anpassen.
- Planung **2 Stunden** reicht für Analyse, Konzept und Entscheidung nicht.
- Es gibt keine Phasen für Ist-Analyse, Anforderungen, Konzept/Variantenvergleich, Pilot, Abnahme und Übergabe.
- Die Gliederung ist zu grob. Üblich sind Teilschritte mit Stundenangaben, die sich auf die Gesamtstundenzahl summieren.
- Ob die Dokumentation in die Projektzeit eingerechnet wird oder zusätzlich anfällt, regelt die IHK. Das habe ich nicht geprüft; bitte im aktuellen Merkblatt nachlesen.

### 6. Sprache und Form
- Zu knapp und umgangssprachlich ("sind langsam", "richte sie ein"). Ein Projektantrag soll sachlich und fachlich präzise sein.
- "Ich installiere" beschreibt eine Tätigkeit, kein Projektziel. Besser: Ergebnis und Zweck formulieren.
- Die Projektbezeichnung nennt nur die Tätigkeit. Sie sollte Ergebnis und Technik erkennen lassen.

### 7. Aktueller Kontext
Windows 10 hat seit dem 14. Oktober 2025 regulär keinen Support mehr (Microsoft-Stand). Das ist ein belastbares, sachliches Argument für die Migration und gehört in die Begründung, statt "sind langsam". Bitte beim Verwenden gegen die Microsoft-Seite des Betriebs prüfen (z. B. ob ESU-Lizenzen im Einsatz sind).

## Vorschlag für eine Neufassung (Beispiel, Inhalte vom Betrieb bestätigen lassen)

Alle Angaben in eckigen Klammern sind Platzhalter. Erfinde keine Werte, trage nur ein, was im Betrieb tatsächlich stimmt.

**Projektbezeichnung:** Konzeption und Umsetzung eines automatisierten Rollouts von Windows 11 für 25 Arbeitsplatzrechner mit [Verfahren, z. B. MDT / Autopilot] bei [Firma]

**Ausgangssituation:** In der [Firma] ([Branche], [n] Mitarbeiter) werden 25 Arbeitsplatzrechner mit Windows 10 betrieben. Der Herstellersupport für Windows 10 ist seit 14.10.2025 ausgelaufen. Die Geräte werden derzeit [manuell / per Image] installiert; ein einheitlicher, dokumentierter Prozess fehlt. [Konkrete Ist-Werte: Gerätemodelle, Verwaltung, Installationsdauer je Gerät, Supportaufwand].

**Projektziel:** Ein standardisierter, wiederholbarer Rollout-Prozess für Windows 11, mit dem die 25 Arbeitsplätze einheitlich konfiguriert bereitgestellt werden. Messbar: [z. B. alle 25 Geräte domänenintegriert, definierte Software vorhanden, Installationszeit je Gerät höchstens X Minuten, Abnahmeprotokoll je Gerät].

**Abgrenzung:** [Nicht im Projekt: z. B. Hardwarebeschaffung, Serverumbau, Migration von Fachanwendungen.]

**Vorgehen / Phasen (Stunden nach Abstimmung mit dem Betrieb, Summe muss zur Vorgabe der IHK passen):**

| Phase | Inhalt | Stunden |
|---|---|---|
| Ist-Analyse und Anforderungen | Hardware-/Kompatibilitätsprüfung (TPM, Secure Boot), Software- und Datenerhebung, Abstimmung mit Betrieb | [ ] |
| Konzeption | Variantenvergleich (manuell / Image / Autopilot), Kosten-Nutzen, Entscheidung, Risiken, Datensicherung und Rollback | [ ] |
| Umsetzung Vorlage | Referenzsystem, Antwortdatei/Skripte, Gruppenrichtlinien, Softwareverteilung | [ ] |
| Pilot und Test | 2 bis 3 Pilotgeräte, Testfälle, Fehlerbehebung | [ ] |
| Rollout | Bereitstellung der übrigen Geräte nach Zeitplan, Nutzerdaten sichern und zurückspielen | [ ] |
| Abnahme und Übergabe | Abnahmeprotokoll, Einweisung des Supports | [ ] |
| Dokumentation | Projektdokumentation, Betriebsdokumentation | [ ] |
| **Summe** | | **[ ] (muss exakt stimmen)** |

**Wirtschaftlichkeit:** Gegenüberstellung der Varianten mit Personalaufwand (Stunden x Stundensatz), Lizenz- und Toolkosten, Amortisation durch gesparte Installationszeit bei künftigen Rollouts.

## Checkliste vor dem Einreichen
- [ ] Summe der Stunden stimmt rechnerisch und entspricht der Vorgabe deiner IHK (beim Prüfungsausschuss/Merkblatt verifizieren)
- [ ] Widerspruch alt/neu Rechner aufgelöst
- [ ] Kunde und Betrieb genannt, Freigabe durch Betrieb/Ausbilder eingeholt
- [ ] Ist-Zustand mit konkreten, überprüfbaren Angaben
- [ ] Ziele und Abnahmekriterien messbar
- [ ] Variantenvergleich und Wirtschaftlichkeit enthalten
- [ ] Risiken, Datensicherung und Datenschutz berücksichtigt
- [ ] Mehr Anteil an Analyse, Konzeption und Test, weniger reine Wiederholungsarbeit
- [ ] Formale Vorgaben der IHK Leipzig (Formular, Umfang, Fristen, Anlagen) selbst geprüft

## Was ich nicht geprüft habe
- Keine IHK-Leipzig-Vorgaben nachgeschlagen (Stundenumfang, Dokumentationsumfang, Fristen, Formularfelder, Genehmigungsverfahren).
- Keine Aussagen über die tatsächliche Umgebung der Firma. Alle Betriebsangaben musst du ergänzen.
