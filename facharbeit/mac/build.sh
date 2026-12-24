#!/bin/zsh
# Builds FisiGui and installs it to ~/Applications/FisiGui.app.
# Build products live in ~/Library/Developer/FisiGui, outside the repo
# (and outside Dropbox or iCloud, which would try to sync them).
#
# Usage: ./build.sh            release build, install
#        ./build.sh --debug    debug build, install
#        ./build.sh --open     install, then quit the running copy and open the new one
# tools/make_dmg.sh sets INSTALL_DIR, VERSION and SIGN_IDENTITY for the download of a release.
set -euo pipefail
here=${0:A:h}
name="FisiGui"
scratch="$HOME/Library/Developer/$name/build"
config=release
[[ " $* " == *" --debug "* ]] && config=debug

# Sign with your Apple Development certificate when you have one (Xcode >
# Settings > Accounts). Otherwise sign ad hoc, which is fine for your own Mac.
identity="${SIGN_IDENTITY:-}"
if [[ -z "$identity" ]]; then
  identity=$(security find-identity -v -p codesigning 2>/dev/null | grep -m1 'Apple Development: ' | awk '{print $2}' || true)   # the hash: two certificates may share a name
fi
[[ -n "$identity" ]] || identity=-

build_log=$(mktemp)
build_ok=1
swift build -c "$config" --package-path "$here" --scratch-path "$scratch" > "$build_log" 2>&1 || build_ok=0
grep -E "error|warning|Build complete" "$build_log" | grep -v "^\[" || true
rm -f "$build_log"
[[ "$build_ok" == 1 ]] || { echo "build failed"; exit 1; }
bin="$scratch/$config/$name"
[[ -x "$bin" ]] || { echo "build failed"; exit 1; }
# swift build can report success while an edited file failed to compile. Catch that.
stale=$(find "$here/Sources" -name '*.swift' -newer "$bin" | head -1)
if [[ -n "$stale" ]]; then
  echo "build failed: binary is older than $stale"
  swift build -c $config --package-path "$here" --scratch-path "$scratch" 2>&1 | grep -E "error" | head -20
  exit 1
fi

folder=${INSTALL_DIR:-$HOME/Applications}
app="$folder/$name.app"
mkdir -p "$folder"
version=${VERSION:-$(python3 -c 'import json, sys; print(json.load(open(sys.argv[1]))["version"])' "$here/../desktop/src-tauri/tauri.conf.json")}
rm -rf "$app"
mkdir -p "$app/Contents/MacOS" "$app/Contents/Resources"
cp "$bin" "$app/Contents/MacOS/$name"
sed -e "s/__BUILD__/$(date +%Y%m%d%H%M)/" -e "s/__VERSION__/$version/" "$here/Info.plist.in" > "$app/Contents/Info.plist"
# The icon: Icon/AppIcon.icon -> Resources/Assets.car + AppIcon.icns, rebuilt when it changed.
if [[ -d "$here/Icon/AppIcon.icon" ]]; then
  car="$here/Resources/Assets.car"
  if [[ ! -f "$car" || -n "$(find "$here/Icon/AppIcon.icon" -newer "$car" | head -1)" ]]; then
    "$here/tools/make_icon.sh"
  fi
  cp -X "$car" "$here/Resources/AppIcon.icns" "$app/Contents/Resources/"
fi
# The Python server and the skill, the same set as in ../desktop/src-tauri/tauri.conf.json.
fisi="$app/Contents/Resources/fisi"
base="$here/.."
mkdir -p "$fisi/gui/fisi_gui" "$fisi/abschlussarbeit/research"
cp -X "$base/gui/fisi-gui.py" "$fisi/gui/"
cp -X "$base"/gui/fisi_gui/*.py "$fisi/gui/fisi_gui/"
cp -RX "$base/gui/fisi_gui/static" "$fisi/gui/fisi_gui/"
for part in assets commands examples modes profiles references scripts templates SKILL.md LICENSE CHANGELOG.md; do
  cp -RX "$base/abschlussarbeit/$part" "$fisi/abschlussarbeit/"
done
cp -X "$base/abschlussarbeit/research/quellen.md" "$fisi/abschlussarbeit/research/"
find "$fisi" -name __pycache__ -type d -prune -exec rm -rf {} +
cp -RX "$base/gui/fisi_gui/static/fonts" "$app/Contents/Resources/fonts"
python3 "$here/tools/make_core.py" "$app/Contents/Resources/core.js"
xattr -cr "$app"
codesign --force --sign "$identity" "$app" 2>&1 | grep -v "replacing existing signature" || true
echo "installed $app (signed: ${identity})"

if [[ " $* " == *" --open "* ]]; then
  osascript -e "quit app \"$name\"" 2>/dev/null || true
  sleep 0.5
  open "$app"
fi
