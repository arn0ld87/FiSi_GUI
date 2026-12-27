// The start questions and the project record: an answer is added, nothing else in the file is lost.
// Real guide and real local backend against a fake server. Run: node facharbeit/gui/tests/test_guide_record.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { readAkte, writeFeld } from "../fisi_gui/static/guide/akte.js";
import { emptyProgress } from "../fisi_gui/static/guide/progress.js";

const TEMPLATE = readFileSync(new URL("../../abschlussarbeit/templates/projektakte.md", import.meta.url), "utf-8");
const AKTE = "projektakte.md";
const KAMMERN = [{ key: "koeln", name: "IHK Köln", suchwoerter: ["köln"] }, { key: "essen", name: "IHK zu Essen", suchwoerter: ["essen"] }, { key: "allgemein", name: "ohne Kammerprofil" }];

// Just enough DOM for the form.
function el(tag) {
  const e = { tagName: String(tag).toUpperCase(), children: [], listeners: {}, dataset: {}, classList: { add() {}, remove() {}, toggle() {} }, elements: {},
    append(...c) { e.children.push(...c); }, replaceChildren(...c) { e.children = c; }, setAttribute(k, v) { e[k] = v; },
    addEventListener(k, f) { e.listeners[k] = f; }, querySelector: () => null, focus() {}, scrollIntoView() {} };
  Object.defineProperty(e, "firstChild", { get: () => e.children[0] ?? null });
  Object.defineProperty(e, "lastChild", { get: () => e.children.at(-1) ?? null });
  return e;
}
globalThis.document = { createElement: el, createElementNS: (_, tag) => el(tag), createTextNode: text => ({ textContent: text }), querySelector: () => el("div") };
globalThis.location = { hash: "#t=tok", pathname: "/", search: "" };
globalThis.history = { replaceState() {} };
const session = new Map();
globalThis.sessionStorage = { getItem: k => session.get(k) ?? null, setItem: (k, v) => session.set(k, v) };
const { createBackend } = await import("../fisi_gui/static/backend/http.js");
const { createGuide } = await import("../fisi_gui/static/guide/view.js");

const find = (node, ok) => {
  if (!node || typeof node !== "object") return null;
  if (ok(node)) return node;
  for (const c of node.children || []) { const hit = find(c, ok); if (hit) return hit; }
  return null;
};
const allText = node => (typeof node === "object" && node ? [node.textContent, ...(node.children || []).map(allText)].join(" ") : String(node ?? ""));

/** One project folder; srv.broken makes every read of a file fail, srv.akte null means there is no record. */
async function open(akte, progress = {}) {
  const srv = { akte, broken: false, writes: 0, gone: [] };
  const answer = (status, data) => ({ ok: status < 400, status, json: async () => data });
  globalThis.fetch = async (url, opts) => {
    const body = opts.body && JSON.parse(opts.body);
    if (url === "/api/state") return answer(200, { project_dir: "P" });
    if (url === "/api/files") return answer(200, { files: srv.akte === null ? [] : [AKTE] });
    if (url === "/api/guide") return answer(200, { fristen: { leipzig: {} }, checklisten: {} });
    if (url === "/api/progress") return answer(200, body ? { ok: true } : { progress: { ...emptyProgress(), ...progress }, project: "P" });
    if (url.startsWith("/api/library/doc")) return answer(200, { text: TEMPLATE });
    if (/^\/api\/(text|file|source)\?/.test(url)) {
      if (srv.broken || srv.akte === null) return answer(400, { error: "Lesefehler" });
      return answer(200, { text: srv.akte, version: srv.akte });
    }
    if (url === "/api/text") {
      if (srv.akte !== body.version) return answer(409, { error: "Konflikt", code: body.version === null ? "exists" : "changed", version: srv.akte });
      srv.akte = body.text; srv.writes += 1;
      return answer(200, { file: AKTE, version: body.text });
    }
    if (url === "/api/akte") { srv.akte = body.text; srv.writes += 1; return answer(200, { file: AKTE }); }
    throw new Error(url);
  };
  const backend = createBackend();
  await backend.state();
  const state = { files: await backend.listFiles(), info: { phases: [], profiles: { berufe: [], kammern: KAMMERN } } };
  const page = { srv, state, root: null };
  const guide = createGuide({ backend, state, mount: (_, detail) => { page.root = detail; }, go: view => srv.gone.push(view),
    refreshFiles: async () => { state.files = await backend.listFiles(); } });
  page.show = () => guide.viewIntake();
  page.plan = () => guide.planView.show(() => true);
  page.input = name => find(page.root, n => n.name === name);
  page.submit = () => find(page.root, n => n.tagName === "FORM").listeners.submit({ preventDefault() {} });
  return page;
}
const chosen = { kammerprofil: "koeln", kammer: "IHK Köln" };
const record = (facts = {}) => Object.entries({ ...chosen, ...facts }).reduce((t, [k, v]) => writeFeld(t, k, v), `${TEMPLATE}\n## Eigene Notizen\n\nWichtig\n`);

