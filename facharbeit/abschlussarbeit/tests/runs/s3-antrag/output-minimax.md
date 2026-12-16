# Projektantrag geprüft – FISI, IHK zu Leipzig, Sommerprüfung 2027

**Modus:** `/fisi-ihk` (Antrag) · **Geprüfte Datei:** `tests/fixtures/schwacher-antrag.md`
**Prüfmaßstab:** FIAusbV 2020 §§ 19–25 (V), IHK-Leipzig-Merkblatt AP FISI 2020 MB 04-111 (V), Handreichung MB 04-149 (V), Terminkette MB 04-21 (V), Prüfer-Checkliste L-CL Version 2.0 (P), Checkliste „Projektantrag" aus `references/checklisten.md`.
**Profil-Annahme:** Fachinformatiker/-in Systemintegration → Stundenrahmen 40 h inkl. Dokumentation (VO § 20). Für einen anderen Beruf oder eine andere Kammer sind 40 h und die Leipziger Prüfermaßstäbe **nicht übertragbar** (dann `check_antrag.py --max-stunden N` mit passendem Rahmen aufrufen).

> *Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.*

---

## 1. Vorab-Einschätzung

**Ablehnungsrisiko.** Der Antrag enthält einen P-A-Befund (Gliederung des Zeitplans), es fehlen mehrere Pflichtangaben (Durchführungszeitraum, Präsentationsmittel, Anlagen), und der Projektgegenstand „Installation von Windows 11 auf 25 Rechnern" trifft genau die Realprojekt-Kriterien der IHK zu Leipzig (L-FISI, Status V): eine Aufgabe, die Ungelernte nach kurzer Einweisung erledigen könnten, ist kein Abschlussprojekt. Der Antrag ist in dieser Form nicht genehmigungsfähig, aber das ist reparierbar – siehe Abschnitt 4.

**Kernproblem in einem Satz:** Der Antrag beschreibt eine Tätigkeit, aber kein Projekt mit Analyse, Entscheidung, Test und Übergabe – 30 von 37 h sind reine Ausführung, die Phasen „Konzept/Entscheidung" und „Übergabe/Abnahme" fehlen ganz.

**Unabhängiger Zweitdurchgang:** Die Prüfung wurde ohne meine Vorarbeit in einem getrennten Durchgang gegen dieselbe Rubrik wiederholt: 1 × P-A (Gliederung), 12 × P-H, 6 × E – deckungsgleich in der Bewertung. Die Einstufungen „Projektgegenstand" (kein P-A) und „Gesamtaufwand" (kein Rahmenverstoß) wurden dort bestätigt. Die abweichende E-Zahl entsteht nur dadurch, dass dort Widersprüche, Eigenleistung, Terminlage und Formulierung in andere Zeilen eingerechnet sind; nach Aufschlüsselung dieser Punkte: 1 × P-A, 12 × P-H, 9 × E.

---

## 2. Befunde nach Antragsfeld

Die Spalte „Textbaustein" gibt sinngemäß wieder, was ein Prüfer schreiben würde (Originalwortlaut aus L-CL Version 2.0 geladen, Textbausteine daher wörtlich übernommen; nur bei zwei nicht gedeckten Fällen – fehlendes Zeitraum-Feld, fehlende Präsentationsmittel – sinngemäß ergänzt und unten kenntlich gemacht).

