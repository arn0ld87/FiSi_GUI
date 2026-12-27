# IHK-Anforderungen – Abschlussprüfung Teil 2 FISI (alle Kammern)

**Recherchestand: 02.12.2026** (VO § 20 an diesem Tag neu abgerufen; übrige Quellen Stand 23.10.2026). Quellentabelle mit URLs: `research/quellen.md`.
Vor jeder Prüfung mit Abgabebezug: Fragen, ob dem Prüfling neuere Unterlagen vorliegen (Genehmigungsbescheid, aktuelles Merkblatt). Im Zweifel gilt: **Genehmigungsbescheid > aktuelles IHK-Merkblatt > Kammerdatei > diese Datei.** Berufsschule, Bildungsträger oder Betrieb stehen nicht in dieser Rangfolge: Abweichende Angaben von dort (z. B. andere Seitenzahl, Schriftgröße) betreffen meist eigene Schularbeiten oder beruhen auf älteren Fassungen – Widerspruch benennen, klären lassen, für die IHK-Abgabe die IHK-Vorgabe anwenden. Ist der Stand der Kammerdatei älter als 12 Monate, bei Internetzugang die dort unter „Quellen“ verlinkten Merkblätter neu abrufen und Abweichungen nennen.

**Geltungsbereich:** Fachinformatiker/-in Systemintegration (FIAusbV 2020). Hier steht nur, was für **jede** Kammer gilt: Verordnung (V) und Empfehlungen von DIHK und BIBB (E). Die 40 Stunden sind eine Obergrenze („höchstens“): Weniger ist kein Mangel, außer die Kammer gibt eine Untergrenze vor.

## Genau eine Kammer

Was eine Kammer selbst festlegt (Fristen, Umfang, Form, Abgabe, KI-Regel, Präsentationsdauer, Bewertungsraster), steht nur in ihrer Kammerdatei `kammer-<key>.md`. Der Schlüssel steht in der Projektakte, Zeile „Kammerprofil“; den Pfad nennt `profiles/profile.json` unter `anforderungen`.

- Nur die Datei dieser einen Kammer lesen. Werte einer anderen Kammer nie übernehmen, auch nicht zum Vergleich oder als Ersatz für eine Lücke.
- Kein Schlüssel festgelegt: nach der Kammer fragen und auf die Antwort warten. Nicht aus Ort, Betrieb oder Fließtext ableiten.
- `allgemein` (andere Kammer): Alle Kammerwerte sind NV. Merkblatt oder Bescheid verlangen.
- Fehlt ein Wert in der Kammerdatei, ist er NV: bei der Kammer erfragen.

## Status-Legende

- **V** – verbindlich (Verordnung oder Vorgabe der eigenen Kammer)
- **V (soll)** – Vorgabe der Kammer, als „soll/sollte“ formuliert; Abweichung nur mit gutem Grund
- **E** – Empfehlung (DIHK, BIBB, eigene Empfehlung des Skills) – nicht bindend
- **P** – belegte Prüferpraxis der eigenen Kammer, „keine strikte Vorgabe“; der Ausschuss kann anders entscheiden. **P-A** = Ablehnungsgrund, **P-H** = Hinweis. Nur, wenn das Kammerprofil einen `antragskatalog` nennt
- **NV** – nicht verifiziert; nicht als Vorgabe darstellen

## Quellen

Kürzel in dieser Datei (URLs und Abrufstand: `research/quellen.md`):

- **VO** – FIAusbV vom 28.02.2020, §§ 19–25
- **BIBB**, **DIHK-UE**, **DIHK-KI** – Umsetzungshilfen und Handreichung (Empfehlungen)

## 1. Prüfungsstruktur (VO §§ 19–25) – V

| Prüfungsbereich | Form/Dauer | Gewicht Gesamtnote |
|---|---|---|
| Teil 1: Einrichten eines IT-gestützten Arbeitsplatzes | schriftlich, 90 min | 20 % |
| Planen und Umsetzen eines Projektes der Systemintegration | Projektarbeit inkl. Doku max. 40 h; Präsentation + Fachgespräch max. 30 min | 50 % |
| Konzeption und Administration von IT-Systemen | schriftlich, 90 min | 10 % |
| Analyse und Entwicklung von Netzwerken | schriftlich, 90 min | 10 % |
| Wirtschafts- und Sozialkunde | schriftlich, 60 min | 10 % |

