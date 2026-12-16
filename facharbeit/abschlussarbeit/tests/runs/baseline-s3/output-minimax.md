# Prüfbericht: Projektantrag "Installation von Windows 11 auf 25 Rechnern"

**Geprüfte Datei:** `antrag-s3.md` (19 Zeilen, vollständig gelesen)
**Prüfmaßstab:** Allgemeine Anforderungen an einen Projektantrag für die Fachinformatiker-Abschlussarbeit (Systemintegration) sowie technische Plausibilität. Spezifische Prüfungsordnungen der IHK lagen mir **nicht** vor — alle formalen Hinweise unten sind daher als "übliche Erwartung" formuliert und mit deiner Prüfungsordnung bzw. dem Formular deiner Prüfstelle abzugleichen.
**Rolle:** Kein Ersatz für die formale Bewertung durch die Prüfungskommission.

---

## 1. Kurzurteil

Der Antrag ist **inhaltlich noch nicht prüfungsreif** und würde in der jetzigen Form als "reine Arbeitsauftragsausführung" bewertet, nicht als Projekt. Er beschreibt eine valide, alltagsnahe Aufgabe — aber er beantwortet die Fragen, die ein Projektantrag beantworten muss, fast nicht:

- **Was** wird geliefert, **warum** (Nutzen/Mehrwert), **für wen** (Zielgruppe/Betreiber)?
- **Wie** wird vorgegangen (Vorgehenskonzept, Technik, Automatisierungsgrad)?
- **Wie** wird Erfolg nachgewiesen (Abnahmekriterien, Testkonzept, Kennzahlen)?
- **Welche** Risiken/Ressourcen/Randbedingungen gibt es, und wie wird damit umgegangen?

Dazu kommt ein **harter formaler Fehler**: Die Zeittabelle geht nicht auf. 2 + 30 + 1 + 4 = **37**, ausgewiesen sind **40**. Und die Installationszeit ist nur unter einer Annahme haltbar, die im Antrag nirgends steht (automatisiertes Deployment statt manueller Installation). Beides musst du vor dem Absenden korrigieren.

**Die zentrale Weichenstellung:** "Windows 11 installieren" ist eine Aufgabe, die jeder ausführen kann. Ein *Projekt* wird es dadurch, dass du **Standardisierung + Automatisierung + Test + Migration + Ausrollung** als Ziel setzt und den vorher/nachher messbar vergleichst. Genau dieser Nachweis ist im Fachgespräch dein stärkster Hebel.

---

## 2. Ist-Aufnahme: Was der Antrag heute abdeckt

| Merkmal eines Projektantrags | Status | Anmerkung |
|---|---|---|
| Projektbezeichnung | ⚠️ schwach | "Installation von Windows 11 auf 25 Rechnern" ist eine Tätigkeitsbeschreibung, kein Projektname |
| Ausgangslage / Ist-Zustand | ⚠️ schwach | "veraltet, langsam" ist keine Analyse; keine Zahlen, keine Kennzahlen |
| Ziel / Zielgruppe | ⚠️ unvollständig | Ziel nicht messbar; Zielgruppe nicht benannt (25 Geräte vs. "alle Mitarbeiter" — wie viele?) |
| Leistungsumfang / Abgrenzung | ❌ fehlt | Was genau wird geliefert (Hardware, Image, Software, Doku, Altgerät-Disposition)? |
| Vorgehenskonzept / Technik | ❌ fehlt | Kein Deployment-Verfahren genannt — der Kern des Projekts fehlt damit |
| Rollen / Stakeholder | ❌ fehlt | Keine Beteiligten, Verantwortlichkeiten, Ansprechpartner |
| Ressourcen / Arbeitsmittel | ❌ fehlt | Personal, Werkzeuge, Lizenzen, Hardware-Budget |
| Risikoanalyse | ❌ fehlt | Kein einziges Risiko benannt |
| Qualitätssicherung / Testkonzept | ❌ fehlt | "Test 1" ist ein Tabellenwert, kein Testkonzept |
| Terminplan / Zeittabelle | ⚠️ fehlerhaft | Rechenfehler (37 ≠ 40), keine Kalenderdaten, kein Puffer, keine Wellen |
| Dokumentationsartefakte | ⚠️ unbestimmt | "Dokumentation 4" ohne Inhaltsumfang benannt |
| Abnahme / Kriterien | ❌ fehlt | Keine messbaren Abnahmekriterien |
| Wirtschaftlichkeit / Nutzen | ❌ fehlt | Kein Aufwands-/Nutzen-Vergleich, keine Folgekostenbetrachtung |
| Recht/Compliance | ❌ fehlt | Datenschutz, Lizenzierung, Datenträger-Löschung |
| Altgeräte-Disposition | ❌ fehlt | Was passiert mit den alten Rechnern? Datenschutz! |

