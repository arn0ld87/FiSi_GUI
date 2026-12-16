#!/usr/bin/env bash
# Startet die FISI-Oberfläche (macOS, per Doppelklick).
# Aufruf: ./start-mac.command [Projektordner] [weitere Optionen für die Oberfläche]
#   Ohne Projektordner wird "mein-projekt" neben dieser Datei benutzt (und angelegt).
#   Weitere Optionen gehen unverändert an gui/fisi-gui.py, z. B. --port 8765 oder --no-browser.
#   FISI_NO_BROWSER=1 verhindert ebenfalls, dass der Browser geöffnet wird.
set -euo pipefail

start_dir="$PWD"
cd "$(dirname "$0")"

fehler() {
  echo >&2
  echo "FEHLER: $*" >&2
  echo "Hilfe steht in der Datei LIESMICH.md, Abschnitt \"Wenn etwas nicht klappt\"." >&2
  exit 1
}

py=""
for cand in python3 python; do
  if command -v "$cand" >/dev/null 2>&1; then py="$cand"; break; fi
done
[[ -n "$py" ]] || fehler "Python wurde nicht gefunden. Bitte Python 3.10 oder neuer installieren: https://www.python.org/downloads/"
"$py" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' 2>/dev/null \
  || fehler "Python ist zu alt oder startet nicht ($("$py" --version 2>&1 | head -1)). Gebraucht wird Python 3.10 oder neuer: https://www.python.org/downloads/"
[[ -f gui/fisi-gui.py ]] || fehler "Der Ordner \"gui\" fehlt neben dieser Datei. Bitte das Paket noch einmal vollständig entpacken."

if [[ $# -gt 0 && "$1" != -* ]]; then
  project="$1"; shift
  case "$project" in /*) ;; *) project="$start_dir/$project" ;; esac   # relativ zum Aufrufort
  [[ -d "$project" ]] || fehler "Projektordner nicht gefunden: $project"
else
  project="mein-projekt"
  mkdir -p "$project"
fi

extra=()
[[ "${FISI_NO_BROWSER:-}" =~ ^(1|true|yes|ja|on)$ ]] && extra+=(--no-browser)

export PYTHONUNBUFFERED=1   # Adresse sofort ausgeben, auch wenn die Ausgabe umgeleitet wird
echo "Starte die FISI-Oberfläche. Dieses Fenster offen lassen. Beenden mit Strg+C."
exec "$py" gui/fisi-gui.py --project "$project" ${extra[@]+"${extra[@]}"} "$@"
