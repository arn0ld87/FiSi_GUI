# Prüfbericht: Zentrale Anmeldung am WLAN per RADIUS und Active Directory (/fisi-review, 23.10.2026)
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

Modus: `/fisi-review`. Fundstellen "Z." beziehen sich auf die Zeilen der Datei `gute-doku-formmaengel.md`.

## Grundlage

- **Geprüftes Dokument:** Auszug (ca. 294 Wörter, rund 0,9 Seiten) der Projektdokumentation, Kapitel 1, 2, 4, 5, 6 und 8. Die Kapitel 3 und 7 fehlen, ebenso Deckblatt, Verzeichnisse, Anlagen und Erklärung.
- **Dokumentationsart:** B, IHK-Abschlussprojekt FISI (IHK zu Leipzig), nach deiner Angabe.
- **Mechanische Prüfung:** `check_doc.py` ausgeführt, Befunde sind unten eingearbeitet. Die Nutzwertanalyse habe ich zusätzlich mit `scripts/wirtschaftlichkeit.py nwa` nachgerechnet.
- **Angewandte Vorgaben** (aus `references/ihk-anforderungen.md`, Recherchestand 23.10.2026):
  - Zeitrahmen "höchstens 40 Stunden" inkl. Dokumentation (VO § 20 Abs. 2) – **V**.
  - Änderungen und Abweichungen begründen (L-111) – **V**.
  - Doku-Zeitanteil ca. 20 % (DIHK-UE) – **E**, nicht bindend.
  - Beschriftung und Verzeichnisse laut `checklisten.md` – **E**.
- **Nicht geprüft (im Auszug nicht vorhanden oder nicht prüfbar):**
  - Layout (11 pt, Zeilenabstand 1,5, Blocksatz), Seitenumfang des Textteils (15 bis max. 25 Seiten, soll), Deckblatt, Verzeichnisse, Persönliche Erklärung.
  - Kunden- und Administratordokumentation (laut L-149 beide erforderlich).
  - Projektantrag und Genehmigungsbescheid, also der Abgleich "Antrag zu Doku".
  - Wirtschaftlichkeit und Amortisation (Kapitel 3).
  - Das Bild `bilder/netzplan.png` und die im Test genannte "Anlage" (Log).
- **Unabhängigkeit der Prüfung:** Es stand kein frischer Prüfer-Agent zur Verfügung. Ich habe in einem eigenen Durchgang streng nach der Rubrik `qualitaetspruefung.md` geprüft.
- **Rückfragen** (bitte kurz beantworten, dann kann ich nachschärfen):
  1. Ist das bewusst ein Auszug? Fehlen die Kapitel 3 und 7 in der Abgabefassung oder nur hier?
  2. Sind die 41 h der Stand deines Zeitnachweises, und welchen Stundenrahmen nennt dein Genehmigungsbescheid?
  3. Liegt dir ein neueres Merkblatt oder Bescheid der IHK Leipzig vor, das von der Referenz abweicht? Dann gilt es vorrangig.
  4. Gibt es Nachweise für die positiven Anmeldungen auf Windows, Android und iOS?
  5. Hast du beim Schreiben KI-Werkzeuge genutzt? Dann gilt die Kennzeichnungspflicht der IHK Leipzig (L-KI, Stand 03/2026, V). Ein reines Review fällt nach der Referenz nicht eindeutig darunter; im Zweifel transparent angeben.

## Ergebnis auf einen Blick

Inhaltlich ist der Auszug solide: konkreter Ist-Zustand, echte Alternativen, eigene Entscheidung und Umsetzung, sachliche Sprache ohne Floskeln. Das größte Risiko liegt in deinen eigenen Zahlen: **41 h sind laut Fazit (Z. 61) mehr als der verbindliche Rahmen von 40 h**, und der Test (Z. 57) belegt nur eines der drei messbaren Ziele aus Z. 17. Dazu kommen ein Rechenfehler in der Nutzwertanalyse (FreeRADIUS 6,1 statt 5,9) sowie mehrere Formmängel (Abbildung ohne Beschriftung, Verweis auf eine nicht vorhandene "Abb. 2", Tabellen ohne Beschriftung, Nummerierungssprünge). Die Formmängel sind schnell behoben; die Zeit- und Testfrage braucht inhaltliche Arbeit.