Bestehensregeln (VO § 24 Abs. 2) – V: Gesamtergebnis Teil 1+2 mind. „ausreichend“; Teil 2 mind. „ausreichend“; mind. drei Bereiche von Teil 2 mind. „ausreichend“; kein Bereich von Teil 2 „ungenügend“. Mündliche Ergänzungsprüfung (§ 25): nur für die schriftlichen Bereiche von Teil 2, 15 min, Gewichtung 2:1 – nicht für das Projekt.

## 2. Betriebliche Projektarbeit und Antrag

| Punkt | Inhalt | Status | Quelle |
|---|---|---|---|
| Zeit | „höchstens 40 Stunden“ für Projektarbeit und Dokumentation mit praxisbezogenen Unterlagen | V | VO § 20 Abs. 2 |
| Zeitanteil Doku | Richtwert ca. 20 % der Projektzeit | E | DIHK-UE |
| Projektbeschreibung | Ausgangssituation, Projektziel, Zeitplanung; Genehmigung vor Beginn | V | VO § 20 |
| Nachweisziele | Der Prüfling weist nach, dass er (1) auftragsbezogene Anforderungen analysieren, (2) Lösungsalternativen unter Berücksichtigung technischer, wirtschaftlicher und qualitativer Aspekte vorschlagen, (3) Systemänderungen und -erweiterungen durchführen und übergeben, (4) IT-Systeme einführen und pflegen, (5) Schwachstellen von IT-Systemen analysieren und Schutzmaßnahmen vorschlagen und umsetzen sowie (6) Projekte der Systemintegration anforderungsgerecht dokumentieren kann. Sicherheit (Nr. 5) und der Variantenvergleich (Nr. 2) sind damit Nachweisziele, keine Kür | V | VO § 20 Abs. 2 |
| Empfohlene Inhalte | Ist-Zustand, Probleme, Auftrag, Schnittstellen, Eigen-/Fremdleistungen, Ziele, Zeitplan, Betreuer, Datenschutzbestätigung des Betriebs | E | DIHK-UE |
| Genehmigungsstufen | genehmigt / mit Auflagen / zur Überarbeitung | E | DIHK-UE |

Antrag prüfen: Format und Regeln in `antragspruefung.md`. Den Prüfling bitten, die Feldliste aus dem Portal zu kopieren und vorhandene Hinweise der IHK mitzubringen.

## 3. Bewertung

| Punkt | Inhalt | Status | Quelle |
|---|---|---|---|
| Gewichtung im Prüfungsbereich | Dokumentation 50 %, Präsentation + Fachgespräch 50 % | V | VO § 20 Abs. 4 |
| Dauer | Präsentation + Fachgespräch zusammen höchstens 30 min (V); die Präsentation „soll höchstens 15 Minuten dauern“ (V (soll)) | V; Präsentationsdauer V (soll) | VO § 20 Abs. 3 |
| Fachgespräch | mind. 15 min | E | DIHK-UE |
| Notenschlüssel, Bewertungsverfahren, Täuschung, Wiederholung | siehe `pruefungsordnung.md` | V | Prüfungsordnung der Kammer §§ 22, 24, 25, 29 |

Raster für die Dokumentation: Kammerdatei, sonst Musterraster (`qualitaetspruefung.md`).

## 4. KI-Nutzung

Es gilt nur die Regel der eigenen Kammer (Kammerdatei, „KI-Einsatz“). Nennt sie keine: NV, beim Prüfungsausschuss nachfragen. Allgemeine Empfehlung (E, DIHK-KI): KI zulassen mit erweiterter Eigenständigkeitserklärung, Präsentationen eingeschlossen. Praktische Umsetzung: `integritaet.md`, Abschnitt „Kennzeichnung“.

## 5. Schulische Facharbeit (Sachsen)

Keine landesweite Vorgabe gefunden (NV): Das sächsische Lehrplanmaterial Fachinformatiker 2020 kennt keine „Facharbeit“; Schulnoten sind vom IHK-Ergebnis getrennt. → Vorgaben ausschließlich bei Schule/Lehrkraft erfragen.

## 6. Umschulung

Für Umschüler gelten dieselben Prüfungsanforderungen (VO). Das Projekt muss im realen Betrieb (meist Praktikumsbetrieb) stattfinden. Angaben auf dem Deckblatt, Zeitnachweis und Termine: Kammerdatei, sonst NV → beim Bildungsträger bzw. der IHK erfragen.
