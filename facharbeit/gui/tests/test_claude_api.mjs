import { capped } from "../fisi_gui/static/history.js";
// Claude through the Messages API (web version): settings, streaming, follow-ups, errors.
// Uses a fake fetch, no network and no cost. node gui/tests/test_claude_api.mjs
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const mem = new Map();
globalThis.localStorage = { getItem: k => mem.get(k) ?? null, setItem: (k, v) => mem.set(k, String(v)), removeItem: k => mem.delete(k) };
const api = await import("../fisi_gui/static/backend/claude-api.js");
const { buildPrompt } = await import("../fisi_gui/static/runs/prompt.js");
const { packProject, unpackProject, emptyProgress } = await import("../fisi_gui/static/guide/progress.js");

const here = dirname(fileURLToPath(import.meta.url));
const material = JSON.parse(execFileSync("python3", ["-c",
  "import json,sys; sys.path.insert(0, sys.argv[1]); from pathlib import Path; from fisi_gui import modes; "
  + "print(json.dumps(modes.api_material(Path(sys.argv[2]))))", join(here, ".."), join(here, "../../abschlussarbeit")], { encoding: "utf-8" }));

const sse = events => new Response(new ReadableStream({ start(c) {
  for (const ev of events) c.enqueue(new TextEncoder().encode(`event: ${ev.type}\ndata: ${JSON.stringify(ev)}\n\n`));
  c.close();
} }), { status: 200, headers: { "content-type": "text/event-stream" } });
const answer = text => sse([{ type: "message_start", message: {} },
  { type: "content_block_start", index: 0, content_block: { type: "text", text: "" } },
  ...text.match(/.{1,5}/gs).map(t => ({ type: "content_block_delta", index: 0, delta: { type: "text_delta", text: t } })),
  { type: "content_block_stop", index: 0 }, { type: "message_delta", delta: { stop_reason: "end_turn" } }, { type: "message_stop" }]);

const akteOf = (key, beruf = "FISI", stelle = "") => `# Projektakte\n\n## Rahmen\n\n| Feld | Wert | Status |\n|---|---|---|\n| Ausbildungsberuf | ${beruf} | ANGABE |\n| Zuständige Stelle | ${stelle} | ANGABE |\n| Kammerprofil | ${key} | ANGABE |\n`;

function setup(files = {}, options = {}) {
  files = "projektakte.md" in files ? files : Object.assign(files, { "projektakte.md": akteOf("koeln") });
  const calls = [];
  const stored = [];
  const runs = api.createApiRuns({
    material: async () => material,
    fileText: async p => files[p] ?? null,
    history: { add: async e => { const full = capped({ id: `h${stored.length}`, ...e }); stored.push(full); return full; },
      update: async (id, patch) => Object.assign(stored.find(e => e.id === id), patch),
      get: async id => stored.find(e => e.id === id) },
    ...options,
  });
  // As conversation.js does it: a new run comes with its finished prompt.
  const { startRun } = runs;
  runs.startRun = async req => startRun(req.followup ? req : { ...req, prompt: buildPrompt(material, { kammer: "koeln", ...req }) });
  return { runs, calls, stored };
}
const until = async (runs, id) => {
  const all = [];
  for (let since = 0; ;) {
    const snap = await runs.runStatus(id, since);
    all.push(...snap.events);
    since = snap.next;
    if (snap.done) return { ...snap, all };
    await new Promise(r => setTimeout(r, 5));
  }
};

test("endpoint is normalised per format and must be https", () => {
  assert.equal(api.normalEndpoint("https://router.example.ts.net/v1/messages/", "anthropic"), "https://router.example.ts.net");
  assert.equal(api.normalEndpoint("https://proxy.example/claude/v1", "anthropic"), "https://proxy.example/claude");
  assert.equal(api.normalEndpoint("", "anthropic"), "https://api.anthropic.com");
  assert.equal(api.normalEndpoint("https://llm.example/v1/chat/completions"), "https://llm.example/v1");
  assert.equal(api.normalEndpoint("https://openrouter.ai/api/v1/"), "https://openrouter.ai/api/v1");
  assert.throws(() => api.normalEndpoint(""), /fehlt/);
  assert.throws(() => api.normalEndpoint("http://192.168.1.5:3456/v1"), /https/);
  assert.throws(() => api.saveSettings({ endpoint: "https://llm.example/v1", key: " ", model: "x" }), /Key/);
  assert.throws(() => api.saveSettings({ endpoint: "https://llm.example/v1", key: "k" }), /Modell/);
});

test("system text per mode: shared part first, then the mode and only its references (ADR 0006)", () => {
  assert.ok(material.commands.plan.includes("$ARGUMENTS"));
  const [core, own] = api.systemBlocks(material, "plan", akteOf("koeln"));
  assert.match(core, /===== SKILL\.md =====/);
  assert.match(core, /===== references\/integritaet\.md =====/);
  assert.equal(api.systemBlocks(material, "sources", akteOf("berlin"))[0], core, "the shared part is the same for every mode");
  assert.match(own, /^===== Beigelegt für diesen Auftrag \(Modus plan\) =====/);
  assert.match(own, /===== modes\/plan\.md =====/);
  assert.doesNotMatch(own, /===== modes\/antrag\.md =====/);
  for (const n of material.references_by_mode.plan) assert.ok(own.includes(`===== references/${n} =====`), n);
  assert.doesNotMatch(own, /===== references\/quellen\.md =====/);
  assert.match(own, /Nicht beigelegt: die übrigen Modi, die übrigen Vorlagen und die Referenzen .*`references\/quellen\.md`/);
  assert.doesNotMatch(own.split("\n")[3], /integritaet/, "integritaet.md is in the shared part, not missing");
  assert.ok(core.length + own.length < 100_000, `plan: ${core.length + own.length} Zeichen`);
  assert.throws(() => api.systemBlocks(material, "toString"), /Unbekannter Modus/);
});

