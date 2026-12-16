# Projektantrag-Prüfung: "Zentrale Protokollierung" (Beispiel 4)

**Modus:** `/fisi-ihk` – Prüfung eines Projektantrags gegen die IHK-Vorgaben zu Leipzig
**Geprüfte Datei:** `examples/beispiel-4-projektantrag-logging.md`
**Maßstab:** `references/ihk-anforderungen.md` (V / V (soll) / P), `references/antragspruefung-leipzig.md` (P-A / P-H nach L-CL v2.0), `references/checklisten.md` (Abschnitt "Projektantrag (IHK)")
**Textbausteine:** wörtlich aus `research/L-CL-checkliste-textbausteine-v2.0.md` (Originalwortlaut geladen)

> **Hinweis vorab:** Die geprüfte Datei ist das **fiktive Lernbeispiel 4** des Skills, kein echter Antrag. Betrieb, Kunde, Personen, Zahlen und Zeitraum sind erfunden. Die Prüfung zeigt daher, *wie gut das Muster den Leipziger Prüfermaßstab trifft* – die Inhalte dürfen nicht als eigene Projektinhalte übernommen werden. Für einen echten Antrag gelten zusätzlich die offenen Punkte in Abschnitt 5.

---

## 1. Vorab-Einschätzung

**Mit Hinweisen** – kein P-A-Kriterium des Leipziger Katalogs trifft zu (Gegenstand in zwei Sätzen benennbar, Abgrenzung vorhanden, Phasenfolge vollständig und logisch, Summe 40 h im Rahmen); zwei P-H-Befunde (Abgrenzung ohne positive Bestandteil-Angabe, Mengengerüst ohne Logvolumen) und sieben E-Punkte sind vor Einreichung nachzuziehen.

*Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.*

---

## 2. Befundtabelle (Beanstandungskatalog L-CL, Feld für Feld)

