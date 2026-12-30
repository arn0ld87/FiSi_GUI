// Building blocks of the interface: elements, messages, form fields and list rows.
// They know neither the backend nor the state of the app, so every view imports them directly.
import { renderMarkdown } from "./md.js";

export const $ = (sel, root = document) => root.querySelector(sel);

export function h(tag, props, ...children) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(props || {})) {
    if (v === false || v === null || v === undefined) continue;
    if (k === "class") el.className = v;
    else if (k === "text") el.textContent = v;
    else if (k.startsWith("on")) el.addEventListener(k.slice(2), v);
    else if (k === "dataset") Object.assign(el.dataset, v);
    else if (v === true) el.setAttribute(k, "");
    else el.setAttribute(k, v);
  }
  for (const c of children.flat()) if (c !== null && c !== undefined && c !== false) el.append(c);
  return el;
}

// Markdown container: the only place besides the reader that sets innerHTML, always from renderMarkdown.
export function mdEl(text, cls = "md") {
  const el = document.createElement("div");
  el.className = cls;
  el.innerHTML = renderMarkdown(text);
  return el;
}

/** Skill documents start with their own title; under the heading of the view it would stand there twice. */
export function dropTitle(el, title) {
  const first = el.firstElementChild;
  if (first?.tagName === "H2" && first.textContent.trim() === title.trim()) first.remove();
}

export function icon(name) {
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("class", "icon");
  svg.setAttribute("aria-hidden", "true");
  const use = document.createElementNS("http://www.w3.org/2000/svg", "use");
  use.setAttribute("href", `#i-${name}`);
  svg.append(use);
  return svg;
}

let toastTimer;
export function toast(text) {
  const t = $("#toast");
  t.textContent = text;
  t.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { t.hidden = true; }, 2600);
}

export function notice(text, { error = false, sub = "" } = {}) {
  return h("div", { class: `notice${error ? " is-error" : ""}`, role: error ? "alert" : null },
    icon(error ? "alert" : "note"),
    h("div", {}, h("p", { text }), sub ? h("p", {}, h("small", { text: sub })) : null));
}

export const fmtTime = iso => {
  const d = iso ? new Date(iso) : new Date();
  return d.toLocaleString("de-DE", { day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" });
};

// Wording follows the status legend in references/ihk-anforderungen.md.
export const STUFE = { "V": "verbindlich", "V (soll)": "Soll-Vorgabe", "E": "Empfehlung", "P": "Prüferpraxis",
  "P-A": "Prüferpraxis: Ablehnungsgrund", "P-H": "Prüferpraxis: Hinweis", "A": "andere IHK", "NV": "nicht verifiziert" };

/** What a finding of a check rests on, see HERKUNFT in check_doc.py and the rules of check_antrag.py. */
export const HERKUNFT = { verordnung: "Ausbildungsverordnung", kammervorgabe: "Vorgabe der Kammer", prueferpraxis: "Prüfer-Checkliste",
  arithmetik: "nachgerechnet", abgleich: "Widerspruch im Dokument", eingabe: "Deine Grenze", markierung: "offene Markierung", heuristik: "eigene Heuristik, keine Vorgabe" };

export const ACTION_ICON = { check_antrag: "sum", check_doc: "doc", check_pdf: "pdf", wirtschaftlichkeit: "coins", export: "export" };
/** Who answered: model and host of an AI run, as far as they are known. */
export const sourceLabel = e => e.model && e.host ? `${e.model} (${e.host})` : e.model || e.host;

// ------------------------------------------------------------------ forms
export function field(label, control, { hint = "", wide = false } = {}) {
  const id = `f-${Math.random().toString(36).slice(2, 9)}`;
  control.id = id;
  return h("div", { class: `field${wide ? " is-wide" : ""}` },
    h("label", { for: id, text: label }), control, hint ? h("p", { class: "field-hint", text: hint }) : null);
}
export const input = (name, attrs = {}) => h("input", { class: "input", name, type: "text", autocomplete: "off", ...attrs });
export const select = (name, options, value) => {
  const sel = h("select", { class: "select", name }, options.map(([v, t]) => h("option", { value: v, text: t })));
  if (value !== undefined) sel.value = value;
  return sel;
};
export function check(name, label, sub) {
  return h("label", { class: "check" }, h("input", { type: "checkbox", name }),
    h("span", { class: "check-text" }, h("span", { text: label }), sub ? h("small", { text: sub }) : null));
}
export function segmented(name, options, value, legend) {
  return h("div", { class: "field" }, h("span", { class: "label", text: legend }),
    h("div", { class: "segmented", role: "radiogroup", "aria-label": legend }, options.map(([v, t]) =>
      h("label", {}, h("input", { type: "radio", name, value: v, checked: v === value }), h("span", { text: t })))));
}
export const more = (...children) => h("details", { class: "more" }, h("summary", { text: "Weitere Optionen" }), h("div", { class: "fields" }, children));

// ------------------------------------------------------------------ list rows
export function row({ id, title, sub, meta, iconName, selected, onselect }) {
  return h("button", { type: "button", class: "row", role: "tab", id: `row-${id.replace(/[^\w-]/g, "-")}`,
    "aria-selected": selected ? "true" : "false", tabindex: selected ? "0" : "-1", dataset: { id }, onclick: onselect },
    icon(iconName), h("span", { class: "row-title", text: title }),
    sub ? h("span", { class: "row-sub", text: sub }) : null,
    meta ? h("span", { class: "row-meta" }, meta.map(t => h("span", { text: t }))) : null);
}

// A tablist holds tabs and nothing else; headings, notes and buttons sit beside it in the .list container.
export function tabs(label, ...rows) {
  const all = rows.flat();
  if (!all.length) return h("div", { hidden: true });   // a tablist without a tab is not valid: no role then
  return h("div", { role: "tablist", "aria-orientation": "vertical", "aria-label": label }, ...all);
}

export function markSelected(id) {
  document.querySelectorAll("#main .row").forEach(r => {
    const on = r.dataset.id === id;
    r.setAttribute("aria-selected", on ? "true" : "false");
    r.tabIndex = on ? 0 : -1;
  });
}
