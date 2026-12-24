#!/bin/zsh
# One PNG per page of the installed app, on a copy of a project.
# Usage: tools/snap.sh [folder]      APP_SNAPSHOT_PAGES=plan,write and APP_SNAPSHOT_SIZE=1000x700 are optional
source "${0:A:h}/agent-run.sh"
APP_SNAPSHOT="${1:-/tmp/FisiGui-shots}" "$app"
