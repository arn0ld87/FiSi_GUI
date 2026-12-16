# Prüfbericht: Projektantrag (FISI, IHK zu Leipzig)

**Modus:** `/fisi-ihk` → Antrag
**Geprüfte Datei:** `tests/fixtures/antrag-listenformat-fehler.md`
**Geprüfter Prüfungstermin:** Winterprüfung 2027 (Präsentation/Fachgespräch Januar–Februar 2027)
**Prüfmaßstab:** VO FIAusbV 2020 §§ 19–25 (V), IHK-Leipzig-Merkblatt MB 04-111 (V), MB 04-149 (V), MB 04-21 Termin-kette (V), Prüfer-Checkliste L-CL v2.0 (P), Checkliste `checklisten.md`
**Mechanische Prüfung:** `python3 scripts/check_antrag.py tests/fixtures/antrag-listenformat-fehler.md` → Exit-Code 1

> **Hinweis vorab:** Das ist eine *Simulation zur Vorbereitung* – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose. Der geprüfte Text ist ausdrücklich eine **fiktive Testfixture** (laut eigenem Kopf: Namen und Zahlen erfunden). Die Prüfung des Kriteriums „reales betriebliches Projekt" (V, L-FISI) ist an diesem Text deshalb nicht durchführbar – sie gilt für deinen echten Antrag.

---

## 1. Vorab-Einschätzung

**Ablehnungsrisiko** – ein Ablehnungsgrund (P-A: unlogische Phasenlogik) plus 13 Hinweise (P-H).

Nach Umsetzung der unten genannten Überarbeitung: **mit Hinweisen**, also voraussichtlich genehmigungsfähig.

Begründung: Der Projektgegenstand ist benennbar, der Aufwand bleibt im Rahmen (40 h ≤ 40 h), der Antrag ist also im Kern tragfähig. Er scheitert derzeit an der Reihenfolge der Phasen (Soll-Konzept *vor* Variantenvergleich und Entscheidungsfindung) und an einem fehlenden Übergabe-/Abnahmeschritt – beides Kriterien, die die Leipziger Prüfer als Ablehnungsgrund führen.

---

## 2. Befunde

**Stufen:** `P-A` = Ablehnungsgrund · `P-H` = Hinweis (Antrag kann genehmigt werden, Hinweis ist in der Projektarbeit umzusetzen) · `E` = Empfehlung ohne Katalogeintrag.

Textbausteine sind im **Originalwortlaut aus L-CL v2.0** zitiert (`research/L-CL-checkliste-textbausteine-v2.0.md`); je Zeile steht die zum Feld passende Passage.

