# Prüfbericht: Zentrale Anmeldung am WLAN per RADIUS und Active Directory (/fisi-review, 2026-12-02)

> Simulation zur Vorbereitung – keine offizielle IHK-Bewertung und keine verlässliche Notenprognose.

## Grundlage

- Geprüft: `tests/fixtures/gute-doku-formmaengel.md` (Auszug mit Kapiteln 1, 2, 4, 5, 6, 8; ca. 294 Wörter).
- Dokumentationsart: vermutlich B (IHK-Abschlussprojekt), angenommen aus Titel und Inhalt. Bitte bestätigen.
- Angewandte Vorgaben: Pflichtteile laut `ihk-anforderungen.md` §4 (V) und Kriterium 12; Eigenständigkeit und KI-Kennzeichnung laut §5 und §6 (V). Die Tabellen der IHK-Referenz kamen beim Lesen nur teilweise an. Die Vorgaben zu Seitenumfang und Deckblatt konnte ich daher nicht vollständig gegen die Referenz prüfen.
- Mechanisch geprüft: `check_doc.py` (Exit 0). Ergebnis: 1 Platzhalter `[[NACHWEIS]]` (Z. 53), 3 Gliederungsbefunde, 3 Abbildungs-/Tabellenbefunde. Exit 0 heißt nicht abgabefertig.
- Zusätzlich nachgerechnet: die gewichtete Nutzwertsumme in Kapitel 4.2 (Python, nicht über `wirtschaftlichkeit.py`).
- Nicht geprüft: Anhänge (Ereignisprotokoll, Screenshots), Deckblatt, Inhaltsverzeichnis, Literaturverzeichnis (im Auszug nicht enthalten).
- KI-Einsatz: nichts bekannt. Der Punkt beruht auf Ihrer Angabe (siehe Rückfragen).

## Ergebnis auf einen Blick

Größtes Risiko: Der Nutzwert von FreeRADIUS ist falsch (5,9 statt 6,1). Die Entscheidung für NPS bleibt zwar gültig, aber ein Prüfer findet den Fehler sofort. Zweitens: Die Tests decken nur einen von vier Messkriterien ab (nur deaktiviertes Konto), und Wirtschaftlichkeit, Übergabe sowie Kunden- und Administratordokumentation fehlen im Auszug. Die Umsetzung ist fachlich korrekt, aber knapp.

## Bewertung nach Kriterien

| # | Bereich | Stufe (0–3) | Begründung |
|---|---|---|---|
| 1 | Fachlichkeit | 2 | PEAP-MSCHAPv2 mit Serverzertifikatsprüfung (Kap. 5) ist korrekt beschrieben. Die bekannte Schwäche von MSCHAPv2 und die Alternative EAP-TLS fehlen (`techcheck.md`, WLAN/802.1X). |
| 2 | Struktur | 1 | Kapitel 3 und 7 fehlen (Z. 31, Z. 59). Kapitel 1.2 hat nur ein Unterkapitel (1.2.1). Die Umsetzung hat nur einen Absatz. |
| 3 | Praxisbezug | 2 | Realer Betrieb mit konkreten Zahlen: 60 Mitarbeitende, 48 Geräte, WPA2-PSK seit 2021 (Kap. 1.1). |
| 4 | Entscheidungen | 2 | Echte Alternativen (NPS vs. FreeRADIUS) mit Gewichtung (Kap. 4.1, 4.2). Der Nutzwert von FreeRADIUS ist falsch (siehe Befund 1). Kosten gehen nur als „bereits lizenziert“ ein, nicht als Zahl. |
| 5 | Wirtschaftlichkeit | 1 | Keine Kostenrechnung, keine Amortisation. Nur der Verweis auf die vorhandene Lizenz. |
| 6 | Sicherheit | 2 | Erzwungene Serverprüfung per Zertifikat und per MDM verteiltes Stammzertifikat (Kap. 5). Deaktivierung im AD wirkt als Sperre (Kap. 1.2). Shared-Secret, Notfallzugang und Risiken fehlen. |
| 7 | Dokumentation | 0 | Kunden- und Administratordokumentation fehlen im Auszug (L-149, Pflicht). Die Anlage, auf die Kap. 6 verweist, ist nicht enthalten. |
| 8 | Quellen | 0 | Keine Quellen für PEAP, MSCHAPv2 und Ereignis-ID 6273. Kein Literaturverzeichnis. |
| 9 | Sprache | 2 | Sachlich und knapp. Keine Floskeln (check_doc: 0). Die Ich-Form ist durchgehend und einheitlich. |
| 10 | Formalien | 1 | Deckblatt, Inhaltsverzeichnis, Literaturverzeichnis und Anlagenverzeichnis fehlen im Auszug. Die Abbildung hat keine Beschriftung, die Tabellen haben keine Nummer. Verweis auf „Abb. 2“ ohne Abbildung. |
| 11 | Eigenleistung | 2 | „Ich habe …“ zeigt die eigenen Tätigkeiten (Kap. 4.1, 5). Die Umsetzung ist aber zu knapp, um sie im Fachgespräch zu belegen. |
| 12 | Prüfungstauglichkeit | 1 | Die Tests decken nur die Abweisung eines deaktivierten Kontos ab (Kap. 6). Anmeldung unter Windows, Android und iOS sowie „ohne Ausfall“ (Kap. 1.2.1) sind nicht getestet oder nicht belegt. Übergabe fehlt. |

