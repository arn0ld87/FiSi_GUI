#!/usr/bin/env python3
"""Write the static web version: UI, check scripts, skill content and Pyodide.

    python3 build_web.py                 write to build/web
    python3 build_web.py --serve 8080    write, then serve it on 127.0.0.1 for a look

The skill folder stays the only source. The output is never checked in; everything
in it is public, so only named parts of the skill are copied.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import io
import json
import shutil
import sys
import tarfile
import urllib.request
import zipfile
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

GUI = Path(__file__).resolve().parent
sys.path.insert(0, str(GUI))

from fisi_gui import checks, modes, runner, webrun  # noqa: E402
from fisi_gui.guide_data import guide_data  # noqa: E402
from fisi_gui.antrag_data import antrag_data  # noqa: E402

STATIC = GUI / "fisi_gui" / "static"
SKILL = GUI.parent / "abschlussarbeit"
BUILD = GUI / "build"

PYODIDE_VERSION = "314.0.8"
PYODIDE_URL = f"https://registry.npmjs.org/pyodide/-/pyodide-{PYODIDE_VERSION}.tgz"
PYODIDE_SHA512 = "74Wq1kXOC+CCEzAfxuRAO701nAcCMLjf8NrwvWpu8S41dVMXwXmLQ05dYB+F4e46AdnGo0oq7YHSVUpHsoarLQ=="
PYODIDE_FILES = ("pyodide.mjs", "pyodide.asm.mjs", "pyodide.asm.wasm", "python_stdlib.zip", "pyodide-lock.json")
PYODIDE_NOTICE = f"""Pyodide {PYODIDE_VERSION}, unverändert aus dem npm-Paket „pyodide“.
Lizenz: Mozilla Public License 2.0, https://www.mozilla.org/MPL/2.0/
Quelltext: https://github.com/pyodide/pyodide/tree/{PYODIDE_VERSION}
Enthält CPython (PSF License), https://docs.python.org/3/license.html
"""

PDFJS_VERSION = "6.5.438"
PDFJS_URL = f"https://registry.npmjs.org/pdfjs-dist/-/pdfjs-dist-{PDFJS_VERSION}.tgz"
PDFJS_SHA512 = "vg8Pw1x+AFKy4AMDvhuWl5cOYV8d698UoEANoFFhc79hqXDnZQqnOXoxw3HG907WHOg1JYOvLhP756boddFxpA=="
# The "legacy" build runs in older browsers too (the modern one needs Math.sumPrecise).
PDFJS_FILES = {"pdf.min.mjs": "legacy/build/pdf.min.mjs", "pdf.worker.min.mjs": "legacy/build/pdf.worker.min.mjs",
               "LICENSE": "LICENSE"}
PDFJS_NOTICE = f"""pdf.js {PDFJS_VERSION} (Mozilla), unverändert aus dem npm-Paket „pdfjs-dist“, Build „legacy“.
Lizenz: Apache License 2.0, siehe LICENSE in diesem Ordner.
Quelltext: https://github.com/mozilla/pdf.js/tree/v{PDFJS_VERSION}
"""

SCRIPTS = ("_bericht.py", "_markdown.py", *(f"{a}.py" for a in webrun.ACTIONS))
MODULES = ("__init__.py", "checks.py", "docx_md.py", "modes.py", "webrun.py")

# Without AI, export and PDF a phase offers less than its usual hint promises.
PHASE_HINTS = {"antrag": "Den Projektantrag vor dem Einreichen nachrechnen",
               "doku": "Umfang, Gliederung und Zahlen der Dokumentation prüfen",
               "pruefen": "Die fertige Dokumentation noch einmal ganz durchsehen",
               "abgabe": "Formales durchgehen und nach offenen Platzhaltern suchen",
               "fachgespraech": "Präsentation vorbereiten und Fragen sammeln"}
# Only the guided version knows the project work itself; it has no tool of its own.
WORK_PHASE = {"key": "durchfuehrung", "label": "Durchführung", "modes": [], "actions": [],
              "hint": "Das genehmigte Projekt umsetzen und dabei alles festhalten"}

# 'wasm-unsafe-eval' is what Pyodide needs to start; plain eval stays forbidden.
# connect-src https: lets the page reach the Claude endpoint the user enters (ADR 0004); scripts stay 'self' only.
CSP = ("default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; style-src 'self'; img-src 'self' data:; "
       "connect-src 'self' https:; worker-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'")
# The host must send these too: a worker takes its policy from its own response, not from the page.
HEADERS = {"Content-Security-Policy": CSP + "; frame-ancestors 'none'", "X-Content-Type-Options": "nosniff",
           "Referrer-Policy": "no-referrer",
           # no-transform: a CDN in front must not rewrite the page. Cloudflare otherwise injects its own
           # script into the HTML, served from this origin, where 'self' allows it and the API key is stored.
           # private: without it Cloudflare replaces no-cache by max-age=14400 for scripts and styles, and a
           # browser then mixes modules of two rollouts for four hours. The browser still revalidates (304).
           "Cache-Control": "private, no-cache, no-transform"}


DOWNLOAD_MAX = 64 * 1024 * 1024  # Pyodide core and pdf.js are far below this

def python_archive(skill: Path) -> bytes:
    """Check scripts, profiles and the shared modules as one archive, the same bytes for the same input."""
    entries = {f"skill/scripts/{n}": skill / "scripts" / n for n in SCRIPTS}
    entries["skill/profiles/profile.json"] = skill / "profiles" / "profile.json"
    entries |= {f"fisi_gui/{n}": GUI / "fisi_gui" / n for n in MODULES}
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, path in sorted(entries.items()):
            zf.writestr(zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0)), path.read_bytes(), zipfile.ZIP_DEFLATED)
    return buf.getvalue()


def app_state(skill: Path) -> dict:
    """What /api/state tells about the skill, without any path of this computer."""
    state = {"skill_version": checks.skill_version(skill), "rules": checks.rule_version(skill), "profiles": checks.profiles(skill), **modes.catalogue(skill)}
    for phase in state["phases"]:
        phase["hint"] = PHASE_HINTS.get(phase["key"], phase["hint"])
    state["phases"].insert(1, WORK_PHASE)
    return state


def fetch_package(cache: Path, label: str, url: str, sha512: str, files: dict[str, str]) -> Path:
    """A pinned npm package, downloaded once and checked against its checksum."""
    target = cache / url.rsplit("/", 1)[1].removesuffix(".tgz")
    if all((target / n).is_file() for n in files):
        return target
    print(f"Lade {label} von registry.npmjs.org …", file=sys.stderr)
    with urllib.request.urlopen(url, timeout=120) as res:  # noqa: S310 - constant https address
        data = res.read(DOWNLOAD_MAX + 1)
        if len(data) > DOWNLOAD_MAX:
            raise SystemExit(f"{url}: Download größer als {DOWNLOAD_MAX // 1024 // 1024} MB, abgebrochen.")
    if base64.b64encode(hashlib.sha512(data).digest()).decode() != sha512:
        raise SystemExit(f"Prüfsumme von {label} stimmt nicht. Nichts geschrieben.")
    target.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        for name, member in files.items():  # read by name, so no path from the archive is ever used
            (target / name).write_bytes(tar.extractfile(f"package/{member}").read())
    return target


def fetch_pyodide(cache: Path) -> Path:
    return fetch_package(cache, f"Pyodide {PYODIDE_VERSION}", PYODIDE_URL, PYODIDE_SHA512,
                         {n: n for n in PYODIDE_FILES})


def fetch_pdfjs(cache: Path) -> Path:
    return fetch_package(cache, f"pdf.js {PDFJS_VERSION}", PDFJS_URL, PDFJS_SHA512, PDFJS_FILES)


def web_index(html: str) -> str:
    """The local page with the browser backend switched on and the policy built in."""
    marker = '<meta name="fisi-backend" content="http">'
    if html.count(marker) != 1:
        raise SystemExit("index.html: Markierung fisi-backend fehlt.")
    return html.replace(marker, f'<meta http-equiv="Content-Security-Policy" content="{CSP}">\n'
                                '  <meta name="fisi-backend" content="browser">')


def build(out: Path, pyodide: Path, pdfjs: Path, skill: Path = SKILL) -> None:
    if out.exists():
        if not (out / "skill" / "state.json").is_file() and any(out.iterdir()):
            raise SystemExit(f"{out} ist kein früherer Web-Build. Nichts gelöscht.")
        shutil.rmtree(out)
    shutil.copytree(STATIC, out, ignore=shutil.ignore_patterns(".*"))
    (out / "index.html").write_text(web_index((STATIC / "index.html").read_text(encoding="utf-8")), encoding="utf-8")

    def write_json(path: Path, data) -> None:
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    (out / "skill").mkdir()
    library = runner.list_library(skill)
    write_json(out / "skill" / "state.json", app_state(skill))
    write_json(out / "skill" / "library.json", library)
    write_json(out / "skill" / "guide.json", guide_data(skill))
    write_json(out / "skill" / "antrag.json", antrag_data(skill))
    write_json(out / "skill" / "ai.json", modes.api_material(skill))
    for kind, items in library.items():
        (out / "skill" / kind).mkdir()
        for item in items:
            shutil.copyfile(skill / kind / item["name"], out / "skill" / kind / item["name"])
    (out / "skill" / "python.zip").write_bytes(python_archive(skill))

    (out / "pyodide").mkdir()
    for name in PYODIDE_FILES:
        shutil.copyfile(pyodide / name, out / "pyodide" / name)
    (out / "pyodide" / "LIZENZ.txt").write_text(PYODIDE_NOTICE, encoding="utf-8")

    (out / "pdfjs").mkdir()
    for name in PDFJS_FILES:
        shutil.copyfile(pdfjs / name, out / "pdfjs" / name)
    (out / "pdfjs" / "LIZENZ.txt").write_text(PDFJS_NOTICE, encoding="utf-8")


class Preview(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".js": "text/javascript", ".mjs": "text/javascript",
                      ".wasm": "application/wasm", ".md": "text/plain; charset=utf-8",
                      ".csv": "text/plain; charset=utf-8"}

    def end_headers(self) -> None:
        for name, value in HEADERS.items():
            self.send_header(name, value)
        super().end_headers()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Web-Version von FISI-GUI als statische Dateien schreiben")
    ap.add_argument("--out", type=Path, default=BUILD / "web", help="Zielordner (Standard: build/web)")
    ap.add_argument("--pyodide", type=Path, help=f"Ordner mit Pyodide {PYODIDE_VERSION} statt Download")
    ap.add_argument("--pdfjs", type=Path, help=f"Ordner mit pdf.js {PDFJS_VERSION} statt Download")
    ap.add_argument("--serve", type=int, metavar="PORT", help="danach auf 127.0.0.1 ausliefern")
    args = ap.parse_args(argv)
    build(args.out, args.pyodide or fetch_pyodide(BUILD / "cache"), args.pdfjs or fetch_pdfjs(BUILD / "cache"))
    size = sum(p.stat().st_size for p in args.out.rglob("*") if p.is_file()) / 1e6
    print(f"Geschrieben: {args.out} ({size:.1f} MB)")
    if args.serve is not None:
        httpd = ThreadingHTTPServer(("127.0.0.1", args.serve), partial(Preview, directory=str(args.out)))
        print(f"Vorschau: http://127.0.0.1:{httpd.server_port}/ (Strg+C beendet)", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