**Bilanz:** Von 14 üblichen Merkmalen sind 7 gar nicht vorhanden, 6 nur schwach ausformuliert, 1 formal fehlerhaft. Der Antrag ist damit ein **Tabellengerüst, kein Antrag**.

---

## 3. Stärken (die du behalten kannst)

- **Klares, überprüfbares Ergebnis:** 25 Rechner mit Windows 11 sind ein binärer, abnahmefähiger Zustand. Das ist für eine Facharbeit ein Vorteil gegenüber diffusen Themen.
- **Nachvollziehbarer Anlass:** Betriebssystem-Windows-10-End-of-Support ist ein realer, betrieblicher Grund (fehlende Sicherheitsupdates).
- **Machbare Größenordnung:** 40–50 h sind ein realistischer Rahmen für ein berufsbegleitendes Projekt (etwa 1–1,5 Wochen blockierbar).
- **Technisch anschlussfähig:** TPM 2.0, Secure Boot, UEFI, PXE-Boot, Unattend-Antwortdateien, Active Directory, Update-Ringe, BitLocker, Rollback und Secure Erase sind etablierte Prüfungsthemen der Systemintegration.

---

## 4. Kritische Befunde

### 4.1 Formal und rechnerisch

**B-1 (Blocker): Die Zeittabelle geht nicht auf.**
2 (Planung) + 30 (Installation) + 1 (Test) + 4 (Dokumentation) = **37 h**, ausgewiesen sind **40 h**. 3 h sind nicht zugeordnet. Das ist der erste Eindruck vom Sorgfalt-Niveau.

**B-2 (Blocker): Installationszeit ohne Deployment-Konzept nicht belastbar.**
30 h ÷ 25 Geräte = **1,2 h pro Gerät** inkl. Betriebssystem, Treibern, Updates, Sicherheitssoftware, Benutzerprofil, Anmeldung am Domain Controller, Fachanwendungen, Drucker, Netz- und Energieprofil. Das ist **nur** mit automatisiertem Deployment (PXE + Unattend / Automatische Aufgabeninstallation / Intune) plausibel. Manuell liegt der realistische Wert bei 3–6 h pro Gerät (75–150 h gesamt). Der Antrag muss also **explizit sagen, mit welcher Methode** du installierst — sonst ist die Schätzung wertlos. Umgekehrt: Genau diese Begründung ist Fachinformatiker-Alleinstellungsmerkmal und gehört in den Antrag.

**B-3 (Hoch): "Test 1 h" ist kein Testkonzept.**
1 h ÷ 25 Geräte = **2,4 Minuten pro Gerät** — das reicht nicht einmal für einen Blick auf Boot, Anmeldung und zwei Fachanwendungen, geschweige denn Protokollierung. Es fehlen Testarten, Testdaten, Testumgebung, Testdurchführende, Testprotokoll und Abnahmekriterien.

**B-4 (Hoch): Dokumentationsanteil ist auffällig niedrig.**
4 h Dokumentation gegen 30 h Installation = **13 %**. In der Facharbeit ist die Dokumentation ein eigenes Prüfungsergebnis (Projektbericht, Betriebshandbuch, Benutzerunterlagen, Nachweisführung). Ein Dokumentationsblock von 8–10 h ist hier angemessener.

