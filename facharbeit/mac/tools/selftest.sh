#!/bin/zsh
# Runs the self-test of the installed app on a copy of a project. Exit code 0 when every check passed.
source "${0:A:h}/agent-run.sh"
cp "$here/../../probelauf-8021x/projektdokumentation.pdf" "$FISI_PROJECT/selbsttest.pdf"
# A Mac without Python: the app says what to do and ends by itself, no server is started.
none=$(FISI_PATH="$work" "$app" --selftest || true)
[[ "$none" == *"Python 3 fehlt"*"Web-Version"* ]] && echo "PASS without Python the app says what to do" || { echo "FAIL start without Python: $none"; exit 1; }
"$app" --selftest
grep -q "Letzte Zeile." "$FISI_PROJECT/selbsttest.md" && echo "PASS quitting saves the text" || { echo "FAIL quitting lost the text"; exit 1; }
sleep 1
if pgrep -f "fisi-gui.py.*${work:t}" >/dev/null; then echo "FAIL a server is left"; exit 1; else echo "PASS no server is left"; fi