test("a record that cannot be read when saving is not replaced by the template", async () => {
  const page = await open(record({ betrieb: "Muster GmbH" }));
  await page.show();
  const before = page.srv.akte;
  page.input("thema").value = "WLAN";
  page.srv.broken = true;
  await page.submit();
  assert.equal(page.srv.akte, before);
  assert.deepEqual(page.srv.gone, [], "the form stays open");
  assert.match(allText(page.root), /Lesefehler/);
  page.srv.broken = false;
  await page.submit();
  assert.equal(page.srv.akte, writeFeld(before, "thema", "WLAN"), "the second try saves the answer and nothing else");
});

test("a record that cannot be read when opening shows the reason, not an empty form", async () => {
  const page = await open(record({ betrieb: "Muster GmbH" }));
  page.srv.broken = true;
  await page.show();
  assert.equal(find(page.root, n => n.tagName === "FORM"), null);
  assert.match(allText(page.root), /Lesefehler/);
});

test("answers the learner did not touch keep what is in the file", async () => {
  const page = await open(record({ betrieb: "Muster GmbH", abgabe: "Mitte Mai", beruf: "Unbekannter Beruf" }));
  await page.show();
  page.srv.akte = writeFeld(page.srv.akte, "betrieb", "Beispiel AG");   // Claude Code wrote it while the form was open
  page.input("thema").value = "WLAN";
  await page.submit();
  const facts = readAkte(page.srv.akte);
  assert.equal(facts.thema.wert, "WLAN");
  assert.equal(facts.betrieb.wert, "Beispiel AG");
  assert.equal(facts.abgabe.wert, "Mitte Mai", "a date the form cannot show");
  assert.equal(facts.beruf.wert, "Unbekannter Beruf", "a profession the list does not have");
  assert.match(page.srv.akte, /Wichtig/);
  page.input("thema").value = "";
  await page.show();
  page.input("thema").value = "";
  await page.submit();
  assert.equal(readAkte(page.srv.akte).thema.wert, "", "clearing an answer still works");
});

test("a record created or deleted while the form was open", async () => {
  const made = await open(null);
  await made.show();
  made.srv.akte = record({ betrieb: "Muster GmbH" });
  made.input("thema").value = "WLAN";
  made.input("kammerprofil").value = "koeln";
  await made.submit();
  assert.match(made.srv.akte, /Wichtig/);
  assert.equal(readAkte(made.srv.akte).betrieb.wert, "Muster GmbH");
  assert.equal(readAkte(made.srv.akte).thema.wert, "WLAN");

  const deleted = await open(record({ betrieb: "Muster GmbH" }));
  await deleted.show();
  deleted.srv.akte = null;
  await deleted.submit();
  assert.equal(deleted.srv.akte, Object.entries({ ...chosen, betrieb: "Muster GmbH" }).reduce((t, [k, v]) => writeFeld(t, k, v), TEMPLATE), "a new record gets every answer of the form");
});

