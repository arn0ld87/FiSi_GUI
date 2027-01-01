# Web-Version bereitstellen (Issue #12)

Ziel: Die Web-Version läuft als statische Seite unter `https://fisi.alex-schneider.dev`. Der Server liefert nur Dateien aus; KI ist optional und läuft über einen Endpunkt, den der Nutzer im Browser einträgt (Details: [Betriebsarten](../../ARCHITECTURE.md#betriebsarten)).

**Stand:** Seit dem 21.12.2026 läuft die Web-Version unter `https://fisi.alex-schneider.dev`. Der erste Rollout war von Hand; die Prüfung unten ist dabei durchgelaufen. Seit dem 01.01.2027 übernimmt ein systemd-Timer auf dem Produktionshost den Rollout nach erfolgreicher CI auf `main`.

## Voraussetzungen

- Host mit Docker und Traefik. `compose.yml` nennt das externe Netz `proxy`, den Entrypoint `websecure` und den Certresolver `letsencrypt`, wie sie auf dem Produktionshost heißen. Auf einem anderen Host diese drei Namen anpassen.
- DNS: `fisi.alex-schneider.dev` zeigt auf den Host. Die Domain läuft über Cloudflare mit Proxy; siehe „Cloudflare“ unten.

## Schritte

Auf dem Produktionshost liegt der Checkout in `/home/alex/fisi-web/src`, die eigene `compose.yaml` eine Ebene darüber (Build-Kontext `./src`). Der Timer prüft ungefähr alle zwei Minuten, ob ein neuer Commit auf `main` vorliegt. Er wartet auf einen erfolgreichen Push-Lauf von `ci.yml` für genau diesen Commit. Fehlgeschlagene, ausstehende oder abgebrochene Läufe lassen die laufende Version unverändert. Bei einem weiteren Merge während des Builds wartet der Dienst auf die neuere Fassung.

### Automatik installieren oder aktualisieren

Einmalig auf dem Host mit dem Benutzer des bestehenden Compose-Projekts ausführen. Voraussetzung sind ein sauberer Checkout, das laufende Image mit zwölfstelligem Commit-Tag, Bash, Git, curl, jq, flock, sha256sum und Docker Compose. Für den Betrieb ohne Anmeldung muss Linger für diesen Benutzer aktiv sein. Die öffentliche GitHub-API benötigt für dieses Repository keinen Schlüssel.

```bash
cd ~/fisi-web/src/deploy/web
install -Dm755 rollout.sh ~/.local/bin/fisi-rollout
install -Dm644 fisi-rollout.service ~/.config/systemd/user/fisi-rollout.service
install -Dm644 fisi-rollout.timer ~/.config/systemd/user/fisi-rollout.timer
systemctl --user daemon-reload
systemctl --user enable --now fisi-rollout.timer
systemctl --user start fisi-rollout.service
systemctl --user list-timers fisi-rollout.timer
journalctl --user -u fisi-rollout.service -n 25
```

Der Dienst aktualisiert sein eigenes Skript nicht. Änderungen an den drei Dateien nach Review separat installieren. Der Host benötigt keine eingehenden Verbindungen von GitHub Actions.

### Fehler und Rückkehr zur vorherigen Version

Das bisherige Image bleibt während des Builds aktiv. Nach dem Wechsel prüft der Dienst den Container und vergleicht die öffentlich gelieferten Dateien `index.html`, `style.css` und `app.js` mit dem Container. Scheitert der Start oder der Vergleich nach drei Versuchen, startet er das vorherige Image und sperrt den fehlgeschlagenen Commit in `~/fisi-web/.failed-rollout`. Ein neuer Commit wird wieder geprüft. Für einen erneuten Versuch desselben Stands nach der Fehlerbehebung die Sperrdatei umbenennen und den Dienst starten.

Für einen manuellen Rücksprung zuerst `systemctl --user stop fisi-rollout.timer` ausführen und einen laufenden Dienst auslaufen lassen. Im Verzeichnis `~/fisi-web` mit `DEPLOY_SHA=<alter-Hash>` und `docker compose up -d --no-build --wait fisi-web` das vorige Image starten. Automatik nach der Reparatur mit `systemctl --user start fisi-rollout.timer` wieder einschalten.

Auf einem anderen Host mit der `compose.yml` aus dem Repo:

1. Das Repo auschecken (nur `main`; die gesperrten Ordner gibt es dort nicht).
2. Bauen und starten, mit dem kurzen Commit-Hash als Image-Tag:
   ```bash
   DEPLOY_SHA=$(git rev-parse --short=12 HEAD) docker compose -f deploy/web/compose.yml up -d --build
   ```
   Der Bau lädt Pyodide und pdf.js von registry.npmjs.org und bricht ab, wenn eine Prüfsumme nicht stimmt.
3. Auf den Zustand `healthy` warten: `docker inspect --format='{{.State.Health.Status}}' fisi-web`.

Ein neuer Stand kommt mit `git pull` und demselben Befehl. Zurück geht es mit dem Tag eines älteren Rollouts: `DEPLOY_SHA=<alter Hash>` und derselbe Befehl ohne `--build`.

## Prüfung

```bash
curl -sI https://fisi.alex-schneider.dev/ | grep -iE "content-security-policy|x-content-type|referrer-policy|cache-control"
curl -sI https://fisi.alex-schneider.dev/pyodide/pyodide.asm.wasm | grep -i content-type   # application/wasm
curl -sI https://fisi.alex-schneider.dev/pdfjs/pdf.worker.min.mjs | grep -i content-type   # text/javascript
curl -s https://fisi.alex-schneider.dev/ | grep -c "<script"                               # 1, nur app.js
curl -sI https://fisi.alex-schneider.dev/app.js | grep -i cache-control                    # private, no-cache, no-transform
```

Dann im Browser: Datei hinzufügen, „Dokument prüfen“ laufen lassen, im Netzwerk-Tab dürfen nur Anfragen an `fisi.alex-schneider.dev` stehen, solange kein KI-Endpunkt eingetragen ist und kein KI-Lauf gestartet wurde.

## Cloudflare

Der Proxy von Cloudflare fügte beim ersten Rollout ein eigenes Skript in die Seite ein (`/.webmcp/bridge.js`, ausgeliefert unter der Subdomain selbst). Die CSP hält das nicht auf, weil das Skript von der eigenen Origin kommt, und es liefe dort, wo der API-Key des Nutzers im Browser-Speicher liegt. Abhilfe ist `Cache-Control: no-transform`: Mit diesem Header verändert Cloudflare die Seite nicht. Er steht in `nginx.conf` und in `HEADERS` von `build_web.py`; ein Test hält beide gleich. Die letzte Zeile der Prüfung oben zeigt, ob wieder etwas eingefügt wird.

Zweiter Befund: Für Skripte und Stylesheets ersetzte Cloudflare `no-cache` durch `max-age=14400`. Ein Browser behielt Module dann vier Stunden und mischte nach einem Rollout alte und neue. Mit `private` reicht Cloudflare den Header unverändert durch; der Browser fragt bei jedem Laden nach und bekommt bei unveränderter Datei ein `304`. Cloudflare speichert die Dateien dadurch nicht mehr selbst zwischen, jede Anfrage geht an den Host.

## Warum so

- **Eigene Subdomain** ([ADR 0002](../../docs/adr/0002-web-core-no-build-own-origin.md)): Der API-Key liegt im Browser-Speicher (`localStorage`); Skripte der Homepage kommen an eine andere Origin nicht heran.
- **Header im Webserver:** Der Web Worker mit Pyodide bekommt seine Sicherheitsregeln aus seiner eigenen Antwort, nicht aus der Seite. Die Header in `nginx.conf` müssen deshalb zu `HEADERS` in `facharbeit/gui/build_web.py` passen.
- **Build-Kontext:** `Dockerfile.dockerignore` lässt nur GUI und Skill in den Bau, die Ordner mit Daten Dritter nie.
- **Container:** läuft ohne root (`nginx-unprivileged`), nur lesend, ohne Capabilities.

Danach: Link von der Startseite (Repo `arn0ld87/alexle135.de`), gekennzeichnet als Beta; KI nur mit eigenem Endpunkt und API-Key des Nutzers.