## Bewertung nach Kriterien

| # | Bereich | Stufe (0–3) | Begründung |
|---|---|---|---|
| 1 | Fachlichkeit | 2 | Technik stimmt im Kern: UDP 1812 für RADIUS-Authentifizierung, PEAP-MSCHAPv2 mit Serverprüfung, FreeRADIUS braucht Samba/winbind für AD, Ereignis-ID 6273 als Zugriff verweigert (Z. 35–39, 53, 57). Abzug für den Rechenfehler in Z. 49 und fehlende Versionsangaben (Windows Server, NPS, AP-Modelle, MDM, Client-OS). |
| 2 | Struktur | 2 | Roter Faden bis Entscheidung gut sichtbar (Problem, Ziel, Alternativen, Entscheidung), danach dünn. Sprünge 2 zu 4 und 6 zu 8 (Z. 31, 59), Kapitel 1.2 hat nur ein Unterkapitel (Z. 15). Anforderungen stehen nur als Fließtext in Z. 17. |
| 3 | Praxisbezug | 3 | Realer Betrieb mit Zahlen (60 Mitarbeitende, 48 Geräte, PSK seit 2021 mit Ursache), vorhandene Umgebung (Member-Server, interne CA, MDM) (Z. 9, 35, 53). Der Abgleich mit dem genehmigten Antrag war nicht möglich. |
| 4 | Entscheidungen | 2 | Zwei echte Alternativen, Kriterien, Gewichte, Begründung im Text (Z. 35, 43–49). Mängel: Rechenfehler, Punkteskala nicht definiert, Punktwerte und Gewichte nicht begründet, keine Sicherheits- oder Betriebskriterien. |
| 5 | Wirtschaftlichkeit | n. b. | Kapitel 3 fehlt im Auszug. Kosten tauchen nur als Nutzwertkriterium auf (Z. 47). Bei Art B ist die Wirtschaftlichkeit relevant und in der Abgabefassung nachzuweisen. |
| 6 | Sicherheit | 2 | Positiv: Serverzertifikat aus interner CA, damit Clients den Server prüfen; Stammzertifikat per MDM; keine Geheimnisse im Text (Z. 53, `check_doc.py` 0 Treffer). Offen im Sichtbaren: Ausfallsicherheit des einzelnen NPS, Zertifikatsablauf, Logging und Datenschutz der Anmeldedaten. |
| 7 | Dokumentation | n. b. | Kunden- und Administratordokumentation sowie Anhänge sind nicht Teil des Auszugs. Die "Anlage" in Z. 57 ist nicht benannt. |
| 8 | Quellen | n. b. | Kein Quellenverzeichnis im Auszug. Technische Fremdaussagen (UDP 1812, Ereignis-ID 6273, winbind-Anbindung) stehen ohne Beleg (Z. 35, 39, 57). |
| 9 | Sprache | 3 | Sachlich, konkret, keine Floskeln (`check_doc.py` 0 Treffer), kein KI-Muster erkennbar. Kleinigkeiten: Abkürzungen nicht eingeführt, Mischung aus Ich-Form und Passiv. |
| 10 | Formalien | 2 | Die Beschriftungs- und Nummerierungsmängel sind einzeln leicht behebbar, aber zahlreich: Z. 31, 37, 39, 59 und beide Tabellen. Layout und Verzeichnisse sind nicht prüfbar (Markdown-Auszug). |
| 11 | Eigenleistung | 2 | Ich-Form bei Vergleich, Umsetzung und Zertifikatsverteilung zeigt eigene Entscheidungen (Z. 35, 53). Unklar bleiben der Akteur beim Test (Z. 57, Passiv) und die Abgrenzung zu Kollegen (CA, MDM, AP-Konfiguration). |
| 12 | Prüfungstauglichkeit | 1 | Laut Fazit liegt die Gesamtzeit über dem verbindlichen 40-h-Rahmen (Z. 61). Im Fachgespräch angreifbar sind die falsch gerechnete Nutzwertanalyse, der dünne Test und die fehlende Ausfallsicherheit. |

## Stärken