test("system text per mode: templates the mode names go with it (#126)", () => {
  const own = api.systemBlocks(material, "antrag", akteOf("koeln"))[1];
  assert.match(own, /===== templates\/ihk-projektantrag\.md =====/);
  assert.match(own.split("\n")[1], /Vorlagen `templates\/ihk-projektantrag\.md`/);
  assert.match(api.systemBlocks(material, "plan", akteOf("koeln"))[1], /===== templates\/ihk-projektantrag\.md =====/);
  const write = api.systemBlocks(material, "write", akteOf("koeln"))[1];
  for (const name of ["kunden-dokumentation", "admin-dokumentation", "testprotokoll"])
    assert.ok(write.includes(`===== templates/${name}.md =====`), name);
  const style = api.systemBlocks(material, "style")[1];   // names no template
  assert.doesNotMatch(style, /===== templates\//);
  assert.doesNotMatch(style.split("\n")[1], /Vorlagen/);
  assert.match(style.split("\n")[3], /die übrigen Vorlagen/);
});

test("exactly the files of the chosen chamber go along, in every mode and for every chamber", () => {
  const names = Object.fromEntries(Object.entries(material.kammern).map(([k, c]) => [k, c.profil.name]));
  assert.equal(Object.keys(names).length, 18);
  for (const [key, chamber] of Object.entries(material.kammern)) for (const mode of Object.keys(material.modes)) {
    const [core, own] = api.systemBlocks(material, mode, akteOf(key)), at = `${key}: ${mode}`;
    const files = [...own.matchAll(/===== (references\/(?:kammer|antragspruefung)-[a-z-]+\.md) =====/g)].map(x => x[1]);
    const wanted = [chamber.anforderungen, material.references_by_mode[mode].includes("antragspruefung.md") && chamber.antragskatalog].filter(Boolean);
    assert.deepEqual(files, wanted.map(f => f.datei), at);
    const rest = core + wanted.reduce((s, f) => s.replace(f.text, ""), own);   // what the run gets besides the chamber's own files
    for (const [other, name] of Object.entries(names)) if (other !== key && other !== "allgemein") assert.ok(!rest.includes(name), `${at} names ${name}`);
    const profile = JSON.parse(/===== profiles\/profile\.json =====\n(\{[\s\S]*?\n\})\n\n/.exec(own)[1]);
    assert.deepEqual(Object.keys(profile.kammern), [key], at);
    assert.equal(core, material.core, "the shared part stays the same, so its cache holds");
  }
  assert.match(api.systemBlocks(material, "check", akteOf("allgemein"))[1], /keine eigene Datei, ihre Werte sind NV/);
});

test("without a chosen chamber only language and export start, whatever the project file says in words", () => {
  for (const akte of ["", akteOf("", "FISI", "IHK zu Essen"), akteOf("Köln"), akteOf("", "FISI", "IHK zu Leipzig") + "\nDer Standort Essen bekommt neue Server.\n"]) {
    for (const mode of Object.keys(material.modes)) {
      const run = () => api.systemBlocks(material, mode, akte)[1];
      if (material.ohne_kammer.includes(mode)) assert.doesNotMatch(run(), /===== references\/kammer-/, mode);
      else assert.throws(run, /Lege zuerst Deine Kammer fest/, mode);
    }
  }
  assert.deepEqual(material.ohne_kammer, ["style", "export"]);
  const own = api.systemBlocks(material, "check", akteOf("koeln", "FISI", "IHK Berlin") + "\nDer Standort Essen bekommt neue Server.\n")[1];
  assert.deepEqual([...own.matchAll(/===== references\/(kammer-[a-z-]+)\.md =====/g)].map(x => x[1]), ["kammer-koeln"], "a name in the text changes nothing");
});

test("a review gets the rubric of the project's chamber, and the sample rubric with the rule when to use it", () => {
  const rubric = text => text.split("## Bewertungsraster Dokumentation\n")[1]?.split("\n## ")[0].match(/\d+(?= % \|)/g)?.map(Number);
  for (const mode of ["review", "redteam", "ihk"]) {
    const own = kammer => api.systemBlocks(material, mode, akteOf(kammer))[1];
    assert.deepEqual(rubric(own("hannover")), [12, 18, 60, 10], mode);
    assert.deepEqual(rubric(own("koblenz")), [15, 15, 40, 10, 15, 5], mode);
    for (const kammer of ["hannover", "koblenz", "leipzig", "allgemein"]) {
      assert.match(own(kammer), /### Welches Raster gewichtet\n/, `${mode}: ${kammer}`);
      assert.match(own(kammer), /\*\*Musterraster\*\* \(BIBB[^)]*Status E\)/, `${mode}: ${kammer}`);
    }
    assert.equal(rubric(own("allgemein")), undefined, mode);
  }
});

test("FISI chamber material is not sent for other or unknown professions", () => {
  for (const beruf of ["FIAE", "Fachinformatiker Anwendungsentwicklung",
    "Fachinformatiker/-in Fachrichtung Anwendungsentwicklung", "FIDP", "FIDV", "Koch", "FISI oder FIAE"]) {
    for (const mode of Object.keys(material.modes)) {
      const own = api.systemBlocks(material, mode, akteOf("koeln", beruf))[1];
      assert.doesNotMatch(own, /===== references\/kammer-/, `${beruf}: ${mode}`);
      assert.match(own, /IHK Köln \(Schlüssel `koeln`\)[^\n]*nur für FISI erhoben/, `${beruf}: ${mode}`);
    }
  }
  // With no profession given the skill's explicit FISI standard still applies.
  assert.match(api.systemBlocks(material, "check", akteOf("koeln", ""))[1], /===== references\/kammer-koeln\.md =====/);
});

test("a run takes the chamber from the project file, and a conversation never changes it", async () => {
  api.saveSettings({ format: "anthropic", endpoint: "https://router.example.ts.net", key: "test-key", model: "claude-sonnet-5-5" });
  const files = { "doku.md": "# Doku", "projektakte.md": akteOf("berlin") };
  const { runs, stored } = setup(files);
  let body, sent = 0;
  globalThis.fetch = async (url, init) => { body = JSON.parse(init.body); sent++; return answer("Fertig."); };
  const first = await until(runs, await runs.startRun({ mode: "check", file: "doku.md", request: "Bitte prüfen" }));
  assert.match(body.system[1].text, /# Kammerprofil: IHK Berlin/);
  assert.equal(stored[0].kammer, "berlin");
  const next = { mode: "check", request: "Weiter", followup: true, session_id: first.session_id, history_id: first.history_id };
  files["projektakte.md"] = akteOf("koeln");
  await assert.rejects(runs.startRun(next), /anderen oder ohne festgelegte Kammer/);
  files["projektakte.md"] = akteOf("");
  await assert.rejects(runs.startRun(next), /Lege zuerst Deine Kammer fest/);
  await assert.rejects(runs.startRun({ mode: "check", file: "doku.md", request: "IHK Essen" }), /Lege zuerst Deine Kammer fest/);
  assert.equal(sent, 1, "nothing was sent");
  files["projektakte.md"] = akteOf("berlin");
  await until(runs, await runs.startRun(next));
  assert.equal(sent, 2);
});

test("Anthropic: a run streams text, sends file and Projektakte, and can be continued", async () => {
  api.saveSettings({ format: "anthropic", endpoint: "https://router.example.ts.net", key: "test-key", model: "claude-sonnet-5-5" });
  const { runs, stored } = setup({ "projektantrag.md": "# Mein Antrag", "projektakte.md": akteOf("koeln") });
  const bodies = [];
  globalThis.fetch = async (url, init) => {
    assert.equal(url, "https://router.example.ts.net/v1/messages");
    assert.equal(init.headers["x-api-key"], "test-key");
    assert.equal(init.headers.authorization, "Bearer test-key");
    assert.equal(init.headers["anthropic-dangerous-direct-browser-access"], "true");
    assert.equal(init.redirect, "error", "a redirect must not carry the key to another address");
    bodies.push(JSON.parse(init.body));
    return answer(bodies.length === 1 ? "Erster Schritt: Thema schärfen." : "Gern, hier der Zeitplan.");
  };
  const id = await runs.startRun({ mode: "plan", file: "projektantrag.md", request: "Ist das tragfähig?" });
  const done = await until(runs, id);
  const body = bodies[0];
  assert.equal(body.model, "claude-sonnet-5-5");
  assert.equal(body.stream, true);
  assert.deepEqual(body.system.map(b => b.text), api.systemBlocks(material, "plan", akteOf("koeln")));
  assert.ok(body.system.every(b => b.cache_control.type === "ephemeral"), "a cache point after each block");
  assert.equal(body.fallbacks, undefined, "no Anthropic-only fields to a router");
  assert.match(body.messages[0].content, /Datei: projektantrag\.md\nIst das tragfähig\?/);
  assert.match(body.messages[0].content, /===== Datei: projektantrag\.md =====\n# Mein Antrag/);
  assert.match(body.messages[0].content, /Projektakte \(Kontext\): projektakte\.md =====\n# Projektakte/);
  const texts = done.all.filter(e => e.kind === "text");
  assert.equal(texts.at(-1).text, "Erster Schritt: Thema schärfen.");
  assert.ok(texts.every(e => e.block === texts[0].block), "snapshots of one block");
  assert.equal(stored.length, 1);
  assert.equal(stored[0].art, "claude");
  assert.deepEqual(stored[0].events.map(e => e.kind), ["user", "text"]);

  const id2 = await runs.startRun({ mode: "plan", request: "Und der Zeitplan?", followup: true,
    session_id: done.session_id, history_id: done.history_id });
  await until(runs, id2);
  assert.deepEqual(bodies[1].messages.map(m => m.role), ["user", "assistant", "user"]);
  assert.equal(bodies[1].messages[1].content, "Erster Schritt: Thema schärfen.");
  assert.equal(stored.length, 1, "follow-up extends the same history entry");
  assert.equal(stored[0].messages.length, 4);
});

test("the note at the start button names what the request really holds (#149)", async () => {
  api.saveSettings({ format: "anthropic", endpoint: "https://llm.example:8443/v1", key: "k", model: "m" });
  const all = { "antrag.md": "# Antrag", "projektakte.md": akteOf("koeln"), "lang.md": "x".repeat(500_000), "leer.md": "" };
  const cases = [
    [all, "antrag.md", "Gesendet werden Dein Anliegen, antrag.md und die Projektakte an llm.example:8443."],
    [{ "antrag.md": "# Antrag", "projektakte.md": null }, "antrag.md", "Gesendet werden Dein Anliegen und antrag.md an llm.example:8443."],
    [all, "projektakte.md", "Gesendet werden Dein Anliegen und die Projektakte an llm.example:8443."],
    [all, "", "Gesendet werden Dein Anliegen und die Projektakte an llm.example:8443."],
    [{ "projektakte.md": null }, "", "Gesendet wird Dein Anliegen an llm.example:8443."],
    [{ "projektakte.md": null }, "weg.md", "Gesendet wird Dein Anliegen an llm.example:8443."],
    [all, "lang.md", "Gesendet werden Dein Anliegen, lang.md (gekürzt) und die Projektakte an llm.example:8443."],
    [all, "leer.md", "Gesendet werden Dein Anliegen, leer.md und die Projektakte an llm.example:8443."],
  ];
  for (const [files, file, want] of cases) {
    const { runs } = setup(files);
    const mode = files["projektakte.md"] ? "plan" : "style";     // without a chamber only language work starts
    const note = await runs.outgoingNote({ mode, file });
    assert.equal(note, want);
    let sent;
    globalThis.fetch = async (url, init) => { sent = { host: new URL(url).host, text: JSON.parse(init.body).messages[0].content }; return answer("Ok."); };
    await until(runs, await runs.startRun({ mode, file, request: "Hi" }));
    assert.ok(note.endsWith(`an ${sent.host}.`), "the host of the request");
    const names = [...sent.text.matchAll(/^===== (?:Datei|Projektakte \(Kontext\)): (.+) =====$/gm)].map(m => m[1]);
    assert.deepEqual(names.map(n => (n === "projektakte.md" ? "Projektakte" : n)).filter(n => !note.includes(n)), [], "all attachments are named");
    assert.equal(names.length, (note.match(/\.md|Projektakte/g) || []).length, "nothing else is named");
    assert.equal(note.includes("gekürzt"), sent.text.includes("[… gekürzt"));
  }
  api.clearSettings();
  assert.equal(await setup(all).runs.outgoingNote({ mode: "plan", file: "antrag.md" }), "", "nothing is sent without an endpoint");
});

test("dollar signs in the request reach the model unchanged (#147)", async () => {
  api.saveSettings({ format: "anthropic", endpoint: "https://llm.example", key: "k", model: "m" });
  const { runs } = setup();
  let body;
  globalThis.fetch = async (url, init) => { body = JSON.parse(init.body); return answer("Ok."); };
  const request = "Kostet 5$$ und $& sowie $` und $' im Skript $ARGUMENTS";
  await until(runs, await runs.startRun({ mode: "plan", request }));
  assert.ok(body.messages[0].content.includes(request), body.messages[0].content.slice(0, 300));
});

test("a history entry names the model and the host, never key or path", async () => {
  api.saveSettings({ format: "anthropic", endpoint: "https://llm.example:8443", key: "secret-key-123", model: "mein-modell" });
  const { runs, stored } = setup();
  globalThis.fetch = async () => answer("Hallo.");
  await until(runs, await runs.startRun({ mode: "plan", request: "Hi" }));
  assert.equal(stored[0].art, "claude");
  assert.equal(stored[0].model, "mein-modell");
  assert.equal(stored[0].host, "llm.example");
  assert.ok(!JSON.stringify(stored[0]).includes("secret-key-123"), "no key in the entry");
  assert.ok(!JSON.stringify(stored[0]).includes("8443"), "no port or path in the entry");
  // The backup keeps both fields.
  const back = unpackProject(packProject({ files: [], history: [{ zeit: "2026-12-21T10:00:00", ...stored[0] }], progress: emptyProgress() }), p => p);
  assert.equal(back.skipped, 0);
  assert.equal(back.history[0].model, "mein-modell");
  assert.equal(back.history[0].host, "llm.example");
  // Old backups without the fields still load.
  const { model, host, ...old } = stored[0];
  const oldBack = unpackProject(packProject({ files: [], history: [{ zeit: "2026-12-21T10:00:00", ...old }], progress: emptyProgress() }), p => p);
  assert.equal(oldBack.skipped, 0);
  assert.equal(oldBack.history[0].model, undefined);
});

test("Anthropic API gets server-side fallback; 401 is explained", async () => {
  api.saveSettings({ format: "anthropic", endpoint: "https://api.anthropic.com", key: "k", model: "claude-opus-5-5" });
  const { runs } = setup();
  let seen;
  globalThis.fetch = async (url, init) => {
    seen = init;
    return new Response(JSON.stringify({ error: { message: "invalid x-api-key" } }), { status: 401 });
  };
  const done = await until(runs, await runs.startRun({ mode: "plan", request: "x" }));
  assert.equal(JSON.parse(seen.body).fallbacks, "default");
  assert.equal(seen.headers["anthropic-beta"], "server-side-fallback-2026-07-01");
  assert.equal(seen.headers.authorization, undefined);
  assert.match(done.all.find(e => e.kind === "error").text, /API-Key stimmen nicht.*401/);
});

test("unreachable endpoint names CORS; without settings no run starts", async () => {
  api.saveSettings({ format: "anthropic", endpoint: "https://router.example.ts.net", key: "k", model: "m" });
  const { runs } = setup();
  globalThis.fetch = async () => { throw new TypeError("Load failed"); };
  const done = await until(runs, await runs.startRun({ mode: "plan", request: "x" }));
  assert.match(done.all.find(e => e.kind === "error").text, /nicht erreichbar.*CORS/);
  api.clearSettings();
  await assert.rejects(runs.startRun({ mode: "plan", request: "x" }), /nicht eingerichtet/);
});

const chunks = text => sse(text.match(/.{1,4}/gs).map(t => ({ choices: [{ index: 0, delta: { content: t } }] })).concat([{ choices: [{ index: 0, delta: {}, finish_reason: "stop" }] }]))
  .body;

test("the entry keeps the version of document and slides, not of the project file, and a follow-up leaves it alone", async () => {
  const hash = text => createHash("sha256").update(text).digest("hex");
  const files = { "doku.md": "# Doku", "folien.md": "# Folien" };
  api.saveSettings({ format: "anthropic", endpoint: "https://llm.example", key: "k", model: "m" });
  const { runs, stored } = setup(files);
  globalThis.fetch = async () => answer("Ok.");
  const first = await until(runs, await runs.startRun({ mode: "praesentation", file: "doku.md", folien: "folien.md", request: "Los" }));
  const started = { "doku.md": hash("# Doku"), "folien.md": hash("# Folien") };
  assert.deepEqual(stored[0].fassung, started);
  files["doku.md"] = "# Neu";
  await until(runs, await runs.startRun({ mode: "praesentation", request: "Weiter", followup: true, session_id: first.session_id, history_id: first.history_id }));
  assert.deepEqual(stored[0].fassung, started);
  await until(runs, await runs.startRun({ mode: "plan", request: "Ohne Datei" }));
  assert.equal("fassung" in stored[1], false);
});

test("OpenAI-compatible: chat completions with system message, stream, follow-up", async () => {
  api.saveSettings({ format: "openai", endpoint: "https://llm.example/v1/", key: "sk-test", model: "gpt-irgendwas" });
  const { runs, stored } = setup({ "projektantrag.md": "# Antrag" });
  const bodies = [];
  globalThis.fetch = async (url, init) => {
    assert.equal(url, "https://llm.example/v1/chat/completions");
    assert.equal(init.headers.authorization, "Bearer sk-test");
    assert.equal(init.headers["x-api-key"], undefined);
    bodies.push(JSON.parse(init.body));
    // OpenAI servers end with data: [DONE]
    const stream = chunks(bodies.length === 1 ? "Erst das Thema." : "Dann der Plan.");
    const done = new TextEncoder().encode("data: [DONE]\n\n");
    const reader = stream.getReader();
    return new Response(new ReadableStream({ async pull(c) { const r = await reader.read(); if (r.done) { c.enqueue(done); c.close(); } else c.enqueue(r.value); } }), { status: 200 });
  };
  const done = await until(runs, await runs.startRun({ mode: "plan", file: "projektantrag.md", request: "Hilf mir" }));
  const b = bodies[0];
  assert.equal(b.model, "gpt-irgendwas");
  assert.equal(b.stream, true);
  assert.equal(b.messages[0].role, "system");
  assert.equal(b.messages[0].content, api.systemBlocks(material, "plan", akteOf("koeln")).join("\n\n"));
  assert.match(b.messages[1].content, /===== Datei: projektantrag\.md =====\n# Antrag/);
  assert.equal(done.all.filter(e => e.kind === "text").at(-1).text, "Erst das Thema.");
  await until(runs, await runs.startRun({ mode: "plan", request: "Weiter", followup: true, session_id: done.session_id, history_id: done.history_id }));
  assert.deepEqual(bodies[1].messages.map(m => m.role), ["system", "user", "assistant", "user"]);
  assert.equal(bodies[1].messages[0].content, b.messages[0].content, "a follow-up sends the same system text");
  assert.equal(stored[0].messages.length, 4);
  // continued from the history, the conversation keeps its mode even if the request names another one
  await until(runs, await runs.startRun({ mode: "write", request: "Noch was", followup: true, history_id: stored[0].id }));
  assert.equal(bodies[2].messages[0].content, b.messages[0].content);
});

test("OpenAI-compatible: 404 names the interface, content_filter is a refusal", async () => {
  api.saveSettings({ format: "openai", endpoint: "https://llm.example/v1", key: "k", model: "m" });
  const { runs } = setup();
  globalThis.fetch = async () => new Response(JSON.stringify({ error: { message: "not found" } }), { status: 404 });
  let done = await until(runs, await runs.startRun({ mode: "plan", request: "x" }));
  assert.match(done.all.find(e => e.kind === "error").text, /Chat-Completions.*404/);
  globalThis.fetch = async () => new Response(sse([{ choices: [{ index: 0, delta: {}, finish_reason: "content_filter" }] }]).body, { status: 200 });
  done = await until(runs, await runs.startRun({ mode: "plan", request: "x" }));
  assert.match(done.all.find(e => e.kind === "error").text, /abgelehnt/);
});

test("HTTP 429: one request, no retry, German hint with status and detail, Retry-After is not shown", async () => {
  for (const [format, endpoint] of [["anthropic", "https://api.anthropic.com"], ["openai", "https://llm.example/v1"]]) {
    api.saveSettings({ format, endpoint, key: "k", model: "m" });
    const { runs } = setup();
    let calls = 0;
    globalThis.fetch = async () => { calls++; return new Response(JSON.stringify({ error: { message: "rate limited" } }), { status: 429, headers: { "retry-after": "30" } }); };
    const done = await until(runs, await runs.startRun({ mode: "plan", request: "x" }));
    const text = done.all.find(e => e.kind === "error").text;
    assert.match(text, /Zu viele Anfragen oder kein Guthaben\. Später noch einmal versuchen\. \(HTTP 429: rate limited\)/, format);
    assert.doesNotMatch(text, /30/, format);
    assert.equal(calls, 1, `${format}: the run is not retried`);
  }
});

test("a stored key stays with its origin and never follows the endpoint to another one", async () => {
  const realFetch = globalThis.fetch;
  const sent = [];
  globalThis.fetch = async (...args) => { sent.push(args); throw new Error("no request expected"); };
  try {
    api.clearSettings();
    // Nothing stored: an empty key is simply missing.
    assert.throws(() => api.saveSettings({ endpoint: "https://router.example/v1", key: "", model: "m" }), /Key fehlt/);

    api.saveSettings({ format: "openai", endpoint: "https://router.example/v1", key: "test-key-a", model: "m" });
    // Same origin, other path, format or model: the key is kept.
    assert.equal(api.saveSettings({ format: "anthropic", endpoint: "https://router.example/anthropic", key: "", model: "m2" }).key, "test-key-a");
    assert.equal(api.saveSettings({ format: "openai", endpoint: "https://router.example/v1", key: " ", model: "m" }).key, "test-key-a");

    // Another host, port or a look-alike host: refused, nothing stored, nothing sent.
    const before = mem.get("fisi-claude-api");
    for (const endpoint of ["https://rooter.example/v1", "https://router.example:8443/v1", "https://router.example.evil.test/v1", "https://evil.test/router.example/v1"]) {
      assert.throws(() => api.saveSettings({ format: "openai", endpoint, key: "", model: "m" }), /neu ein/, endpoint);
      assert.equal(mem.get("fisi-claude-api"), before, endpoint);
    }
    assert.equal(sent.length, 0);

    // Settings written by an older version carry no origin field: they count for the origin of their endpoint.
    mem.set("fisi-claude-api", JSON.stringify({ endpoint: "https://alt.example/v1", key: "test-key-old", model: "m" }));
    assert.equal(api.saveSettings({ format: "openai", endpoint: "https://alt.example/v1", key: "", model: "m3" }).key, "test-key-old");
    assert.throws(() => api.saveSettings({ format: "openai", endpoint: "https://neu.example/v1", key: "", model: "m" }), /neu ein/);

    // A new key for a new origin replaces both together.
    const moved = api.saveSettings({ format: "openai", endpoint: "https://neu.example/v1", key: "test-key-b", model: "m" });
    assert.deepEqual([moved.endpoint, moved.key], ["https://neu.example/v1", "test-key-b"]);
  } finally { globalThis.fetch = realFetch; api.clearSettings(); }
});

test("HTML and truncated streams fail without saving a partial answer as conversation context (B06)", async () => {
  for (const format of ["openai", "anthropic"]) {
    api.saveSettings({ format, endpoint: "https://llm.example", key: "test-key", model: "m" });
    const text = format === "openai" ? { choices: [{ delta: { content: "partial" } }] }
      : { type: "content_block_start", index: 0, content_block: { type: "text", text: "partial" } };
    for (const response of [new Response("<html>Login</html>"), sse([text]), sse([])]) {
      const { runs, stored } = setup();
      globalThis.fetch = async () => response;
      const done = await until(runs, await runs.startRun({ mode: "plan", request: "Hi" }));
      assert.equal(done.exit_code, 1, format);
      assert.equal(done.session_id, null);
      assert.equal(stored[0].exit_code, 1);
      assert.equal(stored[0].kurz, "Fehler");
      assert.equal(stored[0].messages, undefined);
      assert.match(done.all.at(-1).text, /unvollständig|keine gültige Antwort/);
      assert.equal(stored[0].events.at(-1).kind, "error");
    }
  }
});

test("a terminal event does not turn an empty or corrupt stream into an answer (B06)", async () => {
  for (const format of ["openai", "anthropic"]) {
    api.saveSettings({ format, endpoint: "https://llm.example", key: "test-key", model: "m" });
    const data = format === "openai" ? { choices: [{ delta: { content: "Hi" } }] }
      : { type: "content_block_start", index: 0, content_block: { type: "text", text: "Hi" } };
    const end = format === "openai" ? "[DONE]" : '{"type":"message_stop"}';
    for (const prefix of ["", `data: ${JSON.stringify(data)}\n\ndata: broken\n\n`]) {
      const { runs } = setup();
      globalThis.fetch = async () => new Response(prefix + `data: ${end}\n\n`);
      const done = await until(runs, await runs.startRun({ mode: "plan", request: "Hi" }));
      assert.equal(done.exit_code, 1, format);
      assert.equal(done.all.at(-1).kind, "error");
    }
  }
});

test("OpenAI streams ending with [DONE] accept CRLF split over network chunks (B06)", async () => {
  api.saveSettings({ format: "openai", endpoint: "https://llm.example", key: "test-key", model: "m" });
  const { runs, stored } = setup();
  globalThis.fetch = async () => new Response(new ReadableStream({ start(c) {
    for (const part of ['data: {"choices":[{"delta":{"content":"OK"}}]}\r', '\n\r', '\ndata: [DONE]\r', '\n\r\n']) {
      c.enqueue(new TextEncoder().encode(part));
    }
    c.close();
  } }));
  const done = await until(runs, await runs.startRun({ mode: "plan", request: "Hi" }));
  assert.equal(done.exit_code, 0);
  assert.equal(stored[0].messages.at(-1).content, "OK");
});

test("connection tests reject HTML and unrelated JSON even at HTTP 200 (B06)", async () => {
  const realFetch = globalThis.fetch;
  try {
    for (const format of ["openai", "anthropic"]) {
      const settings = { format, endpoint: "https://router.example", key: "test-key", model: "m" };
      for (const body of ["<html>Login</html>", "{}", '{"model":"m"}', '{"error":{"message":"denied"}}']) {
        globalThis.fetch = async () => new Response(body);
        await assert.rejects(api.testSettings(settings), /keine gültige Antwort/, format + body);
      }
    }
  } finally { globalThis.fetch = realFetch; }
});

const testReply = url => Response.json(url.endsWith("/messages")
  ? { model: "m", content: [{ type: "text", text: "ok" }] }
  : { model: "m", choices: [{ message: { content: "ok" } }] });

test("the connection test refuses redirects too", async () => {
  const realFetch = globalThis.fetch;
  let seen = null;
  globalThis.fetch = async (url, init) => { seen = init; return testReply(url); };
  try {
    await api.testSettings({ format: "openai", endpoint: "https://router.example/v1", key: "test-key", model: "m" });
    assert.equal(seen.redirect, "error");
    globalThis.fetch = async () => { throw new TypeError("Failed to fetch"); };
    await assert.rejects(api.testSettings({ format: "openai", endpoint: "https://router.example/v1", key: "test-key", model: "m" }), /leitet .* weiter/);
  } finally { globalThis.fetch = realFetch; }
});

test("Präsentation: documentation and slides both reach the endpoint, and the note names both", async () => {
  api.saveSettings({ format: "anthropic", endpoint: "https://llm.example", key: "test-key", model: "m" });
  const realFetch = globalThis.fetch;
  const { runs } = setup({ "doku.md": "# Doku 6,75", "folien.md": "# Folie 6,57" });
  let sent;
  globalThis.fetch = async (url, init) => { sent = JSON.parse(init.body).messages[0].content; return answer("Ok."); };
  try {
    const req = { mode: "praesentation", file: "doku.md", folien: "folien.md", request: "Passt das?" };
    assert.match(await runs.outgoingNote(req), /doku\.md, folien\.md und die Projektakte an llm\.example/);
    await until(runs, await runs.startRun(req));
    assert.match(sent, /Datei: doku\.md\nFolien: folien\.md/);
    assert.match(sent, /===== Datei: doku\.md =====\n# Doku 6,75/);
    assert.match(sent, /===== Folien: folien\.md =====\n# Folie 6,57/);
    // The note before the start already says that the slides need a file of their own.
    await assert.rejects(runs.outgoingNote({ ...req, folien: "doku.md" }), /andere Datei/);
    // Other modes ignore the field.
    await until(runs, await runs.startRun({ ...req, mode: "plan" }));
    assert.doesNotMatch(sent, /Folie 6,57/);
  } finally { globalThis.fetch = realFetch; api.clearSettings(); }
});

test("OpenAI-compatible connection test sends no token limit (#79)", async () => {
  const realFetch = globalThis.fetch;
  let sent = null;
  globalThis.fetch = async (url, init) => { sent = JSON.parse(init.body); return testReply(url); };
  try {
    await api.testSettings({ format: "openai", endpoint: "https://router.example/v1", key: "test-key", model: "m" });
    assert.equal(sent.model, "m");
    assert.ok(!("max_tokens" in sent) && !("max_completion_tokens" in sent));
    await api.testSettings({ format: "anthropic", endpoint: "https://router.example", key: "test-key", model: "m" });
    assert.ok(sent.max_tokens > 0, "Anthropic requires max_tokens");
  } finally { globalThis.fetch = realFetch; }
});

test("a 404 about the model names the model, a plain 404 keeps the address hint (#80)", async () => {
  const realFetch = globalThis.fetch;
  const s = { format: "openai", endpoint: "https://api.openai.com/v1", key: "test-key", model: "gpt-nope" };
  try {
    globalThis.fetch = async () => new Response(JSON.stringify({ error: { message: "The model `gpt-nope` does not exist or you do not have access to it.", code: "model_not_found" } }), { status: 404 });
    await assert.rejects(api.testSettings(s), e => /Modell/.test(e.message) && e.message.includes("gpt-nope") && !/keine Chat-Completions/.test(e.message));
    globalThis.fetch = async () => new Response(JSON.stringify({ error: { message: "nope", code: "model_not_found" } }), { status: 404 });
    await assert.rejects(api.testSettings(s), e => /Modell/.test(e.message) && e.message.includes("gpt-nope"));
    globalThis.fetch = async () => new Response(JSON.stringify({ error: { message: "not found" } }), { status: 404 });
    await assert.rejects(api.testSettings(s), /keine Chat-Completions.*404/);
  } finally { globalThis.fetch = realFetch; }
});

test("history tracks the responding model and hostname for each round across providers (#87)", async () => {
  const { runs, stored } = setup();
  api.saveSettings({ format: "openai", endpoint: "https://first.example/private/v1", key: "key-one", model: "alias" });
  globalThis.fetch = async () => sse([
    { model: "actual-a", choices: [{ delta: { content: "A" } }] },
    { choices: [{ finish_reason: "stop" }] },
  ]);
  const first = await until(runs, await runs.startRun({ mode: "plan", request: "Hi" }));
  assert.equal(stored[0].model, "actual-a");
  api.saveSettings({ format: "anthropic", endpoint: "https://second.example:8443", key: "key-two", model: "alias-b" });
  globalThis.fetch = async () => sse([
    { type: "message_start", message: { model: "actual-b" } },
    { type: "content_block_start", index: 0, content_block: { type: "text", text: "B" } },
    { type: "content_block_stop", index: 0 },
    { type: "message_delta", delta: { stop_reason: "end_turn" } }, { type: "message_stop" },
  ]);
  const continuation = { mode: "plan", request: "Weiter", followup: true,
    session_id: first.session_id, history_id: first.history_id };
  let receiver;
  await assert.rejects(runs.startRun(continuation), e => {
    receiver = e.receiver;
    return e.code === "provider-switch" && /second.example:8443/.test(e.message);
  });
  assert.equal(stored[0].model, "actual-a", "no provider switch without explicit consent");
  await until(runs, await runs.startRun({ ...continuation, confirmReceiver: receiver }));
  assert.equal(stored.length, 1);
  assert.equal(stored[0].model, "actual-b");
  assert.equal(stored[0].host, "second.example");
  assert.deepEqual(stored[0].events.filter(e => e.kind === "text").map(e => [e.text, e.model, e.host]),
    [["A", "actual-a", "first.example"], ["B", "actual-b", "second.example"]]);
  assert.doesNotMatch(JSON.stringify(stored), /key-one|key-two|private|8443/);
});

test("backup preserves each answer's model and host and still accepts older replies (#87)", () => {
  const events = [{ kind: "text", text: "A" }, { kind: "text", text: "B", model: "model-b", host: "second.example" }];
  const history = [{ art: "claude", id: "c1", zeit: "2026-12-21T10:00:00", events }];
  const back = unpackProject(packProject({ files: [], history, progress: emptyProgress() }), p => p);
  assert.deepEqual(back.history, history);
});

test("continuing a legacy conversation keeps the original first answer's source (#87)", async () => {
  const { runs, stored } = setup();
  stored.push({ id: "h0", kammer: "koeln", model: "original", host: "old.example", messages: [
    { role: "user", content: "Hi" }, { role: "assistant", content: "Hallo" },
  ], events: [{ kind: "user", text: "Hi" }, { kind: "text", text: "Hallo" }] });
  api.saveSettings({ format: "anthropic", endpoint: "https://new.example", key: "key", model: "new" });
  globalThis.fetch = async () => answer("Gern.");
  const continuation = { mode: "plan", request: "Weiter", followup: true,
    session_id: "s0", history_id: "h0" };
  let receiver;
  await assert.rejects(runs.startRun(continuation), e => {
    receiver = e.receiver;
    return e.code === "provider-switch";
  });
  await until(runs, await runs.startRun({ ...continuation, confirmReceiver: receiver }));
  assert.deepEqual(stored[0].events.filter(e => e.kind === "text").map(e => [e.model, e.host]),
    [["original", "old.example"], ["new", "new.example"]]);
});

test("the extra system text of a run goes out, and the answer stays as the model wrote it", async () => {
  const { runs, stored } = setup({ "doku.md": "# Plan" });
  let sent;
  const text = "Antwort\n```befunde\n[]\n```";
  globalThis.fetch = async (url, init) => { sent = JSON.parse(init.body); return answer(text); };
  const { all } = await until(runs, await runs.startRun({ mode: "review", file: "doku.md", request: "", system: "Zusatz für diesen Lauf" }));
  assert.match(JSON.stringify(sent.system), /Zusatz für diesen Lauf/);
  assert.equal(all.at(-1).text, text);
  assert.equal(stored[0].events.at(-1).text, text);
  await until(runs, await runs.startRun({ mode: "review", file: "doku.md", request: "" }));
  assert.doesNotMatch(JSON.stringify(sent), /```befunde/);
});

test("resume requires a matching session with complete context", async () => {
  const { runs, stored } = setup();
  globalThis.fetch = async () => answer("Hallo");
  const done = await until(runs, await runs.startRun({ mode: "plan", request: "Hi" }));
  const entry = stored[0];
  const saved = entry.messages;
  delete entry.messages;
  assert.equal(runs.canResume(entry), true);
  runs.clearSessions();
  assert.equal(runs.canResume(entry), false);
  await assert.rejects(runs.startRun({ mode: "plan", request: "Weiter", followup: true,
    session_id: done.session_id, history_id: done.history_id }), /nicht fortsetzen/);
  entry.messages = saved;
  assert.equal(runs.canResume(entry), true);
  await assert.rejects(runs.startRun({ mode: "plan", request: "Weiter", followup: true,
    session_id: "other", history_id: done.history_id }), /nicht fortsetzen/);
});

test("only the original live answer gets its shortened project-file receipt", async () => {
  const { runs, stored } = setup();
  const text = "ä".repeat(220000) + "\n## Zum Übernehmen in projektakte.md\n- ANGABE: Test";
  globalThis.fetch = async () => sse([
    { type: "content_block_start", index: 0, content_block: { type: "text", text: "" } },
    { type: "content_block_delta", index: 0, delta: { type: "text_delta", text } },
    { type: "content_block_stop", index: 0 }, { type: "message_stop" },
  ]);
  const done = await until(runs, await runs.startRun({ mode: "plan", request: "Hi" }));
  const live = done.all.at(-1);
  assert.equal(live.text.length, text.length);
  assert.equal(stored[0].truncated, true);
  assert.equal(runs.receipt(done.history_id, live).text.length, stored[0].events.at(-1).text.length);
  assert.equal(runs.receipt("other", live), live);
  const copy = { ...live };
  assert.equal(runs.receipt(done.history_id, copy), copy);
});

test("an endpoint that repeats the key does not get it into the page, the history or the export", async () => {
  const key = "sk-invented-0123456789";
  const hidden = value => assert.ok(!JSON.stringify(value).includes("invented"), JSON.stringify(value));
  const data = (...events) => new Response(events.map(e => `data: ${JSON.stringify(e)}\n\n`).join("") + "data: [DONE]\n\n", { status: 200 });
  const delta = content => ({ choices: [{ delta: { content } }] });
  const replies = {
    "HTTP error": () => new Response(JSON.stringify({ error: { message: `Invalid key ${key}` } }), { status: 401 }),
    "nested error": () => new Response(JSON.stringify({ detail: { header: `Bearer ${key}` } }), { status: 400 }),
    // The message is cut after 300 characters: a cut key must not stay either.
    "key at the cut": () => new Response(JSON.stringify({ message: `${"x".repeat(285)}${key}` }), { status: 500 }),
    "error in the stream": () => data(delta("Teil"), { error: { message: `Upstream refused ${key}` } }),
    "answer in pieces": () => data(delta("Dein Key ist sk-inven"), delta("ted-0123456789."), { choices: [{ delta: {}, finish_reason: "stop" }] }),
  };
  api.saveSettings({ format: "openai", endpoint: "https://proxy.example/v1", key, model: "m" });
  const real = globalThis.fetch;
  try {
    for (const [name, reply] of Object.entries(replies)) {
      globalThis.fetch = async () => reply();
      const { runs, stored } = setup();
      const { all } = await until(runs, await runs.startRun({ mode: "review", file: "", request: "x" }));
      const last = all.at(-1);
      hidden({ name, last });
      hidden(stored);
      assert.match(last.text, /\[API-Key\]|x{200}/, name);
      hidden(packProject({ files: [], progress: emptyProgress(), history: stored }));
    }
    globalThis.fetch = async () => replies["HTTP error"]();
    const refused = await api.testSettings(api.getSettings()).catch(e => e);
    assert.match(refused.message, /\[API-Key\]/);
    hidden(refused.message);
    // Local servers often take any word as key; hiding that would only garble the message.
    globalThis.fetch = async () => new Response(JSON.stringify({ error: { message: "next text" } }), { status: 400 });
    await assert.rejects(api.testSettings({ ...api.getSettings(), key: "x" }), /next text/);
  } finally { globalThis.fetch = real; }
});

test("changing only the model permits a follow-up; changing path, port or key requires consent", async () => {
  const { runs, stored } = setup({ "probe.md": "synthetic exam text" });
  api.saveSettings({ format: "openai", endpoint: "https://first.example/private/v1", key: "key-one", model: "m" });
  let calls = 0;
  globalThis.fetch = async () => { calls++; return sse([{ choices: [{ delta: { content: "OK" }, finish_reason: "stop" }] }]); };
  const initial = await until(runs, await runs.startRun({ mode: "plan", file: "probe.md", request: "Test" }));
  const req = { mode: "plan", request: "Weiter", followup: true, session_id: initial.session_id, history_id: initial.history_id };
  api.saveSettings({ format: "openai", endpoint: "https://first.example/private/v1", key: "", model: "m2" });
  await until(runs, await runs.startRun(req));
  assert.equal(calls, 2);
  for (const [endpoint, key] of [["https://first.example/other/v1", "key-one"], ["https://first.example:8443/private/v1", "key-one"], ["https://first.example/private/v1", "key-two"]]) {
    api.saveSettings({ format: "openai", endpoint, key, model: "m2" });
    await assert.rejects(runs.startRun(req), e => e.code === "provider-switch");
    assert.equal(calls, 2, "no network call before consent");
  }
  assert.equal(stored[0].messages.length, 4);
  const old = await runs.startRun(req).catch(e => e.receiver);
  api.saveSettings({ format: "openai", endpoint: "https://third.example/v1", key: "key-three", model: "m" });
  await assert.rejects(runs.startRun({ ...req, confirmReceiver: old }), e => e.code === "provider-switch");
  assert.equal(calls, 2, "a confirmation is bound to the exact access");
});

test("clearing sessions or another tab changing storage prevents delayed replies from entering the new history", async () => {
  for (const clearHere of [true, false]) {
    let generation = "old";
    const { runs, stored } = setup({}, { historyVersion: async () => generation });
    api.saveSettings({ format: "openai", endpoint: "https://first.example/v1", key: "key-one", model: "m" });
    const waiting = Promise.withResolvers();
    let signal;
    globalThis.fetch = async (_url, init) => { signal = init.signal; return waiting.promise; };
    const id = await runs.startRun({ mode: "plan", request: "test" });
    generation = "new";
    if (clearHere) runs.clearSessions();
    else await runs.runStatus(id, 0).then(snap => assert.equal(snap.invalidated, true));
    waiting.resolve(sse([{ choices: [{ delta: { content: "Old reply" }, finish_reason: "stop" }] }]));
    if (clearHere) {
      const snap = await until(runs, id);
      assert.equal(snap.invalidated, true);
      assert.equal(snap.session_id, null);
    }
    await new Promise(resolve => setImmediate(resolve));
    assert.equal(signal.aborted, true);
    assert.deepEqual(stored, []);
  }
});

test("a project replaced during request preparation cannot send its text", async () => {
  const wait = Promise.withResolvers();
  let generation = "old";
  const { runs } = setup({}, { historyVersion: async () => generation, material: () => wait.promise });
  api.saveSettings({ format: "openai", endpoint: "https://first.example/v1", key: "key-one", model: "m" });
  let calls = 0;
  globalThis.fetch = async () => { calls++; throw Error("must not send"); };
  const starting = runs.startRun({ mode: "plan", request: "test" });
  await new Promise(resolve => setImmediate(resolve));
  generation = "new";
  wait.resolve(material);
  await assert.rejects(starting, /inzwischen geändert/);
  assert.equal(calls, 0);
});

test("timeouts bound a stalled connection or response stream even without cooperative cancellation", async () => {
  api.saveSettings({ format: "openai", endpoint: "https://first.example/v1", key: "key-one", model: "m" });
  for (const stall of ["fetch", "stream"]) {
    const { runs, stored } = setup({}, { runTimeout: 10 });
    globalThis.fetch = async () => stall === "fetch" ? new Promise(() => {}) : new Response(new ReadableStream({ start() {} }));
    const done = await until(runs, await runs.startRun({ mode: "plan", request: "x" }));
    assert.equal(done.exit_code, 1, stall);
    assert.match(done.all.at(-1).text, /zu lange/);
    assert.equal(stored[0].messages, undefined);
  }
  globalThis.fetch = async () => new Promise(() => {});
  await assert.rejects(api.testSettings(api.getSettings(), 10), /zu lange/);
});

test("the material of a run holds the file of the chosen chamber and of no other", () => {
  const files = Object.entries(material.kammern).filter(([, k]) => k.anforderungen);
  assert.equal(files.length, 17);
  for (const [key, own] of files) {
    for (const mode of Object.keys(material.modes)) {
      const text = api.systemBlocks(material, mode, akteOf(key)).join("\n\n");
      assert.ok(text.includes(own.anforderungen.text), `${mode}: ${key} has its own file`);
      for (const [other, k] of files) {
        if (other === key) continue;
        assert.ok(!text.includes(k.anforderungen.text), `${mode}: ${key} gets the file of ${other}`);
        assert.ok(!text.includes(k.profil.name), `${mode}: ${key} reads the name ${k.profil.name}`);
        if (k.antragskatalog) assert.ok(!text.includes(k.antragskatalog.text), `${mode}: ${key} gets the catalogue of ${other}`);
      }
    }
  }
});

test("a chamber named in words starts nothing and changes nothing", async () => {
  api.saveSettings({ format: "openai", endpoint: "https://llm.example/v1", key: "k", model: "m" });
  let calls = 0;
  globalThis.fetch = async () => { calls++; return answer("Ok."); };
  for (const akte of [akteOf("", "FISI", "IHK zu Essen"), "Beruf: FISI, IHK zu Essen", ""]) {
    assert.throws(() => api.systemBlocks(material, "ihk", akte), /Lege zuerst Deine Kammer fest/);
    const { runs } = setup({ "projektakte.md": akte, "doku.md": "Wir gehen essen. Standort Essen." });
    await assert.rejects(runs.startRun({ mode: "ihk", file: "doku.md", request: "" }), /Lege zuerst Deine Kammer fest/);
  }
  assert.equal(calls, 0, "nothing was sent");
  const text = api.systemBlocks(material, "ihk", akteOf("koeln", "FISI", "IHK zu Essen")).join("\n\n");
  assert.ok(text.includes(material.kammern.koeln.anforderungen.text) && !text.includes(material.kammern.essen.anforderungen.text), "the key counts, not the name");
  api.clearSettings();
});
