Modus: `/fisi-review`. Art: B (IHK-Abschlussprojekt, FISI, IHK zu Leipzig), Entwurfsstand. Die Datei ist ein Auszug (Kapitel 3, 5 und 7 fehlen, siehe unten). Ich habe sie mit `check_doc.py` (Exit 0) und einem eigenen strengen Durchgang nach `qualitaetspruefung.md` geprüft. Einen frischen Agenten habe ich nicht gestartet.

# Prüfbericht: Zentrale Anmeldung am WLAN per RADIUS und Active Directory (/fisi-review, 09.12.2026)
> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Grundlage
- Geprüft: `tests/fixtures/gute-doku-formmaengel.md` (294 Wörter, Markdown, Ich-Form durchgehend). Keine Konvertierungswarnung (kein DOCX/PDF).
- Skript `check_doc.py`: Exit 0, d. h. kein Befund, der den Exit-Code ändert, kein Urteil über die Qualität. Gemeldet wurden 1 Platzhalter, 2 Nummerierungssprünge, 1 Gliederungsregel, 2 Abbildungsbefunde, 1 Tabellenbefund. „Absätze ohne prüfbaren Beleg“: 0 Kandidaten.
- Nachgerechnet habe ich mit `python3 -c` die Nutzwertanalyse und im Kopf die Stundensumme (5+7+13+5+3+6 = 39, stimmt).
- Vorgaben: `ihk-anforderungen.md` (V: 40-h-Rahmen nach VO § 20; Abbildungs-/Tabellenbeschriftung nur E; KI-Ausweis V nach L-KI), `techcheck.md` (WLAN/802.1X), `schreibstil.md` (acht Fragen).
- Nicht geprüft: Deckblatt, Verzeichnisse, Layout (11 pt, 1,5 Zeilen, Blocksatz), Seitenzahl, Anlagen, Kunden- und Administratordokumentation, Literaturverzeichnis, Glossar, Genehmigungsbescheid und Antrag. Sie liegen im Auszug nicht vor.
- Die Kapitel 3, 5 und 7 fehlen. Ob es sich um einen Auszug oder um Lücken im Aufbau handelt, ist offen (siehe Rückfragen). Ich gehe von einem Auszug aus (Annahme).

## Ergebnis auf einen Blick
Das größte Risiko ist der Stundenrahmen: Das Fazit nennt 41 Stunden, die VO erlaubt „höchstens 40“ für Projektarbeit und Dokumentation (V). Die Entscheidung NPS gegen FreeRADIUS ist nachvollziehbar begründet. Der Nutzwert von FreeRADIUS ist aber falsch gerechnet (6,1 statt 5,9), und der Test belegt nur eines der drei messbaren Ziele, nämlich die Abweisung des deaktivierten Kontos. Dazu kommen Formmängel bei Nummerierung und Beschriftungen. Sprachlich ist der Text sachlich und konkret.

## Bewertung nach Kriterien
| # | Bereich | Stufe (0–3) | Begründung |
|---|---|---|---|
| 1 | Fachlichkeit | 2 | Verfahren stimmt: PEAP-MSCHAPv2 mit Serverzertifikat aus interner CA und per MDM verteiltem Stammzertifikat (Kap. 5), Ereignis-ID 6273 als Ablehnung im NPS-Log (Kap. 6). Es fehlen Windows-Server-Version, Nennung von EAP-TLS als stärkerer Alternative und RADIUS-Shared-Secret (techcheck, WLAN/802.1X). |
| 2 | Struktur | 2 | Roter Faden vorhanden (Problem 1.1, Ziel 1.2, Alternativen 4.1, Entscheidung 4.2, Umsetzung, Test, Fazit). Gliederung springt 2 → 4 und 6 → 8, Kap. 1.2 hat nur ein Unterkapitel. |
| 3 | Praxisbezug | 2 | Konkreter Betrieb (60 Mitarbeitende, 48 Geräte, PSK seit 2021 unverändert, Kap. 1.1). Der Auszug zeigt wenig vom realen Ablauf (Rollout auf 48 Geräte). |
| 4 | Entscheidungen | 2 | Zwei echte Alternativen mit Begründung (Lizenz, Team-Know-how, Samba/winbind-Aufwand, 4.1). Rechenfehler in 4.2, Gewichtung und Punkteskala nicht begründet. |
| 5 | Wirtschaftlichkeit | n. a. | Im Auszug nicht enthalten. „Kosten 8/8“ in 4.2 ohne Zahlen (siehe Befund 6). |
| 6 | Sicherheit | 2 | Serverprüfung durch Zertifikat, Konto-Deaktivierung als Ziel, keine Geheimnisse (Skript: 0). Nicht erwähnt: Shared Secret je AP, Ausfallsicherheit bei nur einem NPS, Datenschutz. |
| 7 | Dokumentation | n. a. | Kunden-/Admindoku und Anlagen liegen nicht vor („siehe Anlage“ in Kap. 6 ist im Auszug nicht auflösbar). |
| 8 | Quellen | n. a. | Kein Literaturverzeichnis im Auszug; der Text enthält keine Fremdzitate. |
| 9 | Sprache | 3 | Sachlich, aktiv, konkret, keine Floskeln (Skript: 0), Ich-Form einheitlich. |
| 10 | Formalien | 1 | Bild ohne Beschriftung, Verweis „Abb. 2“ ohne Ziel, zwei Tabellen ohne Beschriftung, Nummerierungssprünge. Layout und Verzeichnisse nicht prüfbar. |
| 11 | Eigenleistung | 2 | „Ich habe verglichen / eingebunden / verteilt“ (4.1, 5). Abgrenzung zu MDM-Team und CA-Betreibern fehlt. |
| 12 | Prüfungstauglichkeit | 1 | Test belegt nur 1 von 3 Zielen, Zeitüberschreitung nicht begründet belegt (Kap. 6, 8). Im Fachgespräch sind „ohne Ausfall“ und iOS offene Angriffsflächen. |