Gesamtorientierung: 16 von 36 Punkten (44 %). Kein Kriterium ist „n. a.“. Die Zahl dient nur der Orientierung.

## Stärken

- Kap. 1.2 nennt messbare Kriterien (Anmeldung auf drei Plattformen, Abweisung deaktivierter Konten).
- Kap. 4.1 und 4.2 zeigen echte Alternativen mit Gewichtung, und die Gewichte summieren sich auf 100 %.
- Kap. 2: Die Phasensumme (39 h) stimmt mit den Einzelwerten überein.
- Kap. 8 benennt die Abweichung ehrlich (41 statt 39 Stunden) und gibt eine Ursache an.

## Befunde nach Schweregrad

### KRITISCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| K1 | Kap. 7 fehlt, Kap. 8 folgt auf Kap. 6 (Z. 59) | Im Auszug fehlen Kunden- und Administratordokumentation (L-149), Übergabe/Abnahme und Wirtschaftlichkeit. Die Kriterien 5 und 7 sind damit ganz verfehlt. | Nach dem Leipziger Raster sind Kundendokumentation (10 Pkt.) und Wirtschaftlichkeit (4 Pkt.) große Kriterien. Ein Dokument, das sie verfehlt, ist KRITISCH. | Prüfen, ob es sich um den vollständigen Textteil handelt. Falls ja, Kapitel ergänzen. Falls nein, den Auszug als solchen kennzeichnen. |

Hinweis: K1 gilt nur, wenn dies die vollständige Abgabefassung ist. Im Auszug ist es eine Lücke, kein Urteil über die Arbeit.

### HOCH

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| H1 | Kap. 4.2, Zeile „FreeRADIUS“, Nutzwert | Die Summe ist falsch: 0,4·6 + 0,3·4 + 0,2·8 + 0,1·9 = 6,1, im Text steht 5,9. NPS (8,1) stimmt. | Ein Rechenfehler in der Entscheidungstabelle wird bei der Prüfung sofort gefunden. Die Entscheidung bleibt zwar gültig, die Zahl ist aber falsch. | Auf 6,1 korrigieren. Die Tabelle in der Präsentation und im Anhang gegenprüfen. |
| H2 | Kap. 6 (Test), Kap. 1.2.1 | Getestet ist nur ein deaktiviertes Konto. Anmeldung unter Windows, Android und iOS und „Umstellung ohne Ausfall“ tauchen im Test nicht auf. | Tests ohne Anforderungsbezug sind laut `techcheck.md` und Kriterium 12 ein deutlicher Punktverlust. Ein Messkriterium ist nicht belegt. | Je Messkriterium einen Testfall mit erwartetem Ergebnis und Nachweis aufführen. Nicht getestete Punkte ausdrücklich als offen nennen. |
| H3 | Kap. 5, Kap. 6 | Die Umsetzung nennt das Zertifikat und das MDM-Profil, aber nicht die NPS-Richtlinie, die RADIUS-Clients, das Shared-Secret oder die Zertifikatsvorlage. Der einzige Nachweis ist ein Platzhalter. | Die Eigenleistung ist nicht überprüfbar, und das Fachgespräch hat keine Grundlage. | Die Konfigurationsschritte mit Versionen (Windows Server, Android/iOS-Version) knapp auflisten. Den Platzhalter durch einen Nachweis ersetzen. |
| H4 | Kap. 2 und Kap. 8 | Der Soll-Ist-Vergleich erklärt die Mehrzeit mit einem Satz. Es gibt keine Stundenübersicht und keinen Zeitnachweis. | Abweichungen vom Antrag werden im Fachgespräch hinterfragt. | Stundenverteilung je Phase im Vergleich zu den 39 geplanten Stunden angeben. Quelle: Ihre Notizen oder Kalender. |

