import test from "node:test";
import assert from "node:assert/strict";
import { createConversations } from "../fisi_gui/static/conversation.js";

function setup(overrides = {}, prompt = async req => `Prompt für ${req.mode}`, options = {}) {
  const calls = [], events = [], errors = [], states = [], reviews = [];
  let balance = 0, project = 1, blocked = 0;
  const backend = {
    startRun: async req => { calls.push(req); return "job"; },
    runStatus: async () => ({ done: true, events: [], next: 0 }),
    cancelRun: async id => calls.push(id),
    ...overrides,
  };
  const make = createConversations(backend, {
    prompt, epoch: () => project, review: data => reviews.push(data), delay: async () => {},
    busy: n => { balance += n; }, refresh() {}, ...options,
  });
  const pane = () => make({
    events: batch => events.push(...batch), error: e => errors.push(e.message),
    reset: () => { events.length = 0; }, blocked: () => { blocked++; }, state: (...args) => states.push(args),
  });
  return { pane, calls, events, states, errors, reviews, balance: () => balance, blocked: () => blocked, switchProject: () => project++ };
}
const ROW = { kapitel: "Plan", zitat: "Kosten", zeile: 2, befund: "Einheit fehlt", hinweis: "Einheit ergänzen", prioritaet: "mittel" };
const FOUND = { kind: "text", text: "Antwort\n```befunde\n" + JSON.stringify([ROW]) + "\n```" };
const RUN = { mode: "review", file: "doku.md", permission: "read" };
const tick = () => new Promise(resolve => setImmediate(resolve));

test("poll advances the cursor, preserves the last answer and resumes the same entry", async () => {
  const answer = { kind: "text", text: "Antwort" };
  const t = setup({ runStatus: async (_, since) => since === 0
    ? { next: 1, events: [answer], history_id: "h", session_id: "s" }
    : { next: 1, events: [], done: true } });
  const chat = t.pane();
  await chat.start({ mode: "plan" }, "Frage");
  await tick();
  assert.deepEqual(t.events, [{ kind: "user", text: "Frage" }, answer]);
  assert.deepEqual(t.states.at(-1), [false, "s", "h", answer]);
  assert.deepEqual(t.calls[0], { mode: "plan", prompt: "Prompt für plan" });
  await chat.followup({ request: "Weiter" });
  await tick();
  assert.deepEqual(t.calls[1], { request: "Weiter", followup: true, history_id: "h", session_id: "s" });
  assert.equal(t.balance(), 0);
});

test("only the owner can cancel, and a pending start blocks other panes", async () => {
  const start = Promise.withResolvers(), status = Promise.withResolvers();
  const t = setup({ startRun: () => start.promise, runStatus: () => status.promise });
  const chat = t.pane(), other = t.pane();
  const pending = chat.start({}, "Frage");
  assert.equal(await other.start({}, "Zweite"), false);
  assert.equal(t.blocked(), 1);
  start.resolve("job");
  await pending;
  await other.cancel();
  assert.deepEqual(t.calls, []);
  await chat.cancel();
  await chat.cancel();
  assert.deepEqual(t.calls, ["job"]);
  status.resolve({ done: true, events: [{ kind: "text", text: "Teil" }] });
  await tick();
  assert.equal(t.states.at(-1)[3], null);
  assert.equal(t.balance(), 0);
});

test("a prompt that cannot be built is shown and starts nothing", async () => {
  const t = setup({}, async () => { throw new Error("Wähle für die Folien eine andere Datei."); });
  const chat = t.pane();
  assert.equal(await chat.start({ mode: "praesentation" }, "Los"), false);
  assert.deepEqual(t.errors, ["Wähle für die Folien eine andere Datei."]);
  assert.deepEqual(t.calls, []);
  assert.equal(t.balance(), 0);
});

