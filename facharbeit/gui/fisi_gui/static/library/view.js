// The contents of the skill: "Vorlagen" to copy into the project, "Nachschlagen" to read.
import { renderMarkdown } from "../md.js";
import { $, dropTitle, field, h, input, markSelected, notice, row, tabs } from "../ui.js";

async function loadLibrary({ backend, state }) {
  if (!state.library) state.library = await backend.library();
  return state.library;
}

/** @returns {import("../navigation.js").View} */
export function createTemplates(app) {
  const { backend, state, mount, setDetail, setFile, refreshFiles } = app;

  async function showTemplate(item) {
    markSelected(`t:${item.name}`);
    state.selected.templates = item.name;
    const name = input("target", { value: item.name, spellcheck: "false" });
    const msg = h("div");
    const submit = h("button", { type: "submit", class: "btn is-primary", text: backend.texts.templateCopy });
    const form = h("form", { class: "form" },
      h("div", { class: "fields" }, field("Dateiname der Kopie", name, { hint: backend.texts.templateHint })),
      h("div", { class: "actions" }, submit), msg);
    form.addEventListener("submit", async ev => {
      ev.preventDefault();
      submit.disabled = true;
      try {
        const file = await backend.copyTemplate(item.name, name.value);
        await refreshFiles();
        setFile(file);
        msg.replaceChildren(notice(`Kopie angelegt: ${file}`, { sub: backend.texts.templateDone }));
      } catch (e) {
        msg.replaceChildren(notice(e.message, { error: true }));
      } finally { submit.disabled = false; }
    });
    const reader = h("div", { class: "reader md", text: "Vorlage wird geladen …" });
    setDetail(h("div", { class: "detail-inner" }, h("h2", { text: item.title }),
      h("p", { class: "lede", text: backend.texts.templateLede }),
      form, reader));
    try {
      const doc = await backend.libraryDoc("templates", item.name);
      reader.innerHTML = renderMarkdown(doc.text);
      dropTitle(reader, item.title);
    } catch (e) { reader.replaceChildren(notice(e.message, { error: true })); }
  }

  async function viewTemplates(isOpen) {
    mount(h("div", {}, h("p", { class: "list-empty", text: "Vorlagen werden geladen …" })), h("div", { class: "detail-inner" }));
    let lib;
    try { lib = await loadLibrary(app); } catch (e) { if (isOpen()) setDetail(h("div", { class: "detail-inner" }, notice(e.message, { error: true }))); return; }
    if (!isOpen()) return;
    const items = lib.templates;
    const list = $("#main .list");
    list.classList.add("wrap-titles");
    list.replaceChildren(tabs("Vorlagen", items.map(it => row({ id: `t:${it.name}`, title: it.title, sub: it.name, iconName: "stack", onselect: () => showTemplate(it) }))));
    const first = items.find(it => it.name === state.selected.templates) || items.find(it => it.name === "projektakte.md") || items[0];
    if (first) showTemplate(first);
  }

  return { view: "templates", label: "Vorlagen", icon: "stack", place: "material",
    sub: "Ausfüllbare Vorlagen als Kopie in Deinen Projektordner legen", show: viewTemplates };
}

/** @returns {import("../navigation.js").View} */
export function createLibrary(app) {
  const { backend, state, mount, setDetail } = app;

  async function showDoc(kind, item) {
    markSelected(`${kind}:${item.name}`);
    state.selected.library = `${kind}:${item.name}`;
    const reader = h("div", { class: "md", text: "Wird geladen …" });
    const head = kind === "examples"
      ? notice("Lernbeispiel, frei erfunden.", { sub: "Betrieb, Zahlen und Messwerte gibt es nicht. Übernimm nichts davon in Deine Arbeit." })
      : null;
    setDetail(h("div", { class: "detail-inner is-wide" }, h("h2", { text: item.title }),
      h("p", { class: "lede", text: `${kind === "examples" ? "Beispiel" : "Referenz"} aus dem Skill · ${item.name}` }),
      head ? h("div", { class: "form" }, head) : null, h("div", { class: "reader" }, reader)));
    try {
      const doc = await backend.libraryDoc(kind, item.name);
      if (item.name.endsWith(".csv")) reader.replaceChildren(h("pre", { class: "code", text: doc.text }));
      else { reader.innerHTML = renderMarkdown(doc.text); dropTitle(reader, item.title); }
    } catch (e) { reader.replaceChildren(notice(e.message, { error: true })); }
  }

  async function viewLibrary(isOpen) {
    mount(h("div", {}, h("p", { class: "list-empty", text: "Wird geladen …" })), h("div", { class: "detail-inner" }));
    let lib;
    try { lib = await loadLibrary(app); } catch (e) { if (isOpen()) setDetail(h("div", { class: "detail-inner" }, notice(e.message, { error: true }))); return; }
    if (!isOpen()) return;
    const list = $("#main .list");
    const rows = (kind, iconName) => lib[kind].map(it => row({ id: `${kind}:${it.name}`, title: it.title, sub: it.name, iconName, onselect: () => showDoc(kind, it) }));
    list.classList.add("wrap-titles");
    list.replaceChildren(h("h2", { class: "list-heading", text: "Referenzen" }), tabs("Referenzen", rows("references", "book")),
      h("h2", { class: "list-heading", text: "Lernbeispiele (fiktiv)" }), tabs("Lernbeispiele (fiktiv)", rows("examples", "doc")));
    const [kind, name] = (state.selected.library || "references:ihk-anforderungen.md").split(":");
    const item = (lib[kind] || []).find(it => it.name === name) || lib.references[0];
    if (item) showDoc(lib[kind] && lib[kind].includes(item) ? kind : "references", item);
  }

  return { view: "library", label: "Nachschlagen", icon: "book", place: "material",
    sub: "Lernbeispiele und Referenzen des Skills lesen", show: viewLibrary };
}
