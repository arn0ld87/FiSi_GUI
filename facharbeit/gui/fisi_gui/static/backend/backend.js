// The one interface between the UI and everything behind it. The UI asks a backend
// what it can do (`can`) and how to put it (`texts`), never which backend it is.

/**
 * @typedef {Object} Capabilities
 * @property {boolean} ai             runs with Claude (prompts, startRun, runStatus, cancelRun)
 * @property {boolean} projectFolder  project is a folder on disk (setProject); otherwise files are added to the browser
 * @property {boolean} guide          plan, next step and tasks (guide, progress, exportProject …)
 * @property {boolean} [write]        writes files and calculates live (saveFile, calculate): calculators and editor
 * @property {string[]} actions       local actions runScript accepts
 */

/**
 * @typedef {Object} Texts
 * @property {string} project        label of the place where the files live
 * @property {string} setup          name of the view that manages this place
 * @property {string} setupSub
 * @property {string} noFiles        first option of the file list when it is empty
 * @property {string} runsWhere      line above every local check
 * @property {string} templateLede
 * @property {string} templateHint
 * @property {string} templateCopy   label of the copy button
 * @property {string} templateDone   what to do with the copy
 * @property {string} historyWhere
 */

/**
 * @typedef {Object} FilePreview
 * @property {string} path
 * @property {number} size
 * @property {string} suffix
 * @property {string|null} text       null for formats without a preview
 * @property {boolean} truncated
 */

/**
 * Result of a local action, the same for every backend (see API.md).
 * @typedef {Object} ScriptResult
 * @property {string} action
 * @property {string[]} cmd
 * @property {Object<string,string>} env
 * @property {number} exit_code
 * @property {string} meaning
 * @property {{text: string, sub: string}|null} [warning]  written, but not as intended (diagrams left as code)
 * @property {string} not_checked
 * @property {string} stdout
 * @property {string} stderr
 * @property {Object|null} report
 * @property {string} [history_id]
 */

/**
 * Session ids travel on the snapshot. Text events with the same block replace earlier snapshots.
 * @typedef {{kind:"user"|"tool"|"log"|"error", text:string} |
 *   {kind:"text", text:string, block?:string, partial?:boolean, model?:string, host?:string, akteSaved?:boolean} |
 *   {kind:"result", text:string, is_error:boolean, duration_ms?:number|null, cost_usd?:number|null, denials?:string[],
 *     denied_export?:{file:string, params:Object}}} RunEvent
 * @typedef {{events:RunEvent[], next:number, done:boolean, session_id?:string|null, history_id?:string|null,
 *   exit_code?:number|null}} RunSnapshot
 */

/**
 * Commands of the modes and the names of the roles, as modes.prompt_material() writes them.
 * @typedef {{commands: Object<string,string>, rollen: Object<string,string>, ausschuss: Object<string,string>}} Prompts
 */