| Nr | Feld | Befund | Stufe (P-A / P-H / E) | Textbaustein-Vorschlag |
|---|---|---|---|---|
| 1 | 1 Projektthema | Kein Befund. Der Titel nennt Zielart ("Konzeption und Einführung"), Gegenstand ("zentrale Protokollierung mit Alarmierung") und Umfeld ("für die Muster-Kanzlei GmbH") und deckt sich mit Abschnitt 4 und dem Zeitplan. | – | – |
| 2 | 2 Durchführungszeitraum | Kein Befund. 01.10.–12.11.2027 = 6 Kalenderwochen für 40 h (≈ 6,7 h/Woche); der Zeitraum liegt vollständig im Durchführungsfenster der Winterprüfung (01.10.–15.11.). | – | – |
| 3 | 3/4 Projektgegenstand | Kein Befund. In zwei Sätzen benennbar: ein zentraler Protokollserver, der Ereignisse der 6 Systeme sammelt, durchsuchbar macht und bei definierten Ereignissen alarmiert, samt Betriebs- und Kundendokumentation. Ergebnis ist kein Eigenschafts-, sondern ein Ergebnisbegriff. | – | – |
| 4 | 3/4 Abgrenzung | **Befund.** Es steht nur, was **nicht** Bestandteil ist (Hardware, Firewall-Regelwerk, SIEM-Korrelationen, Archivierung). Die positive Bestandteil-Angabe fehlt in der Abgrenzung selbst; sie ist nur indirekt aus Abschnitt 4 (Gegenstand) ableitbar. Katalogzeile: "Hinweis / Ablehnung" – hier **Hinweis**, weil der Gegenstand eindeutig benennbar und das Teilprojekt klar abgegrenzt ist; zur Ablehnung würde es erst kommen, wenn der Umfang des Bestandteils unbestimmt bliebe. | **P-H** (Hinweis, bei deutlichem Mangel Ablehnung) | *L-CL-Originalwortlaut:* „Stellen Sie innerhalb einer Abgrenzung heraus, was Bestandteil Ihres Teilprojektes soll." |
| 5 | 3/4 Projektumfeld | Kein Befund. Systemhaus mit 11 Mitarbeitenden, betreuende Kanzlei, künftige Nutzer (Administratoren, Kanzleileitung) und deren Bedarf (Betrieb, Berichte, Abnahme) sind benannt. | – | – |
| 6 | 3/4 Mengengerüst | **Befund.** Nutzer (24 Arbeitsplätze), Systeme (6), Störungsfälle (7/Monat) und Aufwand (ca. 50 min) sind beziffert – **Datenvolumen, Logvolumen und Ereignisse pro Tag fehlen**. Das Mengengerüst wird erst in der Phase "Detailplanung" (Z. 57) angekündigt, ist aber Voraussetzung für die zugesagte Wirtschaftlichkeit (Speicher-/Lizenzkosten) und für die Prüfbarkeit des Zielwerts "unter 60 Sekunden". | **P-H** | *L-CL-Originalwortlaut:* „Der Umfang/das Mengengerüst der zu verarbeitenden Daten ist nicht ersichtlich. Stellen Sie dies bitte deutlich innerhalb Ihrer Projektarbeit heraus." |
| 7 | 3/4 Intern oder extern | Kein Befund. Ausdrücklich als externes Kundenprojekt benannt; Kosten (interner Verrechnungssatz) und Nutzen (beim Kunden) sind getrennt dargestellt. | – | – |
| 8 | 3/4 Projektschnittstellen | Kein Befund. Technisch, personell und organisatorisch je benannt (Z. 27–31). | – | – |
| 9 | 3/4 Alternativbetrachtung | Kein Befund. Drei Kandidaten (Graylog, Elastic Stack, Windows Event Forwarding mit Bordmitteln), Kriterien, Entscheidung per Nutzwertanalyse; die bestehende Einzelauswertung ist begründet als ungenügend dargestellt. | – | – |
| 10 | 3/4 Wirtschaftlichkeit | Kein Befund. Kosten-Nutzen-Betrachtung, laufende Kosten, Amortisationsdauer, offengelegte Annahmen, qualitative Nutzen – in der Projektbeschreibung, nicht nur im Zeitplan. | – | – |
| 11 | 3/4 Benutzer-/Administratordoku | Kein Befund. Angekündigt in Phase "Übergabe" und in den Anlagen (Nr. 4). Verzicht ist nicht begründet – es liegt aber auch kein Verzicht vor. | – | – |
| 12 | 3/4 Testdokumentation | Kein Befund. Testfälle gegen die Kriterien aus Abschnitt 4, Testprotokoll als Phase und als Anlage. | – | – |
| 13 | 5 Gesamtaufwand | Kein Befund. 40 h = Rahmen 40 h, nicht überschritten. Weniger wäre kein Fehler; das Ausschöpfen ist Empfehlung, kein Mangel. | – | – |
| 14 | 5 Gliederung der Phasen | Kein Befund. Analyse → Konzept → Detailplanung → Umsetzung → Test/QS → Übergabe → Dokumentation → Puffer: alle Kernphasen vorhanden, Reihenfolge logisch, Aufgaben je Phase als Stichpunkte in der Tätigkeitsspalte. | – | – |
| 15 | 5 Phasensummen | Kein Befund. 5+7+3+11+5+3+4+2 = 40; die Summenzeile (Z. 63) nennt 40. Genau **eine** Gesamtsumme, keine "ODER"-Variante, keine zweite Summenzeile. | – | – |
| 16 | 5 Begrenzung Dokumentation 20 % | Entfällt (Beschluss Prüfungsausschuss 04.10.2021). Kein Mangel. Die 4 h Projektdokumentation sind zusätzlich unkritisch. | entfällt | – |
| 17 | 7 Smartphone/Tablet | Kein Befund. Beantragt sind nur eigener Laptop, Prüfungsmonitor/Beamer, PDF und ein vorab aufgezeichnetes Video. Kein mobiles Gerät. | – | – |
| 18 | 7 WLAN/Internet | Kein Befund. "kein Internetzugang vorausgesetzt", Demo als Aufzeichnung – die Anforderung ist vorab erfüllt. | – | – |
| 19 | Allgemein Rechtschreibung/Grammatik | Kein Befund. Keine Doppelpunkte, keine Zweifelssätze, keine "ODER"-Varianten, keine erkennbaren Tippfehler. | – | – |
| 20 | Allgemein Handreichung (L-149) | Kein Befund im Antrag. Kein Widerspruch zu Reihenfolge, Kunden- **und** Administratordokumentation, Präsentationsmitteln; der Hinweis gilt der späteren Projektdokumentation. | – | – |
| 21 | 3/4 Ist-Aufwand gegen Zielwert | **Befund (E).** Der quantitative Zielwert "mehr als 5 fehlgeschlagene Anmeldungen in 5 Minuten" bezieht sich auf **VPN-Anmeldungen** (Ist-Zustand Z. 19), aber die 6 Systeme sind laut Antrag 2 Windows-Server, 3 Linux-VMs und 1 Firewall (Z. 19). Ein VPN-Gateway ist als System **und** als technische Schnittstelle (Z. 29: nur WEF/Agent und Firewall-Syslog) nirgends benannt. Der Alarm ist damit am Ende nicht prüfbar. | E | – |
| 22 | 3/4 Begriffsgenauigkeit | **Befund (E).** "6 Server" (Z. 19) schließt eine Firewall ein; das Zielkriterium "Alle 6 Systeme liefern Logs" (Z. 37) bleibt stimmig, die Bezeichnung im Ist-Zustand ist jedoch ungenau. | E | – |
| 23 | 5 Zeitansatz Übergabe/Doku | **Befund (E).** 3 h "Übergabe" tragen Einweisung, Kunden- und Administratordokumentation (nach L-149 je bis 10 Seiten, eigener Teil) sowie Abnahmeprotokoll. Zusammen mit 4 h Projektdokumentation und 5 h Test sind 12 h (30 %) für Dokumentation, Test und Übergabe angesetzt – auffällig knapp, weil die Doku 50 % der Bewertung trägt. | E | – |
| 24 | 6 Anlagen | **Befund (E).** Kunden- und Administratordokumentation sind in der Anlagenliste (Nr. 4) mitgeführt. Nach L-149 sind beide ein **eigener Teil** der Projektdokumentation mit eigener Seitenzählung (je max. 10 Seiten), nicht Anlage des Textteils (max. 20 Seiten). Für den Antrag folgenlos, für die Projektdoku mit Verwechslungsgefahr. | E | – |
| 25 | 3/4 Sicherheit/QS-Werkzeuge | **Befund (E).** Versionskontrolle, Testwerkzeug und Alarmierungstest sind nicht benannt. Für FISI kein Katalogmangel, aber im Rasterpunkt "Standards/Normen/Qualitätssicherung" (2 P.) nützlich. | E | – |
| 26 | 3/4 Aufbewahrung/Löschung | **Befund (E).** Personenbezogene Logdaten sind nur über die Abstimmung mit dem Datenschutzbeauftragten adressiert, während "Archivierung nach Aufbewahrungsfristen" ausgeschlossen ist (Z. 25). Das Löschkonzept des zentralen Logs bleibt unberührt. | E | – |
| 27 | 2 Prüfungsrunde | **Befund (E).** Prüfungsrunde und Abgabetermin sind nicht benannt; maßgeblich ist der Genehmigungsbescheid. Der Beginn am 01.10.2027 ist der erste Tag des Durchführungsfensters – bei einem Bescheid erst am 30.09. bleibt keine Marge. | E | – |

