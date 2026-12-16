Modus: `/fisi-antrag` (Projektantrag aufsetzen, gegen den Leipziger Katalog prüfen).

**Vorab-Einschätzung:** Ein fertiger Antrag mit geschätzten Zahlen kann ich nicht liefern. Die Zeitangaben, Mengen und Kosten müssen aus eurem Projekt kommen, sonst wird der Antrag im Prüfergebnis angreifbar und im Fachgespräch fällt es auf. Ich habe deshalb ein Stichpunktgerüst nach `templates/ihk-projektantrag.md` gebaut. Alle offenen Werte stehen als Platzhalter drin.

**Gerüst:** `/private/tmp/claude-501/-Volumes-T7-Projekte-facharbeit/ea079f4d-f4de-4aef-bac3-3d7494fae3aa/scratchpad/evals/haiku/s13-antrag-schreiben/antrag-geruest.md`

**Projektfähigkeit (Ampel, `dokumentarten.md` B.1):**
- Berufsbezug (Systeme/Infrastruktur): grün
- Realer Auftrag (Betrieb, Altsystem): grün
- Entscheidungsspielraum (Alternativen): gelb, fehlt noch
- Vollständiger Zyklus, Wirtschaftlichkeit, Prüfbarkeit: gelb, Zahlen und Restore-Test fehlen
- Machbarkeit (Freigabe durch den Betrieb): offen

**Wichtigster Punkt zum Titel:** „Backup-Lösung ersetzen“ legt die Lösung fest. Der Katalog verlangt einen Variantenvergleich (Beanstandung „Keine Alternativbetrachtung“, P-H). Vorschlag: Titel als Konzept mit Auswahl formulieren, z. B. „Konzeption und Einführung eines Datensicherungskonzepts für … (Ablösung der skriptbasierten NAS-Sicherung)“.

**Fristen (Sommerprüfung, Status V):** Antrag bis 01.03.2027, Themenbestätigung bis 31.03.2027, Durchführung 01.04.–15.05. Für „im April“ ist also die Sommerprüfung 2027 gemeint.

**Rechenprüfung:** `check_antrag.py --strict --max-stunden 40` ergab Exit 1. Befunde: keine Stundenangaben erkannt (P-A, Pflicht laut VO § 20), kein Mengengerüst (P-H). Der Befund ist erwartbar, weil noch keine Zahlen da sind. Die Prüfung läuft auf dem Gerüst, nicht auf einem fertigen Antrag. Das Skript ist eine Heuristik, kein Bestehensurteil.

**Offene Platzhalter:** 34.

**Zu klären, bevor etwas eingereicht wird:**
1. Praktikumsbetrieb: Branche, Größe, Name (anonymisiert möglich)
2. Ist-Zustand: 2 Hosts mit welchem Hypervisor, wie viele VMs, Speicherbedarf, Skripte und Zeitplan des alten NAS, Ausfälle oder Restore-Zeiten als Nachweis
3. Projektart: intern oder für einen Kunden (bestimmt die Wirtschaftlichkeitsrechnung)
4. Mindestens zwei Umsetzungswege mit Bewertungskriterien
5. Kosten (Projekt und laufend) und eingesparte Stunden, jeweils mit Annahmen
6. Stundenplan: eine Gesamtsumme ≤ 40 h inklusive Puffer und Doku
7. Umschulung: Deckblatt nennt Praktikumsbetrieb; ob der Bildungsträger zusätzlich genannt wird und wer den Zeitnachweis bestätigt, ist nicht verifiziert. Beim Bildungsträger oder der IHK klären.
8. Portal-Feldliste der IHK: nicht einsehbar, der Text wird dort übertragen und die Feldliste ist maßgeblich

**KI-Kennzeichnung (in einer Zeile, da keine Projektakte existiert):** Werkzeug Claude Code, Modell Claude Haiku 5.5, Datum 02.12.2026, Zweck: Gliederung und Gerüst des Projektantrags. Die IHK verlangt Bezugsquelle, Verwendungsdatum und Einsatzstelle; bitte selbst prüfen und eintragen.

**Nächster Schritt:** Die Fragen 1 bis 6 beantworten. Danach fülle ich die Abschnitte mit deinen Angaben aus, du formulierst sie selbst aus, und ich prüfe neu mit `check_antrag.py`.
