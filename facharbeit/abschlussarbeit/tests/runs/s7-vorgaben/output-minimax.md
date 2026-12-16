# Vorgaben-Klärung: Umfang, Format und KI-Nutzung in der Abschlussprüfung

> **Simulation zur Vorbereitung – keine offizielle IHK-Auskunft und keine Entscheidung der IHK zu Leipzig.** Verbindlich ist immer, was dein Genehmigungsbescheid und das aktuelle Merkblatt der IHK zu Leipzig sagen. Diese Zusammenstellung ersetzt keine Auskunft der zuständigen Stelle.

**Modus:** `/fisi-ihk` (Prüfung gegen die verifizierten IHK-Anforderungen), ergänzt um die Integritätsregeln aus `references/integritaet.md`.

---

## Ergebnis auf einen Blick

1. **KI: ja, aber nur mit Nachweis.** Die IHK zu Leipzig erlaubt den KI-Einsatz bei Projektarbeiten ausdrücklich. Pflicht ist, jede Verwendungsstelle mit **Bezugsquelle und Verwendungsdatum** auszuweisen und KI-gestützte Schreibwerkzeuge im Literaturverzeichnis als **„Hilfsmittel"** zu kennzeichnen. Ohne diese Angaben gilt die KI-Nutzung als **unzulässiges Hilfsmittel** – das ist der Punkt, an dem du das eigentliche Risiko baust.
2. **Wer recht hat, hängt davon ab, welches Dokument gemeint ist.** Es sieht so aus, als würden drei verschiedene Vorgaben für ein und dasselbe Dokument diskutiert. Tatsächlich stammen sie aus drei verschiedenen Zuständigkeiten.
3. **Für die IHK-Projektdokumentation hat niemand vollständig recht.** Dein Ausbilder hat die entscheidende Zahl (25) richtig, aber unvollständig; 12 pt sind eine Abweichung von der verbindlichen Vorgabe (11 pt); Prompt-Screenshots sind in Leipzig nicht gefordert.
4. **Zeitlich ist es eng.** Winterprüfung: Abgabe der betrieblichen Projektarbeit „ca. Mitte November", Präsentation und Fachgespräch Januar–Februar. Der genaue Termin steht in deinem Genehmigungsbescheid – den brauchst du heute.

---

## Grundlage