**Kein P-A-Befund.** Damit kein Ablehnungsrisiko aus dem Katalog. Die beiden P-H-Befunde (Nr. 4, 6) sind die einzigen Punkte, die vor Einreichung zwingend nachzuziehen sind; sie wiegen im L-111-Raster schwer, weil Abgrenzung/Schnittstellen (3 P.) und Projektumfeld/Anforderungsanalyse (2 + 3 P.) bzw. Wirtschaftlichkeit (4 P.) direkt bewertet werden.

---

## 3. Rechenprüfung

**Skript:** `python3 scripts/check_antrag.py examples/beispiel-4-projektantrag-logging.md` → **Exit-Code 0**, kein Rechen- oder Rahmenbefund.

```
Profil: FISI, IHK zu Leipzig (FIAusbV 2020, Rahmen höchstens 40 h inkl. Dokumentation).
Gesamtaufwand: 40 h (Rahmen 40 h; weniger ist kein Fehler)

Befunde (Stufe nach references/antragspruefung-leipzig.md):
  [-] -: keine

Exit-Code 0: kein Rechen-/Rahmenbefund; kein Urteil über die Genehmigungsfähigkeit.
```

**Eigenhändig nachgerechnet** (das Skript führt die Phasen in Markdown-Tabellen in der Tabellenauswertung, nicht in der Phasenliste zusammen):

