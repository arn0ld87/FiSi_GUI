#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PATH="$(dirname "$(rustup which rustc)"):$PATH"
export RUSTC="$(rustup which rustc)"
npm run tauri ios build -- --ci --debug --no-sign -t aarch64-sim
if [ -n "${SIMULATOR_UDID:-}" ]; then
  xcrun simctl bootstatus "$SIMULATOR_UDID" -b
  xcrun simctl install "$SIMULATOR_UDID" src-tauri/gen/apple/build/arm64-sim/FISI-GUI.app
  xcrun simctl launch --terminate-running-process "$SIMULATOR_UDID" dev.alex-schneider.fisi
fi
