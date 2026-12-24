import test from "node:test";
import assert from "node:assert/strict";
import { createConversations } from "../fisi_gui/static/conversation.js";

function setup(overrides = {}, prompt = async req => `Prompt für ${req.mode}`) {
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
    busy: n => { balance += n; }, refresh() {},
  });
  const pane = () => make({
    events: batch => events.push(...batch), error: e => errors.push(e.message),
    reset: () => { events.length = 0; }, blocked: () => { blocked++; }, state: (...args) => states.push(args),
  });
  return { pane, calls, events, states, errors, reviews, balance: () => balance, blocked: () => blocked, switchProject: () => project++ };
}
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
  const t = setup({ runStatus: async () => ({ events: [], done: true, review: {} }) });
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
