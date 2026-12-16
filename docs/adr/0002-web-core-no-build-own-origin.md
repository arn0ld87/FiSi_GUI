# ADR 0002: Web-Kern ohne Build-Schritt, auf eigener Subdomain, neben dem lokalen Server

- Status: angenommen
- Datum: 2026-12-16
- Ergänzt: [ADR 0001](0001-byok-browser-first.md)

## Kontext

ADR 0001 legt den Kern in den Browser. Offen war, ob der lokale Server dabei wegfällt, ob der Kern in TypeScript mit Build-Schritt entsteht und unter welcher Adresse er läuft. Die Projektdokumente widersprachen sich hier.

Die Prüfskripte `check_antrag`, `check_doc` und `wirtschaftlichkeit` laufen unverändert in Pyodide und liefern dieselbe Ausgabe wie lokal (Nachweis unter Node mit dem fiktiven Probelauf, [Issue #4](https://github.com/arn0ld87/FiSi_GUI/issues/4)).

## Entscheidung

1. **Zwei Backends.** Die UI spricht nur mit dem `Backend`-Interface. `HttpBackend` nutzt den lokalen Server, `BrowserBackend` arbeitet im Browser. Der lokale Server fällt erst weg, wenn der Web-Kern auch KI, PDF und DOCX kann.
2. **Kein Build-Schritt.** Der Kern besteht aus ES-Modulen in JavaScript mit Typen in JSDoc. Über TypeScript wird neu entschieden, wenn mit Tauri ohnehin ein Build entsteht.
3. **Eigene Subdomain** (vorgesehen: `fisi.alex-schneider.dev`) statt eines Pfads unter `alex-schneider.dev`.

## Begründung

- Nur die lokale Variante kann heute KI, PDF und DOCX. Sie früh abzuschalten, nähme Funktionen weg.
- Ohne Build-Schritt liefert der lokale Server dieselben Dateien wie die Website, ohne Node beim Nutzer.
- Ab der BYOK-Stufe liegt der API-Schlüssel im Browser-Speicher. Dieser gehört zum Origin: Unter einem gemeinsamen Pfad könnte jedes Skript der Homepage ihn lesen.

## Folgen

- Bis zur Ablösung müssen zwei Backends gepflegt werden. Die Python-Skripte bleiben für beide die einzige Quelle der Prüfregeln.
- Typfehler fallen nur über JSDoc-Prüfung im Editor auf, nicht in einem Build.
- Die Subdomain braucht eigenes DNS, Zertifikat und Deployment. Ein späterer Wechsel des Origins verliert die im Browser gespeicherten Projekte der Nutzer.