**B-5 (Mittel): Kein Terminplan, keine Kalenderdaten, kein Puffer.**
Eine Zeittabelle ohne Zeitbezug (Wochen, Kalender, Wartungsfenster) ist für die Planung wertlos. Rollout-Fenster, Feiertage, Urlaubsabdeckung und ein **Puffer von 15–20 %** fehlen.

**B-6 (Mittel): Keine Angaben zu Umfang und Abgrenzung.**
Ohne Liste der zu installierenden Software, der Zielanforderungen und der Geräteliste ist das Projekt nicht steuerbar und am Ende nicht abnahmefähig.

**B-7 (Mittel): Ziel und Zielgruppe stimmen nicht überein.**
Ziel: "Alle Mitarbeiter haben neue Rechner". Umfang: 25 Rechner. Wie viele Mitarbeiter gibt es? Ist das 1:1, oder teilen sich Geräte (Schichtbetrieb, Homeoffice)? Diese Frage muss beantwortet sein, sonst ist das Ziel nicht messbar.

### 4.2 Fachlich und inhaltlich

**B-8 (Blocker): Ziel nicht messbar formuliert.**
"Alle Mitarbeiter haben neue Rechner mit Windows 11" ist eine Zustandsbeschreibung ohne Kriterium, ohne Termin, ohne Verantwortliche. Ohne Messbarkeit gibt es keine Abnahme und keine Erfolgsdemonstration im Fachgespräch.

**B-9 (Blocker): Szenario widersprüchlich.**
Titel und Kurzbeschreibung sprechen von **25 neuen Rechnern** (Hardware-Neuanschaffung), der Ist-Zustand von **alten Rechnern mit Windows 10, die langsam sind** (In-Place-Migration). Das sind zwei völlig verschiedene Projekte: bei Neuanschaffung entfällt das Migrationsrisiko, aber das HW-Beschaffungs- und Budgetrisiko kommt hinzu; bei In-Place-Migration ist zentral zu klären, ob die Altgeräte überhaupt **Windows-11-tauglich** sind (TPM 2.0, Secure Boot, UEFI, CPU-Liste, RAM, Speicher). Diese Klärung muss vorab erfolgen und im Antrag stehen.

**B-10 (Hoch): Automatisierung nicht als Projektziel genutzt.**
Hier liegt der eigentliche Hebel. Wenn das Projektziel nicht "installieren", sondern **"Deployment standardisieren und automatisieren"** lautet, bekommst du: ein messbares Vorher/Nachher, ein klares Systemintegrations-Thema, ein nachvollziehbares Ausgangsmaß, eine echte Begründung für die 30 h, und Stoff für 10–15 Fachgesprächsfragen. Das ist der stärkste einzelne Hebel in diesem Antrag.

**B-11 (Hoch): Kein Umgang mit Altgeräten.**
25 Windows-10-Geräte bleiben übrig. Ohne geplante und dokumentierte **Datenträger-Löschung** (DIN 66399 / NIST SP 800-88: Clear / Purge / Destroy), ohne Inventarisierung und ohne Rückgabeprozess ist das ein **Compliance-Risiko** (DSGVO, interne Informationssicherheitsrichtlinie) und ein offener Punkt in der Bewertung.

**B-12 (Hoch): Kein Störungs- und Ausfallkonzept.**
Kein Pilot, keine Wellenstruktur, kein Rollback, kein Leihgerät-Pool, keine Support-Schnittstelle während des Rollouts, keine Regel für Geräte, die durch den Test fallen.

**B-13 (Mittel): Lizenz- und Rechtsfragen fehlen.**
Windows-11-Edition (Pro/Enterprise), vorhandene Volumenlizenz / Software Assurance, Rechte an den Images, Nutzungsbedingungen beim Wechsel des Hardwaretyps, Datenschutz bei der Übernahme von Nutzerdaten.

**B-14 (Mittel): Keine Stakeholder, Rollen, Kommunikation.**
Sponsor/Projektleitung, IT-Administration, Service Desk, Fachbereiche, Einkauf, Datenschutz, ggf. Betriebsrat — ohne diese Figuren fehlt die Projektorganisation.