/**
 * Every method rejects with an Error whose message can be shown to the user.
 * @typedef {Object} Backend
 * @property {Capabilities} can
 * @property {Texts} texts
 * @property {() => Promise<Object>} state
 * @property {() => Promise<string[]>} listFiles
 * @property {(path: string) => Promise<FilePreview>} readFile
 * @property {() => Promise<Object>} library
 * @property {(kind: string, name: string) => Promise<{text: string}>} libraryDoc
 * @property {(name: string, target: string) => Promise<string>} copyTemplate  path of the copy; never overwrites
 * @property {(action: string, params: Object, onstatus?: (text: string) => void) => Promise<ScriptResult>} runScript
 * @property {(params: Object, kammer: string) => Promise<Object>} [exportPlan]  parts, target and state of an export; only with the action export
 * @property {(path: string) => Promise<Object>} [openPdf]  shows a PDF of the project in the viewer of the computer
 * @property {(params: Object, csv?: string) => Promise<ScriptResult>} [calculate]  wirtschaftlichkeit without a history entry
 * @property {(action: string, text: string, profile?: {beruf?: string, kammer?: string}) => Promise<ScriptResult>} [checkText]  check_antrag/check_doc on unsaved text, no history entry; profile: keys from guide/profil.js
 * @property {(path: string, text: string, replace?: boolean, version?: string|null) => Promise<string>} [saveFile]  creates or replaces a text file; returns its path. replace=false: FileExistsError if the name is taken.
 *           FileChangedError if the file is not the one openText() returned; a fourth argument, the version of that error, replaces it anyway
 * @property {(path: string) => Promise<string>} [openText]                    only with can.write; whole text of a file that is going to be saved again
 * @property {(id: string|null, answer: Object, text: string) => Promise<void>} [saveAkteAnswer]  confirmed transfer from an AI answer
 * @property {() => Promise<Object>} [antragFields]  fields of the guided application form; only with can.write
 * @property {() => Promise<Object[]>} history
 * @property {(id: string) => Promise<Object>} historyEntry
 * @property {() => Promise<void>} clearHistory
 * @property {(path: string) => Promise<Object>} [setProject]                  only with can.projectFolder
 * @property {(file: File|{name: string, text: string}, replace?: boolean, onstatus?: Function) => Promise<{path: string, notes: string[]}>} [addFile]  only without
 * @property {(path: string) => Promise<{hash: string,rules: string}>} [checkState] snapshot digest and effective rule version, rejects if unavailable
 * @property {(path: string) => Promise<string>} [fileText]                    text for reading
 * @property {(path: string) => Promise<void>} [removeFile]                    only without can.projectFolder
 * @property {() => Promise<void>} [clearProject]                              only without can.projectFolder
 * @property {() => Promise<Object>} [guide]                                   only with can.guide; checklists and deadlines of the skill
 * @property {() => Promise<Object>} [progress]                                only with can.guide
 * @property {(progress: Object) => Promise<void>} [saveProgress]              only with can.guide
 * @property {() => Promise<string>} [exportProject]                           only with can.guide; files, progress and history as one text
 * @property {(file: File, replace?: boolean, acceptSkipped?: boolean) => Promise<void>} [importProject] only with can.guide; replaces everything or nothing; throws SkippedEntriesError if entries would be dropped and acceptSkipped is not set
 * @property {() => Promise<Prompts>} [prompts]                             only with can.ai; what runs/prompt.js builds the prompt from
 * @property {(request: Object) => Promise<string>} [outgoingNote]             only if the page itself sends to the AI host; which files go where, "" if AI is not set up
 * @property {(request: Object) => Promise<string>} [startRun]                 only with can.ai; id of the run. A new run brings its finished `prompt` and maybe `system` (extra system text), a follow-up only `request`
 * @property {(id: string, since: number) => Promise<RunSnapshot>} [runStatus]      only with can.ai
 * @property {(id: string) => Promise<void>} [cancelRun]                       only with can.ai
 * @property {() => Promise<{connected: boolean, via?: string, reason?: string, expires?: string, protection?: {system: boolean, text: string}}>} [claudeStatus]
 *           local version only; login check without a paid request
 * @property {() => Promise<{ok: boolean|null, reason: string}>} [checkMmdc]
 *           local version only; draws a test diagram (takes seconds), ok null if nothing could be tried
 */

const MODULES = { http: "./http.js", browser: "./browser.js" };

/** @returns {Promise<Backend>} the backend the page was delivered with */
export async function loadBackend() {
  const name = document.querySelector('meta[name="fisi-backend"]')?.content;
  return (await import(MODULES[name] || MODULES.http)).createBackend();
}

/** Error the UI can react to: the file is already there. */
export class FileExistsError extends Error {}
/** Someone else changed the file since it was opened. Nothing was saved; `version` is what is there now (null: deleted). */
export class FileChangedError extends Error {
  constructor(message, version) { super(message); this.version = version; }
}
/** An imported project holds history entries that cannot be taken over; `count` of them. Thrown before anything is replaced. */
export class ProjectChangedError extends Error {
  constructor() { super("Das Projekt wurde inzwischen in einem anderen Fenster ersetzt oder gelöscht. Nicht gespeichert. Kopiere gegebenenfalls Deinen Text, bevor Du die Seite neu lädst."); }
}
export class SkippedEntriesError extends Error {
  constructor(count) {
    super(`Die Projektdatei enthält ${count} ${count === 1 ? "Verlaufseintrag" : "Verlaufseinträge"}, ${count === 1 ? "den" : "die"} diese Oberfläche nicht übernehmen kann (unlesbar, widersprüchlich oder über der Verlaufsgrenze). ${count === 1 ? "Er würde" : "Sie würden"} nicht übernommen.`);
    this.count = count;
  }
}

// The catalogue reduced to what this backend can run; phases left without a tool disappear.
export function offered(info, can) {
  const actions = info.actions.filter(a => can.actions.includes(a.key));
  const modes = can.ai ? info.modes.filter(m => m.key !== "export" || can.actions.includes("export") || can.exportAdvice)
    .map(m => m.key === "export" && can.exportAdvice ? { ...m, label: "Abgabe-PDF vorbereiten",
      purpose: "Die KI erklärt die Schritte zur Abgabe. Diese Web-Version erstellt kein PDF", without_input: "", input: "Frage zum PDF-Export" } : m) : [];
  const known = (keys, list) => keys.filter(k => list.some(x => x.key === k));
  const phases = info.phases.map(p => ({ ...p, actions: known(p.actions, actions), modes: known(p.modes, modes) }))
    .filter(p => p.actions.length || p.modes.length || can.guide);
  return { ...info, actions, modes, phases };
}
