# Web-Version bereitstellen (Issue #12)

Ziel: Die Web-Version läuft als statische Seite unter `https://fisi.alex-schneider.dev`. Der Server liefert nur Dateien aus; KI ist optional und läuft über einen Endpunkt, den der Nutzer im Browser einträgt (Details: [Betriebsarten](../../ARCHITECTURE.md#betriebsarten)).

**Stand:** Konfiguration vorbereitet, **noch nicht gebaut und nicht getestet** (auf dem Entwicklungsrechner lief kein Docker). Vor dem ersten Ausrollen einmal lokal oder auf dem Server bauen und die Prüfung unten durchgehen.

## Voraussetzungen

- Host mit Docker und Traefik. In `compose.yml` sind das externe Netz `traefik`, der Entrypoint `websecure` und der Certresolver `letsencrypt` **Annahmen**: an den Host anpassen.
- DNS: `fisi.alex-schneider.dev` als A/AAAA-Eintrag auf den Host. Läuft die Domain über Cloudflare mit Proxy, muss die Seite die Header unten unverändert durchreichen.

## Schritte

1. Auf dem Host das Repo auschecken (nur `main`; die gesperrten Ordner gibt es dort nicht).
2. Bauen und starten:
   ```bash
   docker compose -f deploy/web/compose.yml up -d --build
   ```
   Der Bau lädt Pyodide und pdf.js von registry.npmjs.org und bricht ab, wenn eine Prüfsumme nicht stimmt.
3. DNS-Eintrag setzen, auf das Zertifikat von Traefik warten.

## Prüfung

```bash
curl -sI https://fisi.alex-schneider.dev/ | grep -iE "content-security-policy|x-content-type|referrer-policy"
curl -sI https://fisi.alex-schneider.dev/pyodide/pyodide.asm.wasm | grep -i content-type   # application/wasm
curl -sI https://fisi.alex-schneider.dev/pdfjs/pdf.worker.min.mjs | grep -i content-type   # text/javascript
```

Dann im Browser: Datei hinzufügen, „Dokument prüfen“ laufen lassen, im Netzwerk-Tab dürfen nur Anfragen an `fisi.alex-schneider.dev` stehen, solange kein KI-Endpunkt eingetragen ist und kein KI-Lauf gestartet wurde.

## Warum so

- **Eigene Subdomain** ([ADR 0002](../../docs/adr/0002-web-core-no-build-own-origin.md)): Der API-Key liegt im Browser-Speicher (`localStorage`); Skripte der Homepage kommen an eine andere Origin nicht heran.
- **Header im Webserver:** Der Web Worker mit Pyodide bekommt seine Sicherheitsregeln aus seiner eigenen Antwort, nicht aus der Seite. Die Header in `nginx.conf` müssen deshalb zu `HEADERS` in `facharbeit/gui/build_web.py` passen.
- **Build-Kontext:** `Dockerfile.dockerignore` lässt nur GUI und Skill in den Bau, die Ordner mit Daten Dritter nie.
- **Container:** läuft ohne root (`nginx-unprivileged`), nur lesend, ohne Capabilities.

Danach: Link von der Startseite (Repo `arn0ld87/alexle135.de`), gekennzeichnet als Beta; KI nur mit eigenem Endpunkt und API-Key des Nutzers.