test("without a record the answers go into a copy of the template", async () => {
  const page = await open(null);
  await page.show();
  page.input("kammerprofil").value = "koeln";
  await page.submit();
  assert.equal(page.srv.akte, writeFeld(writeFeld(TEMPLATE, "kammerprofil", "koeln"), "kammer", "IHK Köln"));
  assert.deepEqual(page.srv.gone, ["plan"]);
});

test("a finding of the AI without a quote does not claim that its place got lost", async () => {
  const finding = { id: "1", datei: AKTE, modus: "review", kapitel: "", zitat: "", befund: "Kundendokumentation fehlt", hinweis: "Ergänzen", prioritaet: "hoch", status: "offen" };
  const lost = /Textstelle nicht mehr eindeutig auffindbar/, noJump = /keinen Sprung/;
  const shown = async ki => { const page = await open(record(), { gestartet: true, ki: [ki] }); await page.plan(); return allText(page.root); };
  const text = await shown(finding);
  assert.match(text, /Kundendokumentation fehlt/);
  assert.doesNotMatch(text, lost);
  assert.doesNotMatch(await shown({ ...finding, datei: "doku.pdf" }), noJump);
  assert.match(await shown({ ...finding, zitat: "Steht nicht mehr da" }), lost);
  assert.match(await shown({ ...finding, datei: "doku.pdf", zitat: "Summe" }), noJump);
});

test("the chamber has to be set by hand: nothing is preselected and nothing is saved without it", async () => {
  for (const akte of [null, writeFeld(TEMPLATE, "kammer", "IHK Köln")]) {
    const page = await open(akte);
    await page.show();
    assert.equal(page.input("kammerprofil").value, "", "a name in the file is not a choice");
    assert.equal(find(page.root, n => n.textContent === "Überspringen"), null);
    await page.submit();
    assert.equal(page.srv.akte, akte);
    assert.deepEqual(page.srv.gone, []);
    assert.match(allText(page.root), /Lege zuerst Deine Kammer fest/);
  }
});

test("the name follows the choice, words of the learner stay, and a change says what older reports were based on", async () => {
  const page = await open(record());
  await page.show();
  const choice = page.input("kammerprofil");
  assert.doesNotMatch(allText(page.root), /Bisherige Berichte/);
  choice.value = "essen";
  choice.listeners.change();
  assert.match(allText(page.root), /Bisherige Berichte, Gespräche und KI-Befunde galten für: IHK Köln/);
  await page.submit();
  let facts = readAkte(page.srv.akte);
  assert.deepEqual([facts.kammerprofil.wert, facts.kammer.wert], ["essen", "IHK zu Essen"]);

  const school = await open(record({ kammer: "Berufsschule 7" }));
  await school.show();
  school.input("kammerprofil").value = "essen";
  await school.submit();
  facts = readAkte(school.srv.akte);
  assert.deepEqual([facts.kammerprofil.wert, facts.kammer.wert], ["essen", "Berufsschule 7"]);
});

test("the plan asks for a missing chamber and reports a contradiction, it changes neither", async () => {
  const shown = async akte => { const page = await open(akte, { gestartet: true }); await page.plan(); assert.equal(page.srv.akte, akte); return allText(page.root); };
  assert.match(await shown(record({ kammerprofil: "", kammer: "IHK Köln" })), /Lege zuerst Deine Kammer fest[\s\S]*IHK Köln/);
  assert.match(await shown(record({ kammer: "IHK Essen" })), /steht als zuständige Stelle „IHK Essen“, festgelegt ist aber: IHK Köln/);
  assert.doesNotMatch(await shown(`${record()}\nDie Server stehen in Essen.\n`), /Lege zuerst|festgelegt ist aber/);
});
