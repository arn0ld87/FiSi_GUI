"""Local web server: serves the UI and a small JSON API on 127.0.0.1 only."""
from __future__ import annotations

import argparse
import json
import os
import secrets
import signal
import socketserver
import sys
import threading
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from . import checks, exports, modes, programs, runner, textfiles
from .antrag_data import antrag_data
from .guide_data import guide_data
from .history import document_state

STATIC = Path(__file__).resolve().parent / "static"
CONTENT_TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8",
                 ".css": "text/css; charset=utf-8", ".svg": "image/svg+xml",
                 ".woff2": "font/woff2", ".txt": "text/plain; charset=utf-8"}
MAX_BODY = 1_000_000
PROGRESS_FILE = "fortschritt.json"


class AppState:
    def __init__(self, skill_dir: Path, project_dir: Path, token: str) -> None:
        self.skill_dir = skill_dir
        self.project_dir = project_dir
        self.token = token
        self.jobs = runner.JobStore()
        self.lock = threading.Lock()
        self._histories: dict[Path, runner.History] = {}

    @property
    def history(self) -> runner.History:
        """One object per project folder, because its lock only protects writers that share it."""
        with self.lock:
            return self._histories.setdefault(self.project_dir, runner.History(self.project_dir))

    def _progress_path(self) -> Path:
        return runner.own_file(self.project_dir, PROGRESS_FILE)

    def read_progress(self) -> dict | None:
        """Progress of the guide; the frontend cleans it (cleanProgress), so unknown shapes are harmless."""
        try:
            data = json.loads(self._progress_path().read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        return data if isinstance(data, dict) else None

    def write_progress(self, progress, project) -> bool:
        """Saves for the project the progress was made for; returns False (nothing written) if the project changed since."""
        if not isinstance(progress, dict):
            raise runner.UserError("Fortschritt fehlt.")
        if not isinstance(project, str) or not project:
            raise runner.UserError("Projekt fehlt.")
        with self.lock:
            if project != str(self.project_dir):
                return False
            try:
                path = self._progress_path()
            except PermissionError as exc:
                raise runner.UserError(str(exc)) from None
            path.parent.mkdir(parents=True, exist_ok=True)
            runner.write_atomic(path, json.dumps(progress, ensure_ascii=False))
        return True

    def save_text(self, path, text, version, project) -> dict:
        """Saves a file of the editor, the form or a calculator for the project the page was showing."""
        if not isinstance(path, str) or not isinstance(text, str) or not isinstance(version, (str, type(None))):
            raise runner.UserError("Datei oder Text fehlt.")
        with self.lock:
            if project != str(self.project_dir):
                raise runner.UserError("Der Projektordner wurde inzwischen gewechselt. Lade die Seite neu.")
            return textfiles.save_text(self.project_dir, path, text, version)

    def info(self) -> dict:
        return {
            "skill_dir": str(self.skill_dir),
            "skill_version": runner.skill_version(self.skill_dir),
            "project_dir": str(self.project_dir),
            "claude": runner.claude_bin(self.project_dir),
            "claude_unsafe": runner.claude_unsafe(),
            "tools": runner.tools(self.project_dir),
            "profiles": runner.profiles(self.skill_dir),
            **modes.catalogue(self.skill_dir),
        }


def make_handler(state: AppState):
    class Handler(BaseHTTPRequestHandler):
        server_version = "fisi-gui"
        sys_version = ""  # no Python version in the Server header
        timeout = 30      # seconds a connection may sit idle before its thread is freed

        def log_message(self, fmt, *args):  # quiet by default
            pass

        # ---- helpers
        def _send(self, status: int, body: bytes, ctype: str) -> None:
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Content-Security-Policy",
                             "default-src 'self'; style-src 'self'; script-src 'self'; img-src 'self' data:; "
                             "object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, status: int, data) -> None:
            self._send(status, json.dumps(data, ensure_ascii=False).encode(), "application/json; charset=utf-8")

        def _host_ok(self) -> bool:
            # Blocks DNS-rebinding: only loopback host names are accepted.
            host = (self.headers.get("Host") or "").rsplit(":", 1)[0]
            return host in {"127.0.0.1", "localhost"}

        def _api_ok(self) -> bool:
            # As bytes: compare_digest raises TypeError on text outside ASCII.
            return secrets.compare_digest(self.headers.get("X-Fisi-Token", "").encode("utf-8", "replace"),
                                          state.token.encode())

        def _body(self) -> dict:
            declared = (self.headers.get("Content-Length") or "0").strip()
            if not (declared.isascii() and declared.isdigit()):
                raise runner.UserError("Content-Length ungültig.")
            length = int(declared[:20])
            if length > MAX_BODY:
                raise runner.UserError("Anfrage zu groß.")
            raw = self.rfile.read(length) if length else b"{}"
            data = json.loads(raw or b"{}")
            if not isinstance(data, dict):
                raise runner.UserError("JSON-Objekt erwartet.")
            return data

        def _guard(self, handle) -> None:
            """Last resort: every request gets an answer, and no path or text leaks into it."""
            try:
                handle()
            except (ConnectionError, TimeoutError):
                self.close_connection = True  # the browser is gone or never sent its data
            except Exception as exc:  # noqa: BLE001
                self._json(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": f"Interner Fehler ({type(exc).__name__})."})

        # ---- routing
        def do_GET(self):
            self._guard(self._get)

        def do_POST(self):
            self._guard(self._post)

        def _get(self):
            if not self._host_ok():
                return self._json(HTTPStatus.FORBIDDEN, {"error": "Host nicht erlaubt"})
            url = urlparse(self.path)
            if not url.path.startswith("/api/"):
                return self._static(url.path)
            if not self._api_ok():
                return self._json(HTTPStatus.FORBIDDEN, {"error": "Token fehlt oder falsch"})
            query = {k: v[0] for k, v in parse_qs(url.query).items()}
            try:
                if url.path == "/api/state":
                    return self._json(200, state.info())
                if url.path == "/api/files":
                    return self._json(200, {"files": runner.list_files(state.project_dir)})
                if url.path == "/api/file":
                    return self._json(200, runner.read_project_file(state.project_dir, query.get("path", "")))
                if url.path == "/api/source":
                    return self._json(200, checks.source_state(state.skill_dir, state.project_dir,
                                                              query.get("path", ""), query.get("text") == "1"))
                if url.path == "/api/text":
                    return self._json(200, textfiles.open_text(state.project_dir, query.get("path", "")))
                if url.path == "/api/antrag":
                    return self._json(200, antrag_data(state.skill_dir))
                if url.path == "/api/library":
                    return self._json(200, runner.list_library(state.skill_dir))
                if url.path == "/api/library/doc":
                    return self._json(200, runner.read_library(state.skill_dir, query.get("kind", ""),
                                                               query.get("name", "")))
                if url.path == "/api/guide":
                    return self._json(200, guide_data(state.skill_dir))
                if url.path == "/api/progress":
                    with state.lock:   # progress and its project belong together
                        project, progress = str(state.project_dir), state.read_progress()
                    return self._json(200, {"progress": progress, "project": project})
                if url.path == "/api/prompts":
                    return self._json(200, modes.prompt_material(state.skill_dir))
                if url.path == "/api/claude/status":
                    return self._json(200, {**runner.claude_status(state.project_dir), "protection": runner.claude_protection(state.project_dir)})
                if url.path == "/api/tools/mmdc":
                    return self._json(200, runner.check_mmdc(state.skill_dir, state.project_dir))
                if url.path == "/api/history":
                    return self._json(200, {"entries": state.history.summaries()})
                if url.path.startswith("/api/history/"):
                    entry = state.history.get(url.path.rsplit("/", 1)[-1])
                    if not entry:
                        return self._json(404, {"error": "Eintrag nicht gefunden"})
                    started = entry.get("fassung")
                    current = exports.fingerprints(state.project_dir, started) if isinstance(started, dict) else {}
                    document = document_state(entry, current)
                    return self._json(200, {**entry, "dokument": document} if document else entry)
                if url.path.startswith("/api/job/"):
                    job = state.jobs.get(url.path.rsplit("/", 1)[-1])
                    if not job:
                        return self._json(404, {"error": "Lauf nicht gefunden"})
                    return self._json(200, job.snapshot(int(query.get("since", "0"))))
            except runner.UserError as exc:
                return self._json(400, {"error": str(exc)})
            except ValueError as exc:
                return self._json(400, {"error": f"Ungültige Anfrage: {exc}"})
            return self._json(404, {"error": "Unbekannter Endpunkt"})

        def _post(self):
            if not self._host_ok():
                return self._json(HTTPStatus.FORBIDDEN, {"error": "Host nicht erlaubt"})
            if not self._api_ok():
                return self._json(HTTPStatus.FORBIDDEN, {"error": "Token fehlt oder falsch"})
            path = urlparse(self.path).path
            try:
                body = self._body()
                if path == "/api/project":
                    return self._set_project(body)
                if path == "/api/script":
                    return self._script(body)
                if path == "/api/export/plan":
                    return self._export_plan(body)
                if path == "/api/export/open":
                    exports.open_pdf(state.project_dir, str(body.get("path") or ""))
                    return self._json(200, {"ok": True})
                if path == "/api/template/copy":
                    rel = runner.copy_template(state.skill_dir, state.project_dir,
                                               str(body.get("name", "")), str(body.get("target", "")))
                    return self._json(200, {"file": rel})
                if path == "/api/progress":
                    saved = state.write_progress(body.get("progress"), body.get("project"))
                    return self._json(200, {"ok": saved, "stale": not saved})
                if path == "/api/text":
                    return self._json(200, state.save_text(body.get("path"), body.get("text"), body.get("version"),
                                                           body.get("project")))
                if path == "/api/draft":
                    return self._draft(body)
                if path == "/api/history/clear":
                    state.history.clear()
                    return self._json(200, {"ok": True})
                if path == "/api/claude":
                    return self._claude(body)
                if path.startswith("/api/job/") and path.endswith("/cancel"):
                    job = state.jobs.get(path.split("/")[3])
                    if not job:
                        return self._json(404, {"error": "Lauf nicht gefunden"})
                    job.cancel()
                    return self._json(200, {"ok": True})
            except textfiles.Conflict as exc:
                return self._json(409, {"error": str(exc), "code": exc.code, "version": exc.version})
            except runner.UserError as exc:
                return self._json(400, {"error": str(exc)})
            except (ValueError, KeyError, FileNotFoundError) as exc:
                return self._json(400, {"error": f"Ungültige Anfrage: {exc}"})
            except OSError as exc:
                return self._json(500, {"error": f"Die Datei wurde nicht gespeichert oder gelesen: {exc.strerror or exc}"})
            return self._json(404, {"error": "Unbekannter Endpunkt"})

        # ---- handlers
        def _static(self, path: str):
            name = "index.html" if path in ("", "/") else path.lstrip("/")
            target = (STATIC / name).resolve()
            if STATIC not in target.parents or not target.is_file():
                return self._json(404, {"error": "Nicht gefunden"})
            self._send(200, target.read_bytes(), CONTENT_TYPES.get(target.suffix, "application/octet-stream"))

        def _set_project(self, body: dict):
            p = Path(str(body.get("path", ""))).expanduser()
            if not p.is_dir():
                raise runner.UserError(f"Ordner nicht gefunden: {p}")
            p = p.resolve()
            if p == state.skill_dir or state.skill_dir in p.parents:
                # AGENTS.md: projects never live inside the skill folder.
                raise runner.UserError("Der Projektordner darf nicht im Skill-Ordner liegen.")
            with state.lock:
                state.project_dir = p
            return self._json(200, state.info())

        def _file_arg(self, body: dict, name: str = "file") -> str | None:
            rel = str(body.get(name) or "").strip()
            if not rel:
                return None
            runner.resolve_in(state.project_dir, rel)  # validate only
            return rel

        def _prompt(self, body: dict) -> str:
            """The prompt of a new run. The page builds it (static/runs/prompt.js); mode and files are checked here."""
            if str(body.get("mode")) not in modes.MODE_BY_KEY:
                raise runner.UserError(f"Unbekannter Modus: {body.get('mode')}")
            self._file_arg(body, "folien")
            prompt = body.get("prompt")
            if not isinstance(prompt, str) or not prompt.strip():
                raise runner.UserError("Der Prompt fehlt.")
            return prompt

        def _chamber(self, body: dict, mode: modes.Mode | None, entry: dict | None) -> str:
            """The chamber the learner has set. A conversation stays with the one it was started for."""
            key = str(body.get("kammer") or "").strip()
            if key:
                key = runner.checks._profile_key(state.skill_dir, "kammern", key)
            if mode and mode.chamber:
                if not key:
                    raise runner.UserError(runner.checks.NO_CHAMBER)
                if entry and entry.get("kammer") != key:
                    raise runner.UserError(modes.OTHER_CHAMBER)
            return key

        def _script(self, body: dict):
            action = str(body.get("action"))
            params = body.get("params") or {}
            if not isinstance(params, dict):
                raise runner.UserError("Parameter fehlen.")
            with state.lock:
                project = state.project_dir
                history = state._histories.setdefault(project, runner.History(project))
            if action == "export":
                res, output = exports.run(state.skill_dir, project, params)
            else:
                res, output = runner.run_script(state.skill_dir, project, action, params), None
                if action == "check_pdf":
                    output = exports.status(project, runner.resolve_in(project, params.get("file", "")))
            data = res.as_dict()
            if output:
                data["ausgabe"] = output
            if res.proof:
                data["checked_text"] = res.checked_text
            entry = history.add(runner.history_entry(res, params))
            data["history_id"] = entry["id"]
            return self._json(200, data)

        def _export_plan(self, body: dict):
            params, chamber = body.get("params"), body.get("kammer")
            if not isinstance(params, dict):
                raise runner.UserError("Parameter fehlen.")
            entry = modes.chamber_entry(state.skill_dir, chamber) if isinstance(chamber, str) else None
            return self._json(200, exports.plan(state.skill_dir, state.project_dir, params, entry))

        def _draft(self, body: dict):
            params, text = body.get("params") or {}, body.get("text")
            if not isinstance(params, dict) or not isinstance(text, (str, type(None))):
                raise runner.UserError("Parameter fehlen.")
            return self._json(200, textfiles.run_draft(state.skill_dir, str(body.get("action")), params, text))

        def _claude(self, body: dict):
            binary = runner.claude_bin(state.project_dir)
            if not binary:
                raise runner.UserError(f"{runner.claude_missing(state.project_dir)} Prompt kopieren und selbst ausführen.")
            session_id = str(body.get("session_id") or "") or None
            history_id = str(body.get("history_id") or "") or None
            mode = modes.MODE_BY_KEY.get(str(body.get("mode")))
            file = self._file_arg(body)
            request = str(body.get("request", "")).strip()
            system = body.get("system") or ""   # what the page asks for besides the prompt, e.g. the format of findings
            if not isinstance(system, str):
                raise runner.UserError("Der Zusatz zum Prompt ist kein Text.")
            if session_id and body.get("followup"):
                prompt = request
                if not prompt:
                    raise runner.UserError("Antwort ist leer.")
            else:
                prompt = self._prompt(body)
                session_id = history_id = None
            chamber = self._chamber(body, mode, state.history.get(history_id) if history_id else None)
            cmd = runner.build_claude_cmd(binary, prompt, state.skill_dir,
                                          str(body.get("permission", "read")), session_id,
                                          str(body.get("model") or "") or None, system, chamber)
            history = state.history  # bound to the project folder the run started in
            # What the conversation is about, taken before Claude may change it.
            files = [] if body.get("followup") and session_id else [f for f in (file, self._file_arg(body, "folien")) if f]
            started = {path: sha for path, sha in exports.fingerprints(state.project_dir, files).items() if sha}
            user_event = {"kind": "user", "text": request}

            def store(job: runner.Job) -> None:
                events = [user_event] + [e for e in job.events if e.get("kind") != "session"]
                failed = job.exit_code != 0 or any(e.get("kind") == "error" or e.get("is_error") for e in job.events)
                kurz = "Fehler" if failed else "Antwort liegt vor"
                if history_id and history.extend(history_id, events, exit_code=job.exit_code, kurz=kurz,
                                                 session_id=job.session_id):
                    return
                entry = history.add({"art": "claude", "key": mode.key if mode else "", "datei": file or "",
                                     "label": mode.label if mode else "Claude", "exit_code": job.exit_code,
                                     "kurz": kurz, "session_id": job.session_id, **({"kammer": chamber} if chamber else {}), **({"fassung": started} if started else {}),
                                     "permission": str(body.get("permission", "read")), "events": events})
                job.meta["history_id"] = entry["id"]

            job = state.jobs.create(cmd, state.project_dir, {"history_id": history_id}, store)
            return self._json(200, {"job": job.id})

    return Handler


def default_skill_dir() -> Path:
    here = Path(__file__).resolve().parents[2] / "abschlussarbeit"
    for cand in (here, Path.home() / ".claude" / "skills" / "abschlussarbeit"):
        if (cand / "SKILL.md").is_file():
            return cand.resolve()
    return here


class Server(ThreadingHTTPServer):
    """HTTPServer looks up the name of its address at every start. Where DNS hangs that takes over 30 seconds
    (the Mac app gives up after 20), and nothing here uses the name."""

    def server_bind(self) -> None:
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[:2]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="fisi_gui", description="Grafische Oberfläche für den Skill abschlussarbeit")
    ap.add_argument("--project", default=".", help="Projektordner mit den Unterlagen (Standard: aktueller Ordner)")
    ap.add_argument("--skill", default=None, help="Pfad zum Skill-Ordner (Standard: ../abschlussarbeit oder ~/.claude/skills/abschlussarbeit)")
    ap.add_argument("--port", type=int, default=0, help="Port (Standard: frei wählen)")
    ap.add_argument("--no-browser", action="store_true", help="Browser nicht automatisch öffnen")
    ap.add_argument("--exit-on-eof", action="store_true",
                    help="beenden, sobald stdin endet (für die Desktop-App: stirbt die App, endet der Server mit)")
    args = ap.parse_args(argv)

    skill = Path(args.skill).expanduser().resolve() if args.skill else default_skill_dir()
    if not (skill / "SKILL.md").is_file():
        print(f"Skill nicht gefunden: {skill} (SKILL.md fehlt). Mit --skill angeben.", file=sys.stderr)
        return 2
    project = Path(args.project).expanduser().resolve()
    if not project.is_dir():
        print(f"Projektordner nicht gefunden: {project}", file=sys.stderr)
        return 2

    programs.harden()
    state = AppState(skill, project, secrets.token_urlsafe(24))
    httpd = Server(("127.0.0.1", args.port), make_handler(state))
    url = f"http://127.0.0.1:{httpd.server_address[1]}/#t={state.token}"
    print(f"FISI-GUI läuft: {url}\nSkill: {skill}\nProjekt: {project}\nBeenden mit Strg+C.")
    if not args.no_browser:
        threading.Timer(0.3, webbrowser.open, args=(url,)).start()
    # A closed terminal or a plain kill must also reach the cleanup below.
    for name in ("SIGTERM", "SIGHUP"):
        if hasattr(signal, name) and signal.getsignal(getattr(signal, name)) != signal.SIG_IGN:  # keep nohup working
            signal.signal(getattr(signal, name), signal.default_int_handler)
    if args.exit_on_eof:
        def watch_stdin() -> None:
            try:
                while os.read(sys.stdin.fileno(), 4096):  # not sys.stdin: its lock would crash Python at exit
                    pass
            except OSError:
                pass
            httpd.shutdown()  # serve_forever returns; the cleanup below stops running jobs
        threading.Thread(target=watch_stdin, daemon=True).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        state.jobs.stop_all()
        runner.stop_running()
        httpd.server_close()
    return 0