### MITTEL

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| M1 | Kap. 4.1, Z. 39 | „Wie in Abb. 2 zu sehen“, aber nur eine Abbildung (Netzplan) ohne Beschriftung „Abb. N: …“. | Verweis ins Leere. | Abbildung nummerieren und beschriften, Verweis anpassen. |
| M2 | Kap. 4.2 | Die Kosten gehen nur als „bereits lizenziert“ in die Bewertung ein. Keine Zahlen für Personal, Betrieb oder die Samba/winbind-Anbindung. | Kriterium 5 verlangt eine vollständige Kostenbetrachtung. | Kostenzeilen ergänzen, auch wenn die Lizenz 0 € kostet. |
| M3 | Kap. 5 (PEAP-MSCHAPv2) | Keine Erwähnung der Schwäche von MSCHAPv2 und der Alternative EAP-TLS. | `techcheck.md` verlangt diese Einordnung. | Ein Satz zur Begründung von PEAP-MSCHAPv2 und zur Alternative EAP-TLS, mit Quelle. |
| M4 | Kap. 1.2 | Kapitel 1.2 hat nur ein Unterkapitel (1.2.1). | Gliederungsregel laut `check_doc.py`. | Das Ziel als Fließtext belassen und 1.2.1 zu einem Unterkapitel mit Ausgangs- und Zielwert machen, oder 1.2 zusammenfassen. |
| M5 | Kap. 2, Kap. 4 | Nummerierungssprünge 2→4 und 6→8. | Formal auffällig; die Gliederung wirkt unvollständig. | Nach Ergänzung der fehlenden Kapitel neu nummerieren. |

### NIEDRIG

| Nr | Fundstelle | Befund | Warum problematisch | Empfehlung |
|---|---|---|---|---|
| N1 | Kap. 2, Kap. 4.2 | Tabellen ohne Beschriftung „Tabelle N: …“. | Formal (Kriterium 10). | Beschriften und im Text referenzieren. |

## Fehlende Belege

- Kap. 5: Screenshot des MDM-Profils (`[[NACHWEIS]]`, Z. 53). Einziger Platzhalter laut check_doc.py.
- Kap. 6: Ereignisprotokoll-Auszug (Ereignis-ID 6273) als Anlage. Die Anlage ist nicht enthalten.
- Kap. 6: Testnachweise für Windows, Android und iOS (fehlen komplett, siehe H2).
- Kap. 1.2 und 2: Ausgangszustand als Zahl (Ausfallzeit, Support-Aufwand). Im Auszug nicht belegt.
- Kap. 4.1: Quelle für die Aussage zu FreeRADIUS/Samba/winbind-Aufwand.
- Kap. 8: Zeitnachweis für die 41 Stunden.
- Alle Aussagen zu PEAP-MSCHAPv2 und zur Sicherheit brauchen eine Quelle (Kriterium 8).

Platzhalterzählung check_doc.py: 1 (`[[NACHWEIS]]`).

## Rückfragen an den Prüfling

1. Ist das der vollständige Textteil oder ein Auszug? Davon hängt K1 ab.
2. Welche Art liegt vor (B IHK-Abschlussprojekt)? Davon hängen die Pflichtteile ab.
3. Wurde KI-Unterstützung eingesetzt? Wenn ja, in welchem Umfang und an welchen Stellen? Die Kennzeichnung nach §6 fehlt bisher im Text. Ich füge sie nur auf Ihren Wunsch ein.
4. Gibt es Kundendokumentation und Administratordokumentation, und wie wird die Übergabe dokumentiert?
5. Wie viele Stunden sind je Phase tatsächlich angefallen?

## Empfohlene nächste Schritte

1. Nutzwert auf 6,1 korrigieren (H1, zwei Minuten) und die Kostenzeilen ergänzen (M2).
2. Testmatrix anlegen: Je Messkriterium ein Testfall mit erwartetem Ergebnis, Nachweis und Datum (H2).
3. Fehlende Pflichtteile klären: Wirtschaftlichkeit, Übergabe, Kunden- und Administratordokumentation (K1), dann Quellen (Kriterium 8).

## Bewertungsmaßstab

Skala 0–3 je Kriterium (Rubrik `references/qualitaetspruefung.md`). Gesamtorientierung 16 von 36 Punkten (44 %). Keine Kriterien „n. a.“. Keine Notenprognose.
