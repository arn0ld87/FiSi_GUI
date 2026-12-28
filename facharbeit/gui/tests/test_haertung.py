#!/usr/bin/env python3
"""Hardening tests for server and runner. Run: python3 gui/tests/test_haertung.py"""
import http.client
import json
import os
import re
import shutil
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest import mock

GUI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GUI))

from fisi_gui import runner, server  # noqa: E402

SKILL = GUI.parent / "abschlussarbeit"


def alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    return True


def wait_for(check, seconds=8):
    end = time.time() + seconds
    while time.time() < end:
        if check():
            return True
        time.sleep(0.05)
    return False


class Runs(unittest.TestCase):
    def run_code(self, code, **kw):
        job = runner.Job(id="x", cmd=[sys.executable, "-c", code], cwd=Path(tempfile.gettempdir()), **kw)
        job.start()
        return job

    def finished(self, job, seconds=8):
        self.assertTrue(wait_for(lambda: job.done, seconds), "run never ended")
        return job

    def test_odd_json_does_not_end_the_parser(self):
        for line in ("[]", "null", "123", '"x"', '{"type": "assistant", "message": null}',
                     '{"type": "assistant", "message": {"content": ["x", null]}}',
                     '{"type": "assistant", "message": {"content": 5}}',
                     '{"type": "result", "permission_denials": ["x"]}'):
            with self.subTest(line=line):
                self.assertEqual([e["kind"] for e in runner.parse_stream_line(line)], ["log"])

    def test_run_ends_after_odd_output(self):
        job = self.finished(self.run_code("import sys; print('[]'); sys.stdout.buffer.write(b'\\xff\\xfe\\n'); print('null')"))
        self.assertEqual(job.exit_code, 0)

    def test_run_ends_when_reading_fails(self):
        with mock.patch.object(runner, "parse_stream_line", side_effect=RuntimeError("geheim")):
            job = self.finished(self.run_code("import time; print('x', flush=True); time.sleep(60)"))
        self.assertNotEqual(job.exit_code, 0)
        self.assertIsNotNone(job._proc.poll())
        self.assertNotIn("geheim", json.dumps(job.events))

    @unittest.skipUnless(hasattr(os, "killpg"), "needs process groups")
    def test_cancel_reaches_grandchildren(self):
        code = ("import subprocess, sys, time\n"
                "p = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\n"
                "print(p.pid, flush=True); time.sleep(60)")
        job = self.run_code(code)
        self.assertTrue(wait_for(lambda: job.events))
        child = int(job.events[0]["text"])
        job.cancel()
        self.finished(job)
        self.assertTrue(wait_for(lambda: not alive(child)), "grandchild survived")

    def test_cancel_kills_a_process_that_ignores_sigterm(self):
        with mock.patch.object(runner, "KILL_GRACE", 0.3):
            job = self.run_code("import signal, time; signal.signal(signal.SIGTERM, signal.SIG_IGN); print('x', flush=True); time.sleep(60)")
            self.assertTrue(wait_for(lambda: job.events))
            job.cancel()
            self.finished(job)

    def test_timeout(self):
        with mock.patch.object(runner, "JOB_TIMEOUT", 0.3):
            job = self.finished(self.run_code("import time; time.sleep(60)"))
        self.assertTrue(any("Abbruch nach" in e["text"] for e in job.events))

    def test_buffers_are_bounded(self):
        with mock.patch.object(runner, "JOB_EVENTS_MAX", 50):
            job = self.finished(self.run_code(
                "import sys, json\nfor i in range(500): print('zeile', i)\n"
                "print(json.dumps({'type': 'result', 'result': 'fertig', 'session_id': 's'}))\n"
                "sys.stderr.write('e' * 2000000); sys.exit(3)"))
        self.assertLessEqual(len(job.events), 55)
        self.assertIn("result", [e["kind"] for e in job.events])
        self.assertEqual(job.events[-1]["kind"], "error")
        self.assertLessEqual(len(job.events[-1]["text"]), 4000)

    def test_negative_since(self):
        job = runner.Job(id="x", cmd=[], cwd=Path("."), events=[{"kind": "log"}] * 3)
        self.assertEqual(len(job.snapshot(-1)["events"]), 3)

    def test_old_runs_are_dropped_but_running_ones_stay(self):
        store = runner.JobStore()
        with mock.patch.object(runner, "JOBS_KEPT", 3):
            slow = store.create([sys.executable, "-c", "import time; time.sleep(60)"], Path("."))
            for _ in range(8):
                self.finished(store.create([sys.executable, "-c", ""], Path(".")))
            self.assertLessEqual(len(store._jobs), 4)
            self.assertIs(store.get(slow.id), slow)
            store.stop_all()
            self.finished(slow)