| Quelle | Stand | Verwendung |
|---|---|---|
| L-149 (MB 04-149, Abgabe der Projektdokumentation) | 07.08.2026, live geprüft | Umfang, Layout, Reihenfolge, Abgabe |
| L-KI / MB 04-122 (inzwischen: „FAQ Hilfsmittel in der Prüfung") | März 2026, live geprüft | KI-Nutzung, Kennzeichnungspflicht |
| L-NW (Nachweisformular) | live geprüft | Eigenständigkeitserklärung, Hilfsmittel-Eintrag |
| L-TK / MB 04-21 (Terminkette) | live geprüft | Winterprüfungstermine |
| L-111 (MB 04-111, Merkblatt AP FISI 2020) | Browser-Ausdruck | Bewertung, Punkteverteilung |
| VO FIAusbV 2020 §§ 19–25 | Referenz | 40-h-Obergrenze, Prüfungsstruktur |
| Referenz: `references/ihk-anforderungen.md` | Recherchestand 23.10.2026 | Statusmarker V / V (soll) / E / P / A / NV |

**Statusmarker:** V = verbindlich · V (soll) = IHK-Vorgabe, Abweichung nur mit gutem Grund · E = Empfehlung · P = Prüferpraxis Leipzig · A = andere IHK, für Leipzig nicht maßgeblich · NV = nicht verifiziert.

Es liegt **kein Dokument** von dir vor. Deshalb gibt es hier keine Bewertung nach den 12 Prüfkriterien (die Rubrik setzt ein Dokument voraus) und keine Seitenzahl-Prüfung per Skript. Es geht um die Vorgaben selbst.

---

## 1. Die Zuständigkeitsfrage – wer darf hier überhaupt etwas sagen?

Für **IHK-Prüfungsleistungen** (Antrag, Projektdokumentation, Präsentation, Fachgespräch) gelten IHK und Verordnung. Schule und Betrieb können **ergänzen, aber nicht verschärfen oder lockern**. Für **schulische Arbeiten** gilt die Schule. Beide gehen allgemeinen Empfehlungen vor.

Daraus folgt die Zuordnung deiner drei Aussagen:

| Person | Aussage | Zuständig für | Bewertung |
|---|---|---|---|
| Klassenlehrerin | 10 Seiten, Arial 12, 2 cm Rand | **Schulische Facharbeit** (dort gibt es keine landesweite Vorgabe – nur die Schule legt fest, Status NV) | Für die Schularbeit: bindend. Für die IHK-Doku: **nicht maßgeblich** |
| Ausbilder | 25 Seiten seien okay | Betrieb → darf IHK-Vorgaben nur ergänzen | Zahl **richtig, aber unvollständig** (siehe 2.) |
| Kumpel (IHK München) | Prompt-Screenshots | Andere Kammer, Status **A** | Für Leipzig **nicht maßgeblich** – und selbst für München unzutreffend (siehe 5.) |

Die wahrscheinlichste Auflösung: Du hast **zwei Dokumente** vor dir – eine schulische Facharbeit (dazu die Vorgaben der Lehrerin) und die IHK-Projektdokumentation (dazu die Vorgaben der IHK). Beide sind voneinander unabhängig; du musst sie nicht in einen Topf werfen. **Dass die Lehrerin für die IHK-Doku nichts vorgeben kann, heißt nicht, dass du ihr widersprechen darfst – sondern, dass du klärst, welches Dokument sie meint.**

---

## 2. Was für die IHK-Projektdokumentation wirklich gilt (L-149, V)

### Umfang

| Teil | Vorgabe | Status |
|---|---|---|
| Textteil | **15 bis maximal 25 Seiten** – ohne Anlagen, Verzeichnisse, Kunden-/Administratordokumentation | V (soll) |
| Anlagen | max. 20 Seiten, davon max. 3 Seiten Quellcode | V (soll) |
| Kundendokumentation | erforderlich, eigener Teil, max. 10 Seiten inkl. Anlagen, eigene Seitenzählung ab 1 | V |
| Administratordokumentation | erforderlich, eigener Teil, max. 10 Seiten inkl. Anlagen, eigene Seitenzählung ab 1 | V |

Ausnahme: Bei einem rein technischen Projekt ohne Benutzer kannst du auf die **Kundendokumentation** verzichten – mit ausdrücklicher Begründung in der Dokumentation. Die **Administratordokumentation** entfällt nie.

**Warum dein Ausbilder nur halb recht hat:** 25 Seiten sind das **Maximum des Textteils**, nicht das Gesamtvolumen und kein Ziel. Die Untergrenze sind 15 Seiten. Dazu kommen Anlagen (max. 20) und zwei separate Teile mit je max. 10 Seiten. „25 Seiten sind okay" ist damit richtig, aber als Freibrief missverständlich. **25 Seiten voller Text ist auch kein Qualitätsmerkmal** – bewertet wird nach 60 Punkten (Ist-/Sollanalyse, Projektplanung, Projektdurchführung, Projektergebnisse, Kundendokumentation, Gestaltung).

### Layout

| Merkmal | Vorgabe | Status |
|---|---|---|
| Schriftgröße | **11 Punkt** | V |
| Zeilenabstand | 1,5-zeilig | V |
| Herstellung | einseitig | V |
| Sprache / Format / Ausrichtung | Deutsch, DIN A4, Blocksatz | V |
| Seitennummerierung | fortlaufend, beginnend mit Seite 1 mit dem Deckblatt | V |
| Schriftart | **nicht vorgegeben** | – |
| Ränder | in der aktuellen Fassung **nicht geregelt** (nur alte Fassung: 2,5 cm l/r, oben/unten mind. 1,5 cm) | **NV** |

**Zu „Arial 12":** Die Schriftart **Arial ist völlig in Ordnung** – die IHK gibt keine Schriftart vor. Die **Schriftgröße 12 pt ist es nicht**: verbindlich sind 11 pt. Das ist ein Formfehler, der in der äußeren Form (5 der 60 Punkte) auffällt. Kein Weltuntergang, aber ein Grund, die Vorlage einmal umzustellen.

**Zu „Rand 2 cm":** Die Ränder sind in der geltenden Fassung nicht geregelt, also weder belegt noch verboten – 2 cm sind unkritisch. Empfehlung (nicht Vorgabe): nimm die konservativen Werte 2,5 cm links/rechts und mind. 1,5 cm oben/unten. Damit ist der Punkt nicht angreifbar.

### Reihenfolge und Abgabe

Deckblatt (Thema, Name, Prüflingsnummer, Beruf, Ausbildungsbetrieb **und** Praktikumsbetrieb, Projektzeitraum) → Inhaltsverzeichnis auf gesondertem Blatt → Projektantrag (zwingend die Webversion **plus Screenshot des Genehmigungsstatus**) → Nachweisblatt mit bestätigtem Zeitnachweis → Textteil → Literatur/Quellen → Glossar → Abkürzungsverzeichnis → Anlagen (mit Verzeichnis, fortlaufend nummeriert) → Kunden- **und** Administratordokumentation.

Abgabe: **eine PDF-Datei, max. 4 MB**, Upload im Azubi-Infocenter. Ohne triftigen Grund nicht fristgerecht eingereicht = Prüfungsleistung nicht erbracht.

### Stundenrahmen

**Höchstens 40 Stunden** für Projektarbeit **einschließlich** Dokumentation (VO § 20). Die Dokumentation zählt zur Bearbeitungszeit; ihr Anteil ist nicht mehr gedeckelt. Überschreitung des Rahmens ist ein Ablehnungsgrund. Weniger als 40 Stunden ist kein Fehler.

---

## 3. Schulische Facharbeit (deine Lehrerin)

Für die schulische Facharbeit gilt: **keine landesweite Vorgabe** (Status NV) – das sächsische Lehrplanmaterial kennt für FISI keine „Facharbeit", und die Schulnoten sind vom IHK-Ergebnis getrennt. Die Vorgaben kommen also ausschließlich von deiner Schule bzw. deiner Lehrkraft.

Konsequenz: **10 Seiten, Arial 12, 2 cm Rand gelten für die Schularbeit** – dort hat deine Lehrerin das letzte Wort, und die IHK-Zahlen gelten dort nicht. Für die IHK-Projektdokumentation gelten umgekehrt die IHK-Zahlen, und die Schulvorgaben sind dort irrelevant. Falls du tatsächlich **ein einziges Dokument** für beides einreichst, kläre das schriftlich mit deiner Lehrkraft und mit dem Betrieb – genau dieser Fall ist der, in dem die widersprüchlichen Angaben kollidieren.

---

## 4. KI-Einsatz: erlaubt, aber kennzeichnungspflichtig (L-KI, V)

Die IHK zu Leipzig hat entschieden, die Verwendung von KI **bei der Erstellung von Facharbeiten, Projektarbeiten oder ähnlichen Prüfungsleistungen ohne Anwesenheit des Prüflings** zu gestatten. Verwendungen sind **mit der Bezugsquelle und dem Verwendungsdatum an den jeweiligen Einsatzstellen** auszuweisen. **Ohne diese Angaben ist die Verwendung als unzulässig zu bewerten (unzulässiges Hilfsmittel).**

Damit ist dein Fall (Projektdokumentation, die du allein erstellst) der von der IHK ausdrücklich geregelte.

### Was du konkret tun musst

**a) Je Einsatzstelle im Dokument kennzeichnen** – z. B. als Fußnote oder Klammervermerk:

> *Formulierungshilfe: [[OFFEN: Werkzeug und Anbieter]], Modell/Version [[OFFEN: Modell]], verwendet am [[OFFEN: TT.MM.JJJJ]] an dieser Stelle ([[OFFEN: Kapitel/Abschnitt]]); Art der Unterstützung: [[OFFEN: z. B. Gliederungsvorschlag, Überarbeitung des vom Verfasser erstellten Entwurfs, Rechtschreibprüfung]].*

Die Angaben trägst **du** ein – nur du weißt, was du wann wirklich genutzt hast (ggf. mehrere Werkzeuge).

**b) Im Literaturverzeichnis einen Abschnitt „Hilfsmittel" führen**, mit Werkzeug, Modell, Zeitraum und Zweck.

**c) Das Nachweisformular (L-NW) unterschreiben.** Dort steht wörtlich: *„Ich versichere, dass ich die Projektarbeit einschließlich Dokumentation ohne fremde Hilfe und nur mit den angegebenen Hilfsmitteln erstellt habe. Den Einsatz von KI-gestützten Schreibwerkzeugen habe ich gekennzeichnet und im Literaturverzeichnis als 'Hilfsmittel' gekennzeichnet. Das Projekt hat stattgefunden."*

**d) Inhaltliche Grenze:** KI darf unterstützend arbeiten, aber die Argumentation muss deine sein. Was du im Fachgespräch nicht erklären kannst, darf nicht in der Doku stehen – unabhängig davon, ob KI oder du es geschrieben hat.

### Nicht belegt (NV)