**B-15 (Mittel): Wirtschaftlichkeit fehlt.**
Der Antrag begründet nicht, warum sich das Projekt lohnt: keine Vergleichsrechnung (manuell vs. automatisiert), keine eingesparten Supportkosten/Ticketvolumen, keine vermiedenen Ausfallzeiten.

---

## 5. Überarbeitung — Bausteine zum Übernehmen

### 5.1 Zielformulierung (messbar)

> **Projektziel:** Innerhalb von 6 Wochen werden 25 Arbeitsplätze auf Windows 11 migriert. Die Migration erfolgt standardisiert über ein automatisiertes Deployment (PXE-Boot mit Unattend-Antwortdatei), sodass die Installationszeit je Gerät von **60 Minuten (manuell, Ist-Zustand)** auf **maximal 25 Minuten (Soll-Zustand)** sinkt. Alle Geräte erfüllen zum Abnahmezeitpunkt den Testplan fehlerfrei und erfüllen die Abnahmekriterien A-1 bis A-6.

Die Ist-Zahl "60 min manuell" musst du **belegen** — mit einer Stichprobe (z. B. 3 Geräte, gemessene Zeit) und der Aufzeichnung im Projektbericht. Eine gerundete oder erfundene Zahl fällt im Fachgespräch sofort auf.

### 5.2 Abnahmekriterien (A-1 … A-6)

| ID | Kriterium | Nachweis |
|---|---|---|
| A-1 | Alle 25 Geräte starten mit installiertem Windows 11 von der Zielpartition | Inventarliste, Bootprotokoll |
| A-2 | TPM 2.0 aktiv, Secure Boot aktiv, kein deaktivierter Schutz | Stichprobenprotokoll (5 Geräte) |
| A-3 | Gerät auf aktuellem Servicing-Stand (Feature Update + kumulierte Updates) | Update-Historie, Screenshot |
| A-4 | Anmeldung am Domain Controller, Benutzerprofil, Grund- und Fachanwendungen funktionsfähig | Testprotokoll je Gerät |
| A-5 | Netzwerk- und Druckerkonfiguration sowie Energiesparprofil gesetzt | Konfigurationsprotokoll |
| A-6 | Datenübernahme geprüft (Stichprobe) und Image in ≤ 60 min reproduzierbar | Testprotokoll, Zeitmessung |

**Abnahme:** schriftliche Abnahme durch die Projektleitung anhand der Kriterien; Nachweis in der Dokumentation.

### 5.3 Überarbeitete Zeittabelle (Vorschlag, Summe 47 h)

| Phase | Inhalt | Std |
|---|---|---|
| 0 — Anforderung & Kickoff | Stakeholder-Interviews, Soll-Anforderungen, Abnahmekriterien abstimmen | 4 |
| 1 — Planung & Analyse | HW-Tauglichkeitsprüfung (TPM/UEFI), Software-/Lizenzinventur, Netz-/PXE-Voraussetzungen, Deployment-Entwurf (Unattend), Testkonzept, Risikoanalyse | 6 |
| 2 — Pilot | Image-Erstellung, 2–3 Testgeräte, Feinabstimmung, Freigabe | 5 |
| 3 — Rollout | 5 Wellen à 5 Geräte, Support während des Rollouts, Rollback-Reserve | 15 |
| 4 — Test & Abnahme | Testdurchführung nach Testplan, Protokolle, Restfehler/Nacharbeit, Abnahmeprotokoll | 5 |
| 5 — Ausrollung Altgeräte | Inventarisierung, Datenträger-Löschung nach DIN 66399 / NIST SP 800-88, Löschprotokoll, Rückgabe | 4 |
| 6 — Dokumentation | Betriebshandbuch, Benutzer-/Übergabedoku, Störungsleitfaden, Projektbericht | 8 |
| | **Summe** | **47** |

> Puffer: die rund 15 % Differenz zu 40 h sind **explizite Reserve** für Pilot-Nacharbeit und Ausfälle — schreibe das als eigene Zeile "Reserve/Puffer: 7 h" in die Tabelle, dann ist die Rechnung auf Anhieb nachvollziehbar und die 3-h-Differenz erklärt.