| Nr | Feld | Befund | Stufe | Textbaustein-Vorschlag |
|---|---|---|---|---|
| 1 | 5 Zeitplanung – Phasenlogik (Z31 ff.) | `Erstellung eines Soll-Konzepts (3 h)` steht **vor** `Vergleich geeigneter Virtualisierungslösungen (2 h)` und `Wirtschaftlichkeitsanalyse und Entscheidungsfindung (2 h)`. Zusätzlich fehlt eine Aufgabe für **Übergabe/Abnahme**. Das ist genau das Beispiel aus der Entscheidungshilfe („Soll-Konzept vor Variantenvergleich und Entscheidung") plus eine fehlende Kernphase. | **P-A** | „Die Gliederung ist unlogisch: xxx" / „Zur Umgestaltung dieser Zeitplanung orientieren Sie sich vorzugsweise an den Phasen des Software-Lebenszyklus und schlüsseln jeweils die voraussichtlichen Aufgaben in Stichpunkten auf." |
| 2 | 5 Zeitplanung – Phasensumme (Z28) | Phase `Projektplanungsphase – 12 Stunden`, die Teilaufgaben ergeben **11 h** (1+3+3+2+2). Abweichung 1 h. | **P-H** | „Die Summe der von Ihnen geschätzten Aufwände ist falsch berechnet." |
| 3 | 5 Zeitplanung – Gesamtsumme (Z49–Z53) | Zwei Gesamtsummen (35 h / 40 h) mit `ODER` dazwischen. Ein Antrag braucht **eine** Summe. | **E** | kein Baustein (nicht im Katalog) → Empfehlung: eine Gesamtsumme, Variante streichen |
| 4 | 3/4 – Projektschnittstellen | Keine Schnittstellen betrachtet (technisch, personell, organisatorisch); beim Teilprojekt fehlt die Schnittstelle zu den übrigen Teilprojekten. Nur `Abstimmung mit dem Projektleiter` genannt. | **P-H** | „Ihrem Antrag kann keine geplante Betrachtung der Projektschnittstellen (technisch, personell, organisatorisch) entnommen werden. Bitte berücksichtigen Sie dies in Ihrer Projektarbeit." / „Ebenso müssen Sie eine Betrachtung der Projektschnittstellen (technisch, personell, organisatorisch) durchführen und einbeziehen." |
| 5 | 3/4 – Testdokumentation | Tests *sind* im Zeitplan (Funktionstest, Rechtevergabe), aber **Testprotokolle/Testdokumentation sind nicht angekündigt** und nicht mit Zeit hinterlegt. | **P-H** | „Bitte achten Sie auch auf die Dokumentation der Testergebnisse." |
| 6 | 3/4 – Benutzer-/Administratorendokumentation | Keine kundenorientierte bzw. Admin-Dokumentation angekündigt, keine Zeit eingeplant – obwohl zentrale Benutzerverwaltung die Zielgruppe direkt betrifft. | **P-H** | „Es wird die kundenorientierte Dokumentation des Projektgegenstandes erwartet. Diese schließt eine [Endbenutzerdokumentation | Administratorendokumentation | technische Dokumentation] ein. Sollte die [Endbenutzerdokumentation | Administratorendokumentation] bei Ihrem Projekt nicht notwendig sein, begründen Sie dieses bitte in der Projektdokumentation." / „Bitte ergänzen Sie die Dokumentationen im Antrag und planen Sie Zeit für die Erstellung ein." |
| 7 | 3/4 – intern / extern | Nicht ersichtlich, ob **Beispiel-IT GmbH** (Systemhaus) oder **Musterhalle GmbH** Auftraggeber ist – und wessen Serverumgebung „veraltet" ist. Davon hängt die Plausibilität der Wirtschaftlichkeitsrechnung ab. | **P-H** | „Leider ist aus Ihrem Antrag nicht ersichtlich, ob es sich um ein internes oder externes Projekt handelt. Bitte gehen Sie innerhalb Ihrer Projektarbeit darauf ein, um die Plausibilität Ihrer Wirtschaftlichkeitsbetrachtung nachvollziehbar zu gestalten." |
| 8 | 3/4 – Projektumfeld / Mengengerüst | Keine Zahlen: Nutzerzahl, VMs, Server, Datenvolumen, Standorte. Künftige Nutzer und ihre Anforderungen sind nicht benannt („Es fehlt eine zentrale Benutzerverwaltung" ist keine Anforderung). | **P-H** (Katalogzeile „Hinweis / Ablehnung"; hier Hinweis, weil Umfeld und Beteiligte benannt sind) | „Betrachten Sie die künftigen Nutzer und deren Anforderungen." / „Der Umfang/das Mengengerüst der zu verarbeitenden Daten ist nicht ersichtlich. Stellen Sie dies bitte deutlich innerhalb Ihrer Projektarbeit heraus." |
| 9 | 4 – Projektgegenstand / Ziel | Ergebnis ist benennbar (virtualisierte Serverumgebung mit zentraler Benutzer- und Rechteverwaltung), das Ziel bleibt aber eine Eigenschaftsliste („stabil, skalierbar, wirtschaftlich sinnvoll", „hohe Ausfallsicherheit", „geringer Administrationsaufwand") ohne messbaren Zielwert. Nach Entscheidungshilfe: benennbares Ergebnis → **Hinweis**, nicht Ablehnung. | **P-H** | „Bitte präzisieren Sie den Projektgegenstand: xxx" |
| 10 | 3/4 – Wirtschaftlichkeit | Nur im Zeitplan genannt (`Wirtschaftlichkeitsanalyse und Entscheidungsfindung (2 h)`); in der Projektbeschreibung kein Hinweis auf Kosten-Nutzen-Analyse oder Amortisation. Die kaufmännischen Aspekte stehen laut L-CL ausdrücklich **in die Projektbeschreibung**, nicht nur in den Zeitplan. | **P-H** | „Erwähnen Sie zudem in der Projektbeschreibung die kaufm. Aspekte Ihres Projektes, bspw. dass Sie auch eine Wirtschaftlichkeitsanalyse / Kosten-Nutzen-Analyse / Amortisationsrechnung durchführen werden." / „Bitte berücksichtigen Sie diese in Ihrem Projekt." |
| 11 | 3/4 – Alternativbetrachtung | Ein Vergleich ist angekündigt, aber ohne **Kandidaten, Kriterien** und ohne Begründung, warum die vorhandene Lösung nicht genügt („Vergleich geeigneter Virtualisierungslösungen" bleibt inhaltsleer). | **P-H** | „Stellen Sie unbedingt in einer Alternativ Betrachtung dar, warum keine vorhandene Lösung verwendet wird." |
| 12 | 7/8 Präsentationsmittel – Smartphone | Smartphone für die Vorführung der Verwaltungs-App beantragt. Mobile Geräte außer dem Laptop sind in der Prüfung zu deaktivieren; Vorführung auf kleinem Display ist unzweckmäßig. | **P-H** | „Bezogen auf Ihre beantragten Präsentationsmittel möchten wir Sie darauf hinweisen, dass alle mobilen Geräte, außer dem Laptop (somit also auch das iPhone oder iPad), während der Prüfung zu deaktivieren sind. Zudem ist es selten zielführend, die Anwendung auf einem kleinen Display der Prüfungskommission vorzuführen. Bereiten Sie bestenfalls Ihre Präsentation so auf, dass alle Prüfer teilhaben können und so keine wertvolle Prüfungszeit (bspw. durch die Bedienung der App) verloren geht." |
| 13 | 8 Präsentationsmittel – WLAN/Internet | `Zugriff auf das WLAN der IHK` beantragt; für die Präsentation wird kein Internet bereitgestellt, keine Offline-Variante genannt. | **P-H** | „Es wird kein Internet für die Präsentation zur Verfügung gestellt." / „Bereiten Sie bestenfalls Ihre Präsentation so auf, z.B. mit einer integrierten Bildschirmaufzeichnung, dass Sie die gewünschten Inhalte darstellen können." |
| 14 | 5 – Dokumentationszeit | 2 h für die gesamte Projektdokumentation sind bei 40 h Rahmen dünn, sobald Testprotokolle und Admin-/Benutzerdoku dazukommen (Nr. 5, 6). Das sind 5 % der 40 h; DIHK-UE nennt als Richtwert ca. 20 % (≈ 7–8 h) (E, nicht verbindlich). | **E** | kein Baustein → Empfehlung: Dokuzeit anheben, Gesamtsumme bleibt ≤ 40 h |
| 15 | 5 – Pufferdarstellung | `Ich weiß nicht, ob man den Puffer mit einplant oder ob man 35 Stunden schreibt.` – ein Zweifelssatz im Antragtext; darf nicht stehen bleiben. | **E** | kein Baustein → Empfehlung: vor Einreichung auflösen und streichen |
| 16 | 7 – Anlagen (Z57) | Feld `Anlagen` ist leer. Welche Anlage was belegt (Testprotokolle, Netzplan, Übergabeprotokoll, Screenshots) ist nicht genannt. | **E** | kein Baustein → Empfehlung: Anlagen mit Aussage ergänzen, was jede belegt |
| 17 | Felder 6/7/8 – Nummerierung | Die Nummerierung springt von 5 auf 7 (Feld 6 fehlt), Anlagen stehen auf 7, Präsentationsmittel auf 8. Die Feldnummern der Prüfer-Checkliste sind 1–7, „6" ist dort nicht belegt (vermutlich Anlagen). | **E** | kein Baustein → Empfehlung: Feldnummern aus dem Portal übernehmen |
| 18 | 3 – Eigenleistung | `Ich stimme mich mit dem Projektleiter ab, der die Gesamtkoordination übernimmt.` – welche Anteile **du** selbst entscheidest und umsetzt, ist nicht erkennbar. | **E** | kein Baustein → Empfehlung: Eigenleistung abgrenzen (wer macht was, wer entscheidet was) |
| 19 | Terminlage | Durchführungszeitraum 01.10.2027–15.11.2027 passt nicht zur Winterprüfung **2027**: Nach Terminkette (L-TK, ohne Jahreszahlen) liegt für eine Winterprüfung die Durchführung im 01.10.–15.11. **des Vorjahres** (Präsentation/Fachgespräch dann Januar–Februar). 01.10.–15.11.2027 entspräche einer Prüfung im Januar/Februar 2028. Streng gelesen fällt der Punkt unter die Katalogzeile Feld 2 („Zeitraum zu kurz/lang", P-H); ich führe ihn als E, weil die Jahresangaben der L-TK nicht belegt sind (NV) und die **Länge** des Zeitraums unauffällig ist (siehe Liste „Nicht beanstandet“). | **E** (Bezug zur Terminlage; Jahreszuordnung der Terminkette **NV** – L-TK trägt keine Jahreszahlen) | kein Baustein → Empfehlung: Datum im Portal bzw. bei der IHK zu Leipzig (Bereich IT-Berufe) klären und im Antrag korrigieren |
| 20 | 3 – Vertraulichkeit / Freigabe | Keine Aussage zur Anonymisierung (falls Kundenname genannt wird) und keine Datenschutzbestätigung des Betriebs. | **E** (DIHK-UE-Empfehlung, nicht im L-CL-Katalog) | kein Baustein → Empfehlung: Anonymisierung/Geheimhaltung mit dem Betrieb klären |
| 21 | Allgemein – Handreichung | Kein Hinweis auf die Handreichung zur Durchführung der Projektarbeit (MB 04-149) im Antrag. Dauerhinweis der Prüfer-Checkliste, kein eigener Mangel. | **P-H** | „Beachten Sie die Hinweise innerhalb der Handreichung zur Durchführung der Projektarbeit im Beruf Fachinformatiker/-in [Anwendungsentwicklung \| Systemintegration]". |
| 22 | Allgemein – Rechtschreibung/Grammatik | Keine Rechtschreib- oder Grammatikfehler gefunden; die Katalogzeile verlangt das Gegenlesen vor Einreichung und bleibt als Dauerhinweis stehen. | **P-H** | „Bitte achten Sie in Ihrer Projektarbeit auch auf korrekte Rechtschreibung und Grammatik." |

**Nicht beanstandet (bewusst keine Falsch-Positive):**

- Gesamtaufwand: 40 h ≤ 40 h Rahmen – **kein** P-A. Weniger als der Rahmen wäre ebenfalls kein Mangel.
- Mindestinhalt nach VO § 20: Ausgangssituation, Projektziel und Zeitplanung sind vorhanden.
- Gliederung der Phasen als Stichpunkte ist vorhanden; die Phasen sind benannt.
- Abgrenzung ist als Ausschlussliste vorhanden (Netzverkabelung, Clientinstallation, Backup) – nur die Schnittstelle zu den anderen Teilprojekten fehlt (Nr. 4).
- Antragsform / Listenformat: kein Mangel, die Prüfer lesen auch Fließtextanträge; die Rechenlogik ist trotzdem streng geprüft.
- Rechtschreibung/Grammatik: keine Fehler gefunden (Skript: keine doppelten Wörter); die Katalogzeile bleibt als Dauerhinweis bestehen (Nr. 22).
- Dokumentation zählt zur 40 h (V, L-111) – die 2 h stehen im Plan, die Begrenzung auf 20 % ist seit dem PA-Beschluss vom 04.10.2021 entfallen (keine Beanstandung).
- Beamer/HDMI ist kein Beanstandungsgrund; nur Smartphone und WLAN sind es.
- **Durchführungszeitraum, Länge:** 01.10.–15.11. sind 46 Tage (≈ 6,5 Wochen) → bei 35–40 h rund 5–6 h pro Woche. Aus Längensicht kein Beanstandungsgrund.
- **FISI-Bezug:** Virtualisierung, Hostsystem, Serverrollen und Rechtevergabe sind Systemintegrations-Aufgaben – kein Softwareentwicklungsthema, kein Mangel.
- **FIAE-spezifische Punkte** (Lasten-/Pflichtenheft, Entwicklerdokumentation, QS-Maßnahmen) sind für FISI **kein** Beanstandungsgrund.

---

## 3. Rechenprüfung (aus `check_antrag.py`)

```
Profil: FISI, IHK zu Leipzig (FIAusbV 2020, Rahmen höchstens 40 h inkl. Dokumentation).
Gesamtaufwand: 40 h (Rahmen 40 h; weniger ist kein Fehler)
  Z28: 12 h, Teilaufgaben 11 h – Projektplanungsphase – 12 Stunden
  Z35: 17 h, Teilaufgaben 17 h – Realisierungsphase – 17 Stunden
  Z43: 6 h, Teilaufgaben 6 h – Test- und Abschlussphase – 6 Stunden
  Z51: 5 h, Teilaufgaben 5 h – Puffer – 5 Stunden
Dokumentation im Zeitplan: 2 h (nur Information)

Exit-Code 1: Rechen- oder Rahmenbefund (P-A/P-H).
Exit-Code 0 bedeutet NICHT „Antrag bestanden". Heuristik – ersetzt weder /fisi-ihk noch ein Review.
```

**Eigene Nachrechnung:**

| Phase | Überschrift | Teilaufgaben | Summe Teilaufgaben | Abweichung |
|---|---|---|---|---|
| Projektplanungsphase | 12 h | 1+3+3+2+2 | **11 h** | **−1 h** (P-H, Nr. 2) |
| Realisierungsphase | 17 h | 4+2+1+5+3+2 | 17 h | 0 |
| Test- und Abschlussphase | 6 h | 2+1+1+2 | 6 h | 0 |
| **Phasen gesamt** | **35 h** | | **34 h** | −1 h |
| Puffer | 5 h | | 5 h | – |
| **Summe mit Puffer** | **40 h** | | | Rahmen eingehalten |

Die Rechenkette: **Überschrift 35 h** (Z49) und **Überschrift 40 h** (Z53) sind beide nicht identisch mit den tatsächlich geplanten 34 h Teilaufgaben. Nach Korrektur von Z28 (12 → 11 h) ist die stimmige Planung **34 h Phasen + 5 h Puffer = 39 h**; wenn du bei 40 h landen willst: **34 h Phasen + 6 h Puffer = 40 h**. Der Puffer ist **keine** Zusatzzeit über 40 h, sondern eine benannte Position **innerhalb** des Rahmens.

---

## 4. Deine offene Frage im Antrag: Puffer ja oder nein?

Kurz und direkt: **eine Gesamtsumme, Puffer drin, nicht daneben.**

- Der Antrag braucht **eine** eindeutige Gesamtsumme. „35 Stunden ODER 40 Stunden" ist keine Planung, sondern zwei Anträge in einem.
- Der Rahmen von 40 h gilt für Projektarbeit **und** Dokumentation (VO § 20, V). Die Summe muss also einschließlich Puffer ≤ 40 h bleiben.
- Empfehlung (E): Puffer als eigene, benannte Position im Rahmen führen – z. B. **34 h Phasen + 6 h Puffer = 40 h**. Alternativ bewusst unter 40 h bleiben und im Antrag schreiben, dass der Rest als Reserve gilt.
- Im Fazit der Projektdoku (Soll-Ist-Vergleich) dokumentierst du dann, **wofür** der Puffer tatsächlich genutzt wurde.
- Als Erfahrungswert (E) sind 2 h für die komplette Projektdokumentation bei einem 40-h-Projekt nicht belastbar, sobald Testprotokolle, Übergabeprotokoll oder Admin-/Benutzerdoku mit eingeplant sind.

---

## 5. Konkrete Überarbeitung

### 5.1 Pflicht: Phase 5 neu gliedern (P-A, Nr. 1)

Der Soll-Konzept-/Entwurfsschritt muss **nach** dem Variantenvergleich und der Entscheidung stehen, und eine Übergabe-/Abnahmephase muss dazukommen. Vorschlag – Stunden und Inhalte sind von dir zu belegen, hier bewusst als Platzhalter:

```
Phase 1 – Analyse (… h)
  - Ist-Aufnahme der bestehenden Umgebung: [[Anzahl Server/VMs, Standorte]] (… h)
  - Anforderungen der künftigen Nutzer: [[Nutzungsprofil/Gruppen]] (… h)
Phase 2 – Variantenvergleich und Entscheidung (… h)
  - Kandidaten: [[Variante A]] / [[Variante B]], Kriterien: [[Kriterium 1]] … (… h)
  - Wirtschaftlichkeitsbetrachtung (Kosten-Nutzen / Amortisation): [[Ansatz, Datengrundlage]] (… h)
  - Entscheidung und Begründung (… h)
Phase 3 – Entwurf / Soll-Konzept (… h)
  - Zielarchitektur, Topologie, Nummernkreis, Serverrollen, Berechtigungskonzept (… h)
Phase 4 – Umsetzung (… h)
  - Umsetzung der gewählten Variante inkl. [[Benutzerübernahme mit … Konten]] (… h)
Phase 5 – Test (… h)
  - Testfälle mit Bezug auf die Muss-Anforderungen, Testprotokolle als Anlage (… h)
Phase 6 – Übergabe und Abnahme (… h)
  - Übergabeprotokoll, Einweisung/Schulung der Administratoren [[…]] (… h)
Phase 7 – Dokumentation (… h)
  - Projektdokumentation, Benutzer- und Administratorendokumentation (… h)
Puffer (… h)
Gesamt: … h
```

**Rechne die Stichpunkte je Phase selbst nach** und prüfe, dass die Gesamtzeile stimmt und ≤ 40 h bleibt.

### 5.2 Formulierungen zum Übernehmen (Zeilenbausteine, kein Fremdtext)

- **Projektziel (Z24):** Ziel mit messbarem Kriterium statt Eigenschaftsliste, z. B. „[[Zielwert]]", Ausgangswert "[[Ausgangswert]]" – so, wie es im Betrieb messbar ist (z. B. Zahl unterstützter Konten, Rechteprüfungen je Minute, Restore-Zeit). Keine erfundenen Werte.
- **Ausgangssituation (Z16–Z18):** Auftraggeber eindeutig benennen (intern oder extern), Mengengerüst ergänzen, warum die vorhandene Lösung nicht genügt.
- **Teilprojekt (Z18):** Nicht-Bestandteil steht schon – ergänze je Grenze die **Schnittstelle**: Was liefert dein Teilprojekt an die anderen Teilprojekte, was erwartest du von ihnen, wer ist dafür zuständig.
- **Wirtschaftlichkeit:** in Abschnitt 3 oder 4 einen Satz ergänzen, der Kosten-Nutzen-Analyse bzw. Amortisation ankündigt (nicht nur „wirtschaftlich sinnvoll" als Adjektiv).
- **Präsentationsmittel (Z59):** Laptop und Beamer behalten; Smartphone streichen; WLAN-Zugang streichen; Offline-Variante der App-Vorführung (z. B. Bildschirmaufzeichnung) zusagen.
- **Anlagen (Z57):** ausfüllen, z. B. „Anlage 1: Testprotokolle, Anlage 2: Netzplan/Soll-Architektur, Anlage 3: Übergabeprotokoll" – jeweils mit Aussage, was sie belegen.
- **Felder 6/7/8:** Nummerierung aus dem Portal übernehmen (Feldliste ist NV – nicht im Portal einsehbar).
- **Textzeile Z55:** vollständig streichen, sobald die Summenentscheidung steht.
- **Terminlage:** Durchführungszeitraum an den tatsächlichen Prüfungstermin anpassen (siehe Nr. 19 und offene Punkte).

### 5.3 Was inhaltlich fehlt und du belegen musst (Platzhalter)

`[[OFFEN: Auftraggeber intern oder extern]]` · `[[OFFEN: Anzahl Nutzer/Konten]]` · `[[OFFEN: Anzahl Server/VMs]]` · `[[OFFEN: Virtualisierungskandidaten und Vergleichskriterien]]` · `[[OFFEN: messbares Ziel mit Ausgangs- und Zielwert]]` · `[[OFFEN: Datengrundlage der Wirtschaftlichkeitsrechnung]]` · `[[OFFEN: Testumfang und Testumgebung]]` · `[[OFFEN: Zeitbedarf Admin-/Benutzerdoku]]` · `[[OFFEN: Eigenleistung: was ich selbst entscheide und umsetze]]`

---

## 6. Was jetzt schon passt (nicht anfassen)

- Titel nennt Ziel und Umfeld, nicht nur ein Produkt – passt zum Katalog (kein P-H).
- Die Phasen sind als Stichpunkte mit Einzelaufgaben angelegt – das Format, das die Prüfer sehen wollen.
- Die Dokumentation ist mit 2 h im Plan enthalten (Doku zählt zur Zeit).
- Der Aufwand bleibt im 40-h-Rahmen; „weniger als der Rahmen" wäre kein Mangel.

---

## 7. Offene Punkte

1. **Portal-Feldliste** des FISI-Antragsformulars ist **NV** (nicht einsehbar) – bitte aus dem Azubi-Infocenter kopieren; Pflichtfelder selbst sind verbindlich (V).
2. **Terminlage Winter 2027:** Dein Durchführungszeitraum (01.10.–15.11.2027) passt nicht zur Winterprüfung mit Prüfungstermin Januar–Februar 2027. L-TK trägt keine Jahreszahlen (NV) → mit dem Portal bzw. der IHK zu Leipzig (Bereich IT-Berufe) klären. Zur Orientierung: Antrag bis 01.09., Themenbestätigung bis 30.09., Durchführung 01.10.–15.11., Abgabe ca. Mitte November, Prüfung Januar–Februar.
3. **Genehmigungsbescheid / aktuelles Merkblatt:** Gibt es neuere Unterlagen der IHK zu Leipzig? (Vorrang: Genehmigungsbescheid > aktuelles Merkblatt > Referenzstand 23.10.2026 – der Stand ist erst rund drei Wochen alt, eine Neurecherche ist damit nicht fällig.)
4. **Bisherige Hinweise der IHK** zu einem früheren Antrag: vorhanden? Dann gehören sie in die Überarbeitung; ab dem dritten fehlerhaften Antrag wird laut L-CL nicht mehr abgelehnt, sondern mit Auflagen genehmigt (Zählweise NV → im Zweifel nachfragen).
5. **Realprojekt (V, L-FISI):** Der geprüfte Text ist eine fiktive Fixture. Für deinen echten Antrag muss es ein reales betriebliches Projekt sein, das du selbst durchgeführt hast.
6. **Eigenständigkeit und KI-Einsatz (L-KI, März 2026, V):** KI ist bei Prüfungsleistungen erlaubt, aber nur mit Ausweis **mit Bezugsquelle und Verwendungsdatum** an den Einsatzstellen; ohne diese Angaben gilt KI als unzulässiges Hilfsmittel, zusätzlich Eintrag im Literaturverzeichnis als „Hilfsmittel". Falls du KI beim Schreiben oder Prüfen dieses Antrags eingesetzt hast, gehört das in den Nachweis.
7. **Datenschutz-/Geheimhaltungsfreigabe** des Betriebs für Kundenname und Abbildungen – vor der Abgabe klären.

---

## 8. Unabhängige Gegenprüfung (zweiter Durchgang)

Nach SKILL.md „Unabhängige Qualitätsprüfung" habe ich den Antrag zusätzlich von einem frischen Agenten prüfen lassen – mit Dokument, Vorgaben, `antragspruefung-leipzig.md` und L-CL, ohne meine Begründungen. Der Gegenlauf hat nichts am Dokument geändert und keine Skripte ausgeführt (Stunden manuell nachgerechnet).

**Ergebnis: deckungsgleich.** Der Gegenprüfer kommt unabhängig zum selben P-A (fehlende Übergabe-/Abnahmephase **plus** Reihenfolge Soll-Konzept vor Variantenvergleich und Entscheidung), zu denselben P-H (Phasensumme 11 h statt 12 h, Schnittstellen, Mengengerüst, intern/extern, Alternativen, Wirtschaftlichkeit, Admin-/Benutzerdoku, Testdoku, Smartphone, WLAN) und denselben E-Befunden (zwei Gesamtsummen, Zweifelssatz, Dokuzeit, Eigenleistung, leeres Anlagenfeld, fehlende Feldnummer, Terminlage). Auch die Rechnung stimmt überein: **34 h** Teilaufgaben, **39 h** mit 5 h Puffer.

Übernommen wurden daraus: die beiden generischen Katalogzeilen (Nr. 21 Handreichung, Nr. 22 Rechtschreibung/Grammatik) und der Hinweis, dass die Terminlage (Nr. 19) bei strenger Lesart auch als P-H unter Feld 2 („Zeitraum zu kurz/lang") geführt werden kann – ich führe sie als E, weil die Jahrspanne der L-TK nicht belegt ist (NV).

---

## 9. Nächste Schritte

1. Phase 5 neu gliedern (Soll-Konzept nach Entscheidung, Übergabe/Abnahme ergänzen) und die Stichpunkte neu rechnen → **eine** Gesamtsumme ≤ 40 h.
2. Abschnitte 3, 4 und 8 ergänzen: Auftraggeber (intern/extern), Mengengerüst, messbares Ziel, Schnittstellen, Wirtschaftlichkeitsankündigung, Anlagen, Präsentationsmittel ohne Smartphone/WLAN.
3. Platzhalter aus 5.3 mit echten Daten aus deinem Betrieb füllen, dann den Text gegenlesen lassen (Rechtschreibung, keine Doppelungen) und erst dann im Azubi-Infocenter einreichen – Antragsfrist Winterprüfung: 01.09.