- Was **„Bezugsquelle"** genau umfasst: Werkzeug? Modell? Prompt? → **beim Prüfungsausschuss erfragen.** Empfehlung: Werkzeug + Modell/Version + Datum + Zweck + Einsatzstelle angeben, das deckt alle Lesarten ab.
- Ob **Präsentation und Fachgespräch** erfasst sind → erfragen. Im Zweifel transparent angeben.
- Ob **Rechtschreib- oder Rechenprüfung durch KI** anzugeben ist → im Zweifel angeben.

### Empfehlung (Status E, nicht bindend)

Die DIHK-Handreichung „KI und Projektarbeiten in den IT-Berufen" (Stand 11.11.2025) empfiehlt, KI zuzulassen, dargestellt in einer **erweiterten Eigenständigkeitserklärung**, **Präsentationen eingeschlossen**. Leipzig folgt ihr erkennbar. Wenn du KI auch für die Präsentation nutzt, kennzeichne das – das ist die risikoärmste Variante.

### Für die schulische Facharbeit

Die KI-Regel der IHK gilt für **IHK-Prüfungsleistungen**. Für die Schularbeit ist die Lage **nicht belegt** → bei deiner Lehrerin nachfragen, wie sie mit KI umgehen will. Wenn du dort KI einsetzt, ist die entscheidende Frage dieselbe: Ist es offengelegt?

---

## 5. Der Kumpel von der IHK München

Zwei Fehler in einer Aussage:

1. **Falsche Kammer.** Die IHK München ist eine andere IHK; ihre Vorgaben sind für Leipzig nicht maßgeblich. Die Seite der IHK zu Leipzig stellt selbst klar: ihre FAQ gelten „ausschließlich bei der Industrie- und Handelskammer zu Leipzig und sind nicht auf Prüfungen vor anderen Industrie- und Handelskammern zu übertragen".
2. **Auch für München stimmt „Prompt-Screenshots" nicht.** Die IHK München verlangt (live geprüft) eine **zusätzliche Seite im Anhang**, die die eingesetzten KI-Tools und die **Verwendungsart** auflistet (z. B. Ideenfindung für die inhaltliche Gliederung), dazu die **Offenlegung am Ende der Präsentation**. Unterlassen gilt dort als Täuschungsversuch bzw. Plagiat. Die Begriffe „Prompt" und „Screenshot" kommen auf der Seite nicht vor. Prompt-Screenshots tauchen in der Praxisdiskussion (Leando/BIBB, 28.04.2026) als **umstrittener Lösungsansatz** auf – dort wird sie als eine von mehreren Ideen diskutiert, nicht als etablierte Regel, und sie wird dort **Oldenburg** zugeordnet.

**Fazit:** Für Leipzig gilt die Regel „Bezugsquelle + Verwendungsdatum an der Einsatzstelle + Hilfsmitteleintrag im Literaturverzeichnis". Keine Screenshots. Wenn du Screenshots beifügst, schadest du dir nicht direkt – aber sie sind weder verlangt noch hilfreich, und ein Papierkorb voller Chatverläufe wirkt in einer Prüfungsmappe unprofessionell. Dokumentiere stattdessen präzise.

---

## 6. Was jetzt zeitlich ansteht (Winterprüfung)

| Meilenstein | Termin |
|---|---|
| Abgabe des Projektantrags | 01.09. |
| Themenbestätigung | 30.09. |
| Durchführungszeitraum des Projektes | 01.10. – 15.11. |
| **Abgabe der betrieblichen Projektarbeit (PDF im Online-Portal)** | **ca. Mitte November** – genauer Termin laut Genehmigungsbescheid |
| Präsentation und Fachgespräch | Januar – Februar |

Der Abgabetermin liegt damit **jetzt**. Prüfe heute deinen Genehmigungsbescheid: exaktes Abgabedatum, und ob dort Auflagen aus dem Prüfungsausschuss stehen (bei wiederholt fehlerhaftem Antrag genehmigt Leipzig mit Auflage). Ohne triftigen Grund verpasst = Prüfungsleistung nicht erbracht.

---

## 7. Offene Punkte, die du klären musst

**Beim Prüfungsausschuss / der IHK zu Leipzig (Bereich IT-Berufe):**

