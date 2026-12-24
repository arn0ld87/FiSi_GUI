#!/usr/bin/env python3
"""Bundles the ES modules of the web UI into one classic script for JavaScriptCore.

JavaScriptCore has no public API for ES modules. Every module becomes a function that returns its
exports; core/bridge.js is the entry. Standard library only.

Usage: tools/make_core.py <output file>
"""
import posixpath
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
STATIC = HERE.parent / "gui" / "fisi_gui" / "static"
ENTRY = "bridge.js"

IMPORT = re.compile(r'^import\s*\{([^}]*)\}\s*from\s*"([^"]+)";?', re.M)
REEXPORT = re.compile(r'^export\s*\{([^}]*)\}\s*from\s*"([^"]+)";?', re.M)
EXPORT = re.compile(r"^export\s+(?=(?:async\s+)?(?:function|class|const|let)\s+([A-Za-z_$][\w$]*))", re.M)
LEFTOVER = re.compile(r"^\s*(?:import\s*[{*\"\w]|export\s)", re.M)


def names(block: str) -> list[tuple[str, str]]:
    """`a, b as c` -> [("a", "a"), ("b", "c")]"""
    out = []
    for part in filter(None, (p.strip() for p in block.split(","))):
        source, _, local = part.partition(" as ")
        out.append((source.strip(), (local or source).strip()))
    return out


def convert(key: str, text: str) -> tuple[str, list[str]]:
    """Body of the module function and the modules it needs."""
    needs: list[str] = []
    exported: list[str] = []

    def resolve(target: str) -> str:
        path = posixpath.normpath(posixpath.join(posixpath.dirname(key), target))
        needs.append(path)
        return path

    def take(match: re.Match) -> str:
        fields = ", ".join(a if a == b else f"{a}: {b}" for a, b in names(match[1]))
        return f'const {{ {fields} }} = __load("{resolve(match[2])}");'

    def pass_on(match: re.Match) -> str:
        path = resolve(match[2])
        exported.extend(f'{b}: __load("{path}").{a}' for a, b in names(match[1]))
        return ""

    def keep(match: re.Match) -> str:
        exported.append(match[1])
        return ""

    body = EXPORT.sub(keep, REEXPORT.sub(pass_on, IMPORT.sub(take, text)))
    rest = LEFTOVER.search(body)
    if rest:
        line = body.count("\n", 0, rest.start()) + 1
        raise SystemExit(f"{key}: import or export this script does not know, near line {line}")
    return f"{body}\nreturn {{ {', '.join(exported)} }};", needs


def bundle() -> str:
    done: dict[str, str] = {}
    queue = [ENTRY]
    while queue:
        key = queue.pop()
        if key in done:
            continue
        path = HERE / "core" / ENTRY if key == ENTRY else STATIC / key
        if not path.is_file():
            raise SystemExit(f"Module not found: {path}")
        done[key], needs = convert(key, path.read_text(encoding="utf-8"))
        queue.extend(needs)
    parts = ['"use strict";', "const __modules = {}, __cache = {};",
             "const __load = key => (__cache[key] ||= __modules[key]());"]
    parts += [f'__modules["{key}"] = function () {{\n{body}\n}};' for key, body in sorted(done.items())]
    parts.append(f'globalThis.fisi = __load("{ENTRY}");')
    return "\n".join(parts) + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    target = Path(sys.argv[1])
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(bundle(), encoding="utf-8")
