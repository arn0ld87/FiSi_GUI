#!/usr/bin/env bash
# Baut das Upload-Paket des Skills: ../abschlussarbeit-<Version>.zip
# Enthält nur den Skill. Laufarchiv, Caches, Git- und Editor-Daten bleiben draußen.
# Aufruf: scripts/dist.sh [zieldatei.zip]
#         scripts/dist.sh --name | --version   (nur ausgeben; einzige Stelle, die beides ermittelt)
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
# Der Ordner im Paket heißt wie der Skill, nicht wie das Klon-Verzeichnis (z. B. abschlussarbeit-skill).
name="$(sed -n 's/^name:[[:space:]]*//p' "$root/SKILL.md" | head -1)"
[[ "$name" =~ ^[a-z0-9-]+$ ]] || { echo "Skill-Name in SKILL.md nicht lesbar." >&2; exit 2; }
version="$(sed -n 's/^## \([0-9][0-9.]*\).*/\1/p' "$root/CHANGELOG.md" | head -1)"
case "${1:-}" in
  --name) echo "$name"; exit 0 ;;
  --version) [[ -n "$version" ]] || { echo "Keine Version in CHANGELOG.md gefunden." >&2; exit 2; }; echo "$version"; exit 0 ;;
esac
out="${1:-$(dirname "$root")/$name-${version:-dev}.zip}"
case "$out" in /*) ;; *) out="$PWD/$out" ;; esac   # relatives Ziel gilt ab dem Aufrufverzeichnis
command -v zip >/dev/null || { echo "zip nicht gefunden." >&2; exit 2; }
[[ -e "$out" ]] && [[ ! "${FORCE:-}" =~ ^(1|true|yes|ja|on)$ ]] && { echo "$out existiert bereits. Mit FORCE=1 ersetzen." >&2; exit 2; }
rm -f "$out"
stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT
ln -s "$root" "$stage/$name"   # zip folgt dem Link und legt die Dateien unter dem Skill-Namen ab
cd "$stage"
zip -qr "$out" "$name" \
  -x "$name/.git/*" "$name/.github/*" "$name/.claude/*" "$name/tests/runs/*" \
     '*/__pycache__/*' '*.pyc' '*.DS_Store' "$name/.gitignore"
echo "Paket: $out ($(du -h "$out" | cut -f1), $(unzip -l "$out" | tail -1 | awk '{print $2}') Dateien)"