- **Ist-Zustand mit Zahlen und Ursache (Z. 9):** 60 Mitarbeitende, 48 Geräte, PSK seit 2021 unverändert, weil alle Geräte neu eingerichtet werden müssten. So sieht ein belastbares Problem aus.
- **Ziel mit Zweck (Z. 13):** Das Ziel ist an ein konkretes Szenario geknüpft (ausgeschiedene Mitarbeitende, deaktiviertes AD-Konto) und nicht nur an ein Produkt.
- **Echter Alternativenvergleich mit Begründung im Text (Z. 35):** NPS gegen FreeRADIUS, mit sachlichem Grund (Lizenz vorhanden, Team-Know-how, zusätzliche winbind-Anbindung bei FreeRADIUS).
- **Entscheidung ist robust (nachgerechnet, steht nicht im Dokument):** Bei gleichen Gewichten ergibt sich NPS 7,5 gegen FreeRADIUS 6,75. Ohne das Kriterium Know-how ergibt sich 8,1 gegen 7,0. Das Ergebnis hängt also nicht an einer einzelnen Gewichtung. Das solltest du im Fachgespräch sagen können.
- **Sicherheitsbewusste Umsetzung (Z. 53):** Du benennst, warum das Serverzertifikat nötig ist (Serverprüfung bei PEAP-MSCHAPv2). Der fehlende Screenshot ist ehrlich als `[[NACHWEIS]]` markiert und nicht erfunden.
- **Konkreter Negativtest (Z. 57):** Mit Ereignis-ID 6273 benennst du ein nachprüfbares Merkmal.
- **Ehrliches Fazit zur Zeit (Z. 61):** Abweichung (41 statt 39 h) und Grund (iOS-Zertifikatsverteilung) werden genannt, nicht verschwiegen.
- **Sprache und Hygiene:** 0 Floskeln, 0 Geheimnisse, Summenzeile der Projektplanung stimmt (39 h, nachgerechnet).

## Befunde nach Schweregrad

### KRITISCH

Keine Befunde dieser Stufe im vorliegenden Auszug. Vorbehalt: Antragsbezug, Eigenleistung im Detail, Wirtschaftlichkeit und Anlagen waren nicht prüfbar.

### HOCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| H1 | Fazit Z. 61; Planung Z. 21–29 | Die Gesamtzeit beträgt 41 h. Der Plan nutzte 39 von 40 h, also nur 1 h Puffer. Die Dokumentation hat 6 h, das sind rund 15 % (DIHK-Empfehlung ca. 20 %, E). Die Mehrzeit von 2 h ist nur mit einem Satz begründet und nicht belegt. | VO § 20 Abs. 2 (V) gibt "höchstens 40 Stunden" inkl. Dokumentation vor. Welche Folge eine Überschreitung hat, steht **nicht** in den Referenzen: `[[PRÜFEN: Konsequenz einer Überschreitung des 40-h-Rahmens bei IHK Leipzig bzw. Prüfungsausschuss klären]]`. Ein Prüfer wird die Zahl sofort sehen. | Zeitnachweis und Projekttagebuch prüfen: Sind 41 h tatsächlich im bestätigten Zeitnachweis, oder zählt ein Teil nicht zur Projektzeit? Falls die 41 h stimmen, den Ausschuss früh ansprechen (L-111: Abweichung begründen, bei Nichtrealisierbarkeit sofort IHK kontaktieren) und im Fazit eine Soll-Ist-Tabelle je Phase einfügen. |
| H2 | Kap. 6, Z. 57; Kriterien Z. 17 | Es ist genau ein Test beschrieben (deaktiviertes Konto wird abgewiesen). Nicht belegt sind die Anmeldung mit AD-Konto auf Windows, Android und iOS sowie "Umstellung ohne Ausfall". Es gibt keinen Testfall mit Erwartung, Datum und Tester, und "siehe Anlage" nennt keine Anlagennummer. | Von drei messbaren Zielen ist höchstens eines belegt. Jede Muss-Anforderung braucht mindestens einen Test mit Nachweis (`techcheck.md`, Abschnitt Tests; `dokumentarten.md` B.4). Ohne Test ist das Ziel nicht belegt. | Anforderungen in Z. 17 nummerieren (A1 bis A4), je Anforderung einen Testfall mit Vorbedingung, Erwartung, Ergebnis, Nachweis und Datum anlegen (Vorlage `templates/testprotokoll.md`). Fehlende Nachweise als `[[NACHWEIS: …]]` markieren, nicht auslassen. Anlage benennen ("Anlage 3"). Beim Log den Reason Code mit angeben, damit klar ist, dass das Konto wegen "deaktiviert" abgewiesen wurde und nicht wegen eines Zertifikatsproblems. |

