"""Portable history records. Keep in sync with static/history.js via tests/history.json."""
import json
from decimal import Decimal

LIMIT = 400_000
FIELDS = ("id", "zeit", "art", "key", "label", "datei", "exit_code", "kurz", "kammer", "model", "host")


def encode(value):
    """Compact UTF-8 JSON with the number spelling used by JSON.stringify."""
    if isinstance(value, dict):
        return "{" + ",".join(encode(str(k)) + ":" + encode(v) for k, v in value.items()) + "}"
    if isinstance(value, (list, tuple)):
        return "[" + ",".join(map(encode, value)) + "]"
    if isinstance(value, float):
        if not value:
            return "0"
        if 1e-6 <= abs(value) < 1e21:
            return format(Decimal(repr(value)), "f").removesuffix(".0")
        return json.dumps(value, allow_nan=False).replace("e-0", "e-")
    return json.dumps(value, ensure_ascii=False)


def size(value):
    return len(encode(value).encode())


def summary(entry):
    return {key: entry[key] for key in FIELDS if key in entry}


def document_state(entry, current):
    """Whether the files a conversation started with are still the same; None for an entry without files.

    `current` maps each path in entry["fassung"] to its hash as of now, None for a missing file.
    """
    file = entry.get("datei") or ""
    started = entry.get("fassung")
    if entry.get("art") != "claude" or not (file or started):
        return None
    if not isinstance(started, dict) or not started:
        return {"stand": "unbekannt", "titel": "Fassung nicht festgehalten", "neu": False,
                "sub": f"Ob sich {file or 'das Dokument'} seit diesem Gespräch geändert hat, lässt sich nicht sagen."}
    changed = [path for path, sha in started.items() if current.get(path) and current[path] != sha]
    gone = [path for path in started if not current.get(path)]
    if not changed and not gone:
        return {"stand": "aktuell", "titel": "Gleiche Fassung", "neu": False,
                "sub": f"Seit dem Start dieses Gesprächs unverändert: {', '.join(started)}."}
    what = [f"Seit dem Start dieses Gesprächs geändert: {', '.join(changed)}."] if changed else []
    what += [f"Nicht mehr im Projekt: {', '.join(gone)}."] if gone else []
    return {"stand": "geaendert", "titel": "Dieses Gespräch gehört zu einer älteren Fassung.", "neu": bool(current.get(file)),
            "sub": " ".join([*what, "Fragen, Antworten und Auswertung können überholte Stellen und Zahlen nennen."])}


def capped(entry):
    if size(entry) <= LIMIT:
        return entry
    slim = entry.copy()
    slim.pop("messages", None)
    if size(slim) <= LIMIT:
        return slim
    # Claude repeats the final answer in a metadata event that the UI does not display as text.
    if slim.get("events"):
        slim["events"] = [dict(e, text="") if e.get("kind") == "result" and not e.get("is_error") else e
                          for e in slim["events"]]
        if size(slim) <= LIMIT:
            return slim
    slim["truncated"] = True
    if isinstance(slim.get("result"), dict):
        slim["result"] = dict(slim["result"], stdout="", stderr="(Rohausgabe zu groß für den Verlauf)")
    if size(slim) <= LIMIT:
        return slim

    if isinstance(slim.get("result"), dict) and "report" in slim["result"]:
        slim["result"].pop("report")
        slim["reportOmitted"] = True
        if size(slim) <= LIMIT:
            return slim

    events = slim.pop("events", [])
    slim["events"] = []
    remaining = LIMIT - size(slim)
    if remaining < 0:
        raise ValueError("Metadaten zu groß für den Verlauf.")
    # Count each event once, including separators. Keep a contiguous suffix.
    kept = slim["events"]
    for event in reversed(events):
        cost = size(event) + bool(kept)
        if cost > remaining:
            if all(e.get("kind") == "result" and not e.get("is_error") for e in kept) and isinstance(event.get("text"), str):
                remaining -= bool(kept)
                text = event["text"]
                lo, hi = 0, len(text)
                while lo < hi:
                    mid = (lo + hi) // 2
                    if size(dict(event, text=text[mid:])) <= remaining:
                        hi = mid
                    else:
                        lo = mid + 1
                if lo < len(text):
                    kept.append(dict(event, text=text[lo:]))
            break
        kept.append(event)
        remaining -= cost
    kept.reverse()
    return slim