## Stärken
- 4.1: Die Entscheidung ist mit betrieblichen Gründen unterlegt (bereits lizenziert, Teamkenntnis, Mehraufwand durch Samba/winbind), nicht mit Marketingsprache.
- 5: Der Satz „damit die Clients bei PEAP-MSCHAPv2 den Server prüfen können“ nennt den Zweck der Zertifikatsverteilung. Das ist genau der Punkt, an dem PEAP sonst unsicher ist.
- 8: Die Abweichung (41 statt 39 h) wird offen genannt und mit einer Ursache versehen.
- 1.2.1: Die Ziele sind überprüfbar formuliert (deaktiviertes Konto wird abgewiesen).
- Stunden-Phasensumme (39 h) stimmt, Nutzwert für NPS (8,1) stimmt.

## Befunde nach Schweregrad
### KRITISCH
Keine festgestellt. Der KI-Prüfpunkt ist offen, siehe Rückfragen.

### HOCH
| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| H1 | Kap. 8 „mit 41 statt 39 Stunden abgeschlossen“ | Beobachtung: 41 h Ist. Maßstab: „höchstens 40 Stunden“ für Projektarbeit inkl. Dokumentation (VO § 20 Abs. 2, V); im Antrag ist Überschreitung P-A. Ob die 41 h die Dokumentation enthalten, steht nicht im Auszug. | Bei Zählung inkl. Doku liegt der Ist-Wert über dem verbindlichen Rahmen. Ein Prüfer sieht das sofort. | Klären, was die 41 h umfassen, und das mit dem Zeitnachweis belegen. Wenn die 41 h stimmen: mit dem Betreuer und der IHK klären, wie die 2 Stunden zu behandeln sind. Nicht umrechnen oder runden. Ist-Stunden je Phase in einer Soll-Ist-Tabelle ausweisen. |
| H2 | Kap. 6 „Ein deaktiviertes Testkonto wurde abgewiesen“ | Beobachtung: ein Testfall, Nachweis „siehe Anlage“ (im Auszug nicht auflösbar). Die Ziele aus 1.2.1 nennen Anmeldung mit AD-Konto auf Windows, Android und iOS und Umstellung ohne Ausfall. Dazu steht im Dokument kein Test (im Dokument nicht enthalten, nicht „nicht gemacht“). Maßstab: techcheck „Tests“ (jede Muss-Anforderung mindestens ein Testfall, Positiv- und Negativtest, Ergebnis mit Nachweis und Datum). | Tests/Abnahme sind im Leipziger Raster mit 6 von 60 Punkten das größte Einzelkriterium der Doku. Ohne Positivtests je Plattform ist das Projektziel nicht belegt. | Je Ziel aus 1.2.1 einen Testfall mit erwartetem Ergebnis, Durchführungsdatum und Nachweis (Tabelle: Anforderung → Test → Ergebnis). Falls die Positivtests gemacht wurden, sie ergänzen. Falls nicht, im Fazit ehrlich als offen ausweisen. |

