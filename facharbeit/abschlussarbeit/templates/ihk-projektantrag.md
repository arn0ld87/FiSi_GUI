# Projektantrag – betriebliche Projektarbeit FISI

> Die verbindlichen Felder und Zeichenbegrenzungen gibt das Antragsformular bzw. Online-Portal der IHK vor (siehe `references/ihk-anforderungen.md`). Diese Vorlage folgt der Feldreihenfolge, die sich aus der Prüfer-Checkliste der IHK zu Leipzig ergibt (`references/antragspruefung-leipzig.md`, Status NV bis zum Abgleich mit dem Portal). Zum Vorschreiben und Prüfen; Feldnamen bei Abweichung an das Portal anpassen. Ein Beispiel: `examples/beispiel-4-projektantrag-logging.md`.

## 1. Thema der Projektarbeit

[[OFFEN: Titel mit Problem/Ziel und Umfeld, z. B. „Konzeption und Einführung einer … für …“. Der Titel muss zu Ziel und Zeitplan passen.]]

## 2. Geplanter Durchführungszeitraum

Beginn: [[OFFEN: Datum, erst nach Genehmigung]] · Ende: [[OFFEN: Datum]]

[[PRÜFEN: Passen Zeitraum und Stundenumfang zusammen (Urlaub, Termine des Kunden, Wartungsfenster)?]]

## 3. Ausgangssituation

### 3.1 Unternehmensumfeld und Projektart

[[OFFEN: Ausbildungsbetrieb, Auftraggeber (Name anonymisiert, falls nötig), Branche. Internes oder externes Projekt? Davon hängt die Wirtschaftlichkeitsrechnung ab.]]

### 3.2 Ist-Zustand und Problem

[[OFFEN: Systeme, Mengengerüst (Nutzer, Geräte, Server, Datenvolumen), Probleme mit Zahlen (Ausfälle, Zeitaufwand, Risiken). Künftige Nutzer und ihre Anforderungen nennen.]]

### 3.3 Abgrenzung

Zum Projekt gehört: [[OFFEN]]

Nicht Bestandteil ist: [[OFFEN: bei Teilprojekten ausdrücklich auflisten]]

### 3.4 Schnittstellen

- Personell: [[OFFEN: Rollen, nicht Namen]]
- Technisch: [[OFFEN: Systeme, Dienste, Zugänge]]
- Organisatorisch: [[OFFEN: Freigaben, Wartungsfenster, Fristen]]

## 4. Projektziel

### 4.1 Projektgegenstand

[[OFFEN: In zwei Sätzen: Was existiert am Ende, wer nutzt es? Auch konzeptionell präzise, wenn Details noch offen sind.]]

### 4.2 Quantitative Ziele (Ausgangswert → Zielwert)

[[OFFEN: z. B. „Suchaufwand von ca. X min auf unter Y min“; „Wiederherstellung innerhalb von N h nachgewiesen“]]

### 4.3 Qualitative Ziele

[[OFFEN: z. B. Nachvollziehbarkeit, Reproduzierbarkeit, Verständlichkeit der Kundendokumentation]]

### 4.4 Alternativen

[[OFFEN: Mindestens zwei Wege oder Produkte und die Kriterien des Vergleichs. Warum genügt eine vorhandene Lösung nicht? Ist eine Lösung vorgegeben, die Begründung nennen (Kundenvorgabe, vorhandene Toolchain) und den Vergleich auf Umsetzungsvarianten richten.]]

### 4.5 Wirtschaftlichkeit

[[OFFEN: Kosten-Nutzen-Betrachtung / Amortisation ankündigen: Projektkosten, laufende Kosten, eingesparte Zeit, Annahmen]]

### 4.6 Sicherheit und Datenschutz

[[OFFEN: kurz und konkret, soweit relevant]]

## 5. Projektphasen mit Zeitplanung

Die Summe darf den Stundenrahmen aus `references/ihk-anforderungen.md` nicht überschreiten und gilt einschließlich Puffer und Dokumentation. Eine eindeutige Gesamtsumme angeben, keine „oder“-Varianten.

| Phase | Tätigkeiten | Stunden |
|---|---|---|
| Analyse | Ist-Aufnahme, Anforderungen, Abnahmekriterien | [[OFFEN]] |
| Konzept | Alternativen, Nutzwertanalyse, Wirtschaftlichkeit, Entscheidung | [[OFFEN]] |
| Detailplanung | Architektur, Mengengerüst, Testplan | [[OFFEN]] |
| Umsetzung | … | [[OFFEN]] |
| Test und Qualitätssicherung | Testfälle, Testprotokoll, Fehlerbehebung | [[OFFEN]] |
| Übergabe | Einweisung, Kunden-/Administratordokumentation, Abnahme | [[OFFEN]] |
| Projektdokumentation | Textteil, Anlagen, Soll-Ist-Vergleich | [[OFFEN]] |
| Puffer | benannte Reserve innerhalb des Rahmens | [[OFFEN]] |
| **Summe** | | **[[OFFEN: höchstens Stundenrahmen]]** |

Prüfen mit `python3 scripts/check_antrag.py <datei>` (Summen, Rahmen, Pufferzeile).

## 6. Anlagen

[[OFFEN: Welche Anlagen entstehen und was sie belegen: Testprotokoll, Netzplan/Architektur, Nutzwertanalyse, Kostenrechnung, Kunden- und Administratordokumentation, Abnahmeprotokoll. Feld nicht leer lassen.]]

## 7. Präsentationsmittel

[[OFFEN: Laptop des Prüflings, Beamer/Monitor der Prüfung, Handout. Kein Internet/WLAN und keine Smartphones einplanen; Demos vorab aufzeichnen.]]

## 8. Hinweis auf Eigenleistung

[[OFFEN: Was macht der Prüfling selbst, was Dritte (Kollegen, Dienstleister)? Falls das Portal dieses Feld nicht hat, in Abschnitt 3 aufnehmen.]]

---
**Selbstcheck vor Einreichung:** `references/checklisten.md` → „Projektantrag“, danach `check_antrag.py` und `/fisi-ihk`. Antrag laut lesen oder gegenlesen lassen: Rechtschreibung ist ein eigener Prüfpunkt.
