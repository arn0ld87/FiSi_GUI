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
| `allgemein` | Kammer ohne Profil | nur Verordnung, Kammerwerte sind NV |

## Eine Kammer ergänzen

1. Merkblatt, Handreichung oder Checkliste der Kammer beschaffen. Nur öffentlich zugängliche Unterlagen verwenden und die Fundstelle (URL, Abrufdatum) in `research/quellen.md` eintragen. Keine fremden Dokumente ins Repository kopieren, nur die eigenen Auszüge mit Quellenangabe.
2. `references/kammer-<name>.md` anlegen: jede Vorgabe mit Fundstelle und Status (V / V (soll) / P / E / A / NV), Aufbau wie `references/ihk-anforderungen.md`.
3. In `profile.json` unter `kammern` einen Eintrag ergänzen (`name`, `anforderungen`, `antragskatalog` oder `null`, `prueferpraxis_berufe`, `hinweis`).
4. `prueferpraxis_berufe` nur füllen, wenn eine Beanstandungspraxis der Prüfer belegt ist. Sonst leer lassen: Das Skript stuft die Leipziger Regeln dann auf Empfehlung (E) herab.
5. `python3 tests/test_scripts.py` ausführen und einen Eintrag in `CHANGELOG.md` schreiben.

Es gilt der Grundsatz des Skills: Nichts erfinden. Ein Wert ohne Beleg bleibt NV.
