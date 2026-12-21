// Included only in the simulator probe. Compare the entire report except its local path.
document.body.replaceChildren();
const status = document.body.appendChild(document.createElement("pre"));
status.textContent = "Starte Python …";
const start = performance.now();
try {
  const worker = new Worker("./backend/worker.js", { type: "module" });
  worker.onerror = e => { status.textContent = "Worker: " + e.message; };
  worker.onmessage = ({ data }) => {
    if (data.running) return;
    const report = data.answer?.entry?.result?.report;
    if (!report) {
      status.textContent = JSON.stringify(data).match(/.{1,36}/g).join("\n");
      return;
    }
    delete report.datei;
    delete fixture.expected.datei;
    const same = JSON.stringify(report) === JSON.stringify(fixture.expected);
    status.textContent = (same ? "OK" : "Abweichung") + " · " + Math.round(performance.now() - start) + " ms";
    worker.terminate();
  };
  worker.postMessage({ id: 1, request: fixture.request });
} catch (e) {
  status.textContent = String(e);
}
