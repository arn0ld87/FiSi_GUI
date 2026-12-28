// Backend of the local version: the Python server on 127.0.0.1.
import { FileChangedError, FileExistsError } from "./backend.js";
import { cleanProgress } from "../guide/progress.js";

// Token comes in the URL fragment (never sent to the server in requests or logs).
function readToken() {
  const m = location.hash.match(/t=([\w-]+)/);
  if (m) { sessionStorage.setItem("fisi-token", m[1]); history.replaceState(null, "", location.pathname + location.search); }
  return sessionStorage.getItem("fisi-token") || "";
}

/** @returns {import("./backend.js").Backend} */
export function createBackend() {
  const token = readToken();

  async function api(path, body) {
    if (!token) throw new Error("Der Zugang fehlt. Öffne die Adresse, die das Startfenster anzeigt (sie endet auf #t=…).");
    const opts = { headers: { "X-Fisi-Token": token } };
    if (body !== undefined) {
      opts.method = "POST";
      opts.headers["Content-Type"] = "application/json";
      opts.body = JSON.stringify(body);
    }
    let res;
    try { res = await fetch(path, opts); }
    catch { throw new Error("Der lokale Server antwortet nicht. Läuft das Startfenster noch?"); }
    const data = await res.json().catch(() => ({ error: `HTTP ${res.status}` }));
    if (!res.ok) throw Object.assign(new Error(data.error || `HTTP ${res.status}`), { data });
    return data;
  }
  const q = encodeURIComponent;
  let progressProject = "";   // the project the last loaded progress belongs to; a save names it, so the server can refuse a stale one

  // The project folder is shared with Claude Code and other editors. A save names the project this page shows
  // and the version of the file it is based on; the server writes only if both still hold.
  let project = "";
  const versions = new Map();
  const showing = info => { if (info.project_dir !== project) versions.clear(); project = info.project_dir; return info; };

  return {
    can: { ai: true, projectFolder: true, guide: true, write: true, actions: ["check_antrag", "check_doc", "check_pdf", "wirtschaftlichkeit", "export"] },
    texts: {
      aiName: "Claude",
      aiSubject: "Claude",
      project: "Projektordner",
      setup: "Einrichtung",
      setupSub: "Projektordner, gefundene Werkzeuge und Profile",
      noFiles: "Keine Dokumente im Projektordner",
      runsWhere: "Läuft auf Deinem Rechner, ohne KI und ohne Netz.",
      templateLede: "Vorlage aus dem Skill. Du arbeitest immer in einer Kopie in Deinem Projektordner; das Original bleibt unverändert.",
      templateHint: "Unterordner sind möglich, wenn es sie schon gibt: anlagen/testprotokoll.md",
      templateCopy: "In den Projektordner kopieren",
      templateDone: "Sie ist oben als Datei gewählt. Die Platzhalter füllst Du unter „Schreiben“, in Deinem eigenen Editor oder mit „Abschnitt schreiben“.",
      historyWhere: "Jede Prüfung und jedes Gespräch mit Claude wird im Projektordner abgelegt (Ordner .fisi-verlauf) und steht nach einem Neustart wieder hier.",
    },
    state: async () => showing(await api("/api/state")),
    listFiles: async () => (await api("/api/files")).files,
    readFile: path => api(`/api/file?path=${q(path)}`),
    library: () => api("/api/library"),
    libraryDoc: (kind, name) => api(`/api/library/doc?kind=${q(kind)}&name=${q(name)}`),
    copyTemplate: async (name, target) => (await api("/api/template/copy", { name, target })).file,
    runScript: (action, params) => api("/api/script", { action, params }),
    exportPlan: (params, kammer) => api("/api/export/plan", { params, kammer }),
    openPdf: path => api("/api/export/open", { path }),
    history: async () => (await api("/api/history")).entries,
    historyEntry: id => api(`/api/history/${q(id)}`),
    clearHistory: async () => { await api("/api/history/clear", {}); },
    setProject: async path => showing(await api("/api/project", { path })),
    prompts: () => api("/api/prompts"),
    startRun: async request => (await api("/api/claude", request)).job,
    checkMmdc: () => api("/api/tools/mmdc"),
    claudeStatus: () => api("/api/claude/status"),
    async runStatus(id, since) {
      const snap = await api(`/api/job/${q(id)}?since=${since}`);
      snap.events = snap.events.filter(event => event.kind !== "session");
      if (snap.done && snap.exit_code) snap.events.push({ kind: "log", text: `Claude Code beendet mit Exit-Code ${snap.exit_code}.` });
      return snap;
    },
    cancelRun: async id => { await api(`/api/job/${q(id)}/cancel`, {}); },
    // Guide: progress lives in the project folder (.fisi-verlauf/fortschritt.json); facts go to projektakte.md through saveFile.
    guide: () => api("/api/guide"),
    progress: async () => {
      const res = await api("/api/progress");
      progressProject = res.project || "";
      return cleanProgress(res.progress);
    },
    saveProgress: async progress => {
      const res = await api("/api/progress", { progress, project: progressProject });
      // Never drop a save silently: the server refuses one that was made for another project.
      if (res.stale) throw new Error("Nicht gespeichert: Der Projektordner wurde inzwischen gewechselt.");
    },
    fileText: async path => (await api(`/api/source?path=${q(path)}&text=1`)).text || "",
    checkState: path => api(`/api/source?path=${q(path)}`),
    openText: async path => {
      const { text, version } = await api(`/api/text?path=${q(path)}`);
      versions.set(path, version);
      return text;
    },
    saveFile: async (path, text, replace = true, version = replace ? versions.get(path) ?? null : null) => {
      let saved;
      try { saved = await api("/api/text", { path, text, version, project }); }
      catch (e) {
        if (!e.data?.code) throw e;
        if (replace) throw new FileChangedError(e.message, e.data.version);
        versions.set(path, e.data.version);   // the caller asks first; "replace" then means this version
        throw new FileExistsError(e.message);
      }
      versions.set(path, saved.version);
      return saved.file;
    },
    // Unsaved text and calculators: same scripts, no history entry.
    calculate: (params, csv) => api("/api/draft", { action: "wirtschaftlichkeit", params, text: csv }),
    checkText: (action, text, profile = {}) => api("/api/draft", { action, text,
      params: { kammer: profile.kammer || "", ...(action === "check_antrag" ? { beruf: profile.beruf || "" } : {}) } }),
    antragFields: () => api("/api/antrag"),
  };
}