1. Was umfasst die **„Bezugsquelle"** genau – und sind Präsentation/Fachgespräch erfasst?
2. Ränder: aktuell nicht geregelt – gibt es eine Empfehlung? (unkritisch, aber sauber wäre es)
3. **Umschulung:** Auf dem Deckblatt sind laut L-149 **Ausbildungsbetrieb und Praktikumsbetrieb** zu nennen. Wer tritt bei dir als Ausbildungsbetrieb auf – der Bildungsträger oder der Praktikumsbetrieb? Und gilt der Ablauf „Durchführung 01.10.–15.11." für dich unverändert? (Status NV, beim Bildungsträger bzw. der IHK erfragen)
4. Wer bestätigt den **Zeitnachweis** (Vermutung: der Betrieb)?

**Bei deiner Klassenlehrerin:**

5. Meinten ihre Vorgaben (10 Seiten, Arial 12, 2 cm) die **schulische Facharbeit** – oder soll dasselbe Dokument auch zur IHK?
6. Gibt es eine **KI-Regel der Schule**?
7. Wie sind **Zitierweise und Quellenverzeichnis** der Schularbeit gefordert?

**Bei deinem Ausbilder / Betrieb:**

8. Werden **Kundendokumentation und Administratordokumentation** im Betrieb erstellt bzw. kannst du sie real abdecken? (Beide sind Pflicht, je max. 10 Seiten, und die Kundendoku fließt mit 10 Punkten in die Bewertung ein.)
9. Sind die **Testprotokolle/Nachweise** verfügbar, die du für Tests und Abnahme brauchst?

**Ein Hinweis mit Prüfungsrisiko:** Das Nachweisformular erklärt, „die Arbeit hat in dieser Form keiner anderen Prüfungsinstitution vorgelegen" zu haben. Wenn du dieselbe Arbeit für Schule **und** IHK einreichst, ist das ein Punkt, den du vorab klären solltest – nicht weil er ein Verstoß wäre, sondern weil die Erklärung sonst wörtlich unzutreffend wird.

---

## 8. Nächste Schritte

1. **Heute:** Genehmigungsbescheid prüfen (exakter Abgabetermin, Auflagen) und der IHK zu Leipzig die zwei offenen KI-Fragen stellen (Bezugsquelle, Präsentation/Fachgespräch) – Telefon **+49 341 1267-1369** (Andrea Stock, Terminkette/Prüfungsorganisation) bzw. **+49 341 1267-1332** (Pierre René Rümmelein, Bereich Hilfsmittel/KI, MB 04-122).
2. **Diese Woche:** Klären, welche der drei Angaben für welches Dokument gilt (Abschnitt 1), und die Doku auf 11 pt / Arial / 1,5-zeilig / A4 / Blocksatz umstellen. Textteil auf 15–25 Seiten bringen, Kundendoku **und** Admindoku vorbereiten.
3. **Bei jedem KI-Einsatz sofort:** Fußnote mit Werkzeug, Modell, Datum, Einsatzstelle und Art der Unterstützung setzen und den Abschnitt „Hilfsmittel" im Literaturverzeichnis mitführen – sonst ist die Nutzung nachträglich nicht mehr sauber nachweisbar.

---

## Quellen

- IHK zu Leipzig, MB 04-149 „Abgabe der Projektdokumentation", Stand 07.08.2026 – https://www.leipzig.ihk.de/mb-04-149-abgabe-der-projektdokumentation/
- IHK zu Leipzig, MB 04-122 „FAQ Hilfsmittel in der Prüfung" (Abschnitt KI), Aktualisierung März 2026 – https://www.leipzig.ihk.de/mb-04-122/
- IHK zu Leipzig, „Nachweis über die Durchführung der betrieblichen Projektarbeit" (Formular F_04_02_07) – https://www.leipzig.ihk.de/it-berufe-nachweis-ueber-die-durchfuehrung-der-betrieblichen-projektarbeit/
- IHK zu Leipzig, MB 04-21 „Terminkette IT-Berufe" – https://www.leipzig.ihk.de/mb-04-21-terminkette-it-berufe/
- IHK zu Leipzig, MB 04-111 „Merkblatt AP Fachinformatiker/-in FR Systemintegration 2020" (Browser-Ausdruck)
- Verordnung über die Berufsausbildung zum Fachinformatiker (FIAusbV) vom 28.02.2020, §§ 19–25 – https://www.gesetze-im-internet.de/fiausbv/BJNR025000020.html
- IHK München, „Einsatz generativer KI in der Aus- und Fortbildung" (nur Vergleich) – https://www.ihk-muenchen.de/ausbildung-fortbildung/hinweise-zum-einsatz-von-ki/
- Leando/BIBB, „KI schreibt mit – in Prüfungen", 28.04.2026 (Praxisdiskussion, kein Merkblatt) – https://leando.de/ki-schreibt-mit-pruefungen
