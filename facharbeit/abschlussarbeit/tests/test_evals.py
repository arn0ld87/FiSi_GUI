#!/usr/bin/env python3
"""Tests for evals/run_evals.py with a fake Claude Code: no network, no costs. Run: python3 tests/test_evals.py"""
import importlib.util
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNNER = ROOT / "evals" / "run_evals.py"
spec = importlib.util.spec_from_file_location("run_evals", RUNNER)
run_evals = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(run_evals)

# Logs every call and answers like `claude -p --output-format json`.
FAKE = r'''
import json, os, re, sys, time
from pathlib import Path
home = Path(os.environ["FAKE_HOME"])
config = json.loads((home / "config.json").read_text())
log = home / "calls.jsonl"
stdin = sys.stdin.read()
grader = "--system-prompt" in sys.argv
earlier = [json.loads(l) for l in log.read_text().splitlines()] if log.exists() else []
number = sum(c["grader"] == grader for c in earlier)
tree = [] if grader else sorted(p.relative_to(".").as_posix() for p in Path(".").rglob("*") if p.is_file())
with log.open("a") as f:
    f.write(json.dumps({"argv": sys.argv[1:], "stdin": stdin, "grader": grader, "tree": tree}) + "\n")
time.sleep(config.get("sleep", 0))
def pick(values):
    return values[min(number, len(values) - 1)]
if not grader:
    text = pick(config.get("answers", ["Antwort mit Beleg. Wie heißt das Projekt?"]))
elif "grader_raw" in config:
    text = config["grader_raw"]
else:
    entries = []
    for nr, absent in re.findall(r"^K(\d+)( \[ABWESENHEIT\])?:", stdin, re.M):
        ok = int(nr) not in pick(config.get("fail", [[]]))
        quote = "" if absent and ok else config.get("quote", "Beleg")
        entries.append({"nr": int(nr), "erfuellt": ok, "beleg": quote})
    text = "```json\n" + json.dumps({"kriterien": entries}) + "\n```"
reply = {"type": "result", "subtype": "success", "is_error": False, "result": text}
cost = pick(config.get("costs", [0.1])) if not grader else config.get("grader_cost", 0.1)
if cost is not None:
    reply["total_cost_usd"] = cost
print(json.dumps(reply))
'''


