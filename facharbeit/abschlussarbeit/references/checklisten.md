# Prüfchecklisten

Gilt für jede Kammer. Formale Zahlenwerte (Stunden, Seiten, Fristen, Minuten) nicht hier, sondern aus der Kammerdatei und `ihk-anforderungen.md` mit Status übernehmen. Kennzeichnung: **[V]** = Verordnung oder Vorgabe der eigenen Kammer, **[E]** = Empfehlung. Hat die Kammerdatei einen Abschnitt „Checkliste“, gilt er zusätzlich; steht ein Punkt dort im selben Wortlaut, zählt die Stufe der Kammer.

## Projektantrag (IHK)

- [ ] [V] Mindestinhalt nach VO § 20: Ausgangssituation, Projektziel, Zeitplanung
- [ ] [V/NV] Alle Felder des Portalformulars ausgefüllt (Pflicht ist V, die Feldliste selbst ist NV – vom Prüfling aus dem Portal holen); kein Feld leer (z. B. Anlagen)
- [ ] [E] Projekttitel passt zum Projektziel; nennt Problem/Ziel, nicht nur Produkt
- [ ] [E] Durchführungszeitraum passt zum Stundenumfang
- [ ] [E] Projektgegenstand verständlich (zwei Sätze: was existiert am Ende?)
- [ ] [E] Reales betriebliches Projekt mit eigenem Entscheidungsanteil, keine Routineaufgabe (`dokumentarten.md` B.1)
- [ ] [E] Ist-Zustand konkret: Systeme, Mengengerüst (Nutzer, Geräte, Datenvolumen), Probleme mit Zahlen; künftige Nutzer und ihre Anforderungen genannt
- [ ] [E] Abgrenzung vorhanden (was gehört dazu, was nicht); bei Teilprojekten mit Schnittstelle zu den anderen Teilen
- [ ] [E] Projektschnittstellen betrachtet (technisch, personell, organisatorisch)
- [ ] [E] Internes oder externes Projekt benannt
- [ ] [E] Ziel messbar formuliert, möglichst mit Ausgangs- und Zielwert
- [ ] [E] Alternativbetrachtung: Varianten oder Begründung, warum eine vorhandene Lösung nicht genügt; bei vorgegebener Lösung begründen
- [ ] [V] Zeitplanung mit Phasen und Stunden, Summe höchstens 40 h (VO § 20); eine Untergrenze gilt nur, wenn die Kammer sie nennt
- [ ] [E] Teil- und Phasensummen rechnerisch korrekt (`check_antrag.py`); eine eindeutige Gesamtsumme, Puffer innerhalb des Rahmens
- [ ] [E] Gliederung der Phasen nachvollziehbar (Analyse, Konzept, Umsetzung, Test, Übergabe, Dokumentation), Aufgaben als Stichpunkte
- [ ] [E] Testdokumentation angekündigt; Admin-/Benutzerdokumentation angekündigt und im Zeitplan sichtbar (oder Verzicht begründet)
- [ ] [E] Planung, Test, Übergabe und Dokumentation angemessen im Zeitplan
- [ ] [E] Eigenleistung abgegrenzt (wer macht was)
- [ ] [E] Wirtschaftliche Betrachtung angekündigt (Kosten-Nutzen, Amortisation) und in der Beschreibung erwähnt
- [ ] [V] Präsentationsmittel angegeben, falls im Formular gefordert
- [ ] [E] Rechtschreibung und Grammatik
- [ ] [E] Keine Zweifelssätze und keine „ODER“-Varianten im Antragstext
- [ ] [E] FISI-Bezug klar (Systemintegration, nicht Softwareentwicklung)
- [ ] [E] Keine vertraulichen Daten (Kundennamen ggf. anonymisieren, Absprache mit Betrieb)

## Projektdokumentation (IHK)

Formales
- [ ] [V] Umfang innerhalb der Vorgabe (Zählweise beachten: inkl./exkl. Anlagen)
- [ ] [E] Deckblatt mit allen Angaben, die die Kammer verlangt
- [ ] [V] Persönliche Erklärung/Eigenständigkeitserklärung, falls gefordert, unterschrieben
- [ ] [E] KI-Einsatz so ausgewiesen, wie die Kammer es verlangt; nennt sie nichts, nachfragen und offenlegen (`qualitaetspruefung.md`)
- [ ] [E] Inhaltsverzeichnis
- [ ] [E] Quellenverzeichnis; Glossar und Abkürzungsverzeichnis, falls verlangt oder sinnvoll
- [ ] [E] Abbildungs- und Tabellenverzeichnis
- [ ] [E] Anlagen verzeichnet, nummeriert und im Textteil auf jede verwiesen
- [ ] [E] Fortlaufende Seitenzahlen; Reihenfolge der Teile, wie die Kammer sie vorgibt
- [ ] [E] Nummerierte Überschriften, Kopf-/Fußzeile
- [ ] [E] Alle Abbildungen/Tabellen beschriftet und im Text referenziert
- [ ] [V] Abgabeformat/-weg (z. B. PDF, Upload) eingehalten

Inhalt
- [ ] [E] Textteil enthält Problemstellung, Ablaufplanung, Prozessschritte, Ergebnisse und Zusammenfassung
- [ ] [E] Projektumfeld, Ziel, Begründung, Abgrenzung
- [ ] [E] Ist-Analyse mit Fakten
- [ ] [E] Anforderungen (Muss/Kann), messbar
- [ ] [E] Alternativen + Entscheidung (Nutzwertanalyse o. Ä.)
- [ ] [E] Wirtschaftlichkeit/Amortisation nachvollziehbar und korrekt; Stundensatz mit Lohnneben- und Gemeinkosten oder Hinweis, was fehlt
- [ ] [E] Umsetzung zeigt eigene Arbeit und Entscheidungen im Detail, keine kopierte Herstelleranleitung und keine Klickanleitung
- [ ] [E] Tests mit Anforderungsbezug und Nachweisen
- [ ] [E] Übergabe/Abnahme
- [ ] [E] Kunden- und Administratordokumentation, soweit die Kammer sie verlangt
- [ ] [E] Soll-Ist-Vergleich (Zeit, Kosten, Ziele) mit Begründung der Abweichungen
- [ ] [E] Fazit ehrlich, Ausblick realistisch
- [ ] [E] Abweichungen vom genehmigten Antrag erklärt
- [ ] [E] Keine Passwörter, privaten Schlüssel, ungeschwärzten sensiblen Daten

## Präsentation

- [ ] [V (soll)] Dauer gemäß Vorgabe eingeplant (Probe mit Stoppuhr)
- [ ] [E] Zielgruppe bzw. Rolle des Prüfungsausschusses festgelegt und die Präsentation darauf zugeschnitten
- [ ] [E] Keine Nacherzählung des Verlaufs: Projektumfeld, Entscheidungen, Ergebnis
- [ ] [E] Erlaubte Geräte und Netz bei der Kammer geklärt; Demos auch als Aufzeichnung dabei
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
