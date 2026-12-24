#!/usr/bin/env python3
"""Stands in for Claude Code in the self-test: no network, no costs. Prints stream-json like `claude -p`."""
import json
import sys
import time

FINDINGS = [{"prioritaet": "hoch", "kapitel": "", "zitat": "", "zeile": None, "befund": "Erfundener Befund", "hinweis": "Nur zum Testen"}]
if "auth" in sys.argv or "status" in sys.argv:
    print(json.dumps({"loggedIn": True, "authMethod": "claude.ai", "subscriptionType": "test"}))
    sys.exit(0)
if "--version" in sys.argv:
    print("0.0.0 (fake)")
    sys.exit(0)
if any("LANGSAM" in a for a in sys.argv) or "LANGSAM" in ("" if sys.stdin.isatty() else sys.stdin.read()):
    time.sleep(30)
text = "Das ist eine **Testantwort**.\n\n```befunde\n" + json.dumps(FINDINGS) + "\n```\n"
for event in (
    {"type": "system", "subtype": "init", "session_id": "fake-session"},
    {"type": "assistant", "session_id": "fake-session", "message": {"content": [{"type": "text", "text": text}]}},
    {"type": "result", "subtype": "success", "session_id": "fake-session", "is_error": False, "result": text, "duration_ms": 10, "total_cost_usd": 0},
):
    print(json.dumps(event), flush=True)
