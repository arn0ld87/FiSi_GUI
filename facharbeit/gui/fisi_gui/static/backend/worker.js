// Web worker: Python runs here, so the page stays usable during a check.
import { loadPyodide } from "../pyodide/pyodide.mjs";
import { startPython } from "./pyrun.js";

const url = path => new URL(path, import.meta.url).href;

async function boot() {
  const res = await fetch(url("../skill/python.zip"));
  if (!res.ok) throw new Error(`python.zip: HTTP ${res.status}`);
  return startPython(loadPyodide, url("../pyodide/"), await res.arrayBuffer());
}

let ready;
self.onmessage = async ({ data: { id, request } }) => {
  let run;
  try {
    ready ??= boot();
    run = await ready;
  } catch (e) {
    ready = undefined;
    self.postMessage({ id, failed: "load", detail: String(e) });
    return;
  }
  self.postMessage({ id, running: true });
  try { self.postMessage({ id, answer: run(request) }); }
  catch (e) { self.postMessage({ id, failed: "run", detail: String(e) }); }
};
