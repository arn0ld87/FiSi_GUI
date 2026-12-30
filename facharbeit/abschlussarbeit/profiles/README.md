# Profile

`profile.json` ist die einzige Pflegestelle für Berufs- und Kammerprofile. `scripts/check_antrag.py` liest daraus den Stundenrahmen (`--beruf`) und ob die Kammer einen eigenen Beanstandungskatalog hat und für welchen Beruf er belegt ist (`--kammer`, Pflichtangabe). Eine Standardkammer gibt es nicht: Die Kammer legt der Prüfling fest, gespeichert wird der Schlüssel.

`stand` ist das Datum, an dem die Angaben zuletzt gegen ihre Quellen geprüft wurden. Es steht als Regelstand in jedem Prüfergebnis; bei jeder fachlichen Änderung mitziehen.

## Was gilt wofür

| Ebene | Quelle | Gilt |
|---|---|---|
| Beruf (`berufe`) | FIAusbV 2020, wörtlich geprüft (Status V) | bundesweit |
| Kammer (`kammern`) | Merkblätter, Checklisten und Prüferpraxis der jeweiligen IHK | nur für diese Kammer |

Stundenrahmen, Prüfungsbereiche, Gewichtung und Bestehensregeln stehen in der Verordnung und hängen nur vom Beruf ab. Seitenvorgaben, Fristen, Formvorgaben und Beanstandungsgründe legt jede Kammer selbst fest.

## Vorhandene Profile

| Schlüssel | Bedeutung | Stand |
|---|---|---|
| `fisi` | Systemintegration | Verordnung geprüft |
| `fiae` | Anwendungsentwicklung | Verordnung geprüft |
| `fidp` | Daten- und Prozessanalyse | Verordnung geprüft |
| `fidv` | Digitale Vernetzung | Verordnung geprüft |
| `leipzig` | IHK zu Leipzig | `references/kammer-leipzig.md`, Katalog `references/antragspruefung-leipzig.md` |
| `muenchen`, `stuttgart`, `hamburg`, `hannover`, `berlin`, `koeln`, `bielefeld`, `muenster`, `dortmund`, `nuernberg`, `augsburg`, `frankfurt`, `koblenz`, `duesseldorf`, `rhein-neckar`, `essen` | je eine IHK, nur für FISI | `references/kammer-<key>.md`, recherchiert am 24.12.2026, Bewertungsraster und `dortmund` am 25.12.2026; `bielefeld` nennt öffentlich keine Seitenzahl |
| `allgemein` | Kammer ohne Profil | nur Verordnung (`references/ihk-anforderungen.md`), Kammerwerte sind NV |

Die 16 Kammern sind die mit den meisten FISI-Prüflingen in Sommer 2026 und Winter 2025/26: zusammen 6.951 von 14.266, das sind 48,7 % (Prüfungsstatistik der IHKs, https://pes.ihk.de/, abgerufen 24.12.2026). Leipzig hatte im selben Zeitraum 157.

Die Prüfungsordnungen aller 17 Kammern wurden am 26.12.2026 verglichen (`research/pruefungsordnungen-vergleich.md`). Weicht eine neue Fassung bei §§ 6, 19, 22, 24, 25 oder 29 ab, gehört die Abweichung in die Kammerdatei und die Aussage „alle 17“ in `references/pruefungsordnung.md` wird berichtigt.

Termine mit Jahreszahl veralten jedes halbe Jahr. Beim Nachpflegen die Seite unter „Quellen“ öffnen, Werte vergleichen und den Recherchestand in der Datei und im `hinweis` des Profils ändern.

## Eine Kammer ergänzen

1. Merkblatt, Handreichung oder Checkliste der Kammer beschaffen. Nur öffentlich zugängliche Unterlagen verwenden und die Fundstelle (URL, Abrufdatum) in der Kammerdatei unter „Quellen“ eintragen. Keine fremden Dokumente ins Repository kopieren, nur die eigenen Auszüge mit Quellenangabe.
2. `references/kammer-<name>.md` anlegen: jede Vorgabe mit Fundstelle und Status (V / V (soll) / P / E / A / NV), Aufbau wie die vorhandenen Kammerdateien. Was die Kammer nicht nennt, steht in der Zeile „NV“. Veröffentlicht die Kammer ein Raster für die Dokumentation, kommt es in den Abschnitt „Bewertungsraster Dokumentation“: Bereich, Gewicht in Prozent (zusammen 100) oder in jeder Zeile „ohne Angabe“, dazu die passenden Kriterien aus `references/qualitaetspruefung.md`. Nur das Raster für FISI verwenden und die Gewichte im Dokument der Kammer nachlesen, nicht aus einer Übersicht übernehmen. Ohne Abschnitt gilt das Musterraster von BIBB und DIHK als Empfehlung (E), außer die Zeile „Bewertung“ nennt nur Kriterien ohne Gewichte. Raster gehören nicht in `profile.json`; ein KI-Lauf bekommt daraus nur den Eintrag der eigenen Kammer.
3. In `profile.json` unter `kammern` einen Eintrag ergänzen (`name`, `anforderungen`, `antragskatalog` oder `null`, `prueferpraxis_berufe`, `suchwoerter`, `seiten`, `pruefungsordnung`, `hinweis`). `suchwoerter` dienen nur einer Warnung: Nennt die Projektakte eine andere als die festgelegte Kammer, meldet die App den Widerspruch. Sie wählen nie eine Kammer aus. `seiten` ist die Seitenvorgabe in einem Satzteil oder `null`. `pruefungsordnung` nennt Kammer und Fassung; der Link steht in der Kammerdatei unter `PO-1`. `mindeststunden` nur eintragen, wenn die Kammer eine Untergrenze vorgibt (Anteil am Rahmen, Berufe, Fundstelle). `praesentationsmittel` nur, wenn die Kammer die Angabe im Antrag verlangt (Berufe, Fundstelle); sonst meldet `check_antrag.py` dazu nichts.
4. `antragskatalog` und `prueferpraxis_berufe` nur füllen, wenn eine Beanstandungspraxis der Prüfer dieser Kammer belegt ist. Sonst `null` und leer lassen: Dann gibt es keine Prüferstufen, und Hinweise zum Inhalt sind eigene Empfehlungen (E).
   In einer Kammerdatei stehen nur Werte dieser Kammer, kein Vergleich mit einer anderen. Was für alle gilt, gehört in `references/ihk-anforderungen.md` oder `references/pruefungsordnung.md`.
5. `python3 tests/test_scripts.py` ausführen und einen Eintrag in `CHANGELOG.md` schreiben.

Es gilt der Grundsatz des Skills: Nichts erfinden. Ein Wert ohne Beleg bleibt NV.
