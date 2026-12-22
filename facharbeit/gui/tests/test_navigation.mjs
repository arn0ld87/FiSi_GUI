// Navigation between views: leaving, overtaken clicks, late answers; and which views each backend offers.
// Run: node facharbeit/gui/tests/test_navigation.mjs
import assert from "node:assert/strict";
import { createNavigation } from "../fisi_gui/static/navigation.js";
import { createViews } from "../fisi_gui/static/views.js";

const tests = [];
const test = (name, fn) => tests.push([name, fn]);
const gate = () => { let open; const p = new Promise(r => { open = r; }); return { p, open }; };
const settle = () => new Promise(r => setTimeout(r, 0));

/** Navigation over views a, b, c; records what was entered and keeps the isOpen of each drawing. */
function setup(extra = {}) {
  const all = Object.fromEntries(["a", "b", "c"].map(view => [view, { view, ...extra[view] }]));
  const entered = [], isOpen = [];
  const nav = createNavigation({ find: key => all[key] || all.a, enter: (t, open) => { entered.push(t.view); isOpen.push(open); } });
  return { nav, entered, isOpen };
}

test("a view without leave gives way at once", () => {
  const { nav, entered } = setup();
  nav.go("a"); nav.go("b");
  assert.deepEqual(entered, ["a", "b"]);
});

test("a view that must not be left stays open and may still draw", async () => {
  const { nav, entered, isOpen } = setup({ a: { leave: async () => false } });
  nav.go("a"); nav.go("b");
  await settle();
  assert.deepEqual(entered, ["a"]);
  assert.equal(isOpen[0](), true);
});

test("two clicks while leaving: only the newest view opens", async () => {
  const g = gate();
  const { nav, entered } = setup({ a: { leave: () => g.p } });
  nav.go("a"); nav.go("b"); nav.go("c");
  g.open(true);
  await settle();
  assert.deepEqual(entered, ["a", "c"]);
});

test("opening the open view again, or redrawing it, does not leave it", () => {
  const { nav, entered } = setup({ a: { leave: () => { throw new Error("left"); } } });
  nav.go("a"); nav.go("a"); nav.redraw();
  assert.deepEqual(entered, ["a", "a", "a"]);
});

test("only the newest drawing is open, also when the same view is drawn twice", () => {
  const { nav, isOpen } = setup();
  nav.go("a"); nav.go("a"); nav.go("b");
  assert.deepEqual(isOpen.map(f => f()), [false, false, true]);
});

test("the list drops what the backend does not offer and keeps the order", () => {
  const list = (can, guide) => createViews({ backend: { can, texts: {} }, state: { selected: {} }, guide, historyView: { view: "history" } }).map(v => v.view);
  assert.deepEqual(list({ write: true }, { planView: { view: "plan" } }),
    ["plan", "antrag-form", "write", "calc", "templates", "library", "history", "setup"]);
  assert.deepEqual(list({ projectFolder: true }, null), ["templates", "library", "history", "setup"]);   // one of the two under setup
});

let failed = 0;
for (const [name, fn] of tests) {
  try { await fn(); console.log("ok   ", name); }
  catch (e) { failed += 1; console.error("FAIL ", name, "\n", e.message); }
}
console.log(`${tests.length - failed} of ${tests.length} passed`);
process.exit(failed ? 1 : 0);
