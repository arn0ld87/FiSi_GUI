#!/bin/zsh
# Prepares a run without a person: a fresh copy of a project in a temporary folder and a fake Claude.
# Sourced by snap.sh and selftest.sh. PROJECT=<folder> takes another project; the original is only read.
set -euo pipefail
here=${0:A:h}
app=${FISI_APP:-~/Applications/FisiGui.app}/Contents/MacOS/FisiGui      # FISI_APP: another copy, e.g. the one in a DMG
source_project=${PROJECT:-$here/../../abschlussarbeit/examples}
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir "$work/projekt"
cp -R "$source_project/." "$work/projekt/"
rm -rf "$work/projekt/.fisi-verlauf"
# A crashed run leaves window state, and the next start would wait on a "reopen windows?" alert.
rm -rf ~/Library/Saved\ Application\ State/dev.alex-schneider.fisi.mac.savedState
export FISI_PROJECT="$work/projekt" FISI_CLAUDE_BIN="$here/fake_claude.py"