### MITTEL
| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| M1 | 4.2 Tabelle, Zeile Nutzwert FreeRADIUS | 0,4·6 + 0,3·4 + 0,2·8 + 0,1·9 = 6,1; im Text steht 5,9. NPS stimmt (8,1). | Tragende Entscheidungszahl falsch; die Rangfolge bleibt gleich, aber ein Prüfer rechnet nach. | Auf 6,1 korrigieren (Rechenweg per Skript prüfbar) und alle Stellen, die 5,9 zitieren, anpassen. |
| M2 | 4.2 Tabelle | Gewichte (40/30/20/10 %) und Punktevergabe (z. B. NPS „Integration AD“ 9, FreeRADIUS 6) ohne Begründung; „Kosten 8/8“ ohne Beträge. | Variantenvergleich zählt 3 Punkte; unbegründete Zahlen wirken gesetzt. | Je Kriterium ein Satz Begründung, Skala nennen (z. B. 0–10), bei Kosten die Zahlen aus der Kostenrechnung referenzieren. |
| M3 | 1.2.1 und Kap. 8 | Das Fazit bewertet nur die Stunden. Ein Soll-Ist-Vergleich der drei messbaren Ziele fehlt (im Auszug). | Fazit (2 Punkte) und die acht Fragen (Nr. 7) verlangen den belegten Vergleich. | Fazit mit Tabelle: Ziel – erreicht ja/nein/teilweise – Beleg. |
| M4 | Kap. 5 gegenüber Kap. 8 | Die Mehrzeit „durch die Zertifikatsverteilung auf iOS“ taucht in Kap. 5 nicht auf (dort nur Android/iOS gemeinsam, „per MDM“). | Eine Abweichung, die erst im Fazit erscheint, ist für den Leser nicht nachvollziehbar. | In Kap. 5 das iOS-Problem beschreiben (Ursache, Lösung, Dauer). Der Beleg fehlt (siehe Fehlende Belege). |
| M5 | Kap. 4/5, techcheck „WLAN/802.1X“ | Fachliche Lücken: keine Versionsangabe (Windows Server, NPS), EAP-TLS als stärkere Alternative nicht genannt, Shared Secret nicht erwähnt, Credential Guard nicht berücksichtigt, nur ein NPS (Ausfall = kein WLAN-Login). Zusatz: „WPA2/WPA3-Enterprise“ in 1.2 ist so pauschal, ob die AP-Hardware beides kann, ist nicht belegt. | Für das Fachgespräch absehbare Fragen. Versionen fehlen für die Nachvollziehbarkeit. | Version nennen, einen Satz zu EAP-TLS und Redundanz („nicht umgesetzt, weil …“), Shared-Secret-Handling erwähnen (ohne das Secret zu nennen). WPA3-Aussage prüfen: `[[PRÜFEN: AP-Modelle und WPA3-Enterprise-Unterstützung]]`. |
| M6 | 4.1, Abbildung `bilder/netzplan.png`; Text „Abb. 2“ | Bild ohne Beschriftung „Abb. N: …“; Verweis auf Abb. 2, eine Abbildung 2 gibt es nicht. | Beschriftung und Verweis sind E, aber ein Verweis ins Leere fällt auf. | Beschriften („Abb. 1: Netzplan …“) und den Verweis korrigieren. |
| M7 | Kap. 2 und 4.2 | Zwei Tabellen ohne Beschriftung. | E (Checkliste „alle Abbildungen/Tabellen beschriftet und referenziert“). | „Tabelle 1: Zeitplan“, „Tabelle 2: Nutzwertanalyse“ und im Text darauf verweisen. |
| M8 | Gliederung: 2 → 4, 6 → 8 | Kapitel 3, 5 fehlen/springen, 7 fehlt. | Wenn es kein Auszug ist, fehlen Kapitel (z. B. Anforderungen, Kosten, Übergabe). | Siehe Rückfragen. Nummerierung am Ende prüfen. |

### NIEDRIG
| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| N1 | Kap. 1.2 | Nur ein Unterkapitel (1.2.1). | Gliederungsregel: mind. zwei. | 1.2.1 in den Text von 1.2 ziehen oder ein zweites Unterkapitel anlegen (z. B. Abgrenzung). |
| N2 | Kap. 5 | Platzhalter `[[NACHWEIS: Screenshot MDM-Profil]]` offen. | Dokument mit offenen Markern ist nicht abgabefertig. | Screenshot einfügen und Marker entfernen. |
| N3 | Kap. 4.1, Satz 1 | „NPS … mit FreeRADIUS … verglichen“: Als Satz verständlich, aber lang. Der Vergleichsmaßstab (Kriterien) steht erst in 4.2. | Lesefluss. | Kriterien in 4.1 kurz ankündigen. |