### MITTEL

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| M1 | Nutzwert Z. 43–49 | Nachgerechnet (auch mit `wirtschaftlichkeit.py nwa`): NPS 8,10 stimmt, **FreeRADIUS ergibt 6,10, nicht 5,9**. Die Punkteskala (1–10?) ist nicht definiert, Punktwerte und Gewichte sind nicht begründet. Es fehlen Sicherheits- und Betriebskriterien (EAP-TLS-Fähigkeit, Logging, Ausfallsicherheit). Kosten stehen bei beiden auf 8, ohne Herleitung. | Ein Rechenfehler in der Entscheidungsgrundlage fällt im Fachgespräch sofort auf und lässt Zweifel an der ganzen Tabelle aufkommen. Die Reihenfolge bleibt richtig; `check_doc.py` erkennt gewichtete Summen nicht, der Fehler fällt dort nicht auf. | Wert auf 6,1 korrigieren. Skala und Bewertungsmaßstab nennen (z. B. 0 bis 10 nach definierten Kriterien). Je Kriterium in 1–2 Sätzen begründen, warum die Punkte so vergeben wurden. Optional einen Satz zur Robustheit des Ergebnisses (siehe Stärken). |
| M2 | Abbildung Z. 37, 39 | Das Bild hat keine Beschriftung "Abb. N: …". Der Text verweist auf "Abb. 2", es gibt aber keine Abbildung 2 (`check_doc.py`). Das Bild selbst lag nicht vor und ist daher nicht geprüft. | Beschriftung und Textverweis sind Checklistenpunkt [E]. Ein toter Verweis wirkt unfertig. | Beschriften ("Abb. 1: Netzplan WLAN-Authentifizierung") und den Verweis auf "Abb. 1" korrigieren. Im Netzplan Hostnamen und IP-Adressen so wählen, dass sie zu den übrigen Kapiteln passen. |
| M3 | Tabellen Z. 21–29, 43–49 | Beide Tabellen haben keine Beschriftung "Tabelle N: …" und werden im Text nicht referenziert. | Checklistenpunkt [E] ("alle Tabellen beschriftet und im Text referenziert"). | Beschriften und im Fließtext verweisen ("Tabelle 2 zeigt die Gewichtung der Kriterien"). |
| M4 | Fazit Z. 61 | Das Fazit enthält nur den Zeitvergleich. Die Zielerreichung der Kriterien aus Z. 17 wird nicht bewertet. Die Mehrzeit ist keiner Phase zugeordnet. Lessons Learned und Ausblick fehlen im Auszug. | Der Soll-Ist-Vergleich verlangt Zeit, Kosten **und** Ziele (`checklisten.md`). Ohne Zielvergleich bleibt offen, ob das Projekt sein Ziel erreicht hat. | Je messbarem Kriterium "erfüllt / teilweise / nicht erfüllt" mit Verweis auf den Test. Mehrzeit der Phase zuordnen (Umsetzung oder Test?) und mit dem Projekttagebuch belegen. |
| M5 | Umsetzung Z. 53 | Die Umsetzung besteht aus zwei Sätzen. Versionen fehlen (Windows Server, NPS-Rolle, Zertifikatsvorlage, MDM-Produkt, Android/iOS-Versionen, AP-Modelle). Details fehlen: Zertifikatsvorlage, Gültigkeit, Servername im Client-Profil, Netzwerkrichtlinie und EAP-Typ. Der Screenshot ist als `[[NACHWEIS]]` offen. | Ohne Versionen ist die Konfiguration nicht nachvollziehbar (`techcheck.md`, Allgemein). Zu kurz, um die Eigenleistung zu zeigen; ein Prüfer fragt genau hier nach. | Nur das Wesentliche ergänzen: Entscheidungen mit Begründung (warum PEAP-MSCHAPv2 und nicht EAP-TLS, warum diese Laufzeit des Zertifikats) und die Eigenleistung benennen. Lange Konfiguration in den Anhang. |
| M6 | Architektur Z. 35, 39 | Ein einzelner NPS authentifiziert alle APs. Fällt NPS, AD oder die CA aus (oder läuft das Serverzertifikat ab), ist die WLAN-Anmeldung für alle gestört. Vorher war der PSK unabhängig vom AD. Das Dokument äußert sich dazu nicht. | Single Point of Failure, im Kontext AD analog zu "mindestens zwei DCs" (`techcheck.md`). Klassische Prüferfrage. | Entweder zweiten NPS einplanen oder als bewusst akzeptiertes Restrisiko mit Begründung und Notfallmaßnahme dokumentieren. Zertifikatsablauf in den Betrieb aufnehmen. |
| M7 | Eigenleistung Z. 57, 53 | Beim Test steht nur "wurde abgewiesen"; wer getestet hat, bleibt offen. Unklar ist auch, wer CA, MDM und AP-Konfiguration verantwortet. | Rubrik 11 verlangt Eigen- und Fremdleistung erkennbar getrennt. | Ein Satz: "Ich habe … getestet." Fremdleistungen (z. B. Pflege der CA durch Kollegen) benennen. |

