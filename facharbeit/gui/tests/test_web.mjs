// Web version: the checks must give the same result in Pyodide as with python3 on this computer.
// Run: python3 gui/build_web.py && node gui/tests/test_web.mjs
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { dirname, join } from "node:path";
import test from "node:test";
import { fileURLToPath, pathToFileURL } from "node:url";

const GUI = join(dirname(fileURLToPath(import.meta.url)), "..");
const WEB = join(GUI, "build", "web");
const PROJECT = join(GUI, "..", "probelauf-8021x");
const NWA = "anlagen/nutzwertanalyse.csv";
if (!existsSync(join(WEB, "skill", "python.zip"))) {
  console.error("Kein Web-Build gefunden. Zuerst: python3 gui/build_web.py");
  process.exit(2);
}

const CASES = [
  ["check_doc", { file: "projektdokumentation.md", kammer: "koeln" }],
  ["check_doc", { file: "projektdokumentation.md", strict: true, min_pages: "10", max_pages: "15,5", kammer: "koeln" }],
  ["check_doc", { file: "projektantrag.md", kammer: "koeln" }],
  ["check_antrag", { file: "projektantrag.md", kammer: "koeln" }],
  ["check_antrag", { file: "projektantrag.md", strict: true, max_stunden: "35", beruf: "fisi", kammer: "leipzig" }],
  ["check_antrag", { file: "projektakte.md", kammer: "koeln" }],
  ["wirtschaftlichkeit", { sub: "amort", investition: "3.710", einsparung: "385", laufend: "12,50", periode: "Monat" }],
  ["wirtschaftlichkeit", { sub: "kosten", posten: "Prüfling:40h*15\nFachgespräche:4h*55\nHardware:1890" }],
  ["wirtschaftlichkeit", { sub: "nwa", file: NWA }],
  ["wirtschaftlichkeit", { sub: "tco", jahre: "5", alternativen: "A:einmalig=5000,jaehrlich=1200\nB:einmalig=0,jaehrlich=2400" }],
  ["wirtschaftlichkeit", { sub: "strom", watt: "180", preis: "0.325", stunden: "8760" }],
  ["wirtschaftlichkeit", { sub: "kosten", posten: "kaputt" }],
];

const LOCAL = `
import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from fisi_gui import runner
skill, project = Path(sys.argv[2]), Path(sys.argv[3])
out = []
for action, params in json.load(sys.stdin):
    res = runner.run_script(skill, project, action, params)
    out.append(runner.history_entry(res, params))
print(json.dumps(out))
`;
const local = JSON.parse(execFileSync("python3", ["-c", LOCAL, GUI, join(GUI, "..", "abschlussarbeit"), PROJECT],
  { input: JSON.stringify(CASES), encoding: "utf8", maxBuffer: 1e8 }));

const { loadPyodide } = await import(pathToFileURL(join(WEB, "pyodide", "pyodide.mjs")));
const { startPython } = await import(pathToFileURL(join(WEB, "backend", "pyrun.js")));
const boot = () => startPython(loadPyodide, join(WEB, "pyodide") + "/", new Uint8Array(readFileSync(join(WEB, "skill", "python.zip"))));
const files = params => (params.file ? { [params.file]: readFileSync(join(PROJECT, params.file), "utf8") } : {});

// Only the name of the file and the paths in the command differ between the two.
function comparable(entry) {
  const { cmd, report, stdout, ...result } = structuredClone(entry.result);
  if (report) { delete report.datei; return { ...entry, result: { ...result, report, argc: cmd.length } }; }
  return { ...entry, result: { ...result, stdout, argc: cmd.length } };
}

const run = await boot();
for (const [i, [action, params]] of CASES.entries()) {
  test(`${action} ${JSON.stringify(params).slice(0, 70)}`, () => {
    const answer = run({ action, params, files: files(params) });
    assert.equal(answer.error, undefined);
    assert.deepEqual(comparable(answer.entry), comparable(local[i]));
  });
}

test("the trial project really yields findings", () => {
  assert.ok(local[0].result.report.befunde.length > 100);
});

test("a run does not change the next one", () => {
  const ask = i => run({ action: CASES[i][0], params: CASES[i][1], files: files(CASES[i][1]) }).entry;
  for (const i of [4, 0, 8, 0, 3, 1, 3]) assert.deepEqual(comparable(ask(i)), comparable(local[i]));
});

const hasPandoc = (() => { try { execFileSync("pandoc", ["--version"], { stdio: "ignore" }); return true; } catch { return false; } })();
test("a Word file is converted in the browser exactly as by python3, and the check runs on it", { skip: !hasPandoc && "pandoc fehlt" }, () => {
  const docx = execFileSync("pandoc", ["projektdokumentation.md", "-t", "docx", "-o", "-"], { cwd: PROJECT, maxBuffer: 1e8, stdio: ["ignore", "pipe", "ignore"] });
  const CONVERT = "import sys, json; sys.path.insert(0, sys.argv[1]); from fisi_gui import docx_md; print(json.dumps(docx_md.convert(sys.stdin.buffer.read())))";
  const [text, notes] = JSON.parse(execFileSync("python3", ["-c", CONVERT, GUI], { input: docx, encoding: "utf8", maxBuffer: 1e8 }));
  const answer = run({ convert: "docx", data: new Uint8Array(docx) });
  assert.equal(answer.error, undefined);
  assert.equal(answer.text, text);
  assert.deepEqual(answer.notes, notes);
  const { entry } = run({ action: "check_doc", params: { file: "doku.docx.md", kammer: "koeln" }, files: { "doku.docx.md": answer.text } });
  assert.equal(entry.result.report.quelle.format, "DOCX");
  assert.ok(entry.result.report.befunde.filter(b => b.regel === "platzhalter.offen").length > 100);
  assert.match(run({ convert: "docx", data: new TextEncoder().encode("kein Word") }).error, /kein DOCX-Dokument/);
});

test("input problems come back as text, without hints to install programs", () => {
  const bad = [
    ["check_doc", { file: "a.docx", kammer: "koeln" }], ["check_antrag", { file: "a.csv", kammer: "koeln" }], ["check_doc", { file: "a.md" }], ["check_antrag", { file: "a.md" }], ["wirtschaftlichkeit", { sub: "nwa", file: "a.md" }],
    ["check_doc", { file: "../a.md", kammer: "koeln" }], ["check_doc", { kammer: "koeln" }], ["check_pdf", { file: "a.pdf" }], ["export", { file: "a.md", format: "pdf" }],
  ];
  for (const [action, params] of bad) {
    const { error, entry } = run({ action, params, files: {} });
    assert.equal(entry, undefined);
    assert.ok(error && !/brew|pandoc/.test(error), `${action}: ${error}`);
  }
});

test("build holds no path of this computer and only named scripts", () => {
  const state = readFileSync(join(WEB, "skill", "state.json"), "utf8");
  assert.ok(!state.includes(process.env.HOME) && !state.includes("skill_dir"));
  assert.ok(!existsSync(join(WEB, "skill", "scripts")));
  const library = JSON.parse(readFileSync(join(WEB, "skill", "library.json"), "utf8"));
  for (const [kind, items] of Object.entries(library)) {
    assert.deepEqual(readdirSync(join(WEB, "skill", kind)).sort(), items.map(it => it.name).sort());
  }
});