## Fehlende Belege
- Kap. 5: Screenshot MDM-Profil (offener Platzhalter, 1 laut `check_doc.py`).
- Kap. 6: Log-Auszug mit Ereignis-ID 6273 und Datum in einer Anlage, im Auszug nicht auflösbar.
- Kap. 8: Zeitnachweis für die 41 h und Beleg für die Ursache (iOS-Zertifikatsverteilung).
- Kap. 1.1: „seit 2021 nicht geändert“ und „48 Geräte“ (Angabe des Prüflings, Quelle: Inventarliste o. Ä.).
- Positivtests je Plattform und der Nachweis „ohne Ausfall“ (siehe H2).
- Platzhalter laut `check_doc.py`: 1 `[[NACHWEIS]]`, 0 `[[OFFEN]]`, 0 `[[QUELLE]]`, 0 `[[PRÜFEN]]`. Mein Vorschlag in M5 würde ein `[[PRÜFEN]]` ergänzen.

## Prüfpunkt KI-Kennzeichnung
- Ob KI-Einsatz bekannt ist: Eine Projektakte liegt nicht vor, der Nutzer hat nichts angegeben. Beim Review selbst habe ich den Text nicht verändert.
- Im Auszug sind keine Kennzeichnung an Einsatzstellen und kein Abschnitt „Hilfsmittel“ vorhanden (Literaturverzeichnis liegt nicht vor).
- Einstufung: Der Punkt beruht auf der Angabe des Prüflings (hier: keine Angabe). Ohne bekannten Einsatz kein Befund. Wurde KI verwendet und fehlt die Kennzeichnung, wäre das bei einer Abgabefassung KRITISCH, bei diesem Entwurf HOCH (Maßstab L-KI, `ihk-anforderungen.md` §6).

## Rückfragen an den Prüfling
1. Ist die Datei ein Auszug? Falls nein: Was steht in den fehlenden Kapiteln 3, 5 und 7, oder fehlen sie wirklich?
2. Was umfassen die 41 Stunden (inkl. Dokumentation?), und was steht im bestätigten Zeitnachweis?
3. Wurden Positivtests auf Windows, Android und iOS durchgeführt, und gibt es Belege?
4. Wurde bei der Erstellung oder Überarbeitung dieses Textes KI eingesetzt? Wenn ja: Soll ich die Kennzeichnung (Werkzeug, Modell, Datum, Einsatzstelle) und den Abschnitt „Hilfsmittel“ jetzt als Vorlage einfügen? Ohne dein Ja füge ich nichts ein.
5. Liegen neuere Unterlagen vor (Genehmigungsbescheid, aktuelles Merkblatt)? Sie gehen dieser Referenz (Stand 02.12.2026) vor.
6. Sollen die Kriterien für Wirtschaftlichkeit, Kundendoku und Quellen in einem Durchlauf mit dem vollständigen Dokument geprüft werden?

## Empfohlene nächste Schritte
1. Stundenfrage (H1) klären und eine Soll-Ist-Tabelle mit Ist-Stunden je Phase aufnehmen.
2. Testkapitel ausbauen (H2): Tabelle Anforderung → Testfall → erwartetes Ergebnis → Ergebnis mit Nachweis und Datum, einschließlich Positivtests und iOS-Problem.
3. 4.2 korrigieren (M1/M2): 6,1 statt 5,9, Gewichte und Punkte kurz begründen; danach Abbildungs-/Tabellenbeschriftungen und Nummerierung bereinigen (M6–M8).

## Bewertungsmaßstab
Skala 0–3 je Kriterium wie in `qualitaetspruefung.md`; Gesamtorientierung 17 / 27 Punkten (63 %), nur als Orientierung, kein Notenwert. Kriterien „n. a.“: 5 Wirtschaftlichkeit, 7 Dokumentation und 8 Quellen, weil im Auszug nicht enthalten bzw. nicht beurteilbar; sie sind aus der Gesamtorientierung herausgerechnet. Das Kriterium 10 (Formalien) ist nur auf Beschriftungen und Nummerierung gestützt.

Notiz: Eine Projektakte habe ich nicht angelegt. Prüfmodi bieten sie am Ende an: Soll ich eine `projektakte.md` in deinem Arbeitsverzeichnis anlegen und die offenen Punkte (H1, H2, fehlende Belege) eintragen?