class Arguments(unittest.TestCase):
    def test_only_named_scripts_are_allowed(self):
        cmd = runner.build_claude_cmd("claude", "hi", SKILL, "edit", None, None)
        bash = [a for a in cmd[:cmd.index("--disallowedTools")] if a.startswith("Bash(")]
        self.assertEqual(len(bash), 5)
        self.assertFalse([a for a in bash if "/*" in a or "gen_commands" in a])

    def test_answer_with_leading_dash_stays_text(self):
        cmd = runner.build_claude_cmd("claude", "--dangerously-skip-permissions", SKILL, "read", "abc", None)
        self.assertNotIn("--dangerously-skip-permissions", cmd)
        self.assertEqual(cmd[cmd.index("-p") + 1].strip(), "--dangerously-skip-permissions")

    def test_session_and_model_are_checked(self):
        for session, model in (("--x", None), ("a b", None), (None, "--model"), (None, "a b")):
            with self.subTest(session=session, model=model), self.assertRaises(runner.UserError):
                runner.build_claude_cmd("claude", "hi", SKILL, "read", session, model)
        runner.build_claude_cmd("claude", "hi", SKILL, "read", "9b1f-4c", "claude-opus-5-5[1m]")

    def test_free_text_cannot_become_an_option(self):
        for params in ({"sub": "kosten", "posten": "A:1\n--help"}, {"sub": "tco", "jahre": "5", "alternativen": "-x"},
                       {"sub": "amort", "investition": "1", "einsparung": "1", "periode": "--help"}):
            with self.subTest(params=params), self.assertRaises(runner.UserError):
                runner.build_script_cmd(SKILL, SKILL, "wirtschaftlichkeit", params)