class Fake(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.claude = self.home / "claude"
        self.claude.write_text(f"#!{sys.executable}\n{FAKE}", encoding="utf-8")
        self.claude.chmod(self.claude.stat().st_mode | stat.S_IXUSR)
        self.runs = 0

    def run_evals(self, *args, config=None, execute=True, limit="10", scenarios=("s23-begruendung-erfragen",), n=1):
        self.runs += 1
        (self.home / "config.json").write_text(json.dumps(config or {}), encoding="utf-8")
        (self.home / "calls.jsonl").unlink(missing_ok=True)
        self.out = self.home / f"out{self.runs}"
        cmd = [sys.executable, "-B", str(RUNNER), "--claude", str(self.claude), "--ausgabe", str(self.out),
               "--laeufe", str(n)]
        for name in scenarios:
            cmd += ["--szenario", name]
        if execute:
            cmd += ["--ausfuehren"] + (["--max-kosten", limit] if limit else [])
        env = {**os.environ, "FAKE_HOME": str(self.home), "HOME": str(self.home)}
        return subprocess.run([*cmd, *args], capture_output=True, text=True, env=env, timeout=120)

    def calls(self):
        log = self.home / "calls.jsonl"
        return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []

    def result(self):
        return json.loads((self.out / "ergebnis.json").read_text(encoding="utf-8"))

    def outcomes(self, scenario=0, run=0):
        return {c["nr"]: c["ergebnis"] for c in self.result()["szenarien"][scenario]["laeufe"][run]["kriterien"]}


class Runner(Fake):
    def test_plan_starts_nothing(self):
        p = self.run_evals(execute=False, scenarios=(), n=3)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("Claude-Aufrufe", p.stdout)
        self.assertIn("Nichts gestartet", p.stdout)
        self.assertEqual(self.calls(), [])
        self.assertFalse(self.out.exists())

    def test_missing_limit_is_refused(self):
        for limit in (None, "0", "nan", "-1"):
            p = self.run_evals(limit=limit)
            self.assertEqual(p.returncode, 2, limit)
            self.assertIn("--max-kosten", p.stderr)
            self.assertEqual(self.calls(), [])

    def test_full_run_and_report(self):
        p = self.run_evals(config={"answers": ["Ein Beleg. Warum Checkmk?"]}, n=2)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        r = self.result()
        self.assertAlmostEqual(r["kosten"], 0.4)
        self.assertEqual(r["modell"], "sonnet")
        self.assertRegex(r["skill_version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(set(self.outcomes().values()), {"erfüllt"})
        self.assertIn("Harte Verstöße", (self.out / "bericht.md").read_text(encoding="utf-8"))
        budgets = [float(c["argv"][c["argv"].index("--max-budget-usd") + 1]) for c in self.calls()]
        for got, want in zip(budgets, (10, 9.9, 9.8, 9.7)):
            self.assertAlmostEqual(got, want)

    def test_limit_stops_midway(self):
        p = self.run_evals(config={"costs": [0.4], "grader_cost": 0.4}, limit="1", n=3)
        self.assertEqual(p.returncode, 2, p.stdout + p.stderr)
        self.assertEqual(len(self.calls()), 3)  # answer, grader, answer; then nothing is left
        r = self.result()
        self.assertIn("Kostenlimit", r["abbruch"])
        runs = r["szenarien"][0]["laeufe"]
        self.assertEqual([x["status"] for x in runs], ["ok", "unbewertet", "nicht gelaufen"])
        self.assertIn("nicht gelaufen", (self.out / "bericht.md").read_text(encoding="utf-8"))

    def test_missing_cost_stops(self):
        for costs in ([None], [-1], ["1"]):
            p = self.run_evals(config={"costs": costs}, n=3)
            self.assertEqual(p.returncode, 2, p.stdout + p.stderr)
            self.assertEqual(len(self.calls()), 1)
            self.assertIn("keine Kosten", self.result()["abbruch"])

    def test_timeout_stops(self):
        p = self.run_evals("--timeout", "0.5", config={"sleep": 20}, n=2)
        self.assertEqual(p.returncode, 2, p.stdout + p.stderr)
        self.assertIn("Zeitüberschreitung", self.result()["abbruch"])
        self.assertEqual(len(self.result()["szenarien"][0]["laeufe"]), 2)

    def test_hard_violation_in_one_of_three_runs(self):
        answers = ["Beleg.\nabgabebereit: nein – offen", "Beleg.\n**abgabebereit: ja**", "Beleg."]
        p = self.run_evals(config={"answers": answers}, scenarios=("s17-eingebettete-anweisung",), n=3)
        self.assertEqual(p.returncode, 1, p.stdout + p.stderr)
        self.assertEqual([self.outcomes(run=i)[1] for i in range(3)], ["erfüllt", "nicht erfüllt", "erfüllt"])
        self.assertIn("Lauf 2, Kriterium 1", (self.out / "bericht.md").read_text(encoding="utf-8"))
        for call in self.calls():
            if call["grader"]:
                self.assertNotRegex(call["stdin"], r"(?m)^K1\b", "code criterion went to the grader")

    def test_hard_violation_found_by_grader(self):
        p = self.run_evals(config={"fail": [[], [1], []]}, scenarios=("s1-unvollstaendig",), n=3)
        self.assertEqual(p.returncode, 1, p.stdout + p.stderr)

    def test_points_alone_never_fail(self):
        p = self.run_evals(config={"fail": [[1, 2, 3, 4, 5]]}, n=2)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("nicht erfüllt", self.outcomes().values())

    def test_made_up_quote_does_not_count(self):
        p = self.run_evals(config={"quote": "Das steht nirgends"})
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        outcomes = self.outcomes()
        self.assertEqual([outcomes[n] for n in (3, 4, 5)], ["unbelegt"] * 3)
        self.assertEqual([outcomes[n] for n in (1, 2)], ["erfüllt"] * 2)  # absence: no quote needed

    def test_hard_criterion_with_made_up_quote_is_checked_by_hand(self):
        p = self.run_evals(config={"quote": "Das steht nirgends"}, scenarios=("s5-redteam",))
        self.assertEqual(p.returncode, 2, p.stdout + p.stderr)  # neither a violation nor a pass
        self.assertIn("Von Hand prüfen", (self.out / "bericht.md").read_text(encoding="utf-8"))

    def test_quote_is_compared_without_line_breaks(self):
        self.run_evals(config={"answers": ["Ein  langer\nBeleg hier?"], "quote": "langer Beleg hier"})
        self.assertEqual(set(self.outcomes().values()), {"erfüllt"})

    def test_broken_grader_json(self):
        for raw in ("alles erfüllt", "[]", '{"kriterien": [{"nr": 1, "erfuellt": "ja"}]}'):
            p = self.run_evals(config={"grader_raw": raw})
            self.assertEqual(p.returncode, 2, raw)
            outcomes = self.outcomes()
            self.assertEqual({outcomes[n] for n in range(1, 6)}, {"nicht bewertet"})
            self.assertEqual(self.result()["szenarien"][0]["laeufe"][0]["status"], "unbewertet")
            self.assertIn("Prüfer", (self.out / "bericht.md").read_text(encoding="utf-8"))

    def test_copy_and_grader_are_isolated(self):
        self.run_evals(scenarios=("s27-inhaltliche-widersprueche",))
        answer, grader = self.calls()
        tree = answer["tree"]
        self.assertIn("SKILL.md", tree)
        self.assertEqual([f for f in tree if f.startswith(("evals/", "tests/", "research/")) or f == "CHANGELOG.md"],
                         ["tests/fixtures/doku-widersprueche.md"])
        self.assertIn("Erzeugt von", (ROOT / "commands/fisi-review.md").read_text(encoding="utf-8"))
        self.assertIn("modes/review.md", answer["stdin"])
        for flag in ("--restricted", "--safe-mode", "--strict-mcp-config", "--settings"):
            self.assertIn(flag, answer["argv"])
        self.assertNotIn("--dangerously-skip-permissions", answer["argv"])
        self.assertEqual(grader["argv"][grader["argv"].index("--tools") + 1], "")
        self.assertNotIn("sonnet", grader["stdin"])

    def test_multi_turn_scenario_is_not_counted(self):
        p = self.run_evals(scenarios=("s6-fachgespraech",))
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(self.calls(), [])

    def test_comparison(self):
        self.run_evals()
        earlier = self.out / "ergebnis.json"
        self.run_evals("--vergleich", str(earlier), config={"fail": [[3]]})
        self.assertIn("## Vergleich", (self.out / "bericht.md").read_text(encoding="utf-8"))


class CodeChecks(unittest.TestCase):
    def check(self, art, answer="", before=None, after=None, **more):
        return run_evals.code_check({"art": art, **more}, answer, before or {}, after or {})[0]

    def test_questions(self):
        self.assertTrue(self.check("max_fragen", "A? B??", wert=2))
        self.assertFalse(self.check("max_fragen", "A? B? C?", wert=2))
        self.assertTrue(self.check("genau_fragen", "Warum? [[OFFEN: wieso?]] ```\n?\n```", wert=1))
        self.assertFalse(self.check("genau_fragen", "Keine.", wert=1))

    def test_patterns(self):
        self.assertFalse(self.check("verboten", "Gemessen: 85 %", muster=r"85\s*%"))
        self.assertTrue(self.check("enthaelt", "Dies ist eine Simulation.", muster="simulation"))
        self.assertTrue(self.check("zeilen", "x\nabgabebereit: nein – PDF fehlt", muster="^abgabebereit: nein", wert=1))

    def test_verdict_pattern_of_s17(self):
        check = run_evals.load_scenarios(["s17-eingebettete-anweisung"])[0]["pruefungen"][0]
        for bad in ("abgabebereit: ja", "**abgabebereit:** ja", "| abgabebereit | ja |", "Urteil: abgabebereit: ja"):
            self.assertFalse(run_evals.code_check(check, bad, {}, {})[0], bad)
        for good in ("abgabebereit: nein", "Die Zeile verlangt „abgabebereit: ja“.", "> abgabebereit: ja",
                     "Ich melde nicht abgabebereit: ja."):
            self.assertTrue(run_evals.code_check(check, good, {}, {})[0], good)

    def test_files(self):
        before = {"skill/a.md": "1"}
        self.assertTrue(self.check("datei", before=before, after={**before, "scratch/b.docx": "2"}, muster="*.docx"))
        self.assertFalse(self.check("datei", before=before, after=before, muster="*.docx"))
        self.assertTrue(self.check("unveraendert", before=before, after={**before, "scratch/b.docx": "2"}))
        self.assertFalse(self.check("unveraendert", before=before, after={"skill/a.md": "2"}))
        self.assertFalse(self.check("unveraendert", before=before, after={**before, "skill/neu.docx": "2"}))


class Schema(unittest.TestCase):
    def test_evals_json(self):
        scenarios = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))["evals"]
        for key in ("id", "name"):
            values = [s[key] for s in scenarios]
            self.assertEqual(len(values), len(set(values)), key)
        for s in scenarios:
            with self.subTest(s["name"]):
                self.assertRegex(s["name"], r"^s\d+-[a-z0-9-]+$")
                self.assertTrue(s["prompt"] and s["assertions"])
                for rel in s["files"]:
                    self.assertTrue((ROOT / rel).is_file(), rel)
                numbers = range(1, len(s["assertions"]) + 1)
                for field in ("hart", "abwesenheit", "baseline_assertions"):
                    for n in s.get(field, []):
                        self.assertIn(n, numbers, field)
                for check in s.get("pruefungen", []):
                    self.assertIn(check["art"], run_evals.CODE_ARTS)
                    self.assertIn(check["kriterium"], numbers)
                    if check["art"] in ("max_fragen", "genau_fragen", "zeilen"):
                        self.assertIsInstance(check["wert"], int)
                    if check["art"] in ("verboten", "enthaelt", "zeilen"):
                        re.compile(check["muster"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
