import { FileExistsError, SkippedEntriesError, loadBackend, offered } from "./backend/backend.js";
import { renderMarkdown } from "./md.js";
import { createGuide } from "./guide/view.js";
import { projectProfile } from "./guide/profil.js";
import { createCalc } from "./calc/view.js";
import { createEditor } from "./editor/view.js";
import { createAntrag } from "./antrag/view.js";
import { AKTE, extractBlock } from "./runs/akte.js";

/** @type {import("./backend/backend.js").Backend} */
let backend;
/** Guide of the web version; null where the backend has none. */
let guide = null;
/** Calculators; only where the backend writes files and calculates live. */
let calc = null;
/** Editor with findings at the line; same condition as the calculators. */
let editor = null;
let antrag = null;

const $ = (sel, root = document) => root.querySelector(sel);
const state = {
  info: null, files: [], file: "", view: "", selected: {}, panes: new Map(),
  job: null, busy: 0, preview: { path: "", loaded: "", pending: null }, markers: new Map(),
  library: null, historyEntries: [],
};

// ------------------------------------------------------------------ helpers
function h(tag, props, ...children) {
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
function mdEl(text, cls = "md") {
  const el = document.createElement("div");
  el.className = cls;
  el.innerHTML = renderMarkdown(text);
  return el;
}

function icon(name) {
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("class", "icon");
  svg.setAttribute("aria-hidden", "true");
  const use = document.createElementNS("http://www.w3.org/2000/svg", "use");
  use.setAttribute("href", `#i-${name}`);
  svg.append(use);
  return svg;
}

function setBusy(delta) {
  state.busy = Math.max(0, state.busy + delta);
  $("#progress").hidden = state.busy === 0;
}

let toastTimer;
function toast(text) {
  const t = $("#toast");
  t.textContent = text;
  t.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { t.hidden = true; }, 2600);
}

function notice(text, { error = false, sub = "" } = {}) {
  return h("div", { class: `notice${error ? " is-error" : ""}`, role: error ? "alert" : null },
    icon(error ? "alert" : "note"),
    h("div", {}, h("p", { text }), sub ? h("p", {}, h("small", { text: sub })) : null));
}

// Login state of Claude Code (local version only). Checked once; "Erneut prüfen" asks again.
let claudeCheck = null;
function claudeStatusLine() {
  if (!backend.claudeStatus || !state.info.claude) return null;
  const line = h("div", { class: "claude-status", "aria-live": "polite" }, h("p", { class: "aside-line", text: "Claude-Verbindung wird geprüft …" }));
  const show = s => {
    if (s.connected) {
      line.replaceChildren(h("p", { class: "aside-line is-ok" }, icon("check"), ` Mit Deinem Claude verbunden: ${s.via}.`));
      return;
    }
    const again = h("button", { type: "button", class: "btn", text: "Erneut prüfen", onclick: () => {
      claudeCheck = null;
      line.replaceWith(claudeStatusLine());
    } });
    line.replaceChildren(notice(`Claude ist nicht verbunden. ${s.reason || ""}`, { error: true }), h("div", { class: "actions" }, again));
  };
  (claudeCheck ||= backend.claudeStatus().catch(e => ({ connected: false, reason: e.message })))
    .then(show);
  return line;
}

