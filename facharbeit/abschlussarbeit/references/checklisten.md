# Prüfchecklisten

Formale Zahlenwerte (Stunden, Seiten, Fristen, Minuten) nicht hier, sondern aus `ihk-anforderungen.md` mit Status übernehmen. Kennzeichnung: **[V]** = durch verifizierte Vorgabe gedeckt (siehe Referenz), **[E]** = Empfehlung/bewährte Praxis. **[P-A]** / **[P-H]** = Prüferpraxis Leipzig (Ablehnungsgrund / Hinweis), Katalog und Textbausteine in `antragspruefung-leipzig.md`.

## Projektantrag (IHK)

- [ ] [V] Mindestinhalt nach VO § 20: Ausgangssituation, Projektziel, Zeitplanung
- [ ] [V/NV] Alle Felder des Portalformulars ausgefüllt (Pflicht ist V, die Feldliste selbst ist NV – vom Prüfling aus dem Portal holen); kein Feld leer (z. B. Anlagen)
- [ ] [P-H] Projekttitel passt zum Projektziel; nennt Problem/Ziel, nicht nur Produkt
- [ ] [P-H] Durchführungszeitraum passt zum Stundenumfang
- [ ] [P-A] Projektgegenstand verständlich (zwei Sätze: was existiert am Ende?)
- [ ] [V] Reales Projekt; keine Aufgabe, die Ungelernte nach kurzer Einweisung erledigen könnten (L-FISI) – **Hauptmaßstab**; die Erfahrungswerte in `dokumentarten.md` B.2 dienen nur zur Begründung
- [ ] [P-H] Ist-Zustand konkret: Systeme, Mengengerüst (Nutzer, Geräte, Datenvolumen), Probleme mit Zahlen; künftige Nutzer und ihre Anforderungen genannt
- [ ] [P-H/P-A] Abgrenzung vorhanden (was gehört dazu, was nicht); bei Teilprojekten mit Schnittstelle zu den anderen Teilen
- [ ] [P-H] Projektschnittstellen betrachtet (technisch, personell, organisatorisch)
- [ ] [P-H] Internes oder externes Projekt benannt
- [ ] [E] Ziel messbar formuliert, möglichst mit Ausgangs- und Zielwert
- [ ] [P-H] Alternativbetrachtung: Varianten oder Begründung, warum eine vorhandene Lösung nicht genügt; bei vorgegebener Lösung begründen
- [ ] [V] Zeitplanung mit Phasen und Stunden, Summe höchstens 40 h (VO § 20) – Überschreitung ist [P-A]; [E] Rahmen sinnvoll ausschöpfen
- [ ] [P-H] Teil- und Phasensummen rechnerisch korrekt (`check_antrag.py`); eine eindeutige Gesamtsumme, Puffer innerhalb des Rahmens
- [ ] [P-A] Gliederung der Phasen nachvollziehbar (Analyse, Konzept, Umsetzung, Test, Übergabe, Dokumentation), Aufgaben als Stichpunkte
- [ ] [P-H] Testdokumentation angekündigt; Admin-/Benutzerdokumentation angekündigt und im Zeitplan sichtbar (oder Verzicht begründet)
- [ ] [E] Planung, Test, Übergabe und Dokumentation angemessen im Zeitplan
- [ ] [E] Eigenleistung abgegrenzt (wer macht was)
- [ ] [P-H] Wirtschaftliche Betrachtung angekündigt (Kosten-Nutzen, Amortisation) und in der Beschreibung erwähnt
- [ ] [V] Präsentationsmittel angegeben, falls im Formular gefordert; [P-H] keine Smartphones/Tablets, kein Internet/WLAN eingeplant
- [ ] [P-H] Rechtschreibung und Grammatik
- [ ] [E] Keine Zweifelssätze und keine „ODER“-Varianten im Antragstext (nicht im L-CL-Katalog, daher E ohne Baustein)
- [ ] [E] FISI-Bezug klar (Systemintegration, nicht Softwareentwicklung)
- [ ] [E] Keine vertraulichen Daten (Kundennamen ggf. anonymisieren, Absprache mit Betrieb)

## Projektdokumentation (IHK)

