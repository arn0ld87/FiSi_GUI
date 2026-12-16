// Writing in the web version: CodeMirror 6 with findings at the line, checked after a pause in typing.
// The learner writes; the editor only marks what the check scripts find. No text is suggested.
import { findingsOf } from "../guide/tasks.js";

const SEVERITY = { immer: "error", strict: "warning", hinweis: "info" };
const PAUSE_MS = 900;     // check after this pause in typing
const SAVE_MS = 700;      // save after this pause

/** Which check fits a file: the application form by name, otherwise the documentation. */
export const checkFor = path => (/antrag/i.test(path) ? "check_antrag" : "check_doc");

/** Findings → CodeMirror diagnostics (line based, 1-indexed lines; lines past the end go to the last line). */
export function diagnostics(findings, lineInfo, hints = {}) {
  return findings.map(b => {
    const line = lineInfo(b.zeile);
    const extra = (b.hinweise || []).map(k => hints[k] || k).filter(Boolean);
    return { from: line.from, to: line.to, severity: SEVERITY[b.gewicht] || "info",
      message: [b.befund, ...extra].join("\n") };
  });
}

export function createEditor(ui) {
  const { h, field, notice, backend, state, toast, refreshFiles, mount } = ui;
  let cm = null;           // the CodeMirror module, loaded on first use
  let view = null;         // the open EditorView
  let open = null;         // { path, action, saved }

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
      ".cm-diagnostic": { whiteSpace: "pre-wrap", maxWidth: "36rem" },
    }, { dark: true });
  }

  // Findings of one check of the unsaved text; nothing goes to the history.
  async function check(text, action, status) {
    status.textContent = "Wird geprüft …";
    const r = await backend.checkText(action, text);
    const report = r.report;
    if (!report) { status.textContent = (r.stderr || r.stdout || r.meaning).trim().split("\n").pop(); return { found: [], hints: {} }; }
    // findingsOf keeps the report order and appends placeholders after it.
    const found = findingsOf(report, text).map((b, i) => ({ ...b, hinweise: report.befunde?.[i]?.hinweise || [] }));
    status.textContent = found.length ? `${found.length} Befunde. Kein Befund heißt nie „bestanden“.` : "Keine Befunde. Das heißt nicht „bestanden“.";
    return { found, hints: report.hinweistexte || {} };
  }

  async function openFile(path, detail) {
    const CM = await loadCm();
    let text;
    try { text = await backend.fileText(path); } catch (e) { detail.replaceChildren(notice(e.message, { error: true })); return; }
    view?.destroy();
    const status = h("p", { class: "field-hint", role: "status", text: "" });
    const saved = h("span", { class: "actions-note", text: "Gespeichert" });
    const actionSel = h("select", { class: "select" },
      h("option", { value: "check_antrag", text: "als Projektantrag" }), h("option", { value: "check_doc", text: "als Dokumentation" }));
    actionSel.value = checkFor(path);
    open = { path, action: actionSel.value };
    let saveTimer = 0;
    const save = async () => {
      try { await backend.saveFile(path, view.state.doc.toString()); saved.textContent = "Gespeichert"; }
      catch (e) { saved.textContent = "Nicht gespeichert"; toast(e.message); }
    };
    const lint = CM.linter(async v => {
      const doc = v.state.doc;
      const { found, hints } = await check(doc.toString(), open.action, status)
        .catch(e => { status.textContent = e.message; return { found: [], hints: {} }; });
      if (v !== view || doc !== view.state.doc) return [];   // the text moved on; the next pass marks it
      const lineInfo = n => doc.line(Math.min(Math.max(1, n || 1), doc.lines));
      return diagnostics(found, lineInfo, hints);
    }, { delay: PAUSE_MS });
    // Shadow root: there CodeMirror uses constructed style sheets, which the strict CSP (style-src 'self')
    // allows; in the document it would insert <style> tags, which the CSP blocks.
    const host = h("div", { class: "editor-host" });
    const root = host.attachShadow({ mode: "open" });
    view = new CM.EditorView({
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
            if (!u.docChanged) return;
            saved.textContent = "Ungespeichert …";
            clearTimeout(saveTimer);
            saveTimer = setTimeout(save, SAVE_MS);
          }),
        ],
      }),
    });
    actionSel.addEventListener("change", () => { open.action = actionSel.value; CM.forceLinting(view); });
    detail.replaceChildren(h("h2", { text: path }),
      h("p", { class: "lede", text: "Du schreibst, das Programm markiert. Befunde stehen am Zeilenrand; mit der Maus darüber oder Strg/⌘+Umschalt+M liest Du sie." }),
      h("div", { class: "fields" }, field("Prüfen", actionSel)),
      host, h("div", { class: "actions" }, saved, status));
    view.focus();
  }

  async function viewWrite() {
    const files = (await backend.listFiles()).filter(f => /\.(md|txt)$/i.test(f));
    const detail = h("div", { class: "detail-inner" });
    const list = h("div", { "aria-label": "Dateien zum Schreiben" });
    const select = path => {
      state.selected.write = path;
      list.querySelectorAll(".row").forEach(b => { const on = b.dataset.id === `w:${path}`; b.setAttribute("aria-selected", String(on)); b.tabIndex = on ? 0 : -1; });
      openFile(path, detail).catch(e => detail.replaceChildren(notice(`Der Editor ließ sich nicht laden: ${e.message}`, { error: true })));
    };
    const newFile = async () => {
      const name = prompt("Name der neuen Datei", "entwurf.md");
      if (!name) return;
      const path = /\.(md|txt)$/i.test(name) ? name : `${name}.md`;
      if (files.includes(path)) { toast(`„${path}“ gibt es schon.`); return; }
      try { await backend.saveFile(path, ""); await refreshFiles(); state.selected.write = path; viewWrite(); } catch (e) { toast(e.message); }
    };
    list.append(...files.map(f => ui.row({ id: `w:${f}`, title: f, sub: checkFor(f) === "check_antrag" ? "Projektantrag" : "Dokumentation", iconName: "pen", selected: false, onselect: () => select(f) })),
      h("div", { class: "list-foot" }, h("button", { type: "button", class: "btn", text: "Neue Datei", onclick: newFile })));
    mount(list, detail);
    if (!files.length) { detail.append(notice("Noch keine Markdown- oder Textdatei.", { sub: "Lege unter „Vorlagen“ eine Kopie an oder beginne mit „Neue Datei“." })); return; }
    select(files.includes(state.selected.write) ? state.selected.write : files[0]);
  }

  return { viewWrite };
}
