# /fisi-antrag

Zweck: Projektantrag aufsetzen oder überarbeiten und gegen die Vorgaben prüfen
Nicht dafür: fremden Antrag nur prüfen → `/fisi-ihk`
Eingabe: [Notizen, Projektakte oder vorhandener Antrag]
Ohne Eingabe: nach Projektidee, Betrieb und Durchführungszeitraum fragen
Lade: `references/ihk-anforderungen.md` §2, `references/antragspruefung.md`, die Kammerdatei und, falls das Profil einen nennt, ihren Katalog, `references/integritaet.md`, `templates/ihk-projektantrag.md`; für Formulierungen `references/schreibstil.md`

Dieser Modus schreibt und prüft den Antrag. Nur prüfen: `/fisi-ihk`. Thema und Machbarkeit noch offen: zuerst `/fisi-plan`.

1. Faktenbasis sammeln: Projektakte lesen, sonst die Felder der Vorlage abfragen (höchstens 5 bis 7 Fragen je Runde). Ende: Zu jedem Feld der Vorlage gibt es eine Angabe des Prüflings oder einen Platzhalter `[[OFFEN: …]]`.
2. Projektfähigkeit kurz prüfen (`references/dokumentarten.md` B.1, nur wenn noch nicht in `/fisi-plan` geschehen). Bei Rot nicht weiterschreiben, sondern Umbauvorschläge machen. Ende: Ampel je Kriterium genannt.
3. Vorlage `templates/ihk-projektantrag.md` in das Arbeitsverzeichnis des Nutzers kopieren und füllen. Nur Angaben des Prüflings; keine erfundenen Mengen, Systeme, Termine oder Kosten. Zuerst ein Stichpunktgerüst je Feld anbieten, das der Prüfling selbst ausformuliert; einen Formulierungsvorschlag nur auf Wunsch (`integritaet.md`). Ende: Datei liegt vor, jedes Feld ist gefüllt oder trägt einen Platzhalter.
4. Zeitplan: Phasen mit Stunden, eine Gesamtsumme innerhalb des Stundenrahmens, Puffer benannt (`antragspruefung.md`, „Zeitplan und Puffer“). Stunden für Ausgangsmessung, Tests, Abnahme sowie Kunden- und Administratordokumentation sind sichtbar; fehlt eine Position, fragen, statt sie einzusetzen. Ende: Summe von Hand nachgerechnet und genannt.
5. `python3 scripts/check_antrag.py <datei> --kammer <key> --strict` ausführen (andere Fachrichtung zusätzlich `--beruf`); ohne `--kammer` bricht das Skript ab. Ende: Ausgabe liegt vor; Rechen- und Rahmenbefunde sind behoben oder mit Grund offen.
6. Den Entwurf Feld für Feld gegen die Prüffragen in `antragspruefung.md` und, falls vorhanden, den Katalog der Kammer lesen, als käme er von jemand anderem. Ende: Jeder Befund mit Status V oder Stufe P-A ist behoben oder steht mit dem, was fehlt, in der Liste.
7. Ausgabe: Pfad der Datei; Bericht im Antragsformat aus `antragspruefung.md` (Ergebnis gegen die Quellen, Tabelle mit Stufe und Grundlage, Rechenprüfung); Liste der offenen Platzhalter; der Hinweis, dass der Prüfling den Text ins Portal überträgt und die Feldliste dort maßgeblich ist (NV, wenn die Kammerdatei die Felder nicht nennt).

Den KI-Einsatz in der Projektakte protokollieren. Simulation zur Vorbereitung, keine Entscheidung der IHK.