### NIEDRIG

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| N1 | Z. 31, 59 | Nummerierungssprünge 2 zu 4 und 6 zu 8 (`check_doc.py`). Kapitel 3 (Analyse inkl. Anforderungen und Wirtschaftlichkeit) und 7 (Übergabe) fehlen. | Bei einem bewusst gekürzten Auszug harmlos, in der Abgabefassung ein Mangel; fehlten die Kapitel wirklich, wäre es **HOCH** (Wirtschaftlichkeit und Übergabe sind Teil des Handlungszyklus). | Auslassungen im Auszug kenntlich machen ("[Kapitel 3 hier ausgelassen]"). In der Abgabefassung durchgängig nummerieren. |
| N2 | Z. 15 | Kapitel 1.2 hat nur das Unterkapitel 1.2.1 (`check_doc.py`, Gliederungsregel mind. zwei). | Formale Gliederungsregel des Skills, keine IHK-Vorgabe. | 1.2.1 in den Fließtext von 1.2 übernehmen oder ein zweites Unterkapitel ergänzen (z. B. 1.2.2 Abgrenzung). |
| N3 | Z. 9–17, 39, 53 | Abkürzungen nicht eingeführt: PSK, WPA2/WPA3, MDM, AP, UDP, PEAP-MSCHAPv2. Ein Abkürzungsverzeichnis ist im Auszug nicht vorhanden. | Checklistenpunkt [E]. | Beim ersten Auftreten ausschreiben und ins Abkürzungsverzeichnis aufnehmen. |
| N4 | Z. 13, 57, 61 | Mischung aus Ich-Form (Z. 35, 53) und Passiv ("Ziel war", "wurde abgewiesen", "wurde abgeschlossen"). | Konsistenz der Perspektive (`schreibstil.md`); beim Test ist der Akteur nicht egal. | Ich-Form durchhalten, wo es um eigenes Handeln geht (siehe M7). |
| N5 | Z. 35, 39, 57 | Fremdaussagen ohne Quelle: UDP 1812 für RADIUS, Bedeutung der Ereignis-ID 6273, winbind-Anbindung. | Ohne Beleg nicht nachprüfbar. | `[[QUELLE: Herstellerdokumentation (Microsoft Learn, FreeRADIUS) mit Version und Abrufdatum]]` ergänzen. |
| N6 | Z. 17 | "Umstellung ohne Ausfall außerhalb eines Wartungsfensters" ist mehrdeutig (kein Ausfall im Regelbetrieb, oder Umstellung nur im Wartungsfenster?). | Ein messbares Kriterium muss eindeutig sein, sonst ist es nicht testbar (siehe H2). | Eindeutig formulieren, z. B. "Die Umstellung erfolgt im Wartungsfenster; im Regelbetrieb kommt es zu keinem Ausfall." |

