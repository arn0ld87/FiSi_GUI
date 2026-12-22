// Clock of the oral exam practice. Run: node --test facharbeit/gui/tests/test_clock.mjs
import assert from "node:assert/strict";
import test from "node:test";
import { clockText, clockTime, createTimer } from "../fisi_gui/static/clock.js";

test("only answering time counts, per question and in total", () => {
  let t = 0;
  const timer = createTimer(() => t);
  assert.deepEqual(timer.read(), { total: 0, turn: 0, running: false });
  timer.question(); t += 40_000; timer.pause();
  t += 30_000;                                   // the AI writes
  assert.deepEqual(timer.read(), { total: 40_000, turn: 40_000, running: false });
  timer.question(); t += 5_000;
  assert.deepEqual(timer.read(), { total: 45_000, turn: 5_000, running: true });
  timer.pause(); timer.pause();
  assert.equal(timer.read().total, 45_000);
  timer.reset();
  assert.equal(timer.read().total, 0);
});

test("a system clock set back does not count negative time", () => {
  let t = 100_000;
  const timer = createTimer(() => t);
  timer.question(); t = 0;
  assert.equal(timer.read().total, 0);
  timer.pause();
  assert.equal(timer.read().total, 0);
});

test("text changes after 15 minutes and never promises a result", () => {
  assert.equal(clockTime(0), "0:00");
  assert.equal(clockTime(605_999), "10:05");
  assert.match(clockText({ total: 60_000, turn: 1_000 }), /1:00, diese Frage 0:01/);
  const late = clockText({ total: 900_000, turn: 0 });
  assert.match(late, /Auswertung/);
  assert.doesNotMatch(late, /bestanden|Note/);
});
