// Writing in the program: CodeMirror 6 with findings at the line, checked after a pause in typing.
// The learner writes; the editor only marks what the check scripts find. No text is suggested.
import { FileChangedError } from "../backend/backend.js";
import { AKTE } from "../guide/akte.js";
import { NO_CHAMBER, projectProfile } from "../guide/profil.js";
import { findingsOf, statusText, WEIGHT, weightKey } from "../findings.js";
import { field, h, notice, row, tabs, toast } from "../ui.js";


const PAUSE_MS = 900;     // check after this pause in typing
const SAVE_MS = 700;      // save after this pause

/**
 * Which check fits a file. A role fixed in the guide (`rollen`: { antrag, doku }) wins over the name;
 * without a role the application form is recognised by name, otherwise it is the documentation.
 * The project file has no check of its own: null, so nothing runs until the learner picks one.
 */
export function checkFor(path, rollen = {}) {
  if (path === rollen?.antrag) return "check_antrag";
  if (path === rollen?.doku) return "check_doc";
  if (path === AKTE) return null;
  return /antrag/i.test(path) ? "check_antrag" : "check_doc";
}

/** The kind of a file as the list shows it. */
export function kindLabel(path, rollen = {}) {
  const check = checkFor(path, rollen);
  return check === "check_antrag" ? "Projektantrag" : check === "check_doc" ? "Dokumentation" : "Projektakte";
}

/** Findings → CodeMirror diagnostics (line based, 1-indexed lines; lines past the end go to the last line). */
export function diagnostics(findings, lineInfo, hints = {}) {
  return findings.map(b => {
    const line = lineInfo(b.zeile);
    const extra = (b.hinweise || []).map(k => hints[k] || k).filter(Boolean);
    return { from: line.from, to: line.to, severity: WEIGHT[weightKey(b)].severity,
      message: [b.befund, ...extra].join("\n") };
  });
}

/**
 * Saves one file after a pause in typing. The path and the source of the text are fixed when the saver
 * is made, so a timer that fires after a file switch still writes its own file. Writes run one after
 * another; a failed write keeps the text marked as unsaved.
 */
export function createSaver({ path, read, write, delay = SAVE_MS, onState = () => {} }) {
  let timer = 0;
  let dirty = false;
  let queue = Promise.resolve(true);
  const run = async () => {
    if (!dirty) return true;
    dirty = false;
    try { await write(path, read()); } catch (e) { dirty = true; onState("failed", e); return false; }
    if (!dirty) onState("saved");
    return true;
  };
  const save = () => (queue = queue.then(run));
  /** Writes now. True: nothing unsaved is left. False: the write failed, the text is still unsaved. */
  const flush = async () => {
    clearTimeout(timer);
    const ok = await save();
    return ok && dirty ? flush() : ok;   // typed during the write: write once more
  };
  return {
    touch() { dirty = true; onState("dirty"); clearTimeout(timer); timer = setTimeout(save, delay); },
    flush,
    /** Drops what is unsaved. */
    discard() { dirty = false; clearTimeout(timer); },
    dirty: () => dirty,
  };
}

/**
 * The file on disk is no longer the one that was opened: the learner decides which text stays.
 * keep(version) saves the own text over that version, reload() drops it.
 */
export function conflictNotice(e, { keep, reload }) {
  const note = notice(e.message, { error: true, sub: "Dein Text ist noch nicht gespeichert. Welche Fassung soll gelten?" });
  note.lastChild.append(h("div", { class: "actions" },
    h("button", { type: "button", class: "btn", text: "Meinen Text speichern", onclick: () => { note.remove(); keep(e.version); } }),
    e.version === null ? null : h("button", { type: "button", class: "btn", text: "Meinen Text verwerfen, Datei neu laden", onclick: () => { note.remove(); reload(); } })));
  return note;
}

