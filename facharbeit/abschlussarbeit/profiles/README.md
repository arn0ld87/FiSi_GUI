# Profile

`profile.json` ist die einzige Pflegestelle für Berufs- und Kammerprofile. `scripts/check_antrag.py` liest daraus den Stundenrahmen (`--beruf`) und ob die Prüferpraxis einer Kammer für den Beruf belegt ist (`--kammer`).

## Was gilt wofür

| Ebene | Quelle | Gilt |
|---|---|---|
| Beruf (`berufe`) | FIAusbV 2020, wörtlich geprüft (Status V) | bundesweit |
| Kammer (`kammern`) | Merkblätter, Checklisten und Prüferpraxis der jeweiligen IHK | nur für diese Kammer |

Stundenrahmen, Prüfungsbereiche, Gewichtung und Bestehensregeln stehen in der Verordnung und hängen nur vom Beruf ab. Seitenvorgaben, Fristen, Formvorgaben und Beanstandungsgründe legt jede Kammer selbst fest.

## Vorhandene Profile

| Schlüssel | Bedeutung | Stand |
|---|---|---|
| `fisi` | Systemintegration | Verordnung geprüft, Leipziger Prüferpraxis belegt |
| `fiae` | Anwendungsentwicklung | Verordnung geprüft |
| `fidp` | Daten- und Prozessanalyse | Verordnung geprüft |
| `fidv` | Digitale Vernetzung | Verordnung geprüft |
| `leipzig` | IHK zu Leipzig | `references/ihk-anforderungen.md`, `references/antragspruefung-leipzig.md` |
| `muenchen`, `stuttgart`, `hamburg`, `hannover`, `berlin`, `koeln`, `bielefeld`, `muenster`, `dortmund`, `nuernberg`, `augsburg`, `frankfurt`, `koblenz`, `duesseldorf`, `rhein-neckar`, `essen` | je eine IHK, nur für FISI | `references/kammer-<key>.md`, recherchiert am 24.12.2026; `dortmund` und `bielefeld` nennen öffentlich keine Seitenzahl |
| `allgemein` | Kammer ohne Profil | nur Verordnung, Kammerwerte sind NV |

Die 16 Kammern sind die mit den meisten FISI-Prüflingen in Sommer 2026 und Winter 2025/26: zusammen 6.951 von 14.266, das sind 48,7 % (Prüfungsstatistik der IHKs, https://pes.ihk.de/, abgerufen 24.12.2026). Leipzig hatte im selben Zeitraum 157.

Termine mit Jahreszahl veralten jedes halbe Jahr. Beim Nachpflegen die Seite unter „Quellen“ öffnen, Werte vergleichen und den Recherchestand in der Datei und im `hinweis` des Profils ändern.

## Eine Kammer ergänzen

1. Merkblatt, Handreichung oder Checkliste der Kammer beschaffen. Nur öffentlich zugängliche Unterlagen verwenden und die Fundstelle (URL, Abrufdatum) in der Kammerdatei unter „Quellen“ eintragen. Keine fremden Dokumente ins Repository kopieren, nur die eigenen Auszüge mit Quellenangabe.
2. `references/kammer-<name>.md` anlegen: jede Vorgabe mit Fundstelle und Status (V / V (soll) / P / E / A / NV), Aufbau wie die vorhandenen Kammerdateien. Was die Kammer nicht nennt, steht in der Zeile „NV“.
3. In `profile.json` unter `kammern` einen Eintrag ergänzen (`name`, `anforderungen`, `antragskatalog` oder `null`, `prueferpraxis_berufe`, `suchwoerter`, `seiten`, `hinweis`). `suchwoerter` sind die Namen, an denen die App die Kammer in der Projektakte erkennt; bei mehreren Wörtern müssen alle vorkommen. `seiten` ist die Seitenvorgabe in einem Satzteil oder `null`.
4. `prueferpraxis_berufe` nur füllen, wenn eine Beanstandungspraxis der Prüfer belegt ist. Sonst leer lassen: Das Skript stuft die Leipziger Regeln dann auf Empfehlung (E) herab.
5. `python3 tests/test_scripts.py` ausführen und einen Eintrag in `CHANGELOG.md` schreiben.

Es gilt der Grundsatz des Skills: Nichts erfinden. Ein Wert ohne Beleg bleibt NV.