## Fehlende Belege

- **Platzhalter laut `check_doc.py`:** 1 offen, `[[NACHWEIS]]` Screenshot MDM-Profil (Z. 53). `[[OFFEN]]`, `[[QUELLE]]`, `[[PRÜFEN]]`: 0. Mit den Ergänzungen aus diesem Bericht kommen mindestens 4 weitere Marker dazu, siehe unten.
- **Nachweisbedürftig (bisher ohne Marker):**
  - 41 h Gesamtzeit und die 2 h Mehrzeit für die iOS-Zertifikatsverteilung (Zeitnachweis, Projekttagebuch) – `[[NACHWEIS]]`.
  - Positive Anmeldetests auf Windows, Android und iOS (Z. 17) – `[[NACHWEIS]]`.
  - Test zur unterbrechungsfreien Umstellung – `[[NACHWEIS]]`.
  - Die im Test genannte Anlage mit dem NPS-Log (Z. 57): nicht benannt und nicht im Auszug, daher nicht prüfbar.
  - Konsequenz der 40-h-Überschreitung – `[[PRÜFEN]]`.
- **Quellenbedürftig:** UDP 1812, Ereignis-ID 6273, winbind-Anbindung bei FreeRADIUS (Z. 35, 39, 57) – `[[QUELLE]]`.
- **Als Angabe des Prüflings übernommen (nicht geprüft):** 60 Mitarbeitende, 48 Geräte, PSK seit 2021 (Z. 9). Plausibel; im Fachgespräch bitte belegbar halten (z. B. Inventarliste).
- **Mechanische Befunde `check_doc.py`:** 0 Geheimnisse, 0 Floskeln, 0 unbelegte Behauptungen (Heuristik), 0 Rechenfehler in Summenzeilen, 3 Gliederungsbefunde, 3 Abbildungs- und Tabellenbefunde. Die Heuristik prüft nur Summenzeilen und fand den gewichteten Fehler in Z. 49 nicht; er wurde manuell nachgerechnet.

## Empfohlene nächste Schritte

1. **Zeitfrage klären (H1):** Zeitnachweis und Projekttagebuch prüfen, Genehmigungsbescheid auf den Stundenrahmen ansehen, bei bestätigter Überschreitung beim Ausschuss nachfragen. Danach im Fazit eine Soll-Ist-Tabelle je Phase und die Zielerreichung je Kriterium ergänzen (M4).
2. **Anforderungen und Tests verknüpfen (H2):** Kriterien aus Z. 17 nummerieren, je Anforderung einen Testfall mit Ergebnis und Nachweis (Windows, Android, iOS, Negativtest, Umstellung), Anlage benennen.
3. **Entscheidungsgrundlage und Form bereinigen (M1 bis M3, N1):** FreeRADIUS auf 6,1 korrigieren, Skala und Punktbegründung ergänzen. Abbildung und beide Tabellen beschriften, "Abb. 2" korrigieren, Auslassungen im Auszug kenntlich machen. Zum Schluss einen Satz zur Ausfallsicherheit des NPS (M6) ergänzen, damit du die Prüferfrage "Was passiert, wenn der NPS ausfällt?" beantworten kannst.

## Bewertungsmaßstab

Skala 0–3 je Kriterium wie in `references/qualitaetspruefung.md`.

- **Im Auszug beurteilbar (Kriterien 1–4, 6, 9–12):** 19 / 27 Punkte, das sind **70 %** (Orientierung).
- **Strenge Zählung nach dem Wortlaut der Skala** ("0 – nicht beurteilbar"): Die Kriterien 5, 7 und 8 würden als 0 zählen, das ergibt 19 / 36, also 53 %. Dieser Wert benachteiligt den Auszug und ist weniger aussagekräftig.
- **Kriterien "n. a.":** keine im Sinne der Rubrik (Wirtschaftlichkeit ist bei Art B relevant). Die Kriterien 5, 7 und 8 sind mit "n. b." markiert, weil sie am Auszug nicht beurteilbar sind, nicht weil sie entfallen.
- Bei weniger als einer Seite Text ist die Prozentzahl nur eine grobe Orientierung. Kein Notenwert, keine Punkteprognose nach IHK-Schlüssel.