export function createEditor(ui) {
  const { backend, state, refreshFiles, mount } = ui;
  let cm = null;           // the CodeMirror module, loaded on first use
  let view = null;         // the open EditorView
  let open = null;         // { path, action, saver, nodes }
  let opening = 0;         // the newest request to open a file; older ones give up

  // The roles fixed in the guide; without a guide (or on an error) the names decide.
  const rollenOf = async () => (backend.can.guide ? (await backend.progress().catch(() => null))?.rollen : null) || {};

  const loadCm = async () => (cm ||= await import("../vendor/codemirror.js"));

  function theme(CM) {
    return CM.EditorView.theme({
      "&": { color: "var(--text)", backgroundColor: "var(--paper)", border: "1px solid var(--line)", borderRadius: "var(--radius)", height: "min(70vh, 48rem)" },
      ".cm-content": { fontFamily: "var(--mono)", fontSize: "var(--fs-13, 13px)", caretColor: "var(--accent)" },
      ".cm-gutters": { backgroundColor: "transparent", color: "var(--text-2)", borderRight: "1px solid var(--line)" },
      ".cm-activeLine, .cm-activeLineGutter": { backgroundColor: "var(--row-hover)" },
      "&.cm-focused": { outline: "2px solid var(--accent)", outlineOffset: "1px" },
      ".cm-selectionBackground, &.cm-focused .cm-selectionBackground": { backgroundColor: "color-mix(in srgb, var(--accent) 30%, transparent)" },
      ".cm-tooltip": { backgroundColor: "var(--paper)", color: "var(--text)", border: "1px solid var(--line)" },
      ".cm-diagnostic": { whiteSpace: "pre-wrap", maxWidth: "36rem", borderLeft: "0", padding: "8px 12px", fontFamily: "var(--font)" },
      // The weights of the findings list instead of CodeMirror's own colours; the shape differs too.
      ".cm-lint-marker": { display: "grid", placeItems: "center", width: "1em", height: "1em", content: "normal" },
      ".cm-lint-marker::before": { content: '""', width: "8px", height: "8px", backgroundColor: "var(--note)" },
      ".cm-lint-marker-warning::before": { backgroundColor: "var(--strict)", clipPath: "polygon(50% 0, 100% 100%, 0 100%)" },
      ".cm-lint-marker-error::before": { backgroundColor: "var(--always)", borderRadius: "50%" },
    }, { dark: true });
  }

  // Findings of one check of the unsaved text; nothing goes to the history.
  // `live` turns false when another check was chosen meanwhile: then nothing is shown and null comes back.
  async function check(text, action, status, live = () => true) {
    status.textContent = "Wird geprüft …";
    // The same profile as in the guided form and the single check: the one of the project file.
    const profile = await projectProfile(backend, state.info.profiles);
    if (!live()) return null;
    if (!profile.kammer) { status.textContent = NO_CHAMBER; return { found: [], hints: {} }; }
    const r = await backend.checkText(action, text, profile);
    if (!live()) return null;
    const report = r.report;
    if (!report) { status.textContent = (r.stderr || r.stdout || r.meaning).trim().split("\n").pop(); return { found: [], hints: {} }; }
    // findingsOf keeps the report order and appends placeholders after it.
    const found = findingsOf(report, text).map((b, i) => ({ ...b, hinweise: report.befunde?.[i]?.hinweise || [] }));
    status.textContent = statusText(found.length, report.profil);
    return { found, hints: report.hinweistexte || {} };
  }

  /** Opens a file. False: the file before could not be saved and stays open, so no text is lost. */
  async function openFile(path, detail) {
    const mine = ++opening;
    const CM = await loadCm();
    // The file being left is written first, under its own name.
    if (open && !(await open.saver.flush())) {
      if (!detail.contains(open.nodes[0])) detail.replaceChildren(...open.nodes);
      return false;
    }
    let text;
    const rollen = await rollenOf();
    try { text = await backend.openText(path); }
    catch (e) { if (mine === opening) detail.replaceChildren(notice(e.message, { error: true })); return true; }
    if (mine !== opening) return true;   // a newer click opens another file
    view?.destroy();
    const status = h("p", { class: "field-hint", role: "status", text: "" });
    const saved = h("span", { class: "actions-note", text: "Gespeichert" });
    const actionSel = h("select", { class: "select" },
      h("option", { value: "", text: "nicht prüfen" }),
      h("option", { value: "check_antrag", text: "als Projektantrag" }), h("option", { value: "check_doc", text: "als Dokumentation" }));
    actionSel.value = checkFor(path, rollen) || "";
    let own = null;        // this file's EditorView; `view` moves on when another file opens
    const conflict = h("div", { class: "conflict" });
    let over;              // the version the learner chose to replace; undefined: the one that was opened
    const saver = createSaver({
      path,
      read: () => own.state.doc.toString(),
      write: async (p, t) => { await backend.saveFile(p, t, true, over); over = undefined; },
      onState: (s, e) => {
        saved.textContent = { dirty: "Ungespeichert …", saved: "Gespeichert", failed: "Nicht gespeichert" }[s];
        if (s === "saved") conflict.replaceChildren();
        if (e instanceof FileChangedError) conflict.replaceChildren(conflictNotice(e, {
          keep: version => { over = version; saver.flush(); },
          reload: () => { saver.discard(); openFile(path, detail).catch(err => toast(err.message)); },
        }));
        else if (s === "failed") toast(`„${path}“ ließ sich nicht speichern: ${e.message} Dein Text bleibt im Editor.`);
      },
    });
    open = { path, action: actionSel.value, saver, nodes: [] };
    // Another check was chosen: without this the linter waits for the next change of the text.
    const recheck = CM.StateEffect.define();
    let pass = 0;          // bumped when another check is chosen: a result still on its way is out of date
    let shown = [];        // the marks of the newest pass that still counts
    const lint = CM.linter(async v => {
      const doc = v.state.doc;
      const mine = pass;
      const live = () => mine === pass;
      if (!open.action) { status.textContent = ""; return (shown = []); }   // no check chosen
      const result = await check(doc.toString(), open.action, status, live)
        .catch(e => { if (!live()) return null; status.textContent = e.message; return { found: [], hints: {} }; });
      if (!result) return shown;   // out of date: the pass for the chosen check decides what is shown
      if (v !== view || doc !== view.state.doc) return [];   // the text moved on; the next pass marks it
      const lineInfo = n => doc.line(Math.min(Math.max(1, n || 1), doc.lines));
      return (shown = diagnostics(result.found, lineInfo, result.hints));
    }, { delay: PAUSE_MS, needsRefresh: u => u.transactions.some(tr => tr.effects.some(e => e.is(recheck))) });
    // Shadow root: there CodeMirror uses constructed style sheets, which the strict CSP (style-src 'self')
    // allows; in the document it would insert <style> tags, which the CSP blocks.
    const host = h("div", { class: "editor-host" });
    const outline = h("details", { class: "outline", open: window.matchMedia("(min-width: 640px)").matches },
      h("summary", { text: "Im Dokument" }));
    const sections = h("div", { class: "outline-links" });
    outline.append(sections);
    // Keep headings in sync with unsaved edits. Skip code examples in fenced blocks.
    function updateOutline() {
      const doc = own.state.doc;
      const links = [];
      let fence = "";
      for (let n = 1; n <= doc.lines; n++) {
        const line = doc.line(n).text;
        const delimiter = /^ {0,3}(`{3,}|~{3,})/.exec(line)?.[1];
        if (fence) {
          if (delimiter?.startsWith(fence) && line.trim() === delimiter) fence = "";
          continue;
        }
        if (delimiter) { fence = delimiter; continue; }
        const heading = /^ {0,3}#{1,6}\s+(.+)/.exec(line);
        if (!heading) continue;
        links.push(h("button", { type: "button", class: "link", text: heading[1], onclick: () => {
          const pos = own.state.doc.line(n).from;
          own.dispatch({ selection: { anchor: pos }, scrollIntoView: true });
          own.focus();
        } }));
      }
      sections.replaceChildren(...links);
      outline.hidden = !links.length;
    }
    const root = host.attachShadow({ mode: "open" });
    view = own = new CM.EditorView({
      parent: root,
      root,
      state: CM.EditorState.create({
        doc: text,
        extensions: [
          CM.lineNumbers(), CM.highlightActiveLineGutter(), CM.highlightActiveLine(), CM.drawSelection(), CM.history(),
          CM.highlightSelectionMatches(), CM.markdown(), CM.syntaxHighlighting(CM.defaultHighlightStyle, { fallback: true }),
          CM.EditorView.lineWrapping, CM.lintGutter(), lint, theme(CM),
          CM.keymap.of([...CM.defaultKeymap, ...CM.historyKeymap, ...CM.searchKeymap]),
          CM.EditorView.contentAttributes.of({ "aria-label": `Text von ${path}`, spellcheck: "true", lang: "de" }),
          CM.EditorView.updateListener.of(u => {
            if (u.docChanged) { saver.touch(); updateOutline(); }
          }),
        ],
      }),
    });
    actionSel.addEventListener("change", () => {
      open.action = actionSel.value;
      pass++;
      own.dispatch({ effects: recheck.of(null) });
      CM.forceLinting(own);
    });
    updateOutline();
    open.nodes = [h("h2", { text: path }),
      h("p", { class: "lede", text: "Du schreibst, das Programm markiert. Befunde stehen am Zeilenrand; mit der Maus darüber oder Strg/⌘+Umschalt+M liest Du sie." }),
      h("div", { class: "fields" }, field("Prüfen", actionSel)),
      conflict, h("div", { class: "writing" }, outline, host), h("div", { class: "actions" }, saved, status)];
    detail.replaceChildren(...open.nodes);
    if (state.finding?.file === path) {
      const line = view.state.doc.line(Math.min(state.finding.line, view.state.doc.lines));
      view.dispatch({ selection: { anchor: line.from, head: line.to }, scrollIntoView: true });
      delete state.finding;
    }
    view.focus();
    return true;
  }

  /** Writes what is still unsaved and closes the file, e.g. before the project changes. False: saving failed. */
  async function close() {
    const mine = ++opening;
    if (open && !(await open.saver.flush())) return false;
    if (mine !== opening) return true;   // a file is being opened again: that request keeps the editor
    view?.destroy();
    view = open = null;
    return true;
  }

  async function viewWrite(isOpen) {
    const files = (await backend.listFiles()).filter(f => /\.(md|txt)$/i.test(f));
    const rollen = await rollenOf();
    if (!isOpen()) return;
    const detail = h("div", { class: "detail-inner" });
    const list = h("div");
    const mark = path => {
      state.selected.write = path;
      list.querySelectorAll(".row").forEach(b => { const on = b.dataset.id === `w:${path}`; b.setAttribute("aria-selected", String(on)); b.tabIndex = on ? 0 : -1; });
    };
    const select = path => {
      mark(path);
      openFile(path, detail)
        .then(ok => { if (!ok) mark(open.path); })   // the file before stays open until it is saved
        .catch(e => detail.replaceChildren(notice(`Der Editor ließ sich nicht laden: ${e.message}`, { error: true })));
    };
    const create = h("button", { type: "button", class: "btn", text: "Neue Datei", onclick: () => {
      error.textContent = "";
      dialog.showModal();
      input.select();
    } });
    const input = h("input", { class: "input", value: "entwurf.md", required: true, autofocus: true });
    const error = h("p", { role: "alert", class: "field-error" });
    const submit = h("button", { type: "submit", class: "btn is-primary", text: "Datei anlegen" });
    const dialog = h("dialog", { class: "new-file", "aria-label": "Neue Datei", onclose: () => create.focus() },
      h("form", { class: "stack", onsubmit: ev => { ev.preventDefault(); newFile(); } },
        field("Name der neuen Datei", input), error,
        h("div", { class: "actions" }, submit, h("button", { type: "button", class: "btn", text: "Abbrechen", onclick: () => { if (!submit.disabled) dialog.close(); } }))));
    dialog.addEventListener("cancel", ev => { if (submit.disabled) ev.preventDefault(); });
    const newFile = async () => {
      if (submit.disabled) return;
      const name = input.value.trim();
      if (!name) { error.textContent = "Gib einen Dateinamen ein."; input.focus(); return; }
      const path = /\.(md|txt)$/i.test(name) ? name : `${name}.md`;
      if (files.includes(path)) { error.textContent = `„${path}“ gibt es schon.`; input.select(); return; }
      submit.disabled = true;
      try {
        await backend.saveFile(path, "", false);
        dialog.close();
        await refreshFiles();
        if (isOpen()) { state.selected.write = path; await viewWrite(isOpen); }
      } catch (e) { error.textContent = e.message; }
      finally { submit.disabled = false; }
    };
    list.append(tabs("Dateien zum Schreiben", files.map(f => row({ id: `w:${f}`, title: f, sub: kindLabel(f, rollen), iconName: "pen", selected: false, onselect: () => select(f) }))),
      h("div", { class: "list-foot" }, create, dialog));
    mount(list, detail);
    if (!files.length) { detail.append(notice("Noch keine Markdown- oder Textdatei.", { sub: "Lege unter „Vorlagen“ eine Kopie an oder beginne mit „Neue Datei“." })); return; }
    select(files.includes(state.selected.write) ? state.selected.write : files[0]);
  }

  return {
    view: "write", label: "Schreiben", icon: "pen", place: "material", available: Boolean(backend.can.write),
    sub: "Antrag und Doku im Programm schreiben, Befunde an der Zeile",
    show: viewWrite,
    leave: close,   // unsaved text is written before another view reads or replaces the files
  };
}