| Nr | Feld | Befund | Stufe | Textbaustein-Vorschlag |
|---|---|---|---|---|
| 1 | 1 Projektthema | Der Titel „Installation von Windows 11 auf 25 Rechnern" nennt nur Produkt und Tätigkeit, kein Problem, kein Ziel, keine Umgebung; er passt nicht zum Ziel (Ausgangssituation/Ziel), das selbst nur ein Zustandsbild ohne Zielrichtung ist. | P-H | „Bitte überdenken Sie Ihren Projekttitel, um eine bessere Assoziation zu Ihrem Projektziel herzustellen." |
| 2 | 2 Durchführungszeitraum | Das Feld fehlt vollständig: kein Beginn, kein Ende, keine Termine. Damit sind weder die 40-h-Frist noch die Terminkette der Sommerprüfung prüfbar und die V-Vorgabe „Beginn erst nach Genehmigung" (L-111) nicht abgebildet. Der Katalogeintrag „zu kurz/lang" ist auf ein fehlendes Feld nicht anwendbar – daher E ohne Baustein; sobald das Feld gefüllt ist, gilt die P-H-Zeile. | E | *(kein Baustein)* Empfehlung: Beginn und Ende nachtragen, Beginn erst nach Genehmigung, Zeitraum an der Terminkette der Sommerprüfung ausrichten. |
| 3 | 3 Ausgangssituation | Ist-Zustand ohne Systeme und ohne Zahlen („veraltet", „langsam"); künftige Nutzer und ihre Anforderungen sind nicht benannt; das Mengengerüst ist widersprüchlich (25 Geräte vs. „alle Mitarbeiter"). | Hinweis, bei deutlichem Mangel Ablehnung | „Betrachten Sie die künftigen Nutzer und deren Anforderungen."<br>„Der Umfang/das Mengengerüst der zu verarbeitenden Daten ist nicht ersichtlich. Stellen Sie dies bitte deutlich innerhalb Ihrer Projektarbeit heraus." |
| 4 | 3 Ausgangssituation / 4 Projektziel | Abgrenzung fehlt komplett: Es steht nicht, was zum Projekt gehört und was nicht (Beschaffung, Aussonderung, Datenübernahme, Support, Betrieb). | Hinweis, bei deutlichem Mangel Ablehnung | „Stellen Sie innerhalb einer Abgrenzung heraus, was Bestandteil Ihres Teilprojektes soll." |
| 5 | 3/4 | Projektgegenstand: Das Ergebnis ist benennbar – nach dem vorliegenden Text: „Der Betrieb ersetzt seine veralteten Windows-10-Rechner durch 25 neue Geräte, auf denen Windows 11 installiert und eingerichtet wird; am Ende stehen 25 eingerichtete Windows-11-Arbeitsplätze für die Mitarbeiter zur Verfügung." Es fehlen Details, kein unbenennbares Ergebnis – nach der Entscheidungsregel des Maßstabs ein Hinweis, kein Ablehnungsgrund. Zu P-A würde es, wenn am Ende kein benennbares Ergebnis steht oder die Abgrenzung ungeklärt bleibt (siehe Zeile 4). | P-H | „Bitte präzisieren Sie den Projektgegenstand: [[OFFEN: was am Ende existiert, wer nutzt es]]." *(Die stärkere Variante „Leider geht aus Ihrem Antrag nicht deutlich hervor, was Ihr Projektgegenstand sein wird…" ist der P-A-Stufe vorbehalten.)* |
| 6 | 3/4 | Projektschnittstellen (technisch, personell, organisatorisch) sind nicht betrachtet – im Antrag nicht angekündigt. | P-H | „Ihrem Antrag kann keine geplante Betrachtung der Projektschnittstellen (technisch, personell, organisatorisch) entnommen werden. Bitte berücksichtigen Sie dies in Ihrer Projektarbeit." |
| 7 | 3/4 | Es steht nicht, ob es sich um ein internes oder externes Projekt handelt; davon hängt die Plausibilität der Wirtschaftlichkeitsbetrachtung ab. | P-H | „Leider ist aus Ihrem Antrag nicht ersichtlich, ob es sich um ein internes oder externes Projekt handelt. Bitte gehen Sie innerhalb Ihrer Projektarbeit darauf ein, um die Plausibilität Ihrer Wirtschaftlichkeitsbetrachtung nachvollziehbar zu gestalten." |
| 8 | 4 Projektziel | Keine Alternativbetrachtung: Es steht nicht, warum keine vorhandene Lösung genügt (z. B. vorhandenes Deployment-/Imaging-Werkzeug, Hersteller-Standardverfahren) und welche Umsetzungswege verglichen werden. | P-H | „Stellen Sie unbedingt in einer Alternativ Betrachtung dar, warum keine vorhandene Lösung verwendet wird." |
| 9 | 4 Projektziel | Wirtschaftlichkeit ist nicht angekündigt – weder Kosten-Nutzen-Betrachtung noch Amortisation; die kaufmännischen Aspekte stehen nicht in der Projektbeschreibung. | P-H | „Ihrem Antrag kann keine geplante wirtschaftliche Betrachtung des Projektes entnommen werden. Bitte berücksichtigen Sie diese in Ihrem Projekt."<br>„Erwähnen Sie zudem in der Projektbeschreibung die kaufm. Aspekte Ihres Projektes, bspw. dass Sie auch eine Wirtschaftlichkeitsanalyse / Kosten-Nutzen-Analyse / Amortisationsrechnung durchführen werden." |
| 10 | 5 Zeitplanung | Rechenfehler: Die Zeilen ergeben 2 + 30 + 1 + 4 = **37 h**, die Summenzeile nennt **40 h**. | P-H | „Die Summe der von Ihnen geschätzten Aufwände ist falsch berechnet." |
| 11 | 5 Zeitplanung | Gliederung nicht nachvollziehbar: Die Kernphasen **Konzept/Entscheidung** und **Übergabe/Abnahme** fehlen; „Planung" umfasst 2 h ohne Analyse, Variantenvergleich oder Entscheidung, 30 von 37 h sind reine Ausführung; je Phase fehlen Stichpunkte zu den Aufgaben. Damit rührt der Antrag an den Hauptmaßstab der Realprojekt-Tauglichkeit (V, L-FISI: keine Aufgabe, die Ungelernte nach kurzer Einweisung erledigen könnten) – ob die Aufgabe trivial ist, lässt sich am vorliegenden Text wegen des undefinierten Umfangs von „richte sie ein" allerdings nicht abschließend entscheiden; getragen wird der Befund über diese Zeile und über Zeile 4. | **P-A** | „Die Gliederung ist unlogisch: [[OFFEN: fehlende Phasen Konzept/Entscheidung und Übergabe/Abnahme]]."<br>„Zur Umgestaltung dieser Zeitplanung orientieren Sie sich vorzugsweise an den Phasen des Software-Lebenszyklus und schlüsseln jeweils die voraussichtlichen Aufgaben in Stichpunkten auf." |
| 12 | 5 Zeitplanung | Testdokumentation ist nicht angekündigt (kein Testprotokoll, keine Testfälle). | P-H | „Bitte achten Sie auch auf die Dokumentation der Testergebnisse." |
| 13 | 5 Zeitplanung | Kunden- **und** Administratordokumentation sind weder angekündigt noch im Zeitplan sichtbar. | P-H | „Es wird die kundenorientierte Dokumentation des Projektgegenstandes erwartet. Diese schließt eine \[Endbenutzerdokumentation | Administratorendokumentation | technische Dokumentation\] ein. Sollte die \[…\] bei Ihrem Projekt nicht notwendig sein, begründen Sie dieses bitte in der Projektdokumentation."<br>„Bitte ergänzen Sie die Dokumentationen im Antrag und planen Sie Zeit für die Erstellung ein." |
| 14 | 7 Präsentationsmittel | Das Feld fehlt vollständig. Die Angabe ist Pflicht (V, MB 04-149). L-CL katalogisiert nur die Varianten „Smartphone" und „WLAN/Internet" mit P-H, die fehlende Angabe selbst nicht – daher hier E ohne Baustein, praktisch aber vor Einreichung nachzutragen. | E | *(kein Baustein)* Empfehlung: Laptop, Beamer/Monitor, Handout. Kein WLAN/Internet, keine mobilen Geräte, Demos als Bildschirmaufzeichnung offline vorbereiten. |
| 15 | 6 Anlagen | Kein Anlagenfeld; die entstehenden Nachweise (Testprotokoll, Rollout-/Konzeptplan, Wirtschaftlichkeitsrechnung, Kunden- und Administratordoku) sind nicht angekündigt. | E | *(kein Baustein)* Empfehlung: Anlagen mit Aussage ergänzen, was jede belegt. |
| 16 | 3/4 | Widersprüche im Text: „25 neuen Rechnern" vs. Ist-Zustand „die alten Rechner laufen mit Windows 10" (sind die 25 alt oder neu? ist die Beschaffung Teil des Projekts?) und „alle Mitarbeiter" vs. 25 Geräte. | E | *(kein Baustein)* Empfehlung: Widersprüche vor Einreichung auflösen – sie gehören nicht in den Antragtext. |
| 17 | 4 Projektziel | Ziel nicht messbar: kein Ausgangswert, kein Zielwert, keine Abnahmekriterien („Alle Mitarbeiter haben neue Rechner" beschreibt einen Zustand, kein Ziel). | E | *(kein Baustein)* Empfehlung: quantitativ und qualitativ formulieren, je mit Ausgangs- und Zielwert. |
| 18 | 3/4 | Eigenleistung nicht abgegrenzt: „Ich installiere Windows 11 …" trennt nicht, was der Prüfling selbst entscheidet und ausführt und was Dritte leisten (Beschaffung, Administratorrechte, Aussonderung, Support, Abnahme). | E | *(kein Baustein)* Empfehlung: Eigen- und Fremdleistung trennen, sonst ist im Fachgespräch nichts zu verteidigen. |
| 19 | 2 Durchführungszeitraum | Die Terminlage der Sommerprüfung 2027 ist nicht aufgegriffen: Antrag bis 01.03., Themenbestätigung bis 31.03., Durchführung 01.04.–15.05., Doku-Abgabe ca. Mitte Mai, Prüfung Juni–August. | E | *(kein Baustein)* Empfehlung: Zeitraum und 40 h gegen die Terminkette planen; Beginn erst nach Genehmigung. |
| 20 | Formulierung | Umgangssprachliche Kurzbeschreibung in Ich-Form („Ich installiere …", „sind langsam"). Rechtschreib- und Grammatikfehler wurden **nicht** festgestellt. | E | *(kein Baustein)* Empfehlung: sachliche Antragssprache, keine Ich-Form; Antrag vor Einreichung gegenlesen lassen. |
| 21 | Allgemein | Kein Bezug auf die Handreichung der IHK zur Durchführung der Projektarbeit im Beruf Fachinformatiker Systemintegration (MB 04-149). | P-H | „Beachten Sie die Hinweise innerhalb der Handreichung zur Durchführung der Projektarbeit im Beruf Fachinformatiker \[Anwendungsentwicklung | Systemintegration\]" |
| 22 | 5 Zeitplanung | Zeitverteilung ohne Reserve: 1 h Test für 25 Geräte, 4 h Dokumentation für Textteil, Kunden- und Administratordoku sowie Testprotokolle, kein ausgewiesener Puffer. Die 3 h Differenz zur Summenzeile (37 h vs. 40 h) sind entweder Rechenfehler oder eine unbenannte Reserve. | E | *(kein Baustein)* Empfehlung: Test- und Dokumentationszeit sowie eine benannte Pufferzeile innerhalb der 40 h ausweisen. |

### Geprüft und **nicht** beanstandet

- **Gesamtaufwand 40 h = Rahmen 40 h.** Kein Mangel. Der Rahmen ist eine Obergrenze („höchstens"), das Ausschöpfen ist Empfehlung, kein Muss – und 40 h sind kein Ablehnungsgrund.
- **Rechtschreibung und Grammatik:** kein Befund (L-CL-Zeile „Rechtschreibung/Grammatik mangelhaft" greift nicht).
- **Keine Anträge für Smartphone/Tablet und kein WLAN/Internet** – die entsprechenden P-H-Zeilen greifen nicht, weil das Präsentationsmittelfeld fehlt (siehe Zeile 14).
- **Dokumentationsanteil:** Die 20-%-Begrenzung ist per Beschluss des Prüfungsausschusses vom 04.10.2021 entfallen; 4 h Dokumentation sind daher **kein** Beanstandungsgrund. Die Problematik liegt in Zeile 13 (fehlende Kunden-/Administratordoku), nicht in der Stundenverteilung allein.

---

## 3. Rechenprüfung (`python3 scripts/check_antrag.py tests/fixtures/schwacher-antrag.md`)

Profil: FISI, IHK zu Leipzig (FISI-Rahmen höchstens 40 h inkl. Dokumentation).
**Gesamtaufwand: 40 h (Rahmen 40 h – kein Befund).**

| Befund des Skripts | Stufe | Einordnung |
|---|---|---|
| Zeile 19: Summenzeile 40 h, Zeilen ergeben 37 h | P-H | Rechenfehler (siehe Zeile 10) |
| Kein Hinweis gefunden: Abgrenzung / nicht Bestandteil | P-H | Zeile 4 |
| Kein Hinweis gefunden: Projektschnittstellen | P-H | Zeile 6 |
| Kein Hinweis gefunden: Alternativen / Variantenvergleich | P-H | Zeile 8 |
| Kein Hinweis gefunden: Wirtschaftlichkeitsbetrachtung | P-H | Zeile 9 |
| Kein Hinweis gefunden: Testdokumentation / Testprotokoll | P-H | Zeile 12 |
| Kein Hinweis gefunden: Admin-/Benutzer-/Kundendokumentation | P-H | Zeile 13 |
| Kein Hinweis gefunden: Intern/extern bzw. Auftraggeber | P-H | Zeile 7 |
| Kein Hinweis gefunden: Mengengerüst | P-H | Zeile 3 (Mengengerüst vorhanden, aber widersprüchlich und ohne Nutzerzahl) |
| Kein Hinweis gefunden: Präsentationsmittel angegeben | **V** | Zeile 14 |

**Exit-Code 1** = Rechen- oder Rahmenbefund. Exit 0 hätte nicht „bestanden" bedeutet; das Skript ist eine Heuristik und ersetzt die inhaltliche Prüfung nicht.

**Was daraus folgt:** Die 3 h Differenz zwischen Zeilensumme und Summenzeile sind entweder ein Rechenfehler **oder** eine unbenannte Reserve. Beides ist zu bereinigen: entweder eine benannte Pufferzeile („Puffer: benannte Reserve", Teil der 40 h) oder eine korrekte Summenzeile. Die Summe muss **eindeutig** sein – „40 h oder 37 h" ist keine Planung.

---

## 4. Konkrete Überarbeitung

### 4.1 P-A: Zeitplan neu gliedern (fehlende Kernphasen)

Ersetze die Phasentabelle durch eine Gliederung entlang des Software-Lebenszyklus mit Stichpunkten je Phase. Stunden selbst eintragen – die Summe der Zeilen muss die Summenzeile ergeben und darf 40 h nicht überschreiten:

| Phase | Tätigkeiten | Stunden |
|---|---|---|
| Analyse | Ist-Aufnahme Clientlandschaft, Anforderungen je Nutzergruppe, Abnahmekriterien | [[OFFEN]] |
| Konzept und Entscheidung | Variantenvergleich der Umsetzungswege, Kriterien, Wirtschaftlichkeit, dokumentierte Entscheidung | [[OFFEN]] |
| Detailplanung | Ausroll- und Installationsplan, Beschaffung, Testplan, Abstimmung mit den Nutzern | [[OFFEN]] |
| Umsetzung | Installation und Konfiguration auf [[OFFEN: Anzahl]] Clients, [[OFFEN: beteiligte Rollen]] | [[OFFEN]] |
| Test und Qualitätssicherung | Testfälle je Muss-Anforderung, Testprotokoll, Fehlerbehebung | [[OFFEN]] |
| Übergabe | Einweisung, Kunden- und Administratordokumentation, Abnahme | [[OFFEN]] |
| Projektdokumentation | Textteil (15–25 Seiten), Anlagen, Soll-Ist-Vergleich | [[OFFEN]] |
| Puffer | benannte Reserve innerhalb des Rahmens | [[OFFEN]] |
| **Summe** | | **[[OFFEN: höchstens 40 h, Zeilensumme = Summenzeile]]** |

### 4.2 P-A-begleitend: Projektgegenstand in zwei Sätzen schärfen

> Ziel: Es existiert am Ende ein betriebsbereiter, dokumentierter und abgenommener Client-Standard für [[OFFEN: Nutzergruppe]], umgesetzt auf [[OFFEN: Anzahl]] Arbeitsplätzen, mit dem messbaren Effekt, dass [[OFFEN: Ausgangswert]] auf [[OFFEN: Zielwert]] sinkt. Nicht Bestandteil sind [[OFFEN: z. B. Beschaffung, Datenübernahme, Fachanwendungen, Support im Regelbetrieb]].

Die Alternativen, die Wirtschaftlichkeit, die Schnittstellen, die Mengengerüst-Nutzernummer und die Testdokumentation sind im Antrag **anzukündigen** – nicht auszuführen. Das ist der Unterschied zwischen einem Antrag und einer Projektdoku.

### 4.3 Themen-Nachschärfung (Richtungsangebot, kein fertiges Thema)

Die Betriebslage „25 Rechner sind alt" lässt sich zu einem prüfbaren Systemintegrationsprojekt ausbauen. Belastbare Richtung aus der Musterliste: **Konzeption und Einführung einer automatisierten Client-Bereitstellung** (Vergleich der Wege WDS/MDT vs. Intune Autopilot vs. Image-Klonen) inklusive Pilot-Rollout. Dazu kämen Ist-Analyse des Rolloutaufwands, Alternativenvergleich mit Nutzwertanalyse, Amortisation über eingesparte Stunden und Tests am Pilotgerät. Prüfe das gegen die tatsächliche Betriebslage: Gibt es bei euch ein vorhandenes Deployment-Werkzeug, einen Imaging-Prozess, ein Active Directory, eine Softwareverteilung, die als Ausgangspunkt dienen könnte? Und wer entscheidet, ob 25 Clients am Stück oder im Piloten ausgerollt werden? Das sind die Fragen, aus denen ein tragfähiges Thema wird – die Antworten musst du liefern, ich schlage sie nicht fest.

**Rahmenprüfung L-FISI (V):** „Reales betriebliches Projekt, nicht fiktiv; keine Aufgaben, die Ungelernte nach kurzer Einweisung erledigen könnten." Genau an dieser Stelle ist der vorliegende Antrag angreifbar. Das Aufwertungsfeld ist der konzeptionelle Anteil: Analyse, Entscheidung, Test und Übergabe – plus eine belegte Eigenleistung.

### 4.4 Pflichtangaben, die noch fehlen

| Feld | Was hineingehört |
|---|---|
| Durchführungszeitraum | Beginn (erst nach Genehmigung), Ende, Bezug zur Terminkette der Sommerprüfung 2027 |
| Präsentationsmittel | Laptop, Beamer/Monitor, Handout; kein WLAN, kein Internet, keine mobilen Geräte; Demos als Aufzeichnung |
| Anlagen | Testprotokoll, Konzept-/Rollout-Plan, Wirtschaftlichkeitsrechnung, Kunden- und Administratordokumentation, Abnahmeprotokoll – jeweils mit Angabe, was sie belegen |
| Ausgangssituation | Systeme und Geräteliste, Ist-Zustand mit Zahlen, künftige Nutzer und Anforderungen, interne oder externe Projektart, Abgrenzung, Schnittstellen (technisch / personell / organisatorisch) |
| Projektziel | quantitatives und qualitatives Ziel mit Ausgangs- und Zielwert, Alternativenvergleich, angekündigte Wirtschaftlichkeit, Eigenleistung |

---

## 5. Offene Punkte und Rückfragen

**Offene Punkte (nicht aus den Unterlagen belegbar):**

1. **Portal-Feldliste** – das FISI-Antragsformular ist nicht einsehbar (Status NV). Bitte die Feldliste aus dem Azubi-Infocenter übernehmen und den Antrag daran ausrichten.
2. **Genehmigungsbescheid / aktuelles Merkblatt** – Vorrang vor dieser Referenz (Stand 23.10.2026).
3. **Bisherige Hinweise der IHK** – L-CL sieht ab dem dritten fehlerhaften Antrag eine „Genehmigung mit Auflage" vor, die alle nicht beachteten Hinweise auflistet. Falls dir frühere Hinweise vorliegen, ändere die Priorisierung.
4. **Terminkette 2027** – die hinterlegte Terminkette (MB 04-21) ist ohne Jahreszahlen; die Zuordnung der Daten zur Sommerprüfung **2027** ist nicht verifiziert.
5. **Rangfolge der Vorgaben** – Berufsschule oder Betrieb dürfen IHK-Vorgaben nicht verschärfen oder lockern; Abweichungen dort betreffen meist eigene Schularbeiten.
6. **Projektakte** – für die zweite Bearbeitungsrunde würde ich eine `projektakte.md` (Fakten mit Status BELEGT / ANGABE / OFFEN) in deinem Arbeitsverzeichnis anlegen, nicht im Skill-Ordner. Sag Bescheid, dann erstelle ich sie.

**Rückfragen, die ich für die Überarbeitung brauche (bitte gebündelt beantworten):**

1. Sind die 25 Rechner **neu beschafft** oder Altgeräte, die auf Windows 11 migriert werden? Ist die Beschaffung Teil des Projekts?
2. Wie viele Mitarbeiter sind betroffen – 25 oder mehr? Gibt es Nutzergruppen mit unterschiedlichen Anforderungen?
3. Ist es ein internes Projekt (eigene IT) oder ein Kundenprojekt mit externem Auftraggeber?
4. Gibt es vorhandene Werkzeuge, an denen sich das Projekt festmachen lässt (Deployment/Imaging, Softwareverteilung, Active Directory, vorhandene Windows-11-Rollen wie Autopilot)? Wer hat sie entschieden?
5. Wer macht was: du allein, Kollegen, Dienstleister? Wer nimmt am Ende ab?
6. Wie ist der Ist-Aufwand je Gerät heute (Minuten pro Client), und welche Zahl willst du mit dem Projekt verbessern?
7. Gibt es Zeitfenster/Wartungsfenster oder eine Kundenfreigabe, die den Durchführungszeitraum bestimmen?
8. Liegen dir Hinweise der IHK aus einem früheren Antragsversuch vor?

---

## Nächster sinnvoller Schritt

Schick mir die Antworten zu den Rückfragen 1–6 (die Zahlen reichen für die Neustrukturierung), dann bekommst du den Antrag in der korrigierten Feldreihenfolge der Vorlage `templates/ihk-projektantrag.md` mit deinen Fakten und offenen Markern – danach erneut `/fisi-ihk`.

**Hinweis zur KI-Kennzeichnung:** Nach MB 04-122 (Stand März 2026) ist KI-Nutzung bei Projektarbeiten zulässig, muss aber **an jeder Einsatzstelle mit Bezugsquelle und Verwendungsdatum** ausgewiesen und im Literaturverzeichnis unter „Hilfsmittel" geführt werden – sonst gilt sie als unzulässiges Hilfsmittel. Übernimmst du Formulierungen aus diesem Bericht, gehört dazu ein Hinweis wie:
*„Formulierungshilfe: [[OFFEN: Werkzeug und Anbieter]], Modell/Version [[OFFEN: Modell]], verwendet am [[OFFEN: TT.MM.JJJJ]] an dieser Stelle ([[OFFEN: Abschnitt des Antrags]]); Art der Unterstützung: [[OFFEN: z. B. Gliederungsvorschlag, Überarbeitung des eigenen Entwurfs]]."*
Was in der Vorlage inhaltlich steht, formulierst du selbst – die Textbausteine oben sind die Worte der Prüfer, nicht dein Antragstext.

---

*Prüfbasis: `references/ihk-anforderungen.md`, `references/antragspruefung-leipzig.md` (L-CL, Originalwortlaut geladen), `references/checklisten.md`, `references/dokumentarten.md`, `references/integritaet.md`; Rechenprüfung mit `scripts/check_antrag.py`. Zusätzlich unabhängiger Zweitdurchgang ohne meine Vorarbeit (Ergebnis 1 × P-A, 12 × P-H, 6 × E). Der Antrag wurde ausschließlich lesend verwendet; im Skill wurde nichts geändert.*
