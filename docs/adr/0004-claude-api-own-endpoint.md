# ADR 0004: Claude in Web und iPhone über einen eigenen Endpunkt mit API-Key

- Status: angenommen
- Datum: 2026-12-16
- Ändert: [ADR 0001](0001-byok-browser-first.md) (BYOK nur gegen `api.anthropic.com`) und die Entscheidung aus #8 (Web und iPhone ohne KI)
- Geändert durch: [ADR 0006](0006-system-text-per-mode.md) (Punkt 4: Systemtext je Modus statt des ganzen Skills)
- Nachtrag vom 22.12.2026: gilt nicht mehr für das iPhone (siehe unten); seit [ADR 0010](0010-three-products.md) gibt es keine iPhone-App mehr

## Kontext

Auf dem iPhone gibt es keine Claude CLI. Die App lief dort deshalb ohne KI. Der Maintainer will Claude auch auf dem iPhone nutzen, und zwar über einen Endpunkt seiner Wahl mit OpenAI-kompatibler API, nicht nur über `api.anthropic.com`.

## Entscheidung

1. Die Web-Version und die iPhone-App sprechen den Endpunkt direkt aus dem Browser an, wahlweise OpenAI-kompatibel (`/chat/completions`, Standard) oder über die Anthropic-Messages-API (`/v1/messages`). Schnittstelle, Endpunkt, API-Key und Modell trägt der Nutzer unter „Deine Dateien“ ein.
2. Die Einstellungen liegen nur in `localStorage` des Geräts. Der Key geht nur an den eingetragenen Endpunkt, nie an einen eigenen Server. Nur `https://`.
3. Die CSP erlaubt `connect-src 'self' https:`, weil der Endpunkt frei wählbar ist. Skripte bleiben auf `'self'` beschränkt.
4. Das Modell bekommt den ganzen Skill als Systemtext (bei Anthropic mit Prompt-Caching) und die gewählte Datei samt `projektakte.md` in der Nachricht. Es hat keinen Dateizugriff und schreibt keine Dateien; Vorschläge übernimmt der Nutzer selbst.

## Folgen

- Kosten trägt der Key-Inhaber, abgerechnet pro Token beim Anbieter des Endpunkts.
- Ein Endpunkt, der keine CORS-Antworten schickt, funktioniert nicht; die App meldet das ausdrücklich.
- Die gelockerte CSP erlaubt Verbindungen zu beliebigen https-Zielen. Weil keine fremden Skripte laden können, bleibt das Risiko bei einem Fehler im eigenen Code.
- Lokale Version und Desktop-App bleiben bei der Claude CLI.

## Nachtrag (22.12.2026): iPhone ohne KI

Seit PR #138 (#6) baut das iOS-Ziel eine Fassung ohne KI: Sie zeigt keine API-Einstellungen (`can.ai: false` in `backend/browser.js`), und ihre Content Security Policy erlaubt keine externen Endpunkte (`tauri.ios.conf.json`). Die Entscheidung oben gilt damit nur noch für die Web-Version und die Desktop-App im Web-Modus.
