import assert from "node:assert/strict";
import test from "node:test";
import { packProject, unpackProject, emptyProgress } from "../fisi_gui/static/guide/progress.js";

const entry = (id, stdout = id) => ({ id, zeit: "2026-12-25T01:00:00", art: "script", key: "check_doc", result: { stdout } });
const transfer = history => unpackProject(packProject({ files: [], history, progress: emptyProgress() }), p => p);

test("entries beyond the history limit are counted before the project can be replaced", () => {
  const h = Array.from({ length: 205 }, (_, i) => entry(String(i)));
  const result = transfer(h);
  assert.equal(result.history.length, 200);
  assert.equal(result.history[0].id, "5");
  assert.equal(result.skipped, 5);
});
test("conflicting duplicate history IDs are counted, exact duplicates do not lose information", () => {
  const original = entry("a", "vorher");
  assert.equal(transfer([original, original]).skipped, 0);
  const result = transfer([original, entry("a", "nachher")]);
  assert.equal(result.skipped, 1);
  assert.equal(result.history[0].result.stdout, "nachher");
});