**Anmerkung zur Anschlussfähigkeit:** 47 h entsprechen bei 40 h/Woche rund 1,2 Wochen. Das ist mit dem Betrieb vereinbar, wenn Rollout-Fenster außerhalb der Fachanwendungszeiten liegen — plane das explizit ein (z. B. abends, Wochenende oder Wartungsfenster je Welle).

### 5.4 Risiko-Register (Auswahl, in den Antrag übernehmen)

| Risiko | W/S | Gegenmaßnahme | Owner |
|---|---|---|---|
| Altgerät erfüllt TPM 2.0/Secure Boot/UEFI nicht | hoch/hoch | Vorabprüfung aller Geräte per Script; Entscheidungsliste Neuanschaffung statt Migration | Azubi + IT-Admin |
| Fehlende Treiber/Firmware für ein HW-Modell | mittel/mittel | Hersteller-Driverpaket vorab; jedes HW-Modell zuerst im Pilot | Azubi |
| PXE-/Netzwerkausfall während Rollout | mittel/hoch | Wellenplanung, Ersatzgerät-Pool, USB-Fallback mit gleichem Image | IT-Admin |
| Windows-11-Medium/Update-Stand veraltet | mittel/hoch | Aktuelles offizielles Medium, Servicing-Optionen, Pilot vor Voll-Rollout | Azubi |
| Datenverlust bei Übernahme | niedrig/hoch | Backup-/Restore-Test vor Rollout, Übernahme-Tabelle, OneDrive/Roaming Profile | Azubi + Fachbereich |
| Unsicherheit bei Lizenzdeckung (25 Geräte) | mittel/mittel | Inventur Software Assurance, Eskalation an Einkauf/Lizenzmanagement | Azubi |
| Restdaten auf Altgeräten (DSGVO) | mittel/hoch | Löschen nach DIN 66399 / NIST SP 800-88 mit Protokoll | Azubi |
| Benutzerwiderstand / Schulungsbedarf | mittel/mittel | Übergabekurzdoku, Ansprechpartner während der Erstwoche | Azubi |
| Zeitüberschreitung | mittel/hoch | Puffer, Pilot-Gate vor Welle 1, Status-Check pro Woche | Projektleitung |
| Hardwaretausch nach Abnahme | niedrig/mittel | Abnahmekriterien + Testprotokoll als Nachweisbasis | Projektleitung |

### 5.5 Weitere Punkte, die in den Antrag gehören

- **Kopf/Metadaten:** Unternehmen, Abteilung, Antragsteller, Projektleitung/Sponsor, Datum, Bearbeitungsstand.
- **Ausgangslage mit Zahlen:** Bootzeiten, Ticketvolumen, Supportkosten, Ausfallzeiten, Anteil der Geräte ohne TPM-2.0-taugliche Konfiguration. Ohne diese Zahlen bleibt "veraltet und langsam" eine Behauptung.
- **Ressourcen:** Arbeitszeit (47 h), Testgeräte, PXE-Server/Deploymentshare, Installationsmedium, Softwarelizenzen, Reserve-Leihgeräte, Verfügbarkeit der Rollout-Fenster.
- **Stakeholder-Tabelle:** Rolle, Person/Funktion, Erwartung, Beteiligung (Entscheider/Freigabe/Zustimmung/Information).
- **Werkzeuge/Technik:** PXE/TFTP, Unattend, WDS/MDT/Intune, AD/GPO, Treiberpaket, Testprotokoll-Vorlage.
- **Recht/Compliance:** DSGVO, interne IT-Richtlinie, Lizenzmodell, Löschkonzept DIN 66399 / NIST SP 800-88.
- **Wirtschaftlichkeit:** Aufwandsvergleich manuell vs. automatisiert (Stunden je 25 Geräte), eingesparte Folgekosten, vermiedene Ausfallzeit — mit offengelegter Annahme.
- **Kommunikation:** Benutzerinformation vorab, Service-Desk-Abstimmung, Statusbericht pro Welle, Eskalationsweg.

---

## 6. Themen, die du im Fachgespräch sicher beantworten können musst