test("start and poll failures both release the run", async () => {
  let first = true;
  const t = setup({ startRun: async () => {
    if (first) { first = false; throw new Error("Start"); }
    return "job";
  }, runStatus: async () => { throw new Error("Abfrage"); } });
  const chat = t.pane();
  assert.equal(await chat.start({}, ""), false);
  assert.equal(await chat.start({}, ""), true);
  await tick();
  assert.deepEqual(t.errors, ["Start", "Abfrage"]);
  assert.equal(t.balance(), 0);
});

test("loaded sessions respect missing context and reviews stay in their project", async () => {
  const t = setup({ runStatus: async () => ({ events: [FOUND], done: true, exit_code: 0 }) });
  const chat = t.pane();
  const entry = { session_id: "s", id: "h", events: [] };
  chat.load({ ...entry, canResume: false });
  assert.equal(await chat.followup({ request: "Nein" }), false);
  chat.load(entry);
  const started = chat.followup({ request: "Ja" });
  t.switchProject();
  await started;
  await tick();
  assert.equal(t.calls[0].history_id, "h");
  assert.deepEqual(t.reviews, []);
});

test("a review asks for findings and reads them from the answer, the same for both backends", async () => {
  // Claude Code ends with a result event that repeats the answer; the web version ends with the text itself.
  for (const events of [[FOUND], [FOUND, { kind: "result", is_error: false, text: FOUND.text }]]) {
    const t = setup({ runStatus: async () => ({ events, done: true, exit_code: 0 }) });
    await t.pane().start(RUN, "Los");
    await tick();
    assert.match(t.calls[0].system, /```befunde/);
    assert.deepEqual(t.reviews, [{ mode: "review", file: "doku.md", rows: [ROW] }]);
  }
});

test("an answer in another format is reported as unreadable", async () => {
  const t = setup({ runStatus: async () => ({ events: [{ kind: "text", text: "Alles gut" }], done: true, exit_code: 0 }) });
  await t.pane().start(RUN, "Los");
  await tick();
  assert.deepEqual(t.reviews, [{ mode: "review", file: "doku.md", rows: null }]);
});

test("no findings from follow-ups, failed runs and runs that may change files", async () => {
  const done = { events: [FOUND], done: true, exit_code: 0, session_id: "s" };
  const cases = [
    [{ ...RUN, file: "" }, done], [{ ...RUN, permission: "edit" }, done], [{ ...RUN, mode: "plan" }, done],
    [RUN, done, { unrestricted: () => true }],
    [RUN, { ...done, exit_code: 1 }], [RUN, { ...done, events: [FOUND, { kind: "result", is_error: true, text: "Limit" }] }],
  ];
  for (const [payload, snap, options] of cases) {
    const t = setup({ runStatus: async () => snap }, undefined, options);
    await t.pane().start(payload, "Los");
    await tick();
    assert.deepEqual(t.reviews, [], JSON.stringify([payload, snap]));
    if (snap === done) assert.equal("system" in t.calls[0], false);
  }
  const t = setup({ runStatus: async () => done });
  const chat = t.pane();
  await chat.start({ ...RUN, file: "" }, "Los");
  await tick();
  await chat.followup({ ...RUN, request: "Weiter" });
  await tick();
  assert.equal("system" in t.calls[1], false);
  assert.deepEqual(t.reviews, []);
});

test("follow-up to a changed KI access is not retried until the learner confirms the recipient", async () => {
  for (const approved of [false, true]) {
    const confirmations = [];
    const t = setup({
      startRun: async req => {
        t.calls.push(req);
        if (!req.confirmReceiver) throw Object.assign(new Error("Send previous project text?"), { code: "provider-switch", receiver: "opaque" });
        return "job";
      },
    }, undefined, { confirmProviderSwitch: message => { confirmations.push(message); return approved; } });
    const chat = t.pane();
    chat.load({ session_id: "s", id: "h", events: [] });
    assert.equal(await chat.followup({ request: "Weiter" }), approved);
    await tick();
    assert.deepEqual(confirmations, ["Send previous project text?"]);
    assert.equal(t.calls.length, approved ? 2 : 1);
    if (approved) assert.equal(t.calls[1].confirmReceiver, "opaque");
    assert.equal(t.balance(), 0);
  }
});