Formales
- [ ] [V] Umfang innerhalb der Vorgabe (Zählweise beachten: inkl./exkl. Anlagen)
- [ ] [V] Deckblatt mit den sechs Angaben aus `ihk-anforderungen.md` §4 (Ausbildungsbetrieb und Praktikumsbetrieb)
- [ ] [V] Persönliche Erklärung/Eigenständigkeitserklärung, falls gefordert, unterschrieben
- [ ] [V] KI-Einsatz an jeder Einsatzstelle mit Bezugsquelle und Verwendungsdatum ausgewiesen und im Literaturverzeichnis als „Hilfsmittel“ aufgeführt (IHK zu Leipzig, L-KI; Prüfpunkt in `qualitaetspruefung.md`)
- [ ] [V] Inhaltsverzeichnis auf gesondertem Blatt
- [ ] [V] Literaturverzeichnis/Quellenangabe und Glossar; Abkürzungsverzeichnis, falls sinnvoll
- [ ] [E] Abbildungs- und Tabellenverzeichnis
- [ ] [V] Anlagen: Anlagenverzeichnis, fortlaufend nummeriert, im Textteil auf jede Anlage verwiesen; Verweise auch im Ausdruck nachvollziehbar (nicht nur als Link)
- [ ] [V] Fortlaufende Seitenzahlen, Deckblatt ist Seite 1; Reihenfolge der Teile wie in `ihk-anforderungen.md` §4
- [ ] [E] Nummerierte Überschriften, Kopf-/Fußzeile
- [ ] [E] Alle Abbildungen/Tabellen beschriftet und im Text referenziert
- [ ] [V] Abgabeformat/-weg (z. B. PDF, Upload) eingehalten

Inhalt
- [ ] [V] Textteil enthält Problemstellung, zeitliche Ablaufplanung mit Meilensteinen, Prozessschritte und Ergebnisse, Zusammenfassung (L-149 Nr. 5)
- [ ] [E] Projektumfeld, Ziel, Begründung, Abgrenzung
- [ ] [E] Ist-Analyse mit Fakten
- [ ] [E] Anforderungen (Muss/Kann), messbar
- [ ] [E] Alternativen + Entscheidung (Nutzwertanalyse o. Ä.)
- [ ] [E] Wirtschaftlichkeit/Amortisation nachvollziehbar und korrekt; Stundensatz mit Lohnneben- und Gemeinkosten oder Hinweis, was fehlt
- [ ] [E] Umsetzung zeigt eigene Arbeit und Entscheidungen im Detail, keine kopierte Herstelleranleitung und keine Klickanleitung
- [ ] [E] Tests mit Anforderungsbezug und Nachweisen
- [ ] [E] Übergabe/Abnahme
- [ ] [V] Kunden- und Administratordokumentation als eigene Teile mit eigener Seitenzählung ab 1 (Kundendokumentation entfällt nur bei rein technischem Projekt ohne Benutzer, mit Begründung)
- [ ] [E] Soll-Ist-Vergleich (Zeit, Kosten, Ziele) mit Begründung der Abweichungen
- [ ] [E] Fazit ehrlich, Ausblick realistisch
- [ ] [E] Abweichungen vom genehmigten Antrag erklärt
- [ ] [E] Keine Passwörter, privaten Schlüssel, ungeschwärzten sensiblen Daten

## Präsentation

- [ ] [V (soll)] Dauer gemäß Vorgabe eingeplant (Probe mit Stoppuhr)
- [ ] [V] Zielgruppe bzw. Rolle des Prüfungsausschusses (Kunde, Geschäftsleitung, Projektteam …) vor der Präsentation angegeben und die Präsentation darauf zugeschnitten
- [ ] [V] Keine erneute Verlaufsbeschreibung: Projektumfeld, fachliche Entscheidungen und Handlungen, Ergebnis
- [ ] [P-H] Nur Laptop als Gerät, kein Internet/WLAN, Demos als Aufzeichnung
- [ ] [E] Aufbau: Ausgangslage → Ziel → Entscheidung → Umsetzung (Highlights) → Ergebnis → Fazit
- [ ] [E] Folien unterstützen, nicht vorlesen; max. eine Kernaussage pro Folie
- [ ] [E] Netzplan/Architektur als Grafik; Zahlen aus der Doku identisch
- [ ] [E] Technik vorab getestet, Ausweichplan (PDF auf Stick)

## Schulische Facharbeit

- [ ] Vorgaben der Lehrkraft (Umfang, Form, Abgabe, Zitierweise) erfragt und eingehalten
- [ ] Leitfrage präzise, im Fazit beantwortet
- [ ] Grundlagen auf das Nötige beschränkt
- [ ] Praxisteil reproduzierbar (Versionen, Aufbau)
- [ ] Ergebnisse getrennt von Interpretation
- [ ] Einheitliche Zitierweise, Quellenverzeichnis vollständig

## Technische Dokumentation

- [ ] Zielgruppe, Geltungsbereich, Version, Änderungshistorie
- [ ] Voraussetzungen, Schritte, Prüfschritte, Rollback
- [ ] Keine Geheimnisse im Dokument
- [ ] Verantwortliche und Kontakte
- [ ] Getestet (Schritte von Dritten nachvollzogen?)
