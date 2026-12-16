# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Prüflinge im Beruf Fachinformatiker/-in (zuerst Systemintegration, IHK zu Leipzig), oft in der Umschulung, die ihr Abschlussprojekt vorbereiten. Sie laden das Komplettpaket herunter und starten die Oberfläche per Doppelklick. Sie haben keine Terminal-Erfahrung und kennen weder die Modi des Skills noch Exit-Codes oder Regel-IDs. Sie arbeiten über Wochen an denselben wenigen Dateien (Projektantrag, Projektdokumentation, Anlagen) und kommen mit einer konkreten Sorge: Wird der Antrag genehmigt, ist die Doku abgabefähig, bestehe ich das Fachgespräch.

Zweite Gruppe (bestätigt als nachrangig): der Autor des Skills, der die Oberfläche zum Testen nutzt.

## Product Purpose

Die Oberfläche macht den Skill `abschlussarbeit` ohne Terminal benutzbar. Sie führt entlang des Wegs zur Prüfung: Antrag, Durchführung und Dokumentation, Prüfen, Abgabe, Fachgespräch. In jeder Phase bietet sie die passenden Modi (Läufe mit Claude Code) und die lokalen Prüfskripte an.

Erfolg: Ein Prüfling findet ohne Anleitung die nächste sinnvolle Handlung für seine Phase, versteht jeden Befund (was, wo, warum, wie belastbar) und weiß am Ende, was noch offen ist.

## Positioning

Die Oberfläche erfindet nichts und bescheinigt nichts. Ein Lauf ohne Befund heißt „kein Befund der geprüften Art“, nie „bestanden“. Jeder Befund trägt seine Herkunft (Arithmetik, Verordnung, Prüferpraxis, Heuristik), und jede Vorgabe einen Status. Die Prüfskripte laufen lokal und ohne Modell; nur die Modi brauchen Claude Code.

## Operating Context

- Lokaler Server auf 127.0.0.1 (Python-Standardbibliothek, keine Abhängigkeiten, kein Build-Schritt), geöffnet im Browser des Prüflings. Zugriff nur mit Token aus dem Startlink.
- Der Projektordner des Prüflings liegt außerhalb des Skill-Ordners. Vorlagen werden dorthin kopiert und nie im Skill-Ordner bearbeitet.
- Eingaben: Markdown, DOCX, ODT, RTF, HTML, PDF, CSV. Externe Werkzeuge je nach Aufgabe: Claude Code, pandoc, typst, pdftotext.
- Auslieferung im Komplettpaket (`.github/bundle/bundle.sh` kopiert den Ordner `gui/` ohne `tests/`).

## Capabilities and Constraints

- Zwölf Modi des Skills: plan, antrag, write, style, ihk, techcheck, review, redteam, check, fachgespraech, sources, export. Der Prompt eines Laufs stammt aus `commands/fisi-<modus>.md` des Skills, damit Oberfläche und Skill nicht auseinanderlaufen.
- Lokale Skripte mit allen Optionen: `check_antrag.py` (Beruf, Kammer, Stundenrahmen, streng), `check_doc.py` (Seitenrahmen, streng), `check_pdf.py` (Quelle, Dateigröße, Seitenrahmen, streng), `wirtschaftlichkeit.py` (amort, nwa, kosten, strom, tco), `export.sh` (pdf, docx, html; eingebundener Antrag und Nachweis; ersetzen).
- Befunde kommen aus dem JSON der Skripte (`regel`, `kategorie`, `stufe`, `gewicht`, `zeile`, `stelle`, `befund`, `hinweise`) und erscheinen als Liste, nicht als Rohtext.
- Dateivorschau neben den Befunden; ein Befund führt zu seiner Zeile.
- Vorlagen aus `templates/` in den Projektordner kopieren.
- Beispiele (`examples/`, ausdrücklich fiktiv) und Referenzen (`references/`) in der Oberfläche lesen.
- Verlauf der Läufe und Prüfergebnisse im Projektordner speichern.
- Zwei Berechtigungen für Claude-Läufe: nur lesen, oder Dateien im Projektordner ändern.
- Sicherheit bleibt: nur Loopback, Token, Host-Prüfung, strenge Content-Security-Policy (keine Inline-Skripte oder -Styles, keine fremden Quellen), Pfade nur innerhalb des Projektordners.
- Fehlt Claude Code, bleiben die lokalen Prüfungen nutzbar und der Prompt lässt sich kopieren.

## Brand Commitments

- Sprache der Oberfläche: Deutsch, sachlich, Du-Form.
- Begriffe des Skills gelten unverändert: Befund, Stufe, Gewicht, Herkunft, Platzhalter `[[OFFEN|NACHWEIS|QUELLE|PRÜFEN: …]]`, Status V / V (soll) / P / E / A / NV.

## Evidence on Hand

- Skill-Ordner `abschlussarbeit/` mit Modi, Referenzen, 19 Vorlagen, vier fiktiven Lernbeispielen, Profilen für vier Fachrichtungen.
- Bestehende Oberfläche in `gui/` (neun Modi, vier Skripte, Rohtext-Ausgabe) mit Tests in `gui/tests/test_gui.py`.
- Keine Nutzerzahlen, keine Erfahrungsberichte, keine Erfolgsquoten: nichts davon darf behauptet werden.

## Product Principles

1. Der Weg zur Prüfung ordnet alles; ein Werkzeug steht dort, wo man es braucht.
2. Nichts bescheinigen: kein grüner Haken für „bestanden“, nur Aussagen darüber, was geprüft wurde und was nicht.
3. Jeder Befund ist nachvollziehbar: Stelle, Regel, Herkunft, Gewicht.
4. Ohne Vorwissen bedienbar; die technische Ebene (Befehl, Exit-Code, Rohausgabe) ist erreichbar, aber nicht im Weg.
5. Die Dateien gehören dem Prüfling: ändern nur mit ausdrücklicher Berechtigung, Vorlagen immer als Kopie.

## Accessibility & Inclusion

Tastaturbedienung für alle Funktionen, sichtbarer Fokus, Stufen und Zustände nie nur über Farbe, Rücksicht auf `prefers-reduced-motion`.