Diese Fragen fallen erfahrungsgemäß; dein Antrag muss die Antworten bereits enthalten, weil im Gespräch nur **begründet nachgefragt** wird:

1. Warum ist Windows 11 auf den Altgeräten überhaupt installierbar — wie hast du TPM 2.0, Secure Boot und CPU-Unterstützung geprüft?
2. Warum 1,2 h pro Gerät? Worauf basiert die Schätzung, wie wurde sie gemessen?
3. Wie läuft das Deployment ab: PXE, Unattend, Treiberbereitstellung, Spezialisierung?
4. Wie verhindert du, dass eine Rollout-Welle ein Gerät "zerschießt", und wie rollst du zurück?
5. Welche Fehlerbilder hast du im Pilot tatsächlich gesehen, und wie wurden sie behoben?
6. Wie sicherst du die Datenübernahme ab, und wie ist der Restore getestet?
7. Wie werden die Altgeräte gelöscht, nach welchem Standard, wer kontrolliert das?
8. Wie weist du nach, dass die Lizenzierung für 25 Geräte gedeckt ist?
9. Wer nimmt ab, anhand welcher Kriterien, und wie wird die Abnahme dokumentiert?
10. Was war die größte Abweichung vom Plan, und wie hast du darauf reagiert?

Wenn du zu Frage 2, 5 oder 10 keine belastbare Antwort mit Projektdaten hast, fehlt dir der Nachweis — das ist genau der Punkt, an dem Facharbeiten durchfallen.

---

## 7. Nächste Schritte (genau 3)

1. **Szenario klären (Hardware-Neuanschaffung vs. In-Place-Migration) und den Antrag darauf neu aufsetzen** — inklusive messbarem Ziel, Abnahmekriterien A-1…A-6, Ressourcen, Rollen und Risiko-Register aus 5.3/5.4; Zeittabelle auf eine stimmige Summe bringen und den Puffer als eigene Zeile führen.
2. **Die zwei belastbaren Messwerte erheben, die dein Vorher/Nachher tragen**: (a) Ist-Deploymentzeit pro Gerät an 2–3 Stichproben messen und dokumentieren, (b) TPM-/UEFI-/CPU-Tauglichkeit aller 25 Altgeräte per Skript prüfen und die Entscheidungsliste "Hardware-tauglich / Neuanschaffung" erzeugen.
3. **Pilot auf 1–3 Geräten durchführen und daraus Testplan, Testprotokoll-Vorlage, Deployment-Ablauf und Rollback-Verfahren ableiten** — diese vier Artefakte sind dein Prüfungsnachweis; erst danach Rollout in Wellen.

---

## 8. Prüfhinweis und Annahmen

- **Gelesen wurde ausschließlich** `antrag-s3.md` (19 Zeilen, Inhalt vollständig). Keine IHK-Unterlagen, Prüfungsordnung, Bewertungsraster oder Vorlagen lagen vor; die formalen Kriterien in Abschnitt 2 sind daher allgemein gehalten und mit deiner Prüfstelle abzugleichen.
- **Eigene Berechnung** der Stundensumme (37 statt 40) und der Pro-Gerät-Werte (1,2 h / 2,4 min) — beide direkt aus der Tabelle des Antrags abgeleitet.
- **Technische Einordnung** (TPM 2.0, Secure Boot, PXE/Unattend, DIN 66399 / NIST SP 800-88, Wellen-Rollout, Update-Ringe) aus allgemeinem Fachwissen der Systemintegration; kein Standort- oder Firmenkontext lag vor, daher sind die Anforderungen als Prüfkatalog formuliert, den du gegen die tatsächliche Firmen-IT abgleichen musst.
- **Nicht verifizierbar ohne Firmenkontext:** Ist-Werte (Bootzeiten, Ticketvolumen, Hardwarebestand, Lizenzlage), Hardwaretauglichkeit der Altgeräte, tatsächliche Netzwerk-/PXE-Infrastruktur, Verfügbarkeit von Rollout-Fenstern. Diese Angaben musst du selbst erheben — sie sind die Grundlage der Messbarkeit in 5.1.
