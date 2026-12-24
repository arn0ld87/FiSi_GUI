#!/bin/zsh
# Builds the DMG for a release: signed ad hoc, without names or paths of the person who builds it.
# The app installed in ~/Applications stays as it is.
#
# Usage: tools/make_dmg.sh [version] [folder]      default: version of the desktop app, folder dist/
set -euo pipefail
here=${0:A:h:h}
version=${1:-$(python3 -c 'import json, sys; print(json.load(open(sys.argv[1]))["version"])' "$here/../desktop/src-tauri/tauri.conf.json")}
[[ "$version" =~ '^[0-9]+\.[0-9]+\.[0-9]+$' ]] || { echo "not a version: $version"; exit 1; }
out=${2:-$here/dist}
mkdir -p "$out"
dmg="${out:A}/FISI-GUI_${version}_macos26_aarch64.dmg"      # the Tauri app takes FISI-GUI_<version>_aarch64.dmg
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

# Ad hoc on purpose: a development certificate would put its e-mail address into the download.
INSTALL_DIR="$work" VERSION="$version" SIGN_IDENTITY=- "$here/build.sh"
mkdir "$work/dmg"
app="$work/dmg/FISI-GUI.app"
mv "$work/FisiGui.app" "$app"
bin="$app/Contents/MacOS/FisiGui"
strip -S -x "$bin" 2>/dev/null       # debug symbols hold the paths of this computer
codesign --force --sign - "$app" 2>/dev/null
codesign --verify --deep --strict "$app"
[[ "$(lipo -archs "$bin")" == arm64 ]] || { echo "not an Apple silicon build"; exit 1; }
if grep -rqaF -e "$HOME" -e "${here:h:h}" "$app"; then echo "the app holds a path of this computer"; exit 1; fi

ln -s /Applications "$work/dmg/Applications"
hdiutil create -quiet -ov -volname FISI-GUI -srcfolder "$work/dmg" -format UDZO "$dmg"
hdiutil verify -quiet "$dmg"
shasum -a 256 "$dmg"
