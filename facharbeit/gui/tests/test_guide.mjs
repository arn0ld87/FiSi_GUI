// Tests of the guide logic (web version). Run: node facharbeit/gui/tests/test_guide.mjs
import { offered } from "../fisi_gui/static/backend/backend.js";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { readAkte, writeFeld } from "../fisi_gui/static/guide/akte.js";
import { REFERENCE, STUFE_LAIE, addAnforderungen, anforderungenAus, checklistFor, checklistText, exportCheckFor, exportGate, isGap, plan, route, termine, unplannedRun } from "../fisi_gui/static/guide/plan.js";
import { cleanProgress, emptyProgress, packProject, unpackProject } from "../fisi_gui/static/guide/progress.js";
import { chapters, compare, findingKey, findingsOf, fingerprint, ruleText, tasksOf } from "../fisi_gui/static/guide/tasks.js";

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, "..", "..");
const scripts = join(root, "abschlussarbeit", "scripts");
const probe = join(root, "probelauf-8021x");
const tests = [];
const test = (name, fn) => tests.push([name, fn]);
const checkDoc = file => JSON.parse(execFileSync("python3", [join(scripts, "check_doc.py"), file, "--json"], { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).toString() || "{}");
const runDoc = (text, name) => {
  const tmp = join(process.env.TMPDIR || "/tmp", `guide-${process.pid}-${name}.md`);
  execFileSync("python3", ["-c", "import sys; open(sys.argv[1],'w',encoding='utf-8').write(sys.stdin.read())", tmp], { input: text });
  try { return checkDoc(tmp); } catch (e) { return JSON.parse(e.stdout.toString()); }
};
const docReport = file => { try { return checkDoc(file); } catch (e) { return JSON.parse(e.stdout.toString()); } };
test("Projektakte: Prüfungstermin / Abgabefrist uses the existing row", () => {
  const template = readFileSync(join(root, "abschlussarbeit", "templates", "projektakte.md"), "utf8");
  const label = "| Prüfungstermin / Abgabefrist |";
  const filled = template.replace(label + " | |", label + " Sommer 2027 | ANGABE |");
  assert.notEqual(filled, template);
  assert.equal(writeFeld(template, "pruefung", "Sommer 2027"), filled);
  assert.equal(readAkte(filled).pruefung.wert, "Sommer 2027");
  for (const key of ["betrieb", "thema"]) {
    const updated = writeFeld(template, key, "Netzwerke");
    assert.equal(updated.split("\n").length, template.split("\n").length);
    assert.equal(readAkte(updated)[key].wert, "Netzwerke");
  }
  const legacy = "## Rahmen\n| Prüfungsterminplan | A | |\n" + label + " B | |\n| Prüfungstermin | C | |\n";
  assert.equal(readAkte(legacy).pruefung.wert, "B");
  assert.equal(writeFeld(legacy, "pruefung", "D"), legacy.replace(" B | |", " D | ANGABE |"));
});


test("Abgabe: the export mode requires the export action", () => {
  const phase = { key: "abgabe", actions: ["export"], modes: ["export", "review"] };
  const info = { actions: [{ key: "export" }], modes: [{ key: "export" }, { key: "review" }], phases: [phase] };
  const web = offered(info, { ai: true, guide: true, actions: [] });
  assert.deepEqual(web.modes, [{ key: "review" }]);
  assert.deepEqual(web.phases, [{ key: "abgabe", actions: [], modes: ["review"] }]);
  assert.deepEqual(offered(info, { ai: true, guide: true, actions: ["export"] }), info);
});

test("Probelauf: alle Befunde landen in genau einer Aufgabe", () => {
  const file = join(probe, "projektdokumentation.md");
  const report = docReport(file);
  const text = readFileSync(file, "utf8");
  const findings = findingsOf(report, text);
  assert.equal(findings.length, report.befunde.length);
  assert.ok(findings.length >= 100, `nur ${findings.length} Befunde`);
  const tasks = tasksOf(findings);
  assert.ok(tasks.length < findings.length / 2, "Befunde wurden nicht gebündelt");
  assert.equal(tasks.reduce((n, t) => n + t.befunde.length, 0), findings.length);
  for (const t of tasks) assert.ok(t.titel && t.grund && t.handgriff && t.abschnitt, JSON.stringify(t).slice(0, 200));
});

test("Gefüllter Platzhalter steht unter „behoben“, auch nach eingefügten Zeilen", () => {
  const before = "# Projekt\n\n## Kapitel 1\n\nText [[OFFEN: Zielgruppe nennen]].\n\n## Kapitel 2\n\nMehr [[OFFEN: Kosten]].\n";
  const after = "# Projekt\n\nNeue Zeile.\nNoch eine.\nUnd eine dritte.\n\n## Kapitel 1\n\nText für Auszubildende.\n\n## Kapitel 2\n\nMehr [[OFFEN: Kosten]].\n";
  const a = findingsOf(runDoc(before, "a"), before);
  const b = findingsOf(runDoc(after, "b"), after);
  const diff = compare(a, b);
  assert.ok(diff.behoben.some(x => x.befund.includes("Zielgruppe")), JSON.stringify(diff.behoben));
  assert.ok(diff.offen.some(x => x.befund.includes("Kosten")), "Kosten muss offen bleiben");
  assert.ok(!diff.neu.some(x => x.befund.includes("Kosten")), "verschobene Zeile darf nicht neu sein");
});

test("Projektakte: Schreiben ändert nur die betroffenen Felder", () => {
  const akte = readFileSync(join(root, "abschlussarbeit", "templates", "projektakte.md"), "utf8");
  const out = writeFeld(writeFeld(akte, "thema", "VLAN | Planung"), "kammer", "IHK zu Leipzig");
  const a = akte.split("\n"), b = out.split("\n");
  assert.equal(a.length, b.length);
  const changed = a.map((l, i) => (l === b[i] ? null : i)).filter(i => i !== null);
  assert.equal(changed.length, 2, `geändert: ${changed.map(i => b[i]).join(" / ")}`);
  const read = readAkte(out);
  assert.equal(read.thema.wert, "VLAN | Planung");
  assert.equal(read.thema.status, "ANGABE");
  assert.equal(writeFeld(out, "thema", "VLAN | Planung"), out, "gleicher Wert darf nichts ändern");
  const belegt = out.replace("| VLAN \\| Planung | ANGABE |", "| VLAN \\| Planung | BELEGT |");
  assert.equal(writeFeld(belegt, "thema", "VLAN | Planung"), belegt, "BELEGT bleibt stehen");
  const crlf = akte.replace(/\n/g, "\r\n");
  assert.ok(!/[^\r]\n/.test(writeFeld(crlf, "betrieb", "Musterfirma")), "Zeilenenden bleiben CRLF");
});

test("Export und Import ergeben dasselbe Projekt", () => {
  const progress = { ...emptyProgress(), gestartet: true, rollen: { antrag: "antrag.md", doku: "" }, erledigt: { abc: true }, schritte: { genehmigt: true } };
  const project = { files: [{ path: "antrag.md", text: "# A\nÄöü" }, { path: "ordner/b.txt", text: "b" }], progress: cleanProgress(progress),
    history: [{ id: "1", art: "script", zeit: "2026-12-16T10:00:00Z", result: { action: "check_doc" } }] };
  const { skipped, ...back } = unpackProject(packProject(project), p => p);
  assert.deepEqual(back, project);
  assert.equal(skipped, 0);
  assert.throws(() => unpackProject("{}", p => p), /keine Projektdatei/);
  assert.throws(() => unpackProject(packProject({ ...project, files: [project.files[0], project.files[0]] }), p => p), /doppelt/);
});

test("Fristen nur mit Quelle oder als eigene Angabe", () => {
  const guide = JSON.parse(readFileSync(join(here, "..", "build", "web", "skill", "guide.json"), "utf8"));
  const fakten = readAkte("");
  const empty = termine(fakten, guide.fristen);
  assert.ok(empty.every(t => t.herkunft === "offen" && !t.wert));
  const leipzig = readAkte(writeFeld(writeFeld("", "kammerprofil", "leipzig"), "pruefung", "Sommer 2027"));
  const t = termine(leipzig, guide.fristen);
  assert.equal(t[0].wert, "01.03.2027");
  assert.ok(t[0].quelle.url.startsWith("https://"));
  assert.ok(t.slice(1).every(x => x.herkunft === "offen" && !x.wert), "Abgabe und Fachgespräch werden nie geschätzt");
  const other = termine(readAkte(writeFeld(writeFeld("", "kammerprofil", "berlin"), "pruefung", "Sommer 2027")), guide.fristen);
  assert.ok(other.every(x => x.herkunft === "offen"));
});

test("Fristen nur für die festgelegte Kammer, nie nach dem Namen im Text", () => {
  const guide = JSON.parse(readFileSync(join(here, "..", "build", "web", "skill", "guide.json"), "utf8"));
  for (const name of ["IHK zu Leipzig", "IHK Köln oder Leipzig", "IHK Leipzig und Dresden", "HWK Leipzig", "Standort Leipzig", "IHK Halle-Dessau"]) {
    const facts = readAkte(writeFeld(writeFeld("", "kammer", name), "pruefung", "Sommer 2027"));
    assert.ok(termine(facts, guide.fristen).every(t => t.herkunft === "offen"), name);
  }
  const profiles = JSON.parse(readFileSync(join(here, "..", "build", "web", "skill", "state.json"), "utf8")).profiles;
  for (const p of profiles.berufe) {
    const facts = readAkte(writeFeld(writeFeld(writeFeld("", "kammerprofil", "leipzig"), "pruefung", "Sommer 2027"), "beruf", p.name));
    assert.equal(termine(facts, guide.fristen, profiles)[0].herkunft, p.key === "fisi" ? "quelle" : "offen");
  }
  const unknown = readAkte(writeFeld(writeFeld(writeFeld("", "kammerprofil", "leipzig"), "pruefung", "Sommer 2027"), "beruf", "FISI oder FIAE"));
  assert.equal(termine(unknown, guide.fristen, profiles)[0].herkunft, "offen");
});

test("Checkliste: allgemeine Punkte für alle, eigene Punkte nur für die festgelegte Kammer", () => {
  const guide = JSON.parse(readFileSync(join(here, "..", "build", "web", "skill", "guide.json"), "utf8"));
  assert.doesNotMatch(JSON.stringify(guide.checklisten), /Leipzig|L-\d|L-CL|P-A|P-H/, "the shared list carries no value of a chamber");
  for (const phase of Object.keys(guide.checklisten)) {
    assert.deepEqual(checklistFor(guide, phase, "koeln"), guide.checklisten[phase], phase);
    const own = checklistFor(guide, phase, "leipzig"), ids = own.map(i => i.id);
    assert.equal(new Set(ids).size, ids.length, "no point twice");
    for (const i of guide.checklisten_kammer.leipzig[phase]) assert.deepEqual(own.find(o => o.id === i.id), i, "the weight of the chamber counts");
  }
  assert.equal(checklistFor(guide, "gibtsnicht", "leipzig"), undefined);
});

test("Strecke: ein Abschnitt je Schritt, Fristen an ihrer Etappe, nur eine zählt herunter", () => {
  const step = (id, fertig) => ({ id, fertig });
  const phase = (key, steps, skipped = false) => ({ key, label: key, steps, skipped, erledigt: skipped || steps.every(s => s.fertig) });
  const date = (key, wert, herkunft = "eigen") => ({ key, wert, herkunft });
  const dates = [date("antragsfrist", "01.03.2027", "quelle"), date("abgabe", "14.05.2027"), date("fachgespraech", "", "offen")];
  const way = antrag => [phase("antrag", antrag), phase("doku", [step("x", false)], true), phase("abgabe", [step("abgegeben", false)]), phase("fachgespraech", [step("y", false)])];
  const open = way([step("fakt:thema", true), step("antrag-eingereicht", false)]);
  const at = (y, m, d, phases = open, list = dates) => route(phases, list, new Date(y, m - 1, d, 23, 30));

  const r = at(2026, 12, 24);
  assert.deepEqual(r[0].steps, [true, false]);
  assert.equal(r[0].status, "1 von 2 Schritten");
  assert.deepEqual(r[0].termin, { text: "bis 01.03.2027", offen: false, vorschlag: true, rest: "noch 67 Tage" });
  assert.equal(r[1].status, "übersprungen");
  assert.equal(r[1].termin, null);
  assert.deepEqual(r[2].termin, { text: "bis 14.05.2027", offen: false, vorschlag: false, rest: "" });
  assert.deepEqual(r[3].termin, { text: "Termin offen", offen: true, vorschlag: false, rest: "" });
  assert.deepEqual(r.map(p => p.current), [true, false, false, false]);

  const rest = (...day) => at(...day)[0].termin.rest;
  assert.equal(rest(2027, 2, 28), "morgen");
  assert.equal(rest(2027, 3, 1), "heute");
  assert.equal(rest(2027, 3, 2), "war gestern");
  assert.equal(rest(2027, 3, 4), "war vor 3 Tagen");

  const sent = at(2027, 3, 4, way([step("fakt:thema", true), step("antrag-eingereicht", true)]));
  assert.equal(sent[0].termin.rest, "", "ein eingereichter Antrag zählt nicht weiter");
  assert.equal(sent[2].termin.rest, "noch 71 Tage");
  const free = at(2026, 12, 24, open, [date("antragsfrist", "Anfang März")]);
  assert.deepEqual(free[0].termin, { text: "Anfang März", offen: false, vorschlag: false, rest: "" });
});

test("Jede Phase hat einen nächsten Schritt oder ist ohne offene Schritte", () => {
  const guide = JSON.parse(readFileSync(join(here, "..", "build", "web", "skill", "guide.json"), "utf8"));
  const phases = ["antrag", "durchfuehrung", "doku", "pruefen", "abgabe", "fachgespraech"].map(key => ({ key, label: key }));
  const ctx = { fakten: readAkte(""), progress: emptyProgress(), guide, files: [], geaendert: {}, phases };
  const result = plan(ctx);
  assert.equal(result.length, 6);
  for (const p of result) assert.ok(p.next || p.erledigt);
  assert.equal(result[0].next.id, "fakt:kammerprofil", "the chamber comes first: no check starts without it");
  const chosen = plan({ ...ctx, fakten: readAkte(writeFeld("", "kammerprofil", "koeln")) });
  assert.equal(chosen[0].next.id, "fakt:betrieb");
  const words = JSON.stringify(result).toLowerCase();
  assert.ok(!/bestanden|abgabefertig/.test(words), "keine Zusage über das Ergebnis");
});

test("application TODO findings keep their reported lines and chapter", () => {
  const text = "## A\n[TODO Preis]\n## B\n???\n";
  const report = { befunde: [], platzhalter: [{ typ: "TODO", text: "Preis", zeile: 2 }, { typ: "TODO", text: "", zeile: 4 }] };
  assert.deepEqual(findingsOf(report, text).map(b => [b.regel, b.zeile, b.abschnitt]), [
    ["platzhalter.offen", 2, "A"], ["platzhalter.offen", 4, "B"],
  ]);
});
test("empty placeholders each keep their own line", () => {
  const text = "# A\n[[OFFEN]]\n\n## B\n[[OFFEN]] und [[OFFEN]]\n## C\n[[OFFEN]]\n";
  const report = { befunde: [], platzhalter: [{ typ: "OFFEN", text: "" }, { typ: "OFFEN", text: "" }, { typ: "OFFEN", text: "" }, { typ: "OFFEN", text: "" }] };
  assert.deepEqual(findingsOf(report, text).map(b => b.zeile), [2, 5, 5, 7]);
});

test("Checklisten ohne Fachkürzel, Wortlaut des Skills bleibt erhalten", () => {
  const guide = JSON.parse(readFileSync(join(here, "..", "build", "web", "skill", "guide.json"), "utf8"));
  const items = Object.values(guide.checklisten).flat();
  assert.ok(items.length > 40);
  const jargon = /\[[A-Z]|\bL-[A-Z0-9]|\.py\b|\.md\b|VO §|`|\*\*|\b(NV|P-A|P-H)\b|Ungelernte nach kurzer Einweisung erledigen könnten$/;
  for (const item of items) {
    assert.ok(STUFE_LAIE[item.stufe], `Stufe ohne Laienfassung: ${item.stufe}`);
    const out = checklistText(item.text);
    assert.ok(!jargon.test(out), `Fachkürzel übrig: ${out}`);
    assert.ok(out.length > item.text.length * 0.5, `zu viel gestrichen: ${out}`);
  }
  const library = JSON.parse(readFileSync(join(here, "..", "build", "web", "skill", "library.json"), "utf8")).references;
  for (const [file, label] of Object.entries(REFERENCE)) {
    const entry = library.find(e => e.name === `${file}.md`);
    assert.ok(entry && entry.title.startsWith(label), `„Nachschlagen“ zeigt ${file}.md nicht als „${label}“`);
  }
  assert.equal(checklistText("Summe höchstens 40 h (VO § 20) – Überschreitung ist [P-A]; [E] Rahmen sinnvoll ausschöpfen"),
    "Summe höchstens 40 h (Prüfungsverordnung) – Überschreitung ist ein Ablehnungsgrund; empfohlen: Rahmen sinnvoll ausschöpfen");
});

let failed = 0;
test("a heading line full of spaces is read in linear time (red-team 2026-12)", () => {
  const text = `# Einleitung\n\ntext\n\n# a${" ".repeat(20000)}x\n`;
  const t = Date.now();
  const list = chapters(text);
  assert.ok(Date.now() - t < 200, "took too long");
  assert.deepEqual(list.map(c => c.title.trim().slice(0, 1)), ["E", "a"]);
  assert.deepEqual(chapters("## Titel ##\n\n## A#B\n").map(c => c.title), ["Titel", "A#B"]);
});

test("measuring the starting values comes after approval and is not asked for a finished project", () => {
  const phases = [{ key: "durchfuehrung", label: "Durchführung" }];
  const steps = schritte => plan({ files: [], progress: { ...emptyProgress(), schritte }, fakten: readAkte(""), guide: { fristen: {}, checklisten: {} }, phases })[0].steps;
  const ids = steps({}).map(s => s.id);
  assert.ok(ids.indexOf("genehmigt") < ids.indexOf("ausgangswert"));
  assert.ok(ids.indexOf("ausgangswert") < ids.indexOf("durchgefuehrt"));
  assert.equal(steps({}).find(s => s.id === "ausgangswert").fertig, false);
  assert.equal(steps({ durchgefuehrt: true }).find(s => s.id === "ausgangswert").fertig, true);
});

test("the step for found tasks is done only after a check without open tasks", () => {
  const phases = ["antrag", "doku", "pruefen"].map(key => ({ key, label: key }));
  const guide = { fristen: {}, checklisten: { antrag: [], doku: [] } };
  const taskSteps = laeufe => plan({ files: [], progress: { ...emptyProgress(), laeufe }, fakten: readAkte(""), guide, geaendert: {}, phases })
    .map(p => p.steps.find(s => s.id.startsWith("aufgaben:")).fertig);
  const run = befunde => ({ datei: "a.md", hash: "x", zeit: "2026-12-22T12:00:00Z", befunde });
  const gap = { regel: "platzhalter.offen", befund: "[[OFFEN]] Ziel", abschnitt: "1 Ziel", gewicht: "strict", stelle: "", zeile: 3 };
  assert.deepEqual(taskSteps({}), [false, false, false], "ohne Prüfung ist nichts erledigt");
  assert.deepEqual(taskSteps({ antrag: run([]), doku: run([]) }), [true, true, true]);
  assert.deepEqual(taskSteps({ antrag: run([gap]), doku: run([gap]) }), [false, false, false]);
});

test("missing customer and administrator documentation is one gap task in the documentation phase", () => {
  const found = ["Kundendokumentation", "Administratordokumentation"].map(name =>
    ({ regel: "teil.fehlt", abschnitt: "Ganzes Dokument", gewicht: "hinweis", befund: `Die ${name} ist in dieser Datei nicht enthalten.`, stelle: "" }));
  const tasks = tasksOf(found);
  assert.equal(tasks.length, 1);
  assert.equal(tasks[0].titel, "2 eigene Dokumentteile ergänzen");
  assert.match(JSON.stringify(tasks[0]), /Ob Deine Kammer sie als eigene Teile verlangt/, "the task must not claim a requirement the profile may not have");
  assert.ok(isGap(tasks[0]));
  assert.notEqual(findingKey(found[0]), findingKey(found[1]), "hiding one part must not hide the other");
});

test("a missing conclusion and a missing list of sources are one gap task in the documentation phase", () => {
  const tasks = tasksOf(["kapitel.fazit_fehlt", "kapitel.quellen_fehlen"].map(regel =>
    ({ regel, abschnitt: "Ganzes Dokument", gewicht: "hinweis", befund: regel, stelle: "" })));
  assert.equal(tasks.length, 1);
  assert.equal(tasks[0].titel, "2 fehlende Kapitel ergänzen");
  assert.ok(isGap(tasks[0]));
});

test("rule ids that name Object.prototype members are unknown, not a crash", () => {
  for (const regel of ["constructor", "toString", "__proto__", "hasOwnProperty.x"]) {
    assert.equal(typeof ruleText(regel)[1], "string");
    const tasks = tasksOf([{ regel, abschnitt: "1", gewicht: "hinweis", befund: "x", stelle: "" }]);
    assert.equal(tasks.length, 1);
  }
});

test("imported history must carry string output", () => {
  const ok = packProject({ files: [], history: [], progress: emptyProgress() });
  const raw = JSON.parse(ok);
  raw.verlauf = [{ art: "script", id: "a", zeit: "z", result: { stdout: { x: 1 } } },
                 { art: "script", id: "b", zeit: "z", result: { stdout: "ok", stderr: "" } }];
  const out = unpackProject(JSON.stringify(raw), p => p);
  assert.deepEqual(out.history.map(e => e.id), ["b"]);
});

const scriptEntry = id => ({ id, art: "script", zeit: "2026-12-16T10:00:00", key: "check_doc", label: "Doku prüfen", datei: "doku.md", exit_code: 0,
  kurz: "3 Befunde", params: { file: "doku.md" }, result: { action: "check_doc", stdout: "ok", stderr: "" } });
const claudeEntry = id => ({ id, art: "claude", zeit: "2026-12-16T11:00:00", key: "review", label: "Prüfen lassen", datei: "doku.md", exit_code: 0,
  kurz: "Antwort liegt vor", session_id: `s-${id}`,
  messages: [{ role: "user", content: "Prüfe das" }, { role: "assistant", content: "Gern" }],
  events: [{ kind: "user", text: "Prüfe das" }, { kind: "text", block: "b-1", text: "Gern" }, { kind: "log", text: "Abgebrochen." }, { kind: "error", text: "Fehler" }] });
const roundTrip = history => unpackProject(packProject({ files: [], history, progress: emptyProgress() }), p => p);

test("transferred answers stay marked after importing a backup", () => {
  const entry = claudeEntry("c1");
  entry.events[1].akteSaved = true;
  assert.deepEqual(roundTrip([entry]).history, [entry]);
});


test("Verlauf: zwei Prüfläufe und vier Gespräche überstehen Export und Import unverändert", () => {
  const history = [scriptEntry("s1"), claudeEntry("c1"), claudeEntry("c2"), scriptEntry("s2"), claudeEntry("c3"), claudeEntry("c4")];
  const back = roundTrip(history);
  assert.deepEqual(back.history, history);
  assert.equal(back.skipped, 0);
});

test("Verlauf: jede Art wird einzeln geprüft", () => {
  const noMessages = claudeEntry("c0"); delete noMessages.messages; noMessages.session_id = null;
  assert.deepEqual(roundTrip([noMessages]).history, [noMessages], "Gespräch ohne Nachrichten (zu groß oder ohne Antwort)");
  const bad = [
    { ...claudeEntry("a"), messages: [{ role: "system", content: "x" }] },
    { ...claudeEntry("b"), messages: "x" },
    { ...claudeEntry("c"), events: [{ kind: "script", text: "x" }] },
    { ...claudeEntry("d"), events: [{ kind: "text", text: { x: 1 } }] },
    { ...claudeEntry("e"), exit_code: "0" },
    { ...scriptEntry("f"), params: "x" },
    { ...scriptEntry("g"), exit_code: {} },
    { ...scriptEntry("h"), result: [] },
    { id: "i", art: "unbekannt", zeit: "z" },
    { art: "claude", zeit: "z", events: [] },
    "text", null, 7,
  ];
  const out = roundTrip([scriptEntry("ok"), ...bad]);
  assert.deepEqual(out.history.map(e => e.id), ["ok"]);
  assert.equal(out.skipped, bad.length, "alle verworfenen Einträge werden gezählt");
});

test("Verlauf: fremde Felder, Zugangsdaten und Endpunkt landen nicht in der Sicherung", () => {
  const dirty = { ...claudeEntry("x"), apiKey: "sk-geheim-123", key2: "sk-geheim-123", settings: { endpoint: "https://api.example.invalid/v1", key: "sk-geheim-123" } };
  dirty.events = [{ ...dirty.events[0], endpoint: "https://api.example.invalid/v1" }];
  const text = packProject({ files: [], history: unpackProject(packProject({ files: [], history: [dirty], progress: emptyProgress() }), p => p).history, progress: emptyProgress() });
  assert.ok(!text.includes("sk-geheim-123"), "API-Key");
  assert.ok(!text.includes("api.example.invalid"), "Endpunkt");
  assert.deepEqual(JSON.parse(text).verlauf.map(e => e.id), ["x"]);
});

test("Verlauf: doppelte Ids zählen nicht als verworfen, schwere Einträge stürzen nicht ab", () => {
  const out = roundTrip([claudeEntry("d"), claudeEntry("d")]);
  assert.equal(out.history.length, 1);
  assert.equal(out.skipped, 0);
  const raw = JSON.parse(packProject({ files: [], history: [], progress: emptyProgress() }));
  for (const verlauf of [null, "x", {}, 5]) assert.deepEqual(unpackProject(JSON.stringify({ ...raw, verlauf }), p => p).history, []);
});

test("Anforderungen aus dem Antrag: saubere Zeilen, kein Absturz, keine Dubletten", () => {
  const lines = anforderungenAus(readFileSync(join(probe, "projektantrag.md"), "utf8"));
  assert.ok(lines.length >= 3, `zu wenige Zeilen: ${lines.length}`);
  for (const l of lines) {
    assert.ok(!/\*\*|`|\[\[|^[-*+]\s|^\d+[.)]\s/.test(l), `Markdown-Reste: ${l}`);
    assert.equal(l, l.trim());
  }
  assert.equal(new Set(lines).size, lines.length);
  assert.ok(lines.some(l => l.startsWith("Nachvollziehbare Entscheidung für Produkt und Verfahren")));
  // Markdown inside an item is cleaned, a second run over the same text gives the same lines.
  const md = "## Ziele\n- **Fett:** `code` bleibt lesbar\n- [x] Erledigt\n- Fett: `code` bleibt lesbar\n";
  assert.deepEqual(anforderungenAus(md), ["Fett: code bleibt lesbar", "Erledigt"]);
  assert.deepEqual(anforderungenAus(md), anforderungenAus(md));
});

test("Antrag ohne erkennbare Ziele ergibt eine leere Liste", () => {
  assert.deepEqual(anforderungenAus("# Antrag\n\n## Thema\n- etwas\n"), []);
  assert.deepEqual(anforderungenAus(""), []);
});

test("Zweites Holen aus dem Antrag legt keine Dubletten an und erhält den Stand", () => {
  const lines = anforderungenAus(readFileSync(join(probe, "projektantrag.md"), "utf8"));
  const abgleich = [];
  assert.equal(addAnforderungen(abgleich, lines), lines.length);
  abgleich[0].stand = "erfuellt";
  assert.equal(addAnforderungen(abgleich, lines), 0);
  assert.equal(abgleich.length, lines.length);
  assert.equal(abgleich[0].stand, "erfuellt");
});

test("Anforderungen: nur Abschnitte mit passender Überschrift, Tabellenzeilen inklusive", () => {
  const lines = anforderungenAus(readFileSync(join(probe, "projektantrag.md"), "utf8"));
  assert.equal(lines.length, 7, lines.join("\n"));
  assert.equal(lines[0], "A1: Notebooks authentifizieren sich ohne Benutzereingriff (24 von 24 Notebooks im Büro-VLAN ohne Eingabe)");
  assert.equal(lines[1], "A2: Rückfallverfahren für Geräte ohne 802.1X");
  assert.ok(lines[2].startsWith("A3: Unbekannte Geräte im Gäste-VLAN"));
  assert.equal(lines[3], "A4: Rückbau je Switch (unter 15 Minuten)");
  assert.ok(lines[4].startsWith("Nachvollziehbare Entscheidung") && lines[6].startsWith("Der Ablauf des Piloten"));
  assert.ok(!lines.some(l => l.includes("[[")));
  assert.ok(!lines.some(l => /Windows NPS|FreeRADIUS|PacketFence|Verrechnungssatz|Schwachstelle|RADIUS-Protokolle|Nutzen:/.test(l)), "nichts aus 4.4 bis 4.6");
});

test("Tabellen: Kennung, ohne Kennung, Platzhalterzeile, maskierter Strich, fremder Abschnitt", () => {
  const t = (rows, head = "## Ziele") => anforderungenAus(`${head}\n\n${rows}\n`);
  const hdr = "| Nr. | Anforderung | Zielwert |\n|---|---|---|\n";
  assert.deepEqual(t(`${hdr}| Z1 | Schnell **laden** | unter 2 s |\n| 1.2 | Ohne Ziel |  |`), ["Z1: Schnell laden (unter 2 s)", "1.2: Ohne Ziel"]);
  assert.deepEqual(t("| Thema | Wert |\n|---|---|\n| Laufzeit | 3 Monate |\n|  | nur Wert |"), ["Laufzeit · 3 Monate", "nur Wert"]);
  assert.deepEqual(t(`${hdr}| A1 | Offen [[OFFEN: x]] | 1 |\n| A2 | Fest | 2 |\n| A3 | Ziel offen | [[OFFEN: y]] |\n| A4 |  | 4 |`), ["A2: Fest (2)", "A3: Ziel offen"]);
  assert.deepEqual(t(`${hdr}| A1 | a \\| b | 1 |`), ["A1: a | b (1)"]);
  assert.deepEqual(t(`${hdr}| A1 | x | 1 |`, "## Ziele\n\n### Kosten"), []);
  for (const h of ["Muss", "Soll-Kriterien", "Kann-Anforderungen", "4.2.1 Muss", "Pflicht", "Optional", "Wunsch"])
    assert.deepEqual(anforderungenAus(`## Ziele\n\n### ${h}\n\n- Eins\n`), ["Eins"], h);
  assert.deepEqual(anforderungenAus("## Ziele\n\n### Alternativen\n\n- Eins\n\n### Muss\n\n- Zwei\n\n### Wirtschaftlichkeit\n- Drei\n"), ["Zwei"]);
  assert.deepEqual(anforderungenAus("## Thema\n\n### Muss\n\n- Eins\n"), []);
  assert.deepEqual(t("- Punkt eins\n- Punkt zwei\n\n### Kosten\n\n- Teuer", "## Ziele"), ["Punkt eins", "Punkt zwei"]);
});

test("Anforderungen: Geschwister-Gruppen wie Muss, Soll, Kann zählen alle", () => {
  // "Soll" and "Muss-Anforderungen" also read like aims; they must not become the new enclosing section
  assert.deepEqual(anforderungenAus("## Ziele\n\n### Muss\n- m1\n\n### Soll\n- s1\n\n### Kann\n- k1\n\n## Zeitplan\n- z\n"), ["m1", "s1", "k1"]);
  assert.deepEqual(anforderungenAus("## Ziele\n\n### Muss-Anforderungen\n- m1\n\n### Kann\n- k1\n"), ["m1", "k1"]);
  // a nested aims heading or a topic in between does not end the enclosing section either
  assert.deepEqual(anforderungenAus("## Projektziel\n\n### Qualitative Ziele\n- q1\n\n### Alternativen\n- a1\n\n### Kann\n- k1\n\n## Zeitplan\n\n### Muss\n- x\n"), ["q1", "k1"]);
});

test("export asks before writing a file with open findings (#93)", () => {
  const text = "# 1 Test\n\nText [[OFFEN: Ort]]\n";
  const hash = fingerprint(text);
  const fehler = { regel: "rechnen.summe", befund: "Summe 10, berechnet 12", zeile: 3, stelle: "", gewicht: "strict", stufe: "" };
  const hinweis = { regel: "stil.passiv", befund: "Passiv", zeile: 4, stelle: "", gewicht: "hinweis", stufe: "" };
  const progress = emptyProgress();
  // never checked: neither a run of this file nor of any other
  assert.deepEqual(exportGate(progress, "doku.md", hash), { art: "ungeprueft" });
  progress.laeufe.doku = { datei: "doku.md", hash, zeit: "2026-12-21T08:00:00.000Z", befunde: [fehler, hinweis] };
  assert.deepEqual(exportGate(progress, "anderes.md", hash), { art: "ungeprueft" });
  assert.deepEqual(exportGate(progress, "doku.md", hash), { art: "offen", anzahl: 2, zeit: "2026-12-21T08:00:00.000Z" });
  // a hint the learner has hidden is no longer open
  progress.ausgeblendet[findingKey(hinweis)] = true;
  assert.equal(exportGate(progress, "doku.md", hash).anzahl, 1);
  // the file changed after the check: the old result says nothing about it
  assert.deepEqual(exportGate(progress, "doku.md", fingerprint(text + "mehr\n")), { art: "geaendert", anzahl: 1, zeit: "2026-12-21T08:00:00.000Z" });
  // checked, unchanged, nothing open: no question
  progress.laeufe.doku.befunde = [];
  assert.equal(exportGate(progress, "doku.md", hash), null);
  // the application counts as well when it is the file to export
  progress.laeufe.antrag = { datei: "antrag.md", hash, zeit: "2026-12-21T09:00:00.000Z", befunde: [fehler] };
  assert.equal(exportGate(progress, "antrag.md", hash).art, "offen");
  // a checked file without a role in the plan: its result counts, but it is not in the plan
  progress.weitere["anhang.md"] = { hash, zeit: "2026-12-21T10:00:00.000Z", anzahl: 3 };
  assert.deepEqual(exportGate(progress, "anhang.md", hash), { art: "offen", anzahl: 3, zeit: "2026-12-21T10:00:00.000Z", ohnePlan: true });
  assert.equal(exportGate(progress, "anhang.md", fingerprint(text + "mehr\n")).art, "geaendert");
  progress.weitere["anhang.md"].anzahl = 0;
  assert.equal(exportGate(progress, "anhang.md", hash), null);
  assert.deepEqual(exportGate(progress, "toString", hash), { art: "ungeprueft" });
  // a backup keeps these results and drops damaged ones
  const kept = cleanProgress({ weitere: { "anhang.md": { hash, zeit: "2026-12-21T10:00:00.000Z", anzahl: 3 }, "kaputt.md": { hash: 1 }, "x.md": "nein" } }).weitere;
  assert.deepEqual(kept, { "anhang.md": { hash, zeit: "2026-12-21T10:00:00.000Z", anzahl: 3 } });
  assert.deepEqual(cleanProgress({}).weitere, {});
});

test("export of a file without a role leaves out hidden hints and opens the fitting check", () => {
  const text = "# Projektantrag – betriebliche Projektarbeit FISI\n\nText\n";
  const hash = fingerprint(text);
  const fehler = { regel: "rechnen.summe", befund: "Summe 10, berechnet 12", zeile: 3, stelle: "", gewicht: "strict", stufe: "" };
  const hinweis = { regel: "stil.passiv", befund: "Passiv", zeile: 4, stelle: "", gewicht: "hinweis", stufe: "" };
  const progress = emptyProgress();
  progress.rollen = { antrag: "antrag.md", doku: "doku.md" };
  progress.weitere["zweit.md"] = unplannedRun([fehler, hinweis, hinweis], text, "check_antrag", "2026-12-21T10:00:00.000Z");
  assert.deepEqual(progress.weitere["zweit.md"], { hash, zeit: "2026-12-21T10:00:00.000Z", anzahl: 3,
    hinweise: [findingKey(hinweis), findingKey(hinweis)], pruefung: "check_antrag" });
  assert.equal(exportGate(progress, "zweit.md", hash).anzahl, 3);
  // a hint hidden in the plan is no longer open here either; every copy of it goes
  progress.ausgeblendet[findingKey(hinweis)] = true;
  assert.deepEqual(exportGate(progress, "zweit.md", hash), { art: "offen", anzahl: 1, zeit: "2026-12-21T10:00:00.000Z", ohnePlan: true });
  progress.weitere["zweit.md"] = unplannedRun([hinweis], text, "check_doc", "2026-12-21T11:00:00.000Z");
  assert.equal(exportGate(progress, "zweit.md", hash), null);
  // a backup keeps hints and check, drops what does not belong there, and old entries stay as they were
  const kept = cleanProgress({ weitere: {
    "a.md": { hash, zeit: "z", anzahl: 2, hinweise: ["x|y|z", 7], pruefung: "check_antrag" },
    "b.md": { hash, zeit: "z", anzahl: 1, pruefung: "rm -rf" },
    "c.md": { hash, zeit: "z", anzahl: 1 } } }).weitere;
  assert.deepEqual(kept["a.md"], { hash, zeit: "z", anzahl: 2, hinweise: ["x|y|z"], pruefung: "check_antrag" });
  assert.deepEqual(kept["b.md"], { hash, zeit: "z", anzahl: 1 });
  assert.deepEqual(kept["c.md"], { hash, zeit: "z", anzahl: 1 });

  // "Check first": the check the file had last, else its role, else what it looks like
  const rollen = { antrag: "", doku: "" };
  const p = { ...emptyProgress(), rollen };
  assert.equal(exportCheckFor(p, "Abschluss/Projektantrag.md", "# 1 Einleitung\n"), "check_antrag");
  assert.equal(exportCheckFor(p, "entwurf.md", text), "check_antrag");
  assert.equal(exportCheckFor(p, "entwurf.md", "Vorwort\n\n# Projektantrag\n"), "check_antrag");
  assert.equal(exportCheckFor(p, "doku.md", "# 1 Einleitung\n\nDer Projektantrag wurde genehmigt.\n"), "check_doc");
  assert.equal(exportCheckFor(p, "doku.md", "## Projektantrag\n"), "check_doc");
  p.rollen = { antrag: "entwurf.md", doku: "antrag-doku.md" };
  assert.equal(exportCheckFor(p, "entwurf.md", "# 1 Einleitung\n"), "check_antrag");
  assert.equal(exportCheckFor(p, "antrag-doku.md", text), "check_doc");
  p.weitere = { "alt-antrag.md": { hash, zeit: "z", anzahl: 0, pruefung: "check_doc" } };
  assert.equal(exportCheckFor(p, "alt-antrag.md", text), "check_doc");
  assert.equal(exportCheckFor(p, "toString", ""), "check_doc");
});

for (const [name, fn] of tests) {
  try { fn(); console.log(`ok   ${name}`); }
  catch (e) { failed += 1; console.log(`FAIL ${name}\n     ${e.message}`); }
}
console.log(`${tests.length - failed}/${tests.length}`);
process.exit(failed ? 1 : 0);