| Phase | h | Prüfung |
|---|---|---|
| Analyse | 5 | – |
| Konzept | 7 | – |
| Detailplanung | 3 | – |
| Umsetzung | 11 | – |
| Test und Qualitätssicherung | 5 | – |
| Übergabe | 3 | – |
| Projektdokumentation | 4 | – |
| Puffer | 2 | – |
| **Summe** | **40** | 5+7+3+11+5+3+4+2 = 40 ✔ |
| Kernphasen ohne Puffer | 38 | + 2 h Puffer = 40 ✔ |
| Doku/Test/Übergabe | 12 | 30 % – die 20-%-Begrenzung entfällt ohnehin |

- **Rahmen:** 40 h ≤ 40 h (VO § 20, Dokumentation eingeschlossen) → kein P-A.
- **Eindeutigkeit:** genau eine Gesamtsumme, kein "ODER", keine zweite Summenzeile → kein Befund.
- **Puffer:** 2 h sind als benannte Position **im** Rahmen enthalten, nicht zusätzlich. Empfehlung (E) aus `antragspruefung-leipzig.md`, "Zeitplan und Puffer", ist damit erfüllt.
- **Terminlage:** 01.10.–12.11.2027 liegt vollständig im Winterfenster (Durchführung 01.10.–15.11., Doku-Abgabe ca. Mitte November). Der Start am ersten Tag des Fensters setzt einen Bescheid bis 30.09. voraus (s. Befund Nr. 27).
- **Exit-Code 0 ist kein "bestanden".** Das Skript prüft Summen, Rahmen, Themenabdeckung, Präsentationsmittel und Text-Hygiene – nicht Verständlichkeit, Abgrenzungstiefe oder Quellenlage. Die Befunde Nr. 4, 6 und 21–27 stammen aus der inhaltlichen Prüfung, nicht aus dem Skript.

---

## 4. Konkrete Überarbeitung

**Keine P-A-Befunde** – daher ist kein Ablehnungsgrund abzuarbeiten. Nachzuziehen sind die zwei P-H-Punkte, mit Platzhaltern statt erfundener Werte:

**P-H Nr. 4 – Abgrenzung um die positive Bestandteil-Angabe ergänzen (Z. 25):**

> **Projektabgrenzung.** Zum Projekt gehören: Aufbau und Betrieb eines zentralen Protokollervers für die 6 Systeme der Kanzlei, Anbindung dieser Systeme, Suchfunktion, Alarmierung nach [[OFFEN: Anzahl] definierten Alarmmustern], Auswertung der VPN-Anmeldeereignisse sowie Betriebs-, Kunden- und Administratordokumentation.
> Nicht Bestandteil sind: Beschaffung neuer Hardware, Umbau der Firewall-Regeln, Einführung eines SIEM mit Korrelationsregeln, Archivierung nach Aufbewahrungsfristen.
> Schnittstelle zu den nicht enthaltenen Themen: [[OFFEN: z. B. Das zentrale Protokollformat ist so gewählt, dass eine spätere SIEM-Einführung darauf aufsetzen kann / keine Schnittstelle, da unabhängige Projekte – bitte im Betrieb klären und begründen.]]

**P-H Nr. 6 – Mengengerüst ergänzen (Z. 19/57):**