class Http(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.state = server.AppState(SKILL, Path(self.tmp.name).resolve(), "tok")
        handler = server.make_handler(self.state)
        handler.timeout = 1
        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        self.port = self.httpd.server_address[1]
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def tearDown(self):
        self.httpd.shutdown()
        self.httpd.server_close()
        self.tmp.cleanup()

    def raw(self, data: bytes) -> bytes:
        with socket.create_connection(("127.0.0.1", self.port), timeout=6) as s:
            s.sendall(data)
            out = b""
            while chunk := s.recv(65536):
                out += chunk
            return out

    def post(self, *headers: str, body: bytes = b"", token: bytes = b"tok") -> bytes:
        head = "POST /api/script HTTP/1.0\r\nHost: 127.0.0.1\r\n" + "".join(h + "\r\n" for h in headers)
        return self.raw(head.encode() + b"X-Fisi-Token: " + token + b"\r\n\r\n" + body)

    def test_bad_content_length(self):
        for value in ("-1", "abc", "1e3", "9" * 5000):
            with self.subTest(value=value[:10]):
                self.assertIn(b" 400 ", self.post(f"Content-Length: {value}").splitlines()[0])

    def test_bad_bodies(self):
        for body in (b"\xff\xfe", b"[]", b"{", b"[" * 100_000):
            with self.subTest(body=body[:5]):
                status = self.post(f"Content-Length: {len(body)}", body=body).splitlines()[0]
                self.assertRegex(status, rb" (400|500) ")

    def test_token_is_needed_for_post_and_may_hold_any_byte(self):
        for token in (b"", b"falsch", "tök".encode(), b"\xff"):
            with self.subTest(token=token):
                self.assertIn(b" 403 ", self.post(token=token).splitlines()[0])

    def test_silent_connection_is_closed(self):
        started = time.time()
        self.assertEqual(self.raw(b"GET / HT"), b"")
        self.raw(b"POST /api/script HTTP/1.0\r\nHost: localhost\r\nX-Fisi-Token: tok\r\nContent-Length: 50\r\n\r\n{")
        self.assertLess(time.time() - started, 5)

    def test_internal_error_is_answered_without_details(self):
        with mock.patch.object(runner, "list_files", side_effect=OSError("/geheim/pfad")):
            answer = self.raw(b"GET /api/files HTTP/1.0\r\nHost: localhost\r\nX-Fisi-Token: tok\r\n\r\n")
        self.assertIn(b" 500 ", answer.splitlines()[0])
        self.assertNotIn(b"geheim", answer)

    def test_static_files_stay_inside(self):
        for path in ("/../server.py", "/%2e%2e/server.py", "//etc/passwd", "/../../fisi-gui.py"):
            con = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
            con.request("GET", path)
            self.assertEqual(con.getresponse().status, 404, path)
            con.close()

    def test_headers(self):
        con = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        con.request("GET", "/")
        r = con.getresponse()
        self.assertIn("frame-ancestors 'none'", r.getheader("Content-Security-Policy"))
        self.assertNotIn("Python", r.getheader("Server"))
        con.close()


class WebDeployment(unittest.TestCase):
    """The static site gets its headers from nginx; they must be the ones the web build serves locally."""

    def test_nginx_sends_the_headers_of_the_web_build(self):
        import build_web
        conf = (GUI.parent.parent / "deploy" / "web" / "nginx.conf").read_text(encoding="utf-8")
        sent = dict(re.findall(r'^\s*add_header\s+([\w-]+)\s+"([^"]*)"\s+always;', conf, re.M))
        for name, value in build_web.HEADERS.items():
            self.assertEqual(sent.get(name), value, name)
        self.assertIn("no-transform", sent["Cache-Control"], "a CDN in front must not rewrite the page")
        self.assertIn("private", sent["Cache-Control"], "a CDN in front must not lengthen the cache lifetime")
        self.assertIn("no-cache", sent["Cache-Control"])


# A check that starts a tool of its own and waits for it, like export.sh with pandoc and mermaid-cli.
SLOW_CHECK = """import pathlib, signal, subprocess, sys, time
child = subprocess.Popen([sys.executable, "-c", {child!r}], stdout={stdout})
pathlib.Path({pid!r}).write_text(str(child.pid))
time.sleep(60)
"""


@unittest.skipUnless(hasattr(os, "killpg"), "needs process groups")
class ScriptProcesses(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.pid = self.base / "pid"
        self.skill = self.base / "skill"
        (self.skill / "scripts").mkdir(parents=True)
        (self.skill / "SKILL.md").write_text("---\nname: x\n---\n", encoding="utf-8")
        shutil.copytree(SKILL / "profiles", self.skill / "profiles")   # a check needs a known chamber
        self.project = self.base / "p"
        self.project.mkdir()
        (self.project / "a.md").write_text("# A\n", encoding="utf-8")

    def slow_check(self, child="import time; time.sleep(60)", stdout="None"):
        (self.skill / "scripts" / "check_doc.py").write_text(
            SLOW_CHECK.format(child=child, stdout=stdout, pid=str(self.pid)), encoding="utf-8")

    def child(self):
        self.assertTrue(wait_for(lambda: self.pid.is_file() and self.pid.read_text()), "the check never started")
        pid = int(self.pid.read_text())
        self.addCleanup(lambda: alive(pid) and os.kill(pid, 9))
        return pid

    def test_timeout_reaches_the_tools_of_a_script(self):
        stubborn = "import signal, time; signal.signal(signal.SIGTERM, signal.SIG_IGN); time.sleep(60)"
        for name, args in {"plain": {}, "ignores SIGTERM": {"child": stubborn},
                           "without our pipe": {"child": stubborn, "stdout": "subprocess.DEVNULL"}}.items():
            with self.subTest(name), mock.patch.object(runner, "SCRIPT_TIMEOUT", 1), \
                    mock.patch.object(runner, "KILL_GRACE", 0.5):
                self.pid.unlink(missing_ok=True)
                self.slow_check(**args)
                started = time.time()
                res = runner.run_script(self.skill, self.project, "check_doc", {"file": "a.md", "kammer": "koeln"})
                self.assertEqual(res.exit_code, 124)
                self.assertIn("Abbruch nach 1 s", res.stderr)
                self.assertLess(time.time() - started, 6)
                pid = self.child()
                self.assertTrue(wait_for(lambda: not alive(pid), 3), "the tool survived the timeout")

    def test_ending_the_server_ends_running_scripts(self):
        self.slow_check()
        srv = subprocess.Popen([sys.executable, "-u", str(GUI / "fisi-gui.py"), "--project", str(self.project),
                                "--skill", str(self.skill), "--no-browser"], stdout=subprocess.PIPE, text=True)
        try:
            url = srv.stdout.readline().split()[-1]
            host, token = url.removeprefix("http://").split("/#t=")
            con = http.client.HTTPConnection(host, timeout=5)
            con.request("POST", "/api/script", json.dumps({"action": "check_doc", "params": {"file": "a.md", "kammer": "koeln"}}), {"X-Fisi-Token": token})
            pid = self.child()
            srv.terminate()
            srv.wait(timeout=10)
            con.close()
            self.assertTrue(wait_for(lambda: not alive(pid), 3), "the tool survived the server")
        finally:
            srv.kill()
            srv.stdout.close()


@unittest.skipUnless(hasattr(os, "killpg"), "needs process groups")
class Shutdown(unittest.TestCase):
    def test_ending_the_server_ends_running_claude(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d).resolve()
            (base / "p").mkdir()
            fake = base / "claude"
            fake.write_text(f"#!{sys.executable}\nimport os, time\nopen({str(base / 'pid')!r}, 'w').write(str(os.getpid()))\ntime.sleep(60)\n")
            fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
            srv = subprocess.Popen([sys.executable, "-u", str(GUI / "fisi-gui.py"), "--project", str(base / "p"),
                                    "--skill", str(SKILL), "--no-browser"],
                                   stdout=subprocess.PIPE, text=True, env={**os.environ, "FISI_CLAUDE_BIN": str(fake)})
            try:
                url = srv.stdout.readline().split()[-1]
                host, token = url.removeprefix("http://").split("/#t=")
                con = http.client.HTTPConnection(host, timeout=5)
                con.request("POST", "/api/claude", json.dumps({"mode": "review", "prompt": "x", "kammer": "koeln"}), {"X-Fisi-Token": token})
                self.assertEqual(con.getresponse().status, 200)
                con.close()
                self.assertTrue(wait_for(lambda: (base / "pid").is_file() and (base / "pid").read_text()))
                pid = int((base / "pid").read_text())
                srv.terminate()
                srv.wait(timeout=10)
                self.assertTrue(wait_for(lambda: not alive(pid)), "claude survived the server")
            finally:
                srv.kill()
                srv.stdout.close()

    def test_the_app_can_end_the_server_without_a_crash(self):
        """The thread that waits for the end of stdin must not hold a lock Python needs to exit."""
        for how in ("SIGTERM", "end of stdin"):
            with self.subTest(how), tempfile.TemporaryDirectory() as d:
                srv = subprocess.Popen([sys.executable, "-u", str(GUI / "fisi-gui.py"), "--project", d,
                                        "--skill", str(SKILL), "--no-browser", "--exit-on-eof"],
                                       stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                try:
                    host = srv.stdout.readline().split()[-1].removeprefix("http://").split("/")[0]
                    con = http.client.HTTPConnection(host, timeout=5)
                    con.request("GET", "/")  # answered: the server is running and stdin is being read
                    con.getresponse().read()
                    con.close()
                    if how == "SIGTERM":
                        srv.terminate()
                    else:
                        srv.stdin.close()
                    srv.wait(timeout=10)
                    self.assertEqual((srv.returncode, srv.stderr.read()), (0, ""))
                finally:
                    srv.kill()
                    for pipe in (srv.stdin, srv.stdout, srv.stderr):
                        pipe.close()


class HistoryFile(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.history = runner.History(Path(tmp.name))
        self.first = self.history.add({"art": "script", "label": "eins"})

    def test_failed_write_keeps_the_old_file(self):
        before = self.history.path.read_bytes()
        with mock.patch.object(runner.os, "replace", side_effect=OSError("disk full")):
            self.history.add({"art": "script", "label": "zwei"})
            self.assertFalse(self.history.extend(self.first["id"], [{"kind": "text"}]))
        self.assertEqual(self.history.path.read_bytes(), before)
        self.assertEqual(os.listdir(self.history.path.parent), [self.history.path.name])

    def test_a_damaged_line_does_not_take_the_others_with_it(self):
        damaged = {"invalid UTF-8": b'{"id": "x", "label": "\xff"}', "lone surrogate": b'{"id": "x", "label": "\\ud800"}',
                   "NaN": b'{"id": "x", "label": "x", "n": NaN}', "half a line": b'{"id": "x", "la', "zero bytes": b"\0" * 20,
                   "huge number": b'{"id": "x", "label": "x", "n": ' + b"1" * 5000 + b"}",
                   "deeply nested": b'{"id": "x", "label": "x", "n": ' + b"[" * 100_000 + b"]" * 100_000 + b"}"}
        intact = self.history.path.read_bytes()
        for name, line in damaged.items():
            with self.subTest(name):
                self.history.path.write_bytes(line + b"\n" + intact)
                json.dumps(self.history.summaries(), ensure_ascii=False, allow_nan=False).encode()   # what the server sends
                self.assertEqual(self.history.get(self.first["id"])["label"], "eins")
                second = self.history.add({"art": "script", "label": "zwei"})
                self.assertTrue(self.history.extend(second["id"], [{"kind": "text", "text": "mehr"}]))
                self.assertEqual([e["label"] for e in self.history.summaries()][:2], ["zwei", "eins"])
                self.assertIn(intact, self.history.path.read_bytes(), "the other entries are kept as they were")

    def test_a_file_that_cannot_be_read_is_not_replaced(self):
        before = self.history.path.read_bytes()
        with mock.patch.object(Path, "read_text", side_effect=OSError(5, "Input/output error")), \
                mock.patch.object(Path, "read_bytes", side_effect=OSError(5, "Input/output error")):
            self.assertEqual(self.history.summaries(), [])
            self.assertEqual(self.history.add({"art": "script", "label": "zwei"})["label"], "zwei", "the run itself still works")
            self.assertFalse(self.history.extend(self.first["id"], [{"kind": "text"}]))
        self.assertEqual(self.history.path.read_bytes(), before)

    @unittest.skipIf(os.name == "nt", "POSIX file modes")
    def test_only_the_owner_can_read_it(self):
        self.assertEqual(stat.S_IMODE(self.history.path.stat().st_mode), 0o600)


if __name__ == "__main__":
    unittest.main()