const fmtTime = iso => {
  const d = iso ? new Date(iso) : new Date();
  return d.toLocaleString("de-DE", { day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" });
};
const fmtNum = n => (typeof n === "number" ? n.toLocaleString("de-DE", { maximumFractionDigits: 2 }) : String(n));
const pretty = key => key.replace(/_/g, " ").replace(/^./, c => c.toUpperCase());
const suffix = path => (path.match(/\.[^./]+$/) || [""])[0].toLowerCase();

// ------------------------------------------------------------------ catalogue
const MODE_ICON = { plan: "plan", antrag: "pen", write: "pen", style: "quote", ihk: "scale", techcheck: "search",
  review: "eye", redteam: "alert", check: "list", fachgespraech: "chat", sources: "book", export: "export" };
const ACTION_ICON = { check_antrag: "sum", check_doc: "doc", check_pdf: "pdf", wirtschaftlichkeit: "coins", export: "export" };
const WEIGHT = {
  immer: { label: "zählt immer", icon: "alert" },
  strict: { label: "zählt bei „streng“", icon: "strict" },
  hinweis: { label: "Hinweis", icon: "note" },
};
const WEIGHT_ORDER = ["immer", "strict", "hinweis"];
// Wording follows the status legend in references/ihk-anforderungen.md.
const STUFE = { "V": "verbindlich", "V (soll)": "Soll-Vorgabe", "E": "Empfehlung", "P": "Prüferpraxis",
  "P-A": "Prüferpraxis: Ablehnungsgrund", "P-H": "Prüferpraxis: Hinweis", "A": "andere IHK", "NV": "nicht verifiziert" };
const FACT = { seiten: ["Seiten", ""], mb: ["Dateigröße", " MB"], woerter_quelle: ["Wörter in der Quelle", ""] };
const COVER = { abgrenzung: "Abgrenzung", schnittstellen: "Schnittstellen", alternativen: "Alternativen",
  wirtschaftlichkeit: "Wirtschaftlichkeit", testdoku: "Testdokumentation", kundendoku: "Kundendokumentation",
  intern_extern: "Intern oder extern", mengengeruest: "Mengengerüst", praesentationsmittel: "Präsentationsmittel" };
const MATERIAL = [
  { view: "templates", label: "Vorlagen", icon: "stack", sub: "Ausfüllbare Vorlagen als Kopie in Deinen Projektordner legen" },
  { view: "library", label: "Nachschlagen", icon: "book", sub: "Lernbeispiele und Referenzen des Skills lesen" },
  { view: "history", label: "Verlauf", icon: "clock", sub: "Frühere Prüfungen und Gespräche dieses Projekts" },
];
const CALC_VIEW = { view: "calc", label: "Rechner", icon: "coins", sub: "Amortisation, Kosten und Nutzwertanalyse mit Reglern" };
const WRITE_VIEW = { view: "write", label: "Schreiben", icon: "pen", sub: "Antrag und Doku im Programm schreiben, Befunde an der Zeile" };
const ANTRAG_VIEW = { view: "antrag-form", label: "Antrag geführt", icon: "list", sub: "Projektantrag Feld für Feld, mit Erwartung der IHK und Live-Summe" };
const materialViews = () => (calc ? [ANTRAG_VIEW, WRITE_VIEW, CALC_VIEW, ...MATERIAL] : MATERIAL);
const PLAN_VIEW = { view: "plan", label: "Fahrplan", sub: "Dein Weg zur Prüfung, ein Schritt nach dem anderen" };
const setupView = () => ({ view: "setup", label: backend.texts.setup, sub: backend.texts.setupSub });
const TOOLS = [
  ["claude", "Claude Code", "Alle Aufgaben „Mit Claude“. Ohne Claude Code kannst Du den Prompt kopieren."],
  ["pandoc", "pandoc", "DOCX, ODT, RTF und HTML lesen; jeder Export."],
  ["typst", "typst", "Export als PDF."],
  ["pdftotext", "pdftotext", "PDF-Dateien mit Textebene prüfen."],
  ["pdfinfo", "pdfinfo", "Antrag und Nachweisblatt in die Abgabe-PDF einbinden."],
  ["mmdc", "mermaid-cli", "Mermaid-Diagramme beim Export zeichnen."],
];

const mode = key => state.info.modes.find(m => m.key === key);
const action = key => state.info.actions.find(a => a.key === key);
const phase = key => state.info.phases.find(p => p.key === key);

// ------------------------------------------------------------------ forms
const filesWith = (...suffixes) => state.files.filter(f => suffixes.includes(suffix(f)));

function fileSelect(name, suffixes, emptyLabel) {
  const sel = h("select", { class: "select", name, dataset: { suffixes: suffixes.join(",") } });
  fillFileSelect(sel, emptyLabel);
  return sel;
}
function fillFileSelect(sel, emptyLabel) {
  const keep = sel.value;
  const list = filesWith(...sel.dataset.suffixes.split(","));
  sel.replaceChildren(h("option", { value: "", text: emptyLabel || sel.dataset.empty || "Keine" }),
    ...list.map(f => h("option", { value: f, text: f })));
  sel.dataset.empty = emptyLabel || sel.dataset.empty || "Keine";
  if (list.includes(keep)) sel.value = keep;
}

function field(label, control, { hint = "", wide = false } = {}) {
  const id = `f-${Math.random().toString(36).slice(2, 9)}`;
  control.id = id;
  return h("div", { class: `field${wide ? " is-wide" : ""}` },
    h("label", { for: id, text: label }), control, hint ? h("p", { class: "field-hint", text: hint }) : null);
}
const input = (name, attrs = {}) => h("input", { class: "input", name, type: "text", autocomplete: "off", ...attrs });
const select = (name, options, value) => {
  const sel = h("select", { class: "select", name }, options.map(([v, t]) => h("option", { value: v, text: t })));
  if (value !== undefined) sel.value = value;
  return sel;
};
function check(name, label, sub) {
  return h("label", { class: "check" }, h("input", { type: "checkbox", name }),
    h("span", { class: "check-text" }, h("span", { text: label }), sub ? h("small", { text: sub }) : null));
}
function segmented(name, options, value, legend) {
  return h("div", { class: "field" }, h("span", { class: "label", text: legend }),
    h("div", { class: "segmented", role: "radiogroup", "aria-label": legend }, options.map(([v, t]) =>
      h("label", {}, h("input", { type: "radio", name, value: v, checked: v === value }), h("span", { text: t })))));
}
const more = (...children) => h("details", { class: "more" }, h("summary", { text: "Weitere Optionen" }), h("div", { class: "fields" }, children));

function actionFields(key) {
  const p = state.info.profiles;
  const pages = () => [
    field("Mindestens Seiten", input("min_pages", { inputmode: "numeric", placeholder: "keine Vorgabe" })),
    field("Höchstens Seiten", input("max_pages", { inputmode: "numeric", placeholder: "keine Vorgabe" }),
      { hint: "Nur eintragen, was Deine Kammer vorgibt." }),
  ];
  if (key === "check_antrag") {
    const beruf = select("beruf", p.berufe.map(b => [b.key, `${b.kurz} · ${b.name.replace(/^Fachinformatiker\/-in Fachrichtung /, "")}`]), p.standard.beruf);
    const stunden = input("max_stunden", { inputmode: "decimal" });
    const sync = () => {
      const b = p.berufe.find(x => x.key === beruf.value);
      stunden.placeholder = b && b.max_stunden ? `${b.max_stunden} (${b.fundstelle})` : "aus dem Berufsprofil";
    };
    beruf.addEventListener("change", sync);
    sync();
    const kammer = select("kammer", p.kammern.map(k => [k.key, k.name]), p.standard.kammer);
    // The project file decides, as in the guided form and the editor; without it the standard stays.
    if (backend.can.guide) {
      // Locked until the project file is read: no pick the preset would overwrite. Submitting waits for `preset`.
      beruf.disabled = kammer.disabled = true;
      beruf.preset = projectProfile(backend, p).then(own => {
        if (own.beruf) { beruf.value = own.beruf; sync(); }
        if (own.kammer) kammer.value = own.kammer;
      }).catch(() => {}).finally(() => { beruf.disabled = kammer.disabled = false; });
    }
    return [h("div", { class: "fields" },
      field("Beruf", beruf),
      field("Kammer", kammer,
        { hint: "Prüferpraxis ist nur für belegte Kammern und Berufe ein Maßstab." }),
      field("Stundenrahmen", stunden, { hint: "Leer lassen: Wert aus der Verordnung." })),
    check("strict", "Streng prüfen", "Auch Inhalts- und Textbefunde zählen, nicht nur Rechen- und Rahmenfehler.")];
  }
  if (key === "check_doc") {
    return [h("div", { class: "fields" }, pages()),
      check("strict", "Streng prüfen", "Offene Platzhalter und mögliche Geheimnisse zählen als Befund.")];
  }
  if (key === "check_pdf") {
    return [h("div", { class: "fields" },
      field("Markdown-Quelle", fileSelect("quelle", [".md"], "Ohne Quelle"),
        { hint: "Mit Quelle zusätzlich: Wortbestand und Seiten je Kapitel." }),
      field("Höchstens MB", input("max_mb", { inputmode: "decimal", placeholder: "keine Vorgabe" })),
      pages()),
    check("strict", "Streng prüfen", "Jeder Befund an der PDF zählt.")];
  }
  if (key === "export") {
    return [segmented("format", [["pdf", "PDF"], ["docx", "DOCX"], ["html", "HTML"]], "pdf", "Format"),
      h("div", { class: "fields" },
        field("Genehmigter Antrag", fileSelect("antrag_pdf", [".pdf"], "Nicht einbinden"), { hint: "Wird nach dem Inhaltsverzeichnis eingebunden (nur PDF)." }),
        field("Nachweisblatt", fileSelect("nachweis_pdf", [".pdf"], "Nicht einbinden"), { hint: "Beide Dateien lieferst Du selbst." })),
      check("force", "Vorhandene Ausgabedatei ersetzen", "Die Markdown-Quelle wird nie überschrieben."),
      more(
        field("Deckblatt", select("deckblatt", [["", "Automatisch"], ["1", "Immer"], ["0", "Nie"]]), { hint: "Automatisch: sobald das Front-Matter eine Prüfnummer enthält." }),
        field("Inhaltsverzeichnis", select("toc", [["", "Ja"], ["0", "Nein"]])),
        field("Kopfzeile links", input("kurztitel", { placeholder: "Kurztitel" })),
        field("Fußzeile links", input("fusstext")),
        field("Word-Formatvorlage", fileSelect("reference_docx", [".docx"], "Keine"), { hint: "Nur für DOCX." }),
        h("div", { class: "field is-wide" },
          check("lof", "Abbildungsverzeichnis"), check("lot", "Tabellenverzeichnis"),
          check("number_sections", "Überschriften nummerieren", "Nur wenn das Markdown selbst keine Nummern trägt.")))];
  }
  if (key === "wirtschaftlichkeit") {
    const sub = select("sub", [["amort", "Amortisation"], ["kosten", "Projektkosten"], ["nwa", "Nutzwertanalyse"],
      ["tco", "Gesamtkosten über Jahre"], ["strom", "Stromkosten"]], "amort");
    const group = (name, ...children) => h("div", { class: "fields", dataset: { sub: name } }, children);
    const groups = [
      group("amort",
        field("Investition (€)", input("investition", { inputmode: "decimal", placeholder: "3.710" })),
        field("Einsparung je Periode (€)", input("einsparung", { inputmode: "decimal", placeholder: "385" })),
        field("Laufende Zusatzkosten (€)", input("laufend", { inputmode: "decimal", placeholder: "0" })),
        field("Periode", input("periode", { placeholder: "Monat" }))),
      group("kosten",
        field("Posten, einer je Zeile", h("textarea", { class: "textarea is-mono", name: "posten", rows: "4", placeholder: "Prüfling:40h*15\nFachgespräche:4h*55\nHardware:1890" }),
          { wide: true, hint: "Name:Stunden h*Satz oder Name:Betrag" })),
      group("nwa",
        field("Punkteskala", input("skala", { placeholder: "1-10" }),
          { hint: "Die CSV-Datei wählst Du oben: Kriterium;Gewicht;Alternative1;Alternative2;…" })),
      group("tco",
        field("Jahre", input("jahre", { inputmode: "numeric", placeholder: "5" })),
        field("Alternativen, eine je Zeile", h("textarea", { class: "textarea is-mono", name: "alternativen", rows: "3", placeholder: "A:einmalig=5000,jaehrlich=1200\nB:einmalig=0,jaehrlich=2400" }), { wide: true })),
      group("strom",
        field("Leistung (Watt)", input("watt", { inputmode: "decimal", placeholder: "180" })),
        field("Preis je kWh (€)", input("preis", { inputmode: "decimal", placeholder: "0,32" })),
        field("Stunden im Jahr", input("stunden", { inputmode: "decimal", placeholder: "8760" }))),
    ];
    const sync = () => groups.forEach(g => { g.hidden = g.dataset.sub !== sub.value; });
    sub.addEventListener("change", sync);
    sync();
    return [h("div", { class: "fields" }, field("Rechnung", sub)), ...groups,
      h("p", { class: "field-hint", text: "Zahlen in deutscher Schreibweise: 1.890 und 1.890,50 sind Tausender, 14,02 ist eine Dezimalzahl." })];
  }
  return [];
}

function collect(form) {
  const params = {};
  for (const el of form.elements) {
    if (!el.name || el.closest("[hidden]")) continue;
    if (el.type === "checkbox") params[el.name] = el.checked;
    else if (el.type === "radio") { if (el.checked) params[el.name] = el.value; }
    else params[el.name] = el.value;
  }
  return params;
}

const needsFile = (key, params) => key !== "wirtschaftlichkeit" || params.sub === "nwa";

function fileNoteText(key, sub) {
  if (key === "wirtschaftlichkeit" && sub !== "nwa") return "Diese Rechnung braucht keine Datei.";
  if (key.startsWith("m:")) return state.file ? `Datei: ${state.file}` : `Ohne Datei: ${backend.texts.aiSubject} fragt nach, was fehlt.`;
  if (!state.file) return "Oben in der Leiste eine Datei wählen.";
  return `Datei: ${state.file}`;
}
function updateFileNotes() {
  for (const pane of state.panes.values()) {
    const note = $("[data-file-note]", pane);
    if (!note) continue;
    const sub = $("select[name=sub]", pane);
    note.textContent = fileNoteText(note.dataset.fileNote, sub ? sub.value : "");
    pane.querySelectorAll("select[data-suffixes]").forEach(sel => fillFileSelect(sel));
  }
}

// ------------------------------------------------------------------ results of local checks
function weightKey(b) { return WEIGHT[b.gewicht] ? b.gewicht : "hinweis"; }

function findingRow(b, file, hints) {
  const w = weightKey(b);
  const canJump = Boolean(b.zeile && file && [".md", ".txt", ".csv", ".html"].includes(suffix(file)));
  const meta = [];
  if (b.stelle) meta.push(h("span", { text: b.stelle }));
  meta.push(h("span", { text: WEIGHT[w].label }));
  meta.push(h("code", { text: b.regel || "" }));
  const body = [icon(WEIGHT[w].icon),
    h("span", { class: "finding-text" }, b.stufe ? h("span", { class: "tag", title: `Stufe der Vorgabe: ${b.stufe}`, text: STUFE[b.stufe] || b.stufe }) : null, b.befund || ""),
    h("span", { class: "finding-line", text: b.zeile ? `Zeile ${b.zeile}` : "" }),
    (b.hinweise || []).map(id => h("span", { class: "finding-hint", text: hints[id] || id })),
    h("span", { class: "finding-meta" }, meta)].flat();
  if (!canJump) return h("div", { class: "finding", dataset: { weight: w } }, body);
  return h("button", { type: "button", class: "finding", dataset: { weight: w },
    title: "In der Dateivorschau zeigen", onclick: () => jumpTo(file, b.zeile) }, body);
}

function findingsBlock(befunde, file, hints = {}) {
  const counts = Object.fromEntries(WEIGHT_ORDER.map(w => [w, befunde.filter(b => weightKey(b) === w).length]));
  const sorted = [...befunde].sort((a, b) => WEIGHT_ORDER.indexOf(weightKey(a)) - WEIGHT_ORDER.indexOf(weightKey(b)) || (a.zeile || 1e9) - (b.zeile || 1e9));
  const list = h("div", { class: "findings" });
  const name = `filter-${Math.random().toString(36).slice(2, 8)}`;
  const options = [["alle", `Alle ${befunde.length}`], ...WEIGHT_ORDER.filter(w => counts[w]).map(w => [w, `${WEIGHT[w].label} ${counts[w]}`])];
  const draw = which => {
    const rows = sorted.filter(b => which === "alle" || weightKey(b) === which).map(b => findingRow(b, file, hints));
    list.replaceChildren(...rows);
  };
  const filter = h("div", { class: "segmented", role: "radiogroup", "aria-label": "Befunde filtern" }, options.map(([v, t], i) =>
    h("label", {}, h("input", { type: "radio", name, value: v, checked: i === 0, onchange: () => draw(v) }), h("span", { text: t }))));
  draw("alle");
  const legend = h("p", { class: "legend" }, WEIGHT_ORDER.map(w => h("span", { dataset: { weight: w } }, icon(WEIGHT[w].icon), WEIGHT[w].label)));
  return [h("div", { class: "findings-bar" }, options.length > 2 ? filter : h("span"), legend), list];
}

function factsBlock(report) {
  const facts = [];
  const add = (label, value, small) => facts.push(h("div", { class: "fact" }, h("dt", { text: label }),
    h("dd", {}, value, small ? h("small", { text: ` ${small}` }) : null)));
  if ("gesamt_stunden" in report) {
    if (report.gesamt_stunden !== null) add("Gesamtstunden", `${fmtNum(report.gesamt_stunden)} h`, report.rahmen_stunden ? `von ${fmtNum(report.rahmen_stunden)} h Rahmen` : "");
    if (report.doku_stunden !== null && report.doku_stunden !== undefined) add("Dokumentation", `${fmtNum(report.doku_stunden)} h`);
  }
  if ("woerter" in report) add("Wörter", fmtNum(report.woerter));
  if ("seiten_geschaetzt" in report) add("Seiten", fmtNum(report.seiten_geschaetzt), "geschätzt");
  const known = new Set(["datei", "exit_code", "exit_grund", "profil", "quelle", "befunde", "gesamt_stunden", "rahmen_stunden",
    "doku_stunden", "woerter", "seiten_geschaetzt", "beruf", "kammer", "fehler", "prueferpraxis_belegt"]);
  for (const [k, v] of Object.entries(report)) {
    if (known.has(k) || !FACT[k] || typeof v !== "number") continue;
    add(FACT[k][0], fmtNum(v) + FACT[k][1]);
  }
  return facts.length ? h("dl", { class: "facts" }, facts) : null;
}

function antragTables(report) {
  const out = [];
  if (Array.isArray(report.phasen) && report.phasen.length) {
    out.push(h("h3", { text: "Zeitplanung, wie das Skript sie gelesen hat" }),
      h("table", { class: "sheet-table" },
        h("thead", {}, h("tr", {}, h("th", { class: "num", text: "Zeile" }), h("th", { text: "Phase" }), h("th", { class: "num", text: "Stunden" }))),
        h("tbody", {}, report.phasen.map(p => h("tr", {}, h("td", { class: "num", text: p.zeile ?? "" }), h("td", { text: p.text || "" }),
          h("td", { class: "num", text: p.stunden === null || p.stunden === undefined ? "" : `${fmtNum(p.stunden)} h` }))))));
  }
  if (report.abdeckung && typeof report.abdeckung === "object") {
    out.push(h("h3", { text: "Stichworte im Antrag" }),
      h("table", { class: "sheet-table" },
        h("tbody", {}, Object.entries(report.abdeckung).map(([k, v]) =>
          h("tr", {}, h("td", { text: COVER[k] || pretty(k) }), h("td", { text: v ? "Hinweis gefunden" : "kein Hinweis gefunden" }))))));
  }
  return out;
}

function vermerk(r, ctx) {
  const report = r.report;
  const cell = (label, value, cls = "") => h("div", { class: cls }, h("dt", { text: label }), h("dd", {}, value));
  const script = r.action === "export" ? "export.sh" : `${r.action}.py`;
  const n = report && Array.isArray(report.befunde) ? String(report.befunde.length) : "–";
  return h("dl", { class: "vermerk", "aria-label": "Prüfvermerk" },
    cell("Prüfvermerk", "Was geprüft wurde, womit, und was nicht.", "is-4 vermerk-head"),
    cell("Datei", ctx.file || "–", "is-2"),
    cell("Profil", (report && report.profil) || "–", "is-2 is-end"),
    cell("Prüfskript", script),
    cell("Regelstand", `abschlussarbeit ${state.info.skill_version || ""}`.trim()),
    cell("Zeitpunkt", fmtTime(ctx.time)),
    cell("Befunde", n, "is-end"),
    cell("Ergebnis", h("strong", { text: r.meaning }), "is-4"),
    cell("Nicht geprüft", r.not_checked || "–", "is-4 is-last"));
}

function techDetails(r) {
  const cmd = r.cmd.map(a => (/\s/.test(a) ? `"${a}"` : a)).join(" ");
  const env = Object.entries(r.env || {}).map(([k, v]) => `${k}=${v}`).join("\n");
  const cap = s => (s.length > 20000 ? s.slice(0, 20000) + "\n… (gekürzt)" : s);
  return h("details", { class: "tech" }, h("summary", { text: "Technische Details" }),
    h("pre", { class: "code", text: `${env ? env + "\n" : ""}${cmd}\n\nExit-Code ${r.exit_code}` }),
    r.stdout && r.stdout.trim() ? h("pre", { class: "code", text: cap(r.stdout) }) : null,
    r.stderr && r.stderr.trim() ? h("pre", { class: "code", text: cap(r.stderr) }) : null);
}

function resultHead(stateKey, title, sub) {
  const icons = { immer: "alert", strict: "strict", ok: "note", none: "none" };
  return h("div", { class: "result-head", dataset: { state: stateKey } }, icon(icons[stateKey]),
    h("div", {}, h("p", { class: "result-title", text: title }), sub ? h("p", { class: "result-sub", text: sub }) : null));
}

function renderScriptResult(r, ctx) {
  const out = h("section", { class: "result", "aria-label": "Ergebnis" });
  const report = r.report;
  if (report && Array.isArray(report.befunde)) {
    const befunde = report.befunde;
    const stateKey = r.exit_code === 1 ? (befunde.some(b => b.gewicht === "immer") ? "immer" : "strict") : "ok";
    const title = befunde.length === 0 ? "Kein Befund der geprüften Art" : `${befunde.length} ${befunde.length === 1 ? "Befund" : "Befunde"}`;
    const scope = r.action === "check_antrag"
      ? "Da hier nur Rechnung, Rahmen und Stichworte geprüft wurden, lass Ziele, Begründungen und Wirtschaftlichkeit über „IHK-Vorgaben prüfen“ mit KI inhaltlich prüfen."
      : "Kein Urteil über die Abgabe. Was nicht geprüft wurde, steht im Prüfvermerk.";
    const grund = befunde.length === 0 ? scope
      : report.exit_grund ? report.exit_grund.replace(/^./, c => c.toUpperCase()) + "." : "";
    out.append(resultHead(stateKey, title, grund));
    const facts = factsBlock(report);
    if (facts) out.append(facts);
    for (const w of (report.quelle && report.quelle.warnungen) || []) out.append(notice(w));
    if (befunde.length) out.append(...findingsBlock(befunde, ctx.file, report.hinweistexte));
    if (r.action === "check_antrag") out.append(...antragTables(report));
  } else if (r.action === "check_doc" || r.action === "check_antrag" || r.action === "check_pdf") {
    const why = (report && report.fehler) || r.stderr.trim() || r.meaning;
    out.append(resultHead("none", "Nichts geprüft", why));
  } else if (r.exit_code === 0) {
    out.append(resultHead("ok", r.action === "export" ? "Export geschrieben" : "Gerechnet", r.action === "export" ? r.meaning : ""));
    if (r.stdout.trim()) {
      out.append(r.action === "export" ? h("pre", { class: "code", text: r.stdout.trim() })
        : mdEl(r.stdout));
    }
  } else {
    out.append(resultHead("none", r.action === "export" ? "Nichts exportiert" : "Nichts berechnet", r.meaning),
      h("pre", { class: "code", text: (r.stderr.trim() || r.stdout.trim()).slice(0, 2000) }));
  }
  out.append(vermerk(r, ctx), techDetails(r));
  return out;
}

function rememberMarkers(r, file) {
  const report = r.report;
  if (!file || !report || !Array.isArray(report.befunde)) return;
  const map = new Map();
  for (const b of report.befunde) {
    if (!b.zeile) continue;
    const w = weightKey(b);
    const old = map.get(b.zeile);
    if (!old || WEIGHT_ORDER.indexOf(w) < WEIGHT_ORDER.indexOf(old)) map.set(b.zeile, w);
  }
  state.markers.set(file, map);
  if (state.preview.loaded === file) paintMarkers();
}

// ------------------------------------------------------------------ panes: local action
// Before an export: what the last check of the file says, and the choice to check first or to export anyway (#93).
function exportQuestion(gate, proceed) {
  const n = `${gate.anzahl} ${gate.anzahl === 1 ? "Befund" : "Befunde"}`;
  const [text, sub] = gate.art === "ki" ? ["Offene KI-Befunde", "Du entscheidest, ob Du trotzdem exportierst."] : gate.art === "ungeprueft"
    ? ["Für diese Datei liegt kein Prüfergebnis vor.", "Offene Platzhalter und Rechenfehler stünden unverändert im Export."]
    : gate.art === "geaendert"
      ? ["Die Datei wurde seit der letzten Prüfung geändert.", `Die Prüfung vom ${fmtTime(gate.zeit)} zeigte ${n}. Ob sie noch gelten, zeigt erst eine neue Prüfung.`]
      : [`Die letzte Prüfung zeigt noch ${n}.`, `${gate.ohnePlan ? "" : "Sie stehen als Aufgaben im Fahrplan. "}Der Export übernimmt den Text so, wie er ist.`];
  return h("div", { class: "form" }, notice(text, { sub }), gate.ki ? notice(gate.ki) : null,
    h("div", { class: "actions" },
      h("button", { type: "button", class: "btn is-primary", text: "Erst prüfen", onclick: () => openTool(`a:${gate.pruefung || "check_doc"}`) }),
      h("button", { type: "button", class: "btn", text: "Trotzdem exportieren", onclick: proceed })));
}

function buildActionPane(key) {
  const a = action(key);
  const result = h("div");
  const progress = h("p", { class: "aside-line", role: "status" });
  const fileNote = h("span", { class: "actions-note", dataset: { fileNote: key } });
  const labels = { check_antrag: "Antrag prüfen", check_doc: "Dokument prüfen", check_pdf: "PDF messen", wirtschaftlichkeit: "Rechnen", export: "Exportieren" };
  const submit = h("button", { type: "submit", class: "btn is-primary", text: labels[key] || "Ausführen" });
  const form = h("form", { class: "form", novalidate: true }, actionFields(key), h("div", { class: "actions" }, submit, fileNote));
  form.addEventListener("change", updateFileNotes);
  let confirmed = false;   // export only: the learner has read what the last check says and exports anyway
  form.addEventListener("submit", async ev => {
    ev.preventDefault();
    await Promise.all([...form.elements].map(el => el.preset));   // a preset still loading (profile of the project file)
    const params = collect(form);
    if (needsFile(key, params)) {
      if (!state.file) {
        result.replaceChildren(notice("Wähle zuerst oben in der Leiste die Datei, die geprüft werden soll.", { error: true }));
        result.firstChild.scrollIntoView({ block: "nearest" });
        $("#file").focus();
        return;
      }
      params.file = state.file;
    }
    if (key === "export" && guide && !confirmed) {
      const gate = await guide.exportCheck(params.file).catch(e => { console.error("guide", e); return null; });
      if (gate) {
        result.replaceChildren(exportQuestion(gate, () => { confirmed = true; form.requestSubmit(); }));
        result.firstChild.scrollIntoView({ block: "nearest" });
        return;
      }
    }
    confirmed = false;
    submit.disabled = true;
    submit.classList.add("is-busy");
    setBusy(1);
    const project = state.info.project_dir;
    try {
      const r = await backend.runScript(key, params, text => { progress.textContent = text; });
      if (state.info.project_dir !== project) return;   // the project changed meanwhile: this result belongs to the old one
      const ctx = { file: params.file || "", time: null };
      result.replaceChildren(renderScriptResult(r, ctx));
      rememberMarkers(r, params.file);
      if (guide) {
        const extra = await guide.afterRun(key, params.file, r).catch(e => { console.error("guide", e); return null; });
        if (extra) result.firstChild.after(extra);
      }
      if (key === "export" && r.exit_code === 0) { await refreshFiles(); toast("Export geschrieben"); }
      result.firstChild.scrollIntoView({ block: "nearest" });
    } catch (e) {
      result.replaceChildren(notice(e.message, { error: true }));
    } finally {
      progress.textContent = "";
      submit.disabled = false;
      submit.classList.remove("is-busy");
      setBusy(-1);
      refreshHistory();
    }
  });
  return h("div", { class: "detail-inner" },
    h("h2", { text: a.label }), h("p", { class: "lede", text: a.purpose + "." }),
    h("p", { class: "aside-line", text: backend.texts.runsWhere }),
    form, progress, result);
}

// ------------------------------------------------------------------ panes: Claude mode
const openSteps = new WeakMap();   // talk element -> the group of working steps still being filled

const sourceLabel = e => e.model && e.host ? `${e.model} (${e.host})` : e.model || e.host;

function renderEvents(talk, events) {
  let steps = openSteps.get(talk) || null;
  const stepList = () => {
    if (!steps) {
      const ul = h("ul");
      const summary = h("summary");
      steps = { ul, summary, n: 0 };
      talk.append(h("details", { class: "steps" }, summary, ul));
    }
    return steps;
  };
  for (const ev of events) {
    if (ev.kind === "user") {
      steps = null;
      if (ev.text) talk.append(h("div", { class: "turn is-user" }, h("p", { class: "turn-who", text: "Du" }), h("div", { class: "turn-body", text: ev.text })));
    } else if (ev.kind === "text") {
      steps = null;
      // A streamed answer arrives as growing snapshots of the same block: replace, do not append.
      const shown = ev.block && [...talk.querySelectorAll(".turn[data-block]")].find(t => t.dataset.block === ev.block);
      const speaker = sourceLabel(ev) || backend.texts.aiName;
      if (shown) { shown.firstChild.textContent = speaker; shown.lastChild.replaceWith(mdEl(ev.text)); }
      else {
        const turn = h("div", { class: "turn", dataset: ev.block ? { block: ev.block } : {} }, h("p", { class: "turn-who", text: speaker }), mdEl(ev.text));
        talk.append(turn);
      }
    } else if (ev.kind === "tool") {
      const s = stepList();
      s.ul.append(h("li", { text: ev.text }));
      s.n += 1;
      s.summary.textContent = `${s.n} ${s.n === 1 ? "Arbeitsschritt" : "Arbeitsschritte"}`;
    } else if (ev.kind === "result") {
      steps = null;
      if (ev.is_error) talk.append(notice(ev.text || `${backend.texts.aiSubject} meldet einen Fehler.`, { error: true }));
      const bits = [];
      if (ev.duration_ms) bits.push(`${Math.round(ev.duration_ms / 1000)} s`);
      if (typeof ev.cost_usd === "number") bits.push(`${ev.cost_usd.toFixed(3)} USD`);
      if (ev.denials && ev.denials.length) bits.push(`nicht erlaubt: ${[...new Set(ev.denials)].join(", ")}`);
      if (bits.length) talk.append(h("p", { class: "run-meta", text: bits.join(" · ") }));
    } else if (ev.kind === "error") {
      steps = null;
      talk.append(notice(ev.text || "Fehler", { error: true }));
    } else if (ev.kind === "log" && ev.text) {
      talk.append(h("p", { class: "run-meta", text: ev.text }));
    }
  }
  if (steps) openSteps.set(talk, steps); else openSteps.delete(talk);
}

// Below a finished answer with a take-over block: shows it for editing and appends it to projektakte.md after confirmation.
// Only where the app can write files itself (web version); the AI writes nothing.
function offerAkte(talk, answer, historyId) {
  talk.querySelectorAll(".akte-offer").forEach(el => el.remove());
  if (!backend.can.write || !backend.saveAkteAnswer || answer?.kind !== "text" || answer.partial || answer.akteSaved) return;
  const block = extractBlock(answer.text);
  if (!block) return;
  const box = h("div", { class: "akte-offer" });
  const button = h("button", { type: "button", class: "btn", text: "In die Projektakte übernehmen", onclick: () => {
    const edit = h("textarea", { class: "textarea", rows: "10", "aria-label": "Text für die Projektakte" });
    edit.value = block;
    const msg = h("div");
    const ok = h("button", { type: "button", class: "btn is-primary", text: "Jetzt übernehmen", onclick: async () => {
      if (!edit.value.trim()) { msg.replaceChildren(notice("Der Text ist leer.", { error: true })); return; }
      ok.disabled = true;
      try {
        await backend.saveAkteAnswer(historyId, answer, edit.value);
        await refreshFiles();
        toast("In die Projektakte übernommen");
        box.replaceChildren(notice("In die Projektakte übernommen.", { sub: `Die Datei ${AKTE} steht unter „Deine Dateien“.` }));
      } catch (e) {
        ok.disabled = false;
        msg.replaceChildren(notice(e.message, { error: true }));
      }
    } });
    box.replaceChildren(h("div", { class: "form" },
      h("p", { class: "field-hint", text: `Die KI fügt nichts selbst ein. Du prüfst den Text und er kommt ans Ende von ${AKTE}. Es wird nichts überschrieben.` }),
      edit, h("div", { class: "actions" }, ok, h("button", { type: "button", class: "btn", text: "Abbrechen", onclick: () => box.replaceChildren(h("div", { class: "actions" }, button)) })), msg));
  } });
  box.append(h("div", { class: "actions" }, button));
  talk.append(box);
}

// One conversation: start, follow up, cancel. Used by mode panes and by the history.
function conversation({ modeKey, getPayload, permission }) {
  const talk = h("div", { class: "talk", "aria-live": "polite" });
  const text = h("textarea", { class: "textarea", rows: "3", placeholder: "Antwort oder Rückfrage" });
  const send = h("button", { type: "submit", class: "btn is-primary", text: "Senden" });
  const cancel = h("button", { type: "button", class: "btn", hidden: true }, icon("stop"), "Abbrechen");
  const composer = h("form", { class: "composer", hidden: true },
    h("label", { class: "turn-who", text: "Weiter im Gespräch" }), text,
    h("div", { class: "actions" }, send, h("span", { class: "actions-note", text: "Strg oder ⌘ + Eingabe sendet." })));
  const chat = { talk, composer, cancel, session: null, historyId: null, running: false, onstate: () => {} };

  const setRunning = (on, answer) => {
    chat.running = on;
    offerAkte(talk, answer, chat.historyId);
    cancel.hidden = !on;
    composer.hidden = on || !chat.session || !state.info.claude;
    send.disabled = on;
    chat.onstate(on);
  };
  chat.start = async (payload, echo) => {
    if (state.job) { toast(`Es läuft schon eine Anfrage an ${backend.texts.aiName}.`); return; }
    try {
      const job = await backend.startRun(payload);
      renderEvents(talk, [{ kind: "user", text: echo }]);
      state.job = { id: job, chat, since: 0, project: guide?.epoch };
      setBusy(1);
      setRunning(true);
      poll();
      return true;
    } catch (e) {
      talk.append(notice(e.message, { error: true }));
      return false;
    }
  };
  chat.finish = answer => setRunning(false, answer);
  chat.load = entry => {
    chat.session = entry.canResume === false ? null : entry.session_id || null;
    chat.historyId = entry.id || null;
    renderEvents(talk, entry.events || []);
    setRunning(false, entry.exit_code === 0 ? entry.events?.at(-1) : null);
  };
  composer.addEventListener("submit", ev => {
    ev.preventDefault();
    const answer = text.value.trim();
    if (!answer) return;
    chat.start({ ...(getPayload ? getPayload() : { mode: modeKey, permission }), request: answer,
      session_id: chat.session, history_id: chat.historyId, followup: true }, answer).then(started => {
      if (started && text.value.trim() === answer) text.value = "";
    });
  });
  text.addEventListener("keydown", ev => { if (ev.key === "Enter" && (ev.ctrlKey || ev.metaKey)) composer.requestSubmit(); });
  cancel.addEventListener("click", () => state.job && backend.cancelRun(state.job.id).catch(e => toast(e.message)));
  return chat;
}

async function poll() {
  const job = state.job;
  if (!job) return;
  try {
    const snap = await backend.runStatus(job.id, job.since);
    job.since = snap.next;
    renderEvents(job.chat.talk, snap.events);
    if (snap.events.length) job.lastEvent = snap.events.at(-1);
    // Follow the output while the run is live and the conversation is on screen.
    if (snap.events.length && job.chat.talk.isConnected && job.chat.talk.lastElementChild) {
      job.chat.talk.lastElementChild.scrollIntoView({ block: "end", behavior: "smooth" });
    }
    if (snap.session_id) job.chat.session = snap.session_id;
    if (snap.history_id) job.chat.historyId = snap.history_id;
    if (!snap.done) { setTimeout(poll, 700); return; }
    if (snap.review && guide && job.project === guide.epoch) {
      const message = await guide.recordReview(snap.review);
      job.chat.talk.append(notice(message));
    }
    if (snap.exit_code) job.lastEvent = null;
    if (snap.exit_code && backend.can.aiFiles !== false) job.chat.talk.append(h("p", { class: "run-meta", text: `Claude Code beendet mit Exit-Code ${snap.exit_code}.` }));
  } catch (e) {
    job.lastEvent = null;
    job.chat.talk.append(notice(e.message, { error: true }));
  }
  state.job = null;
  setBusy(-1);
  job.chat.finish(job.lastEvent);
  refreshHistory();
}

function notForLine(m) {
  if (!m.not_for) return null;
  const parts = m.not_for.split(/(`\/fisi-[a-z]+`)/);
  const line = h("p", { class: "aside-line" }, "Nicht dafür: ");
  for (const part of parts) {
    const ref = part.match(/^`\/fisi-([a-z]+)`$/);
    const target = ref && mode(ref[1]);
    if (target) line.append(h("button", { type: "button", class: "link", text: target.label, onclick: () => openTool(`m:${target.key}`) }));
    else line.append(part.replace(/`/g, ""));
  }
  return line;
}

function buildModePane(key) {
  const m = mode(key);
  const hasClaude = Boolean(state.info.claude);
  const request = h("textarea", { class: "textarea", name: "request", rows: "4",
    placeholder: m.without_input ? `Leer lassen: ${backend.texts.aiSubject} wird ${m.without_input.replace(/^./, c => c.toLowerCase())}` : "" });
  const model = input("model", { placeholder: backend.can.aiFiles === false ? "Wie unter „Deine Dateien“ eingestellt" : "Standard von Claude Code" });
  const start = h("button", { type: "submit", class: "btn is-primary", text: m.chat ? "Gespräch starten" : "Starten", disabled: !hasClaude });
  const promptBox = h("pre", { class: "code", hidden: true });
  const form = h("form", { class: "form", novalidate: true },
    field("Dein Anliegen", request, { wide: true, hint: m.input ? `Der Modus erwartet: ${m.input.replace(/[<>\[\]]/g, "")}. Die Datei wählst Du oben in der Leiste.` : "" }),
    ...(backend.can.aiFiles === false
      ? [h("p", { class: "field-hint", text: "Die KI antwortet hier nur und ändert keine Dateien. Vorschläge übernimmst Du selbst, zum Beispiel unter „Schreiben“." })]
      : state.info.claude_unsafe
      ? [h("p", { class: "field-hint", text: "Ohne Rechteprüfung gestartet (FISI_CLAUDE_UNSAFE=1): Claude darf in diesem Lauf alle Befehle ausführen und überall schreiben, auch außerhalb des Projektordners." })]
      : [segmented("permission", [["read", "Nur lesen"], ["edit", "Dateien ändern"]], "read", "Was Claude darf"),
         h("p", { class: "field-hint", text: "„Dateien ändern“ erlaubt Claude, Dateien in Deinem Projektordner zu schreiben. Der Skill-Ordner bleibt unberührt." })]),
    ...(key === "fachgespraech"
      ? [segmented("ausschuss", [["keine", "Keine besondere Rolle"], ["kunde", "Kunde"], ["geschaeftsleitung", "Geschäftsleitung"],
          ["projektteam", "Projektteam / IT-Betrieb"]], "keine", "Rolle des Ausschusses in Deiner Präsentation"),
         segmented("rolle", [["gemischt", "Gemischt"], ["fachlich", "Fachlich-technisch"], ["wirtschaftlich", "Wirtschaftlich"],
          ["kritisch", "Kritisch nachhakend"], ["vorschlagen", "Vorschlagen lassen"]], "gemischt", "Prüferrolle"),
         h("p", { class: "field-hint", text: "Nur Texteingabe. Am Ende gibt es Punkte und eine Note als unverbindliche Übungseinschätzung: keine Prognose, kein Bestehen." })]
      : []),
    more(field("Modell", model, { hint: "Leer lassen, wenn Du nichts Bestimmtes brauchst." })));
  const payload = () => ({ mode: key, file: state.file, ...collect(form) });
  const chat = conversation({ modeKey: key, getPayload: payload });
  const showPrompt = h("button", { type: "button", class: "btn", text: "Prompt anzeigen", onclick: async () => {
    if (!promptBox.hidden) { promptBox.hidden = true; showPrompt.textContent = "Prompt anzeigen"; return; }
    try { promptBox.textContent = await backend.prompt(payload()); promptBox.hidden = false; showPrompt.textContent = "Prompt ausblenden"; }
    catch (e) { toast(e.message); }
  } });
  const copyPrompt = h("button", { type: "button", class: "btn", text: "Prompt kopieren", onclick: async () => {
    try { await navigator.clipboard.writeText(await backend.prompt(payload())); toast("Prompt kopiert"); }
    catch (e) { toast(e.message); }
  } });
  const status = claudeStatusLine();
  if (status) form.prepend(status);
  form.append(h("div", { class: "actions" }, start, chat.cancel, showPrompt, copyPrompt,
    h("span", { class: "actions-note", dataset: { fileNote: `m:${key}` } })));
  chat.onstate = on => { start.disabled = on || !hasClaude; start.classList.toggle("is-busy", on); };
  form.addEventListener("submit", ev => {
    ev.preventDefault();
    chat.session = null;
    chat.historyId = null;
    chat.talk.replaceChildren();
    const p = payload();
    // The request now stands in the conversation; an emptied field cannot be sent twice or added to by mistake.
    chat.start(p, [p.file ? `Datei: ${p.file}` : "", p.request.trim()].filter(Boolean).join("\n") || "(ohne Anliegen gestartet)")
      .then(ok => { if (ok) request.value = ""; });
  });
  return h("div", { class: "detail-inner" },
    h("h2", { text: m.label }), h("p", { class: "lede", text: m.purpose ? m.purpose + "." : "" }), notForLine(m),
    hasClaude ? null : h("div", { class: "form" }, notice(backend.aiEnabled && !backend.aiEnabled() ? "KI ausgeschaltet. Unter „Deine Dateien“ kannst Du sie einschalten." : backend.texts.noClaude || "Claude Code wurde auf diesem Rechner nicht gefunden.",
      { sub: backend.texts.noClaude ? "" : "Du kannst den Prompt kopieren und in Claude einfügen. Die Aufgaben „Ohne KI“ funktionieren ohne Claude Code." })),
    form, promptBox, chat.talk, chat.composer);
}

// ------------------------------------------------------------------ list + detail scaffolding
function row({ id, title, sub, meta, iconName, selected, onselect }) {
  return h("button", { type: "button", class: "row", role: "tab", id: `row-${id.replace(/[^\w-]/g, "-")}`,
    "aria-selected": selected ? "true" : "false", tabindex: selected ? "0" : "-1", dataset: { id }, onclick: onselect },
    icon(iconName), h("span", { class: "row-title", text: title }),
    sub ? h("span", { class: "row-sub", text: sub }) : null,
    meta ? h("span", { class: "row-meta" }, meta.map(t => h("span", { text: t }))) : null);
}

// A tablist holds tabs and nothing else; headings, notes and buttons sit beside it in the .list container.
function tabs(label, ...rows) {
  const all = rows.flat();
  if (!all.length) return h("div", { hidden: true });   // a tablist without a tab is not valid: no role then
  return h("div", { role: "tablist", "aria-orientation": "vertical", "aria-label": label }, ...all);
}

function listKeys(list) {
  list.addEventListener("keydown", ev => {
    if (!["ArrowDown", "ArrowUp", "Home", "End"].includes(ev.key)) return;
    const rows = [...list.querySelectorAll(".row")];
    const i = rows.indexOf(document.activeElement);
    if (i < 0) return;
    const next = ev.key === "Home" ? rows[0] : ev.key === "End" ? rows[rows.length - 1] : rows[i + (ev.key === "ArrowDown" ? 1 : -1)];
    if (next) { ev.preventDefault(); next.focus(); next.click(); }
  });
}

function mount(list, detail) {
  const main = $("#main");
  const nodes = [];
  if (list) { list.classList.add("list"); listKeys(list); nodes.push(list); }
  nodes.push(h("div", { class: "detail", role: list ? "tabpanel" : null }, detail));
  main.replaceChildren(...nodes);
  syncRun();
}
function setDetail(inner) {
  const detail = $("#main .detail");
  detail.replaceChildren(inner);
  detail.scrollTop = 0;
  syncRun();
}

// The toolbar carries the primary action of the open task; it mirrors the form's own submit button.
function runTarget() {
  if (!state.view.startsWith("phase:")) return null;
  return $('#main .detail .form > .actions > .btn.is-primary[type="submit"]');
}
function syncRun() {
  const btn = $("#tb-run");
  const target = runTarget();
  btn.hidden = !target;
  $("#app").dataset.run = target ? "bar" : "form";
  if (!target) return;
  btn.textContent = target.textContent;
  btn.disabled = target.disabled;
  btn.classList.toggle("is-busy", target.classList.contains("is-busy"));
}
function markSelected(id) {
  document.querySelectorAll("#main .row").forEach(r => {
    const on = r.dataset.id === id;
    r.setAttribute("aria-selected", on ? "true" : "false");
    r.tabIndex = on ? 0 : -1;
  });
}

// ------------------------------------------------------------------ view: phase
function paneFor(toolId) {
  if (toolId.startsWith("g:")) return guide.phasePane(toolId.slice(2));   // always fresh: progress changes elsewhere
  if (!state.panes.has(toolId)) {
    const [kind, key] = toolId.split(":");
    state.panes.set(toolId, kind === "a" ? buildActionPane(key) : buildModePane(key));
    updateFileNotes();
  }
  return state.panes.get(toolId);
}

function openTool(toolId) {
  const current = phase(state.view.replace("phase:", ""));
  const [kind, key] = toolId.split(":");
  const inPhase = p => (kind === "g" ? p.key === key : (kind === "a" ? p.actions : p.modes).includes(key));
  if (!current || !inPhase(current)) {
    const target = state.info.phases.find(inPhase);
    if (!target) return;
    state.selected[target.key] = toolId;
    go(`phase:${target.key}`);
    return;
  }
  state.selected[current.key] = toolId;
  markSelected(toolId);
  setDetail(paneFor(toolId));
}

function viewPhase(p) {
  const list = h("div");
  const ids = [...(guide ? [`g:${p.key}`] : []), ...p.actions.map(k => `a:${k}`), ...p.modes.map(k => `m:${k}`)];
  const selected = ids.includes(state.selected[p.key]) ? state.selected[p.key] : ids[0];
  state.selected[p.key] = selected;
  if (ids.length === 1) { mount(null, paneFor(selected)); return; }
  if (guide) list.append(tabs(`Schritte in ${p.label}`, row({ id: `g:${p.key}`, title: "Schritte", sub: "Was in dieser Phase zu tun ist", iconName: "list", selected: selected === `g:${p.key}`, onselect: () => openTool(`g:${p.key}`) })));
  if (p.actions.length) {
    list.append(h("h2", { class: "list-heading", text: "Ohne KI" }), tabs(`Aufgaben ohne KI in ${p.label}`, p.actions.map(k => {
      const a = action(k);
      return row({ id: `a:${k}`, title: a.label, sub: a.purpose, iconName: ACTION_ICON[k] || "doc", selected: selected === `a:${k}`, onselect: () => openTool(`a:${k}`) });
    })));
  }
  if (p.modes.length) list.append(h("h2", { class: "list-heading", text: `Mit ${backend.texts.aiName}` }));
  if (p.modes.length && !state.info.claude) list.append(h("p", { class: "list-note", text: backend.texts.noClaude || "Claude Code fehlt. Prompts lassen sich kopieren." }));
  if (p.modes.length) list.append(tabs(`Aufgaben mit ${backend.texts.aiName} in ${p.label}`, p.modes.map(k => {
    const m = mode(k);
    return row({ id: `m:${k}`, title: m.label, sub: m.purpose, iconName: MODE_ICON[k] || "chat", selected: selected === `m:${k}`, onselect: () => openTool(`m:${k}`) });
  })));
  mount(list, paneFor(selected));
}

// ------------------------------------------------------------------ view: templates and library
async function loadLibrary() {
  if (!state.library) state.library = await backend.library();
  return state.library;
}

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
  } catch (e) { reader.replaceChildren(notice(e.message, { error: true })); }
}

async function viewTemplates() {
  mount(h("div", {}, h("p", { class: "list-empty", text: "Vorlagen werden geladen …" })), h("div", { class: "detail-inner" }));
  let lib;
  try { lib = await loadLibrary(); } catch (e) { setDetail(h("div", { class: "detail-inner" }, notice(e.message, { error: true }))); return; }
  if (state.view !== "templates") return;
  const items = lib.templates;
  const list = $("#main .list");
  list.replaceChildren(tabs("Vorlagen", items.map(it => row({ id: `t:${it.name}`, title: it.title, sub: it.name, iconName: "stack", onselect: () => showTemplate(it) }))));
  const first = items.find(it => it.name === state.selected.templates) || items.find(it => it.name === "projektakte.md") || items[0];
  if (first) showTemplate(first);
}

async function showDoc(kind, item) {
  markSelected(`${kind}:${item.name}`);
  state.selected.library = `${kind}:${item.name}`;
  const reader = h("div", { class: "md", text: "Wird geladen …" });
  const head = kind === "examples"
    ? notice("Lernbeispiel, frei erfunden.", { sub: "Betrieb, Zahlen und Messwerte gibt es nicht. Übernimm nichts davon in Deine Arbeit." })
    : null;
  setDetail(h("div", { class: "detail-inner is-wide" }, h("h2", { text: item.title }),
    h("p", { class: "lede", text: `${kind === "examples" ? "Beispiel" : "Referenz"} aus dem Skill · ${item.name}` }),
    h("div", { class: "form" }, head), h("div", { class: "reader" }, reader)));
  try {
    const doc = await backend.libraryDoc(kind, item.name);
    if (item.name.endsWith(".csv")) reader.replaceChildren(h("pre", { class: "code", text: doc.text }));
    else reader.innerHTML = renderMarkdown(doc.text);
  } catch (e) { reader.replaceChildren(notice(e.message, { error: true })); }
}

async function viewLibrary() {
  mount(h("div", {}, h("p", { class: "list-empty", text: "Wird geladen …" })), h("div", { class: "detail-inner" }));
  let lib;
  try { lib = await loadLibrary(); } catch (e) { setDetail(h("div", { class: "detail-inner" }, notice(e.message, { error: true }))); return; }
  if (state.view !== "library") return;
  const list = $("#main .list");
  const rows = (kind, iconName) => lib[kind].map(it => row({ id: `${kind}:${it.name}`, title: it.title, sub: it.name, iconName, onselect: () => showDoc(kind, it) }));
  list.replaceChildren(h("h2", { class: "list-heading", text: "Referenzen" }), tabs("Referenzen", rows("references", "book")),
    h("h2", { class: "list-heading", text: "Lernbeispiele (fiktiv)" }), tabs("Lernbeispiele (fiktiv)", rows("examples", "doc")));
  const [kind, name] = (state.selected.library || "references:ihk-anforderungen.md").split(":");
  const item = (lib[kind] || []).find(it => it.name === name) || lib.references[0];
  if (item) showDoc(lib[kind] && lib[kind].includes(item) ? kind : "references", item);
}

// ------------------------------------------------------------------ view: history
async function refreshHistory() {
  try { state.historyEntries = await backend.history(); } catch { state.historyEntries = []; }
  const count = $("#count-history");
  if (count) count.textContent = state.historyEntries.length ? String(state.historyEntries.length) : "";
}

async function showEntry(summary) {
  markSelected(`h:${summary.id}`);
  let entry;
  try { entry = await backend.historyEntry(summary.id); }
  catch (e) { setDetail(h("div", { class: "detail-inner" }, notice(e.message, { error: true }))); return; }
  const inner = h("div", { class: "detail-inner" }, h("h2", { text: entry.label || entry.key }),
    h("p", { class: "lede history-meta", text: [entry.datei, fmtTime(entry.zeit), sourceLabel(entry)].filter(Boolean).join(" · ") }));
  if (entry.art === "script" && entry.result) {
    if (entry.reportOmitted) inner.append(notice("Der Prüfbericht war zu groß für den Verlauf. Für die vollständigen Befunde starte die Prüfung erneut."));
    else inner.append(renderScriptResult(entry.result, { file: entry.datei, time: entry.zeit }));
  } else {
    const chat = conversation({ modeKey: entry.key, permission: entry.permission || "read" });
    if (entry.truncated) inner.append(notice("Gespräch gekürzt. Teile des Gesprächs waren zu groß für den Verlauf und fehlen hier."));
    if (entry.session_id && entry.canResume === false) inner.append(notice("Der vollständige Gesprächskontext fehlt. Starte ein neues Gespräch."));
    chat.load(entry);
    inner.append(chat.talk, chat.cancel, chat.composer);
    if (entry.session_id && !state.info.claude) inner.append(h("p", { class: "aside-line", text: backend.texts.noClaudeResume || "Zum Fortsetzen fehlt Claude Code." }));
  }
  setDetail(inner);
}

async function viewHistory() {
  mount(h("div"), h("div", { class: "detail-inner" }));
  await refreshHistory();
  if (state.view !== "history") return;
  const list = $("#main .list");
  const entries = state.historyEntries;
  if (!entries.length) {
    list.replaceChildren(h("p", { class: "list-empty", text: "Noch kein Lauf in diesem Projekt." }));
    setDetail(h("div", { class: "detail-inner" }, h("h2", { text: "Verlauf" }),
      h("p", { class: "lede", text: backend.texts.historyWhere }),
      h("div", { class: "form" }, h("div", { class: "actions" }, h("button", { type: "button", class: "btn is-primary", text: "Zur ersten Prüfung", onclick: () => go("phase:antrag") })))));
    return;
  }
  const clear = h("div", { class: "list-note" });
  const ask = () => clear.replaceChildren(h("button", { type: "button", class: "link", text: "Verlauf leeren …", onclick: () => {
    clear.replaceChildren(h("span", { text: `Alle ${entries.length} Einträge löschen? ` }),
      h("button", { type: "button", class: "link", text: "Löschen", onclick: async () => { await backend.clearHistory().catch(e => toast(e.message)); viewHistory(); } }),
      " · ", h("button", { type: "button", class: "link", text: "Abbrechen", onclick: ask }));
  } }));
  ask();
  list.replaceChildren(tabs("Verlauf", entries.map(e => row({ id: `h:${e.id}`, title: e.label || e.key, sub: [e.datei, e.kurz, sourceLabel(e)].filter(Boolean).join(" · "),
    meta: [fmtTime(e.zeit)], iconName: e.art === "claude" ? "chat" : (ACTION_ICON[e.key] || "doc"), onselect: () => showEntry(e) }))), clear);
  showEntry(entries[0]);
}

// ------------------------------------------------------------------ view: files (project lives in the browser)
async function saveFile(path) {
  try {
    const url = URL.createObjectURL(new Blob([await backend.fileText(path)], { type: "text/plain;charset=utf-8" }));
    h("a", { href: url, download: path.split("/").pop() }).click();
    setTimeout(() => URL.revokeObjectURL(url), 10_000);
  } catch (e) { toast(e.message); }
}

// Two steps for everything that cannot be undone: the question replaces the button.
function confirmButton(label, question, yes, run) {
  const box = h("span", { class: "confirm" });
  const ask = () => box.replaceChildren(h("button", { type: "button", class: "link", text: label, onclick: () => {
    const go = h("button", { type: "button", class: "link", text: yes, onclick: run });
    box.replaceChildren(h("span", { text: `${question} ` }), go, " · ", h("button", { type: "button", class: "link", text: "Abbrechen", onclick: ask }));
    go.focus();
  } }));
  ask();
  return box;
}

function viewFiles() {
  const msg = h("div", { "aria-live": "polite" });
  const list = h("div", { class: "env" });

  const draw = () => list.replaceChildren(...(state.files.length ? state.files.map(f => h("div", { class: "env-row file-row" }, icon("doc"),
    h("button", { type: "button", class: "link file-name", text: f, title: "Ansehen", onclick: () => { setFile(f); setInspector(true); } }),
    h("span", { class: "file-tools" },
      h("button", { type: "button", class: "link", text: "Herunterladen", "aria-label": `${f} herunterladen`, onclick: () => saveFile(f) }),
      confirmButton("Löschen", "Wirklich löschen?", "Löschen", async () => {
        try { await backend.removeFile(f); state.markers.delete(f); await refreshFiles(); draw(); msg.replaceChildren(notice(`Gelöscht: ${f}`)); }
        catch (e) { msg.replaceChildren(notice(e.message, { error: true })); }
      }))))
    : [h("p", { class: "aside-line", text: "Noch keine Datei. Füge oben Deinen Antrag oder Deine Dokumentation hinzu." })]));

  // Returns true when everything was stored; an existing file is only replaced after a click.
  const add = async (files, replace = false) => {
    const added = [];
    const notes = [];
    const converted = [];
    for (const file of files) {
      try {
        const res = await backend.addFile(file, replace, status => msg.replaceChildren(notice(status)));
        added.push(res.path);
        if (res.notes.length) converted.push(notice(`${file.name} → ${res.path}`, { sub: res.notes.join(" ") }));
      }
      catch (e) {
        const note = notice(e.message, { error: !(e instanceof FileExistsError) });
        if (e instanceof FileExistsError) {
          note.lastChild.append(h("p", {}, h("button", { type: "button", class: "link", text: "Durch die neue Fassung ersetzen", onclick: () => add([file], true) })));
        }
        notes.push(note);
      }
    }
    for (const path of added) state.markers.delete(path);   // old findings do not belong to the new text
    if (added.length) {
      await refreshFiles();
      setFile(added[0]);
      draw();
      const first = state.info.phases[0];
      const ok = notice(replace ? `Ersetzt: ${added[0]}` : `Hinzugefügt: ${added.join(", ")}`, { sub: "Oben in der Leiste ist die Datei schon gewählt." });
      ok.lastChild.append(h("p", {}, h("button", { type: "button", class: "link", text: `Weiter zu „${first.label}“`, onclick: () => go(`phase:${first.key}`) })));
      notes.unshift(ok, ...converted);
    }
    msg.replaceChildren(...notes);
    return added.length === files.length;
  };

  const picker = h("input", { type: "file", multiple: true, accept: ".docx,.pdf,application/pdf,.md,.txt,.csv,application/vnd.openxmlformats-officedocument.wordprocessingml.document,text/markdown,text/plain,text/csv", class: "file-input", id: "file-input",
    onchange: async ev => { await add([...ev.target.files]); ev.target.value = ""; } });
  const drop = h("label", { class: "drop", for: "file-input" }, picker, icon("folder"),
    h("span", { class: "drop-text" }, h("strong", { text: "Dateien auswählen" }), h("span", { text: "oder hierher ziehen. Möglich sind Word (.docx), PDF, .md, .txt und .csv." })));
  drop.addEventListener("dragover", ev => { ev.preventDefault(); drop.classList.add("is-over"); });
  drop.addEventListener("dragleave", () => drop.classList.remove("is-over"));
  drop.addEventListener("drop", ev => { ev.preventDefault(); drop.classList.remove("is-over"); add([...ev.dataTransfer.files]); });

  const text = h("textarea", { class: "textarea", name: "text", rows: "6", placeholder: "Text aus Word oder einem anderen Programm hier einfügen" });
  const name = input("name", { value: "mein-text.md", spellcheck: "false" });
  const paste = h("form", { class: "form", novalidate: true }, field("Dein Text", text, { wide: true }),
    h("div", { class: "fields" }, field("Speichern als", name, { hint: "Die Endung .md passt für Antrag und Dokumentation." })),
    h("div", { class: "actions" }, h("button", { type: "submit", class: "btn", text: "Text hinzufügen" })));
  paste.addEventListener("submit", async ev => {
    ev.preventDefault();
    if (await add([{ name: /\.[^./]+$/.test(name.value.trim()) ? name.value : `${name.value.trim()}.md`, text: text.value }])) text.value = "";
  });

  const wipe = confirmButton("Alles löschen …", "Alle Dateien und den ganzen Verlauf aus diesem Browser löschen?", "Alles löschen", async () => {
    try {
      await backend.clearProject();
      guide?.reset();
      state.markers.clear();
      state.panes.clear();                                  // old results show the deleted text
      await Promise.all([refreshFiles(), refreshHistory()]);
      viewFiles();
      toast("Alles gelöscht");
    } catch (e) { msg.replaceChildren(notice(e.message, { error: true })); }
  });

  const projectBlock = [];
  if (guide) {
    const importer = async (file, replace = false, acceptSkipped = false) => {
      try {
        await backend.importProject(file, replace, acceptSkipped);
        guide.reset();
        state.markers.clear();
        state.panes.clear();
        await Promise.all([refreshFiles(), refreshHistory()]);
        viewFiles();
        toast("Projekt geladen");
      } catch (e) {
        const asks = e instanceof FileExistsError || e instanceof SkippedEntriesError;
        const note = notice(e.message, { error: !asks });
        if (e instanceof SkippedEntriesError) {
          note.lastChild.append(h("p", {}, h("button", { type: "button", class: "link", text: "Trotzdem laden", onclick: () => importer(file, replace, true) }),
            " · ", h("button", { type: "button", class: "link", text: "Abbrechen", onclick: () => { msg.replaceChildren(); toast("Nichts geändert"); } })));
        } else if (e instanceof FileExistsError) note.lastChild.append(h("p", {}, h("button", { type: "button", class: "link", text: "Vorhandenes Projekt ersetzen", onclick: () => importer(file, true, acceptSkipped) })));
        msg.replaceChildren(note);
      }
    };
    const pick = h("input", { type: "file", accept: ".json,application/json", class: "file-input", id: "project-input",
      onchange: ev => { const f = ev.target.files[0]; ev.target.value = ""; if (f) importer(f); } });
    projectBlock.push(h("h3", { text: "Projekt sichern und mitnehmen" }),
      h("p", { class: "aside-line", text: "Eine Datei mit allen Dateien, Deinem Fortschritt und dem Verlauf. Damit wechselst Du das Gerät oder sicherst Deinen Stand." }),
      h("div", { class: "actions" },
        h("button", { type: "button", class: "btn", text: "Projekt herunterladen", onclick: () => guide.exportProject().catch(e => toast(e.message)) }),
        h("label", { class: "btn", for: "project-input" }, pick, "Projekt laden …")));
  }
  const { berufe, kammern } = profileBlocks(state.info.profiles);
  draw();
  mount(null, h("div", { class: "detail-inner" },
    h("h2", { text: "Deine Dateien" }),
    h("p", { class: "lede", text: "Füge Deinen Projektantrag oder Deine Dokumentation hinzu. Danach prüfst Du sie in den Schritten unter „Weg zur Prüfung“." }),
    drop, msg,
    h("details", { class: "more" }, h("summary", { text: "Text einfügen, zum Beispiel aus Word" }), paste),
    h("h3", { text: "Hinzugefügte Dateien" }), list,
    ...projectBlock,
    ...(backend.aiSettings ? claudeSettings() : []),
    h("h3", { text: "Wo liegen die Daten?" }),
    h("p", { class: "aside-line", text: "Dateien und Verlauf liegen nur in diesem Browser auf diesem Gerät. Es wird nichts hochgeladen. Der Browser kann den Speicher aber leeren, zum Beispiel nach längerer Pause: Behalte deshalb immer Deine Originaldatei." }),
    h("p", { class: "aside-line" }, wipe),
    h("h3", { text: "Berufsprofile" }), berufe, kammern,
    h("p", { class: "aside-line", text: `Regelstand: abschlussarbeit ${state.info.skill_version || ""}` })));
}

// Endpoint, key and model for an API provider (web and iPhone). Stored only on this device.
function claudeSettings() {
  const saved = backend.aiSettings();
  const msg = h("div", { "aria-live": "polite" });
  const format = segmented("format", [["openai", "OpenAI-kompatibel"], ["anthropic", "Anthropic"]], saved?.format || "openai", "Schnittstelle");
  const endpoint = input("endpoint", { value: saved?.endpoint || "", type: "url", inputmode: "url",
    placeholder: "https://mein-server.example/v1", autocapitalize: "off", autocomplete: "off", spellcheck: "false" });
  const key = input("key", { type: "password", autocomplete: "off", autocapitalize: "off", spellcheck: "false",
    placeholder: saved ? "Gespeichert. Leer lassen, um ihn zu behalten." : "Schlüssel Deines Anbieters" });
  const model = input("model", { value: saved?.model || "", placeholder: "Modellname beim Anbieter", autocapitalize: "off", spellcheck: "false" });
  const apply = async () => { state.info = offered(await backend.state(), backend.can); state.panes.clear(); renderChrome(); };
  const values = () => ({ format: format.querySelector("input:checked")?.value || "openai", endpoint: endpoint.value,
    key: key.value.trim(), model: model.value });   // empty: the backend keeps the stored key, but only for the same server
  const form = h("form", { class: "form", novalidate: true }, format,
    h("p", { class: "field-hint", text: "OpenAI-kompatibel: Basis-URL wie in den OpenAI-SDKs, meist mit /v1 am Ende; die App hängt /chat/completions an. Anthropic: https://api.anthropic.com oder ein Proxy mit /v1/messages." }),
    h("div", { class: "fields" },
      field("Endpunkt", endpoint, { hint: "Nur https. Muss vom Gerät erreichbar sein und Anfragen aus der App erlauben (CORS)." }),
      field("API-Key", key, { hint: "Bleibt nur auf diesem Gerät und geht nur an den Endpunkt oben. Trägst Du einen anderen Server ein, musst Du den Key neu eingeben." }),
      field("Modell", model, { hint: "Der Modellname, den Dein Endpunkt erwartet." })),
    h("div", { class: "actions" },
      h("button", { type: "submit", class: "btn is-primary", text: "Speichern und testen" }),
      ...(saved ? [h("button", { type: "button", class: "btn", text: "Zugang löschen", onclick: async () => {
        backend.clearAiSettings(); await apply(); viewFiles(); toast("KI-Zugang gelöscht");
      } })] : [])));
  form.addEventListener("submit", async ev => {
    ev.preventDefault();
    const submit = form.querySelector('[type="submit"]');
    submit.disabled = true;
    msg.replaceChildren(notice("Teste den Zugang …"));
    try {
      const s = backend.saveAiSettings(values());
      key.value = "";
      await apply();
      try {
        const r = await backend.testAiSettings(s);
        msg.replaceChildren(notice(`Gespeichert und getestet: ${r.model} antwortet.`, { sub: "Unter „Weg zur Prüfung“ steht an jedem Schritt jetzt „Mit KI“." }));
      } catch (e) {
        msg.replaceChildren(notice(`Gespeichert, aber der Test schlug fehl: ${e.message}`, { error: true }));
      }
    } catch (e) {
      msg.replaceChildren(notice(e.message, { error: true }));
    } finally { submit.disabled = false; }
  });
  const enabled = !saved || backend.aiEnabled();
  return [h("h3", { text: "KI" }),
    saved ? h("button", { type: "button", class: "btn", text: enabled ? "KI ausschalten" : "KI einschalten",
      onclick: async () => { backend.enableAi(!enabled); await apply(); viewFiles(); } }) : null,
    h("p", { class: "aside-line", text: saved
      ? `Eingerichtet: ${state.info.claude || "KI ausgeschaltet"}. Jede Anfrage kostet je nach Endpunkt Geld; abgerechnet wird über Deinen Key.`
      : "Für die Hilfe der KI brauchst Du einen Endpunkt und einen API-Key. Ohne laufen nur die Prüfungen." }),
    form, msg];
}

// ------------------------------------------------------------------ view: setup (project is a folder)
function profileBlocks(p) {
  return {
    berufe: h("table", { class: "sheet-table" },
      h("thead", {}, h("tr", {}, h("th", { text: "Beruf" }), h("th", { text: "Fachrichtung" }), h("th", { class: "num", text: "Projektrahmen" }), h("th", { text: "Fundstelle" }))),
      h("tbody", {}, p.berufe.map(b => h("tr", {}, h("td", { text: b.kurz }), h("td", { text: b.name.replace(/^Fachinformatiker\/-in Fachrichtung /, "") }),
        h("td", { class: "num", text: b.max_stunden ? `höchstens ${b.max_stunden} h` : "" }), h("td", { text: b.fundstelle }))))),
    kammern: h("div", { class: "form" }, p.kammern.map(k => h("p", { class: "aside-line" }, h("strong", { text: `${k.name}: ` }), k.hinweis))),
  };
}

function viewSetup() {
  const info = state.info;
  const path = input("path", { value: info.project_dir, spellcheck: "false" });
  const msg = h("div");
  const submit = h("button", { type: "submit", class: "btn is-primary", text: "Ordner übernehmen" });
  const form = h("form", { class: "form" },
    field("Pfad des Projektordners", path, { wide: true, hint: "Der Ordner mit Deinem Antrag und Deiner Dokumentation. Er darf nicht im Skill-Ordner liegen. Im Finder: Ordner wählen, ⌥⌘C kopiert den Pfad." }),
    h("div", { class: "actions" }, submit), msg);
  form.addEventListener("submit", async ev => {
    ev.preventDefault();
    submit.disabled = true;
    try {
      state.info = offered(await backend.setProject(path.value.trim()), backend.can);
      guide?.reset();                                       // progress of the old project must not be shown or saved
      state.markers.clear();
      state.panes.clear();                                  // old results belong to the old project
      setFile("");
      await refreshFiles();
      await refreshHistory();
      renderChrome();
      msg.replaceChildren(notice(`Projektordner: ${state.info.project_dir}`, { sub: `${state.files.length} Dokumente gefunden.` }));
    } catch (e) {
      msg.replaceChildren(notice(e.message, { error: true }));
    } finally { submit.disabled = false; }
  });
  const found = { claude: Boolean(info.claude), ...info.tools };
  const env = h("div", { class: "env" }, TOOLS.map(([key, name, what]) =>
    h("div", { class: "env-row", dataset: { found: String(found[key]) } }, icon(found[key] ? "check" : "none"),
      h("span", { class: "env-name", text: name }),
      h("span", { class: "env-what", text: `${found[key] ? "Gefunden." : "Nicht gefunden."} ${what}` }))));
  const { berufe: profiles, kammern } = profileBlocks(info.profiles);
  mount(null, h("div", { class: "detail-inner" },
    h("h2", { text: "Einrichtung" }),
    h("p", { class: "lede", text: "Wo Deine Unterlagen liegen und welche Programme die Oberfläche auf diesem Rechner gefunden hat." }),
    h("h3", { text: "Projektordner" }), form,
    h("h3", { text: "Programme" }), env, claudeStatusLine(),
    h("p", { class: "aside-line", text: "Markdown-Dateien lassen sich ohne jedes dieser Programme prüfen." }),
    h("h3", { text: "Berufsprofile" }), profiles,
    kammern,
    h("h3", { text: "Skill" }),
    h("p", { class: "aside-line", text: `abschlussarbeit ${info.skill_version || ""} · ${info.skill_dir}` })));
}

// ------------------------------------------------------------------ inspector
function setInspector(open) {
  $("#app").dataset.inspector = open ? "open" : "closed";
  $("#toggle-inspector").setAttribute("aria-pressed", open ? "true" : "false");
  if (open) loadPreview();
}

function paintMarkers() {
  const map = state.markers.get(state.preview.loaded) || new Map();
  document.querySelectorAll("#insp-body .src-line").forEach(line => {
    const w = map.get(Number(line.dataset.n));
    if (w) { line.dataset.weight = w; line.title = WEIGHT[w].label; }
    else { delete line.dataset.weight; line.removeAttribute("title"); }
  });
}

// Returns the running load, so a second caller waits for the lines instead of finding "Datei wird geladen …".
function loadPreview() {
  const path = state.file;
  if (state.preview.loaded !== path || !$("#insp-body").childElementCount) {
    state.preview.loaded = path;
    state.preview.pending = showPreview(path);
  }
  return state.preview.pending;
}

async function showPreview(path) {
  const body = $("#insp-body");
  $("#insp-name").textContent = path || "Dateivorschau";
  $("#insp-meta").textContent = "";
  if (!path) {
    body.replaceChildren(h("div", { class: "insp-empty" }, h("strong", { text: "Keine Datei gewählt" }),
      "Wähle oben in der Leiste eine Datei. Befunde mit Zeilenangabe springen dann hier an ihre Stelle."));
    return;
  }
  body.replaceChildren(h("div", { class: "insp-empty", text: "Datei wird geladen …" }));
  try {
    const f = await backend.readFile(path);
    if (state.file !== path) return;
    const kb = f.size < 1024 ? `${f.size} Byte` : `${fmtNum(Math.round(f.size / 102.4) / 10)} KB`;
    if (f.text === null) {
      $("#insp-meta").textContent = kb;
      body.replaceChildren(h("div", { class: "insp-empty" }, h("strong", { text: "Keine Vorschau für dieses Format" }),
        "Die Vorschau zeigt Markdown, Text, CSV und HTML. Die Prüfungen lesen die Datei trotzdem."));
      return;
    }
    const lines = f.text.replace(/\r/g, "").split("\n");
    $("#insp-meta").textContent = `${lines.length} Zeilen · ${kb}${f.truncated ? " · gekürzt" : ""}`;
    const frag = document.createDocumentFragment();
    lines.forEach((t, i) => frag.append(h("div", { class: "src-line", dataset: { n: String(i + 1) } },
      h("span", { class: "src-no", text: String(i + 1) }), h("span", { class: "src-text", text: t || " " }))));
    body.replaceChildren(h("div", { class: "source" }, frag));
    paintMarkers();
  } catch (e) {
    body.replaceChildren(h("div", { class: "insp-empty" }, notice(e.message, { error: true })));
  }
}

async function jumpTo(file, line) {
  const n = Number(line);
  if (!Number.isInteger(n) || n < 1) return;      // line comes from a report: never put it into a selector unchecked
  line = n;
  if (state.file !== file) setFile(file);
  setInspector(true);
  await loadPreview();
  const target = $(`#insp-body .src-line[data-n="${line}"]`);
  if (!target) return;
  document.querySelectorAll("#insp-body .is-target").forEach(el => el.classList.remove("is-target"));
  target.classList.add("is-target");
  target.scrollIntoView({ block: "center" });
}

// ------------------------------------------------------------------ files, chrome, navigation
function setFile(path) {
  state.file = path;
  const sel = $("#file");
  if (sel.value !== path) sel.value = path;
  updateFileNotes();
  if ($("#app").dataset.inspector === "open") loadPreview();
}

async function refreshFiles() {
  try { state.files = await backend.listFiles(); }
  catch (e) { toast(e.message); return; }
  const sel = $("#file");
  sel.replaceChildren(h("option", { value: "", text: state.files.length ? "Datei wählen …" : backend.texts.noFiles }),
    ...state.files.map(f => h("option", { value: f, text: f })));
  if (!state.files.includes(state.file)) state.file = "";
  sel.value = state.file;
  state.preview.loaded = "\u0000";             // force the preview to reload its content
  updateFileNotes();
  if ($("#app").dataset.inspector === "open") loadPreview();
}

function renderChrome() {
  const info = state.info;
  const name = info.project_dir.split(/[\\/]/).filter(Boolean).pop() || info.project_dir;
  $("#project-name").textContent = name;
  $("#project-label").textContent = backend.texts.project;
  $("#ai-note").hidden = backend.can.ai;
  $("#reload-files").hidden = !backend.can.projectFolder;
  $("#add-file").hidden = backend.can.projectFolder;
  $("#project-button").title = info.project_dir;
  const planItem = guide ? [h("li", {}, h("button", { type: "button", class: "side-item", dataset: { view: "plan" }, onclick: () => go("plan") },
    icon("plan"), h("span", { text: "Fahrplan" })))] : [];
  $("#nav-phases").replaceChildren(...planItem, ...info.phases.map((p, i) => h("li", {},
    h("button", { type: "button", class: "side-item", dataset: { view: `phase:${p.key}` }, onclick: () => go(`phase:${p.key}`) },
      h("span", { class: "step", "aria-hidden": "true", text: String(i + 1) }), h("span", { text: p.label })))));
  $("#nav-material-list").replaceChildren(...materialViews().map(m => h("li", {},
    h("button", { type: "button", class: "side-item", dataset: { view: m.view }, onclick: () => go(m.view) },
      icon(m.icon), h("span", { text: m.label }),
      m.view === "history" ? h("span", { class: "side-count", id: "count-history" }) : null))));
  markNav();
}

function markNav() {
  document.querySelectorAll("[data-view]").forEach(b => {
    if (b.dataset.view === state.view) b.setAttribute("aria-current", "page");
    else b.removeAttribute("aria-current");
  });
}

let navigation = 0;        // the newest request to change the view
function go(view) {
  // Leaving the editor: unsaved text is written before another view reads or replaces the files.
  // If saving fails, the editor stays open and keeps the text.
  // A click that a newer one has overtaken does not switch the view any more.
  const mine = ++navigation;
  if (state.view === "write" && view !== "write" && editor) {
    editor.close().then(ok => { if (ok && mine === navigation) show(view); });
    return;
  }
  show(view);
}

function show(view) {
  const p = view.startsWith("phase:") ? phase(view.slice(6)) : null;
  const material = [...materialViews(), setupView(), ...(guide ? [PLAN_VIEW] : [])].find(m => m.view === view);
  if (!p && !material) return go(`phase:${state.info.phases[0].key}`);
  const entering = Boolean(p) && state.view !== view;
  state.view = view;
  $("#app").dataset.sidebar = "closed";
  $("#toggle-sidebar").setAttribute("aria-expanded", "false");
  $("#view-title").textContent = p ? p.label : material.label;
  $("#view-sub").textContent = p ? p.hint : material.sub;
  document.title = `${p ? p.label : material.label} · FISI-GUI`;
  $("#tb-file").hidden = !p;
  history.replaceState(null, "", `?view=${encodeURIComponent(view)}`);
  markNav();
  if (p) {
    viewPhase(p);
    if (entering) guide?.preselect(p.key).catch(() => {});   // only on entering: a file picked by hand stays within the phase
  } else if (view === "plan") guide.viewPlan();
  else if (view === "calc") calc.viewCalc(state.selected.calc, row, mount);
  else if (view === "write") editor.viewWrite().catch(e => toast(e.message));
  else if (view === "antrag-form") antrag.viewAntrag().catch(e => toast(e.message));
  else if (view === "templates") viewTemplates();
  else if (view === "library") viewLibrary();
  else if (view === "history") viewHistory();
  else if (backend.can.projectFolder) viewSetup();
  else viewFiles();
  return undefined;
}

function bindChrome() {
  $("#file").addEventListener("change", ev => { setFile(ev.target.value); guide?.handPicked(); });
  $("#reload-files").addEventListener("click", async () => { await refreshFiles(); toast("Dateiliste neu geladen"); });
  $("#add-file").addEventListener("click", () => go("setup"));
  $("#toggle-inspector").addEventListener("click", () => setInspector($("#app").dataset.inspector !== "open"));
  $("#close-inspector").addEventListener("click", () => setInspector(false));
  $("#project-button").addEventListener("click", () => go("setup"));
  const side = open => {
    $("#app").dataset.sidebar = open ? "open" : "closed";
    $("#toggle-sidebar").setAttribute("aria-expanded", String(open));
    const focus = open ? ($('.sidebar [aria-current="page"]') || $(".sidebar .side-item")) : $("#toggle-sidebar");
    if (focus && focus.offsetParent !== null) focus.focus();
  };
  $("#tb-run").addEventListener("click", () => { const t = runTarget(); if (t) t.form.requestSubmit(t); });
  new MutationObserver(syncRun).observe($("#main"), { subtree: true, attributes: true, attributeFilter: ["disabled", "class"] });
  $("#toggle-sidebar").addEventListener("click", () => side($("#app").dataset.sidebar !== "open"));
  $("#scrim").addEventListener("click", () => side(false));
  document.addEventListener("keydown", ev => {
    if (ev.key !== "Escape") return;
    if ($("#app").dataset.sidebar === "open") side(false);
    else if ($("#app").dataset.inspector === "open" && !ev.target.closest("input, textarea, select")) { setInspector(false); $("#toggle-inspector").focus(); }
  });
}

(async function init() {
  try {
    backend = await loadBackend();
    state.info = offered(await backend.state(), backend.can);
    if (backend.can.guide) {
      guide = createGuide({ h, icon, notice, field, input, backend, state, STUFE, fmtTime, toast, refreshFiles, mount, setFile, jumpTo,
        openTool, go, claudeStatusLine, rerender: () => go(state.view) });
      await guide.load();
    }
    if (backend.can.write) {
      calc = createCalc({ h, field, input, notice, backend, state, toast, mdEl, refreshFiles, tabs });
      editor = createEditor({ h, field, notice, backend, state, toast, refreshFiles, mount, row, tabs });
      antrag = createAntrag({ h, field, notice, backend, state, toast, refreshFiles, mount, row, mdEl, tabs });
    }
  } catch (e) {
    $("#boot").textContent = e.message;
    return;
  }
  bindChrome();
  renderChrome();
  await Promise.all([refreshFiles(), refreshHistory()]);
  const params = new URLSearchParams(location.search);
  const legacy = params.get("mode");
  if (legacy && mode(legacy)) { go("phase:antrag"); openTool(`m:${legacy}`); }
  else go(params.get("view") || (guide ? "plan" : backend.can.projectFolder || state.files.length ? "phase:antrag" : "setup"));
  if (window.matchMedia("(min-width: 1360px)").matches) setInspector(true);
})();
