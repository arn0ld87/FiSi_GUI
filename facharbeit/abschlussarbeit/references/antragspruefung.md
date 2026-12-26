# Antragsprüfung – Stufen, Prüffragen, Ausgabeformat (alle Kammern)

Gilt für jeden IHK-Projektantrag. Was die eigene Kammer verlangt (Fristen, Felder, Anlagen), steht in ihrer Kammerdatei. Kein Wert einer anderen Kammer gehört in den Bericht.

## Welcher Maßstab gilt

1. **Verordnung** (V): Mindestinhalt und Stundenrahmen, `ihk-anforderungen.md` §2.
2. **Kammerdatei** (V, V (soll)): Vorgaben der eigenen Kammer.
3. **Katalog der eigenen Kammer** (P-A, P-H): nur, wenn ihr Eintrag in `profiles/profile.json` einen `antragskatalog` nennt. Dann diese Datei lesen; nur sie liefert Prüferstufen und Textbausteine.
4. **Eigene Empfehlung** (E): die Prüffragen unten. Ohne Katalog gibt es keine Stufe P-A oder P-H und keinen Textbaustein.

## Prüffragen je Feld (E)

| Feld (Nr. der Vorlage) | Prüfen |
|---|---|
| 1 Thema | Nennt der Titel Problem oder Ziel und Umfeld, nicht nur ein Produkt? Passt er zu Ziel und Zeitplan? |
| 2 Zeitraum | Passt der Kalenderzeitraum zum Stundenumfang (Urlaub, Betriebsabläufe, Termine des Kunden)? Termine mit der Kammerdatei vergleichen. |
| 3 Ausgangssituation und 4 Ziel | Kann ein Fachfremder in zwei Sätzen sagen, was am Ende existiert? Sind Abgrenzung, Schnittstellen (technisch, personell, organisatorisch), künftige Nutzer und Mengengerüst genannt? Interner oder externer Auftrag? |
| 4 Entscheidung | Stehen Alternativen im Antrag oder eine Begründung, warum die vorhandene Lösung nicht genügt? Ist die Wirtschaftlichkeit angekündigt? |
| 5 Zeitplanung | Logische Reihenfolge, Aufgaben als Stichpunkte, rechnerisch richtige Summen, Tests und Übergabe sichtbar? |
| 5 Dokumente | Sind Testprotokolle und die von der Kammer verlangten Dokumentationen angekündigt? |
| 7 Präsentationsmittel | Verlangt die Kammer die Angabe? Was sie an Geräten und Netz erlaubt, steht in der Kammerdatei, sonst NV. |

## Zeitplan und Puffer

Häufige Frage: „35 Stunden ausweisen und der Puffer ist dann ‚frei‘, oder 40 mit Puffer?“

- Der Antrag braucht **eine** eindeutige Gesamtsumme. Eine Darstellung „35 Stunden ODER 40 Stunden“ ist keine Planung.
- Der Rahmen von 40 h gilt für Projektarbeit **und** Dokumentation (VO § 20). Also muss die Summe einschließlich Puffer ≤ 40 sein.
- Empfehlung (E): Puffer als eigene benannte Position in den Rahmen aufnehmen (z. B. 36 h Phasen + 4 h Puffer = 40 h) oder bewusst unter 40 h bleiben und im Antrag schreiben, dass der Rest als Reserve gilt. Der Puffer ist keine Zusatzzeit über 40 h.
- Im Fazit der Doku Soll-Ist-Vergleich: Wurde der Puffer genutzt, wofür?
- Dokumentation, Tests und Übergabe sollen im Zeitplan sichtbar und nicht zu knapp sein. Als Erfahrungswert (E) wirken 2 h für die komplette Projektdokumentation bei einem 40-h-Projekt unglaubwürdig, wenn zugleich Testprotokolle, Runbook oder Kundendoku angekündigt sind.

## Ausgabeformat (Antrag)

Beim Antrag gilt **nur** dieses Format, nichts aus `qualitaetspruefung.md`: keine 0–3-Stufen, kein Prozentwert, keine Schweregrade.

1. **Kammer** in der ersten Zeile: Name und Schlüssel des Kammerprofils.
2. **Ergebnis gegen die Quellen** in einer Zeile. Mit Katalog: P-A vorhanden → *Ablehnungsgrund der Checkliste erfüllt*; nur P-H → *Hinweise gefunden*; sonst *kein Ablehnungsgrund gefunden*. Ohne Katalog: *Vorgabe verletzt* (V) oder *keine verletzte Vorgabe gefunden*. Danach: „Simulation; über die Genehmigung entscheidet der Prüfungsausschuss.“ Keine Wahrscheinlichkeit nennen.
3. **Tabelle** `Nr | Feld | Befund | Stufe | Grundlage | Textbaustein-Vorschlag`. Grundlage: Quelle mit Status oder „eigene Empfehlung“. Der Textbaustein ist der Satz, den ein Prüfer sinngemäß schreiben würde, keine Formulierung für den Antrag; ohne Katalog entfällt die Spalte.
4. **Stärken:** zwei bis vier Punkte, die der Antrag schon belegt, mit Feld.
5. **Rechenprüfung** aus `check_antrag.py`.
6. **Konkrete Überarbeitung** je P-A- oder V-Befund: was im Antrag stehen müsste, ohne Fakten zu erfinden (Platzhalter `[[OFFEN: …]]`).
7. **Offene Punkte:** Portal-Feldliste, Genehmigungsbescheid, bisherige Hinweise der IHK.

**Regeln für Stufe und Textbaustein (keine Verschärfung):**
- Die Stufe stammt aus dem Katalog der eigenen Kammer. P-H bleibt P-H, auch wenn der Mangel groß wirkt. Steht dort „P-H / P-A“, schreibe „Hinweis, bei deutlichem Mangel Ablehnung“ und begründe, was den Einzelfall bestimmt.
- Der Baustein trägt die Schärfe der Stufe: bei P-H ein Hinweis („bitte berücksichtigen Sie …“), nur bei P-A eine Ablehnungsformulierung. Keine Wörter wie „nicht genehmigungsfähig“, „Pflichtfeld“ oder „können nicht genehmigt werden“ bei P-H.
- Was in keiner Quelle steht, bekommt Stufe **E** und **keinen** Baustein, sondern eine Empfehlung in eigenen Worten. Dazu gehören zum Beispiel: leeres Feld, mehrere Gesamtsummen oder „ODER“-Varianten, Zweifelssätze im Text, fehlende Eigenleistung, nicht messbare Ziele, fachliche Widersprüche.
- Textbausteine sind sinngemäß formuliert, solange der Originalwortlaut nicht geladen wurde; das im Bericht in einem Satz sagen.