> Die Kanzlei betreibt 6 Systeme (2 Windows-Server mit Active Directory und Dateidienst, 3 Linux-VMs, 1 Firewall) für 24 Arbeitsplätze. Das zu verarbeitende Logvolumen beträgt ca. [[OFFEN: Größenordnung, z. B. X GB/Tag über die 6 Systeme, geschätzt aus …]] bzw. [[OFFEN: Anzahl Ereignisse pro Tag]]. Ziel: Verzögerung bis zur Suchbarkeit unter 60 Sekunden bei diesem Volumen.

**E-Punkte, die ohne Aufwand mit erledigt sind:**

- VPN als System **und** als technische Schnittstelle aufnehmen (Nr. 21) – sonst ist das Alarmkriterium nicht testbar.
- "6 Server" → "2 Windows-Server, 3 Linux-VMs, 1 Firewall (6 Systeme)" (Nr. 22).
- Übergabe von 3 h auf 4–5 h anheben und aus dem Puffer oder der Umsetzung umverteilen (Nr. 23).
- Kunden-/Administratordoku im Antrag als **eigener Doku-Teil** kennzeichnen, nicht als Anlage (Nr. 24).
- Lösch-/Aufbewahrungsregel für das zentrale Log in einem Satz benennen (Nr. 26).

---

## 5. Offene Punkte

1. **Portal-Feldliste (NV).** Die verbindliche Feldliste des Antragsformulars im Azubi-Infocenter ist nicht einsehbar; die Gliederung 1–7 folgt der Prüfer-Checkliste und zwei echten Anträgen. Bitte die Feldliste aus dem Portal übernehmen und die Reihenfolge abgleichen.
2. **Neuere oder abweichende IHK-Vorgaben.** Der Referenzstand ist 23.10.2026 (L-149 vom 07.08.2026). Gibt es ein aktuelleres Merkblatt, einen Genehmigungsbescheid oder betriebliche Vorgaben, die von dieser Referenz abweichen? Genehmigungsbescheid > aktuelles Merkblatt > Referenzdatei.
3. **Jahreszuordnung der Fristen.** Die Terminkette (L-TK) trägt keine Jahreszahlen; die Zuordnung 01.10.–12.11.2027 zur Winterprüfung 2027/2028 ist daher eine **Annahme** aus dem Musterdatum. Für einen echten Antrag die Fristen der aktuellen Prüfungssaison übernehmen.
4. **Bisherige IHK-Hinweise.** Gab es zu einem früheren Antragsversuch Hinweise der Prüfer? Ein „3. fehlerhafter Projektantrag" führt zur Genehmigung mit Auflage; die Zählweise ist nicht belegt – im Zweifel bei der IHK nachfragen.
5. **Projektakte.** Bisher ist keine `projektakte.md` vorhanden. Für eine einmalige Prüfung wurde sie nicht angelegt; bei längerer Begleitung (Antrag → Projektdoku → Fachgespräch) ist sie der sinnvolle nächste Schritt – Vorlage `templates/projektakte.md`, im Arbeitsverzeichnis, nicht im Skill-Ordner.
6. **KI-Einsatz bei der späteren Projektdokumentation.** Nach L-KI (V, Stand März 2026) ist KI-Nutzung bei Prüfungsleistungen erlaubt, muss aber an jeder Einsatzstelle mit Bezugsquelle und Verwendungsdatum ausgewiesen und im Literaturverzeichnis als "Hilfsmittel" geführt werden. Für diesen reinen Prüf-/Rechenlauf ist das nicht einschlägig – für Formulierungshilfen an der Doku später schon.
7. **Fachgesprächsrisiken.** Am angreifbarsten sind: die zugesagte Amortisationsrechnung ohne jede Größenordnung (4 Rasterpunkte), die Zielwerte ohne Logvolumen und ohne VPN-Quelle, der Variantenvergleich ohne dokumentierte Gewichtung (3 Punkte) sowie der knappe Übergabe- und Dokumentationsansatz.

---

*Prüfung durchgeführt im Modus `/fisi-ihk` nach `references/modi.md`. Die inhaltliche Prüfung wurde zusätzlich durch einen unabhängigen, frisch gestarteten Prüfdurchgang bestätigt (Sicht auf den Antrag ohne Begründung des Erstprüfers, Maßstab `references/antragspruefung-leipzig.md`). Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.*
