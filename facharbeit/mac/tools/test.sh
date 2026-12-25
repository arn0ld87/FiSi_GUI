#!/bin/zsh
# Unit tests: builds once, then runs the suites side by side. Exit code 0 when all pass.
set -uo pipefail
here=${0:A:h:h}
scratch="$HOME/Library/Developer/FisiGui/test-build"
swift build --build-tests --package-path "$here" --scratch-path "$scratch" 2>&1 | grep -E "error:|warning:" | grep -v SwiftDriver | cut -c1-300
(( ${pipestatus[1]} == 0 )) || { echo "build failed"; exit 1; }
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
pids=()
for suite in CoreTests AddressTests CommandTests PythonTests ServerTests; do
  swift test --skip-build --package-path "$here" --scratch-path "$scratch" --filter "$suite" >"$work/$suite" 2>&1 &
  pids+=($!)
done
failed=0
for pid in $pids; do wait $pid || failed=1; done
cat "$work"/* | grep -E "✘|recorded an issue|Test run with|error:" | cut -c1-400
exit $failed
