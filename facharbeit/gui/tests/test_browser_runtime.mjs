import test from "node:test";
import assert from "node:assert/strict";
import { createPython } from "../fisi_gui/static/backend/browser.js";

test("a worker that never starts times out and releases the check queue", async () => {
  let workers = [];
  const original = globalThis.Worker;
  globalThis.Worker = class {
    constructor() { workers.push(this); }
    terminate() { this.terminated = true; }
    postMessage({ id, request }) {
      if (request.result) queueMicrotask(() => this.onmessage({ data: { id, answer: { entry: request.result } } }));
    }
  };
  try {
    const run = createPython({ loadTimeout: 10, runTimeout: 50 });
    const hung = run({});
    const next = run({ result: "next" });
    await assert.rejects(hung, /konnte nicht geladen werden/);
    assert.equal(await next, "next");
    assert.equal(workers.length, 2);
    assert.equal(workers[0].terminated, true);
  } finally { globalThis.Worker = original; }
});

test("the loading deadline is replaced by the running deadline", async () => {
  let worker;
  const original = globalThis.Worker;
  globalThis.Worker = class {
    constructor() { worker = this; }
    terminate() { this.terminated = true; }
    postMessage({ id }) { queueMicrotask(() => this.onmessage({ data: { id, running: true } })); }
  };
  try {
    const run = createPython({ loadTimeout: 1, runTimeout: 10 });
    await assert.rejects(run({}), /Prüfung hat zu lange gedauert/);
    assert.equal(worker.terminated, true);
  } finally { globalThis.Worker = original; }
});
