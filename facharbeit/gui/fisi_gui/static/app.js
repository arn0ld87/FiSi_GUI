import { WEIGHT, WEIGHT_ORDER, weightKey, interpret } from "./findings.js";
import { loadBackend, offered } from "./backend/backend.js";
import { createHistory } from "./history/view.js";
import { createGuide } from "./guide/view.js";
import { NO_CHAMBER, chamberName, pageRule, projectProfile, UNKNOWN_PROFESSION } from "./guide/profil.js";
import { createNavigation } from "./navigation.js";
import { createViews } from "./views.js";
import { AKTE, extractBlock } from "./runs/akte.js";

import { clockText, createTimer } from "./clock.js";
import { createConversations } from "./conversation.js";
import { buildPrompt } from "./runs/prompt.js";
import { prose, reviews } from "./guide/ai-findings.js";
import { $, h, mdEl, icon, toast, notice, fmtTime, STUFE, field, input, select, check, segmented, more, row, tabs, markSelected, ACTION_ICON, sourceLabel } from "./ui.js";

/** @type {import("./backend/backend.js").Backend} */
let backend;
let createConversation;
/** Guide of the web version; null where the backend has none. */
let guide = null;
/** "Verlauf" with its counter; refreshed after every run. */
let historyView;
const refreshHistory = () => historyView.refresh();
/** @type {import("./navigation.js").View[]} Every view this backend offers, apart from the phases. */
let views = [];

const state = {
  info: null, files: [], file: "", view: "", selected: {}, panes: new Map(),
  busy: 0, preview: { path: "", loaded: "", pending: null }, markers: new Map(),
  library: null,
};

// ------------------------------------------------------------------ helpers
function setBusy(delta) {
  state.busy = Math.max(0, state.busy + delta);
  $("#progress").hidden = state.busy === 0;
}

// Login state of Claude Code (local version only). Checked once; "Erneut prüfen" asks again.
let claudeCheck = null;
function claudeStatusLine() {
  if (!backend.claudeStatus || !state.info.claude) return null;
  const line = h("div", { class: "claude-status", "aria-live": "polite" }, h("p", { class: "aside-line", text: "Claude-Verbindung wird geprüft …" }));
  const show = s => {
    if (s.connected) {
      line.replaceChildren(h("p", { class: "aside-line is-ok" }, icon("check"), ` Mit Deinem Claude verbunden: ${s.via}.`),
        ...(s.protection && !s.protection.system ? [h("p", { class: "field-hint", text: s.protection.text })] : []));
      return;
    }
    const again = h("button", { type: "button", class: "btn", text: "Erneut prüfen", onclick: () => {
      claudeCheck = null;
      line.replaceWith(claudeStatusLine());
    } });
    line.replaceChildren(h("p", { class: "aside-line", text: `Claude ist nicht verbunden. ${s.reason || ""}` }), h("div", { class: "actions" }, again));
  };
  (claudeCheck ||= backend.claudeStatus().catch(e => ({ connected: false, reason: e.message })))
    .then(show);
  return line;
}

const fmtNum = n => (typeof n === "number" ? n.toLocaleString("de-DE", { maximumFractionDigits: 2 }) : String(n));
const pretty = key => key.replace(/_/g, " ").replace(/^./, c => c.toUpperCase());
const suffix = path => (path.match(/\.[^./]+$/) || [""])[0].toLowerCase();

// ------------------------------------------------------------------ catalogue
const MODE_ICON = { plan: "plan", antrag: "pen", write: "pen", style: "quote", ihk: "scale", techcheck: "search",
  review: "eye", redteam: "alert", check: "list", praesentation: "eye", fachgespraech: "chat", sources: "book", export: "export" };
const FACT = { seiten: ["Seiten", ""], mb: ["Dateigröße", " MB"], woerter_quelle: ["Wörter in der Quelle", ""] };
const COVER = { abgrenzung: "Abgrenzung", schnittstellen: "Schnittstellen", alternativen: "Alternativen",
  wirtschaftlichkeit: "Wirtschaftlichkeit", testdoku: "Testdokumentation", kundendoku: "Kundendokumentation",
  intern_extern: "Intern oder extern", mengengeruest: "Mengengerüst", praesentationsmittel: "Präsentationsmittel" };
const mode = key => state.info.modes.find(m => m.key === key);
const action = key => state.info.actions.find(a => a.key === key);
const phase = key => state.info.phases.find(p => p.key === key);
// The chamber always comes from the project file, for every check and every run alike.
const ownChamber = async () => (await projectProfile(backend, state.info.profiles)).kammer;
const withChamber = async request => ({ ...request, kammer: await ownChamber() });
const promptFor = async request => buildPrompt(await backend.prompts(), request);
const setChamber = () => guide?.viewIntake("kammerprofil");
const chamberMissing = () => h("div", { class: "form" }, notice(NO_CHAMBER, { error: true }),
  h("div", { class: "actions" }, h("button", { type: "button", class: "btn is-primary", text: "Kammer festlegen", onclick: setChamber })));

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

function actionFields(key) {
  const p = state.info.profiles;
  const pages = () => {
    const minInput = input("min_pages", { inputmode: "numeric", placeholder: "keine Vorgabe" });
    const maxInput = input("max_pages", { inputmode: "numeric", placeholder: "keine Vorgabe" });
    const max = field("Höchstens Seiten", maxInput, { hint: "Nur eintragen, was Deine Kammer vorgibt." });
    // These are deliberate user entries, not parsed limits. Never carry the previous chamber's values
    // into a newly resolved profile merely because the same cached form is still open.
    if (backend.can.guide) {
      let previous = null, pending = null;
      maxInput.refreshProfile = () => {
        if (pending) return pending;
        minInput.disabled = maxInput.disabled = true;
        pending = projectProfile(backend, p).then(own => {
          if (previous && (previous.beruf !== own.beruf || previous.kammer !== own.kammer)) {
            minInput.value = maxInput.value = "";
          }
          previous = own;
          const rule = pageRule(p, own);
          max.querySelector(".field-hint").textContent = rule
            ? `${rule} Das Programm zählt nur die Hauptkapitel. Prüfe, welche Seiten die Kammer zählt, bevor Du Grenzen einträgst.`
            : "Keine passende belegte Seitenvorgabe. Nur eintragen, was Deine Kammer für Deinen Beruf vorgibt.";
        }).finally(() => { minInput.disabled = maxInput.disabled = false; pending = null; });
        return pending;
      };
    }
    return [field("Mindestens Seiten", minInput), max];
  };
  if (key === "check_antrag") {
    const beruf = select("beruf", [[UNKNOWN_PROFESSION, "Bitte eindeutigen Beruf wählen"], ...p.berufe.map(b => [b.key, `${b.kurz} · ${b.name.replace(/^Fachinformatiker\/-in Fachrichtung /, "")}`])], p.standard.beruf);
    const stunden = input("max_stunden", { inputmode: "decimal" });
    const sync = () => {
      const b = p.berufe.find(x => x.key === beruf.value);
      stunden.placeholder = b && b.max_stunden ? `${b.max_stunden} (${b.fundstelle})` : "aus dem Berufsprofil";
    };
    beruf.addEventListener("change", () => { stunden.value = ""; sync(); });
    sync();
    // The project file decides, as in the guided form and the editor. The chamber is only shown here: one value for the whole app.
    const kammer = select("kammer", [["", "Noch nicht festgelegt"], ...p.kammern.map(k => [k.key, chamberName(p, k.key)])], "");
    kammer.disabled = true;
    if (backend.can.guide) {
      // Locked until the project file is read: no pick the preset would overwrite. Submitting waits for `preset`.
      let previous = null, pending = null;
      beruf.refreshProfile = () => {
        if (pending) return pending;
        beruf.disabled = true;
        pending = projectProfile(backend, p).then(own => {
          // A manual selection stays until the corresponding fact in the project file changes.
          if (previous?.beruf !== own.beruf) {
            if (previous) stunden.value = "";
            beruf.value = own.beruf || p.standard.beruf;
            sync();
          }
          kammer.value = own.kammer;
          previous = own;
        }).finally(() => { beruf.disabled = false; pending = null; });
        return pending;
      };
    }
    return [h("div", { class: "fields" },
      field("Beruf", beruf, { hint: "Ohne Angabe in der Projektakte gilt das Standardprofil. Bei unklarem Beruf musst Du hier bewusst wählen." }),
      field("Kammer", kammer,
        { hint: "Aus Deinen Angaben. Ändern kannst Du sie links unter „Kammer“." }),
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
let outgoingRequest = 0;
/** Says before the start which files go to which host; the backend builds it from the list it really sends. */
async function paintOutgoing(note) {
  const file = state.file;
  const request = String(++outgoingRequest);
  note.dataset.request = request;
  const slides = note.closest("form")?.elements.folien?.value || "";
  const text = await backend.outgoingNote({ mode: note.dataset.fileNote.slice(2), file, folien: slides }).catch(e => e.message);   // e.g. slides that are the documentation itself
  if (!text || note.dataset.request !== request) return;
  note.textContent = file ? text : `${text} Ohne Datei fragt die KI nach, was fehlt.`;
}
function updateFileNotes() {
  for (const pane of state.panes.values()) {
    const note = $("[data-file-note]", pane);
    if (!note) continue;
    const sub = $("select[name=sub]", pane);
    note.textContent = fileNoteText(note.dataset.fileNote, sub ? sub.value : "");
    if (note.dataset.fileNote.startsWith("m:") && backend.outgoingNote) paintOutgoing(note);
    pane.querySelectorAll("select[data-suffixes]").forEach(sel => fillFileSelect(sel));
    $(".export-plan", pane)?.refreshPlan();
  }
}

// ------------------------------------------------------------------ results of local checks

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

function findingsBlock({ counts, sorted }, file, hints = {}) {
  const list = h("div", { class: "findings" });
  const name = `filter-${Math.random().toString(36).slice(2, 8)}`;
  const options = [["alle", `Alle ${sorted.length}`], ...WEIGHT_ORDER.filter(w => counts[w]).map(w => [w, `${WEIGHT[w].label} ${counts[w]}`])];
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
  if ("seiten_textteil" in report) add("davon Textteil", fmtNum(report.seiten_textteil), "geschätzt");
  const known = new Set(["datei", "exit_code", "exit_grund", "profil", "quelle", "befunde", "gesamt_stunden", "rahmen_stunden",
    "doku_stunden", "woerter", "seiten_geschaetzt", "seiten_textteil", "beruf", "kammer", "fehler", "prueferpraxis_belegt"]);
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
    cell("Profil", (report && (report.profil || report.kammer_name)) || "–", "is-2 is-end"),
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
    const result = interpret(report, r.exit_code);
    const title = befunde.length === 0 ? "Kein Befund der geprüften Art" : `${befunde.length} ${befunde.length === 1 ? "Befund" : "Befunde"}`;
    const scope = r.action === "check_antrag"
      ? "Da hier nur Rechnung, Rahmen und Stichworte geprüft wurden, lass Ziele, Begründungen und Wirtschaftlichkeit über „IHK-Vorgaben prüfen“ mit KI inhaltlich prüfen."
      : "Kein Urteil über die Abgabe. Was nicht geprüft wurde, steht im Prüfvermerk.";
    const grund = befunde.length === 0 ? scope
      : report.exit_grund ? report.exit_grund.replace(/^./, c => c.toUpperCase()) + "." : "";
    out.append(resultHead(result.stateKey, title, grund));
    const facts = factsBlock(report);
    if (facts) out.append(facts);
    if (report.grundlage) out.append(h("p", { class: "legend", text: `Grundlage: ${report.grundlage}` }));
    for (const w of (report.quelle && report.quelle.warnungen) || []) out.append(notice(w));
    if (befunde.length) out.append(...findingsBlock(result, ctx.file, report.hinweistexte));
    if (r.action === "check_antrag") out.append(...antragTables(report));
  } else if (r.action === "check_doc" || r.action === "check_antrag" || r.action === "check_pdf") {
    const why = (report && report.fehler) || r.stderr.trim() || r.meaning;
    out.append(resultHead("none", "Nichts geprüft", why));
  } else if (r.exit_code === 0) {
    out.append(resultHead("ok", r.action === "export" ? "Export geschrieben" : "Gerechnet", r.action === "export" ? r.meaning : ""));
    if (r.warning) out.append(notice(r.warning.text, { error: true, sub: r.warning.sub }));
    if (r.stdout.trim()) {
      out.append(r.action === "export" ? h("pre", { class: "code", text: r.stdout.trim() })
        : mdEl(r.stdout));
    }
  } else {
    out.append(resultHead("none", r.action === "export" ? "Nichts exportiert" : "Nichts berechnet", r.meaning),
      h("pre", { class: "code", text: (r.stderr.trim() || r.stdout.trim()).slice(0, 2000) }));
  }
  if (r.ausgabe && (r.exit_code === 0 || r.ausgabe.alt || r.action === "check_pdf")) {
    // Right after a build the line stands in the plan above the button already.
    out.append(outputState(r.ausgabe, { line: r.action !== "export" || r.ausgabe.stand !== "aktuell" }));
  }
  out.append(vermerk(r, ctx), techDetails(r));
  return out;
}

function rememberMarkers(r, file) {
  const report = r.report;
  if (!file || !report || !Array.isArray(report.befunde)) return;
  state.markers.set(file, interpret(report).markers);
  if (state.preview.loaded === file) paintMarkers();
}

// State of a built file (fisi_gui/exports.py): what it was built from may have changed since.
const pagesText = b => (b.ab === b.bis ? `Seite ${b.ab}` : `Seite ${b.ab} bis ${b.bis}`);
function outputState(a, { pages: withPages = true, line = true } = {}) {
  const built = a.zeit ? ` Gebaut am ${fmtTime(a.zeit)} aus ${a.quelle}.` : "";
  return h("div", { class: "form output-state", dataset: { stand: a.stand } },
    a.hinweis ? notice(a.hinweis, { error: true }) : null,
    line ? notice(`${a.titel}: ${a.datei}`, { error: a.stand === "veraltet", sub: a.sub + built }) : null,
    withPages && a.bereiche?.length ? h("table", { class: "sheet-table" }, h("thead", {}, h("tr", {}, h("th", { text: "Teil" }), h("th", { text: "Seiten in der Datei" }))),
      h("tbody", {}, a.bereiche.map(b => h("tr", {}, h("td", { text: b.teil }), h("td", { text: pagesText(b) }))))) : null,
    a.stand !== "fehlt" && a.datei.endsWith(".pdf") && backend.openPdf
      ? h("div", { class: "actions" }, h("button", { type: "button", class: "btn", text: "PDF öffnen", onclick: () => backend.openPdf(a.datei).catch(e => toast(e.message)) })) : null);
}

// Before the build: the parts in their order, what is missing, and the target. Follows the form and the chosen file.
function exportPlanBox(form) {
  const box = h("section", { class: "export-plan", "aria-label": "Was gebaut wird" });
  let turn = 0;
  box.refreshPlan = async () => {
    const mine = ++turn;
    if (!state.file.toLowerCase().endsWith(".md")) { box.replaceChildren(); return; }
    let nodes;
    try {
      const plan = await backend.exportPlan({ ...collect(form), file: state.file }, await ownChamber());
      nodes = [h("h3", { text: "Was gebaut wird" }), h("p", { class: "aside-line", text: `Ziel: ${plan.ziel}` }),
        h("table", { class: "sheet-table" }, h("thead", {}, h("tr", {}, h("th", { text: "Teil" }), h("th", { text: "Woher" }))),
          h("tbody", {}, plan.teile.map(t => h("tr", { dataset: { zustand: t.zustand } }, h("td", { text: t.teil }), h("td", { text: t.text }))))),
        plan.stand.stand === "fehlt" ? null : outputState(plan.stand, { pages: false })];
    } catch (e) { nodes = [notice(e.message, { error: true })]; }
    if (mine === turn) box.replaceChildren(...nodes.filter(Boolean));
  };
  return box;
}

// ------------------------------------------------------------------ panes: local action
// Before an export: what the last check of the file says, and the choice to check first or to export anyway (#93).
function exportQuestion(gate, proceed) {
  const n = `${gate.anzahl} ${gate.anzahl === 1 ? "Befund" : "Befunde"}`;
  const [text, sub] = gate.art === "ki" ? ["Offene KI-Befunde", "Du entscheidest, ob Du trotzdem exportierst."] : gate.art === "ungeprueft"
    ? ["Für diese Datei liegt kein Prüfergebnis vor.", "Offene Platzhalter und Rechenfehler stünden unverändert im Export."]
    : gate.art === "geaendert"
      ? ["Datei, Prüfprofil oder Regeln sind nicht mehr auf dem geprüften Stand.", `Die Prüfung vom ${fmtTime(gate.zeit)} zeigte ${n}. Ob sie noch gelten, zeigt erst eine neue Prüfung.`]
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
  const plan = key === "export" && backend.exportPlan ? exportPlanBox(form) : null;
  if (plan) { form.querySelector(".actions").before(plan); form.addEventListener("reset", () => setTimeout(plan.refreshPlan)); }
  form.addEventListener("change", () => { updateFileNotes(); guide?.noteOptions(key, state.file, collect(form)); });
  let confirmed = false;   // export only: the learner has read what the last check says and exports anyway
  form.addEventListener("submit", async ev => {
    ev.preventDefault();
    await Promise.all([...form.elements].map(el => el.refreshProfile?.() || el.preset));   // a preset still loading (profile of the project file)
    const params = collect(form);
    if (["check_antrag", "check_doc"].includes(key)) {
      params.kammer = await ownChamber();
      if (!params.kammer) { result.replaceChildren(chamberMissing()); result.firstChild.scrollIntoView({ block: "nearest" }); return; }
    }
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
      const gate = await guide.exportCheck(params.file).catch(e => { console.error("guide", e); return { art: "ungeprueft" }; });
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
    const project = state.info.project_dir, epoch = guide?.epoch;
    try {
      const profile = ["check_antrag", "check_doc"].includes(key) ? await guide?.checkProfile() : null;
      if (state.info.project_dir !== project || guide?.epoch !== epoch) return;
      if (profile) profile.options = guide.noteOptions(key, params.file, params)[key];
      const r = await backend.runScript(key, params, text => { progress.textContent = text; });
      if (state.info.project_dir !== project || guide?.epoch !== epoch) return;   // the project changed meanwhile: this result belongs to the old one
      const ctx = { file: params.file || "", time: null };
      result.replaceChildren(renderScriptResult(r, ctx));
      rememberMarkers(r, params.file);
      if (guide) {
        const extra = await guide.afterRun(key, params.file, r, profile, epoch).catch(e => { console.error("guide", e); return null; });
        if (extra) result.firstChild.after(extra);
      }
      if (key === "export" && r.exit_code === 0) { await refreshFiles(); toast("Export geschrieben"); }
      if (plan) plan.refreshPlan();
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
// A run was not allowed to start export.sh: say what that means and hand over to the local export, form filled in.
function deniedExport({ file, params }) {
  return h("div", { class: "form" },
    notice("Claude durfte einen Aufruf des Export-Skripts nicht ausführen.",
      { sub: "Dieser Aufruf hat nichts geschrieben. Eine vorhandene Ausgabedatei kann also älter sein. Der lokale Export läuft ohne KI." }),
    h("div", { class: "actions" }, h("button", { type: "button", class: "btn", text: "Lokal exportieren", onclick: () => {
      const form = paneFor("a:export").querySelector("form");
      form.reset();   // nothing left over from an earlier export, above all not "replace the file"
      for (const [name, value] of Object.entries(params)) {
        const el = form.elements[name];
        if (!el || name === "force") continue;
        if (el.type === "checkbox") el.checked = value === true;
        else el.value = value;
        if (el.selectedIndex === -1) el.value = "";   // a file that is not in the project
      }
      openTool("a:export");
      if (state.files.includes(file)) setFile(file);   // opening a phase may choose another file
    } })));
}

const openSteps = new WeakMap();   // talk element -> the group of working steps still being filled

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
      const text = prose(ev.text, ev.partial);
      if (shown) { shown.firstChild.textContent = speaker; shown.lastChild.replaceWith(mdEl(text)); }
      else {
        const turn = h("div", { class: "turn", dataset: ev.block ? { block: ev.block } : {} }, h("p", { class: "turn-who", text: speaker }), mdEl(text));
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
      if (ev.denied_export && backend.can.actions.includes("export")) talk.append(deniedExport(ev.denied_export));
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
  const block = extractBlock(prose(answer.text));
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
  const chat = { talk, composer, cancel, onstate: () => {} };
  const flow = createConversation({
    reset: () => talk.replaceChildren(),
    blocked: () => toast(`Es läuft schon eine Anfrage an ${backend.texts.aiName}.`),
    error: e => talk.append(e.message === NO_CHAMBER ? chamberMissing() : notice(e.message, { error: true })),
    message: text => talk.append(notice(text)),
    events(events, live) {
      renderEvents(talk, events);
      if (live && talk.isConnected) talk.lastElementChild?.scrollIntoView({ block: "end", behavior: "smooth" });
    },
    state(on, session, historyId, answer) {
      offerAkte(talk, answer, historyId);
      cancel.hidden = !on;
      composer.hidden = on || !session || !state.info.claude;
      send.disabled = on;
      chat.onstate(on);
    },
  });
  chat.start = flow.start;
  chat.load = flow.load;
  composer.addEventListener("submit", ev => {
    ev.preventDefault();
    const answer = text.value.trim();
    if (!answer) return;
    flow.followup({ ...(getPayload ? getPayload() : { mode: modeKey, permission }), request: answer }).then(started => {
      if (started && text.value.trim() === answer) text.value = "";
    });
  });
  text.addEventListener("keydown", ev => { if (ev.key === "Enter" && (ev.ctrlKey || ev.metaKey)) composer.requestSubmit(); });
  cancel.addEventListener("click", flow.cancel);
  return chat;
}

// Optional clock for the oral exam practice: shows only the time spent answering.
function examClock() {
  const timer = createTimer();
  const line = h("p", { class: "field-hint", role: "timer", hidden: true });
  const toggle = h("button", { type: "button", class: "btn", text: "Uhr einblenden", "aria-pressed": "false" });
  let tick = null;
  const show = () => { line.textContent = clockText(timer.read()); };
  const run = () => {
    clearInterval(tick);
    tick = null;
    if (line.hidden) return;
    show();
    // A cached pane comes back when the learner returns to it, so its clock goes on; a discarded pane stops for good.
    if (timer.read().running) tick = setInterval(() => {
      if (line.isConnected || [...state.panes.values()].some(pane => pane.contains(line))) show();
      else clearInterval(tick);
    }, 1000);
  };
  toggle.addEventListener("click", () => {
    line.hidden = !line.hidden;
    toggle.textContent = line.hidden ? "Uhr einblenden" : "Uhr ausblenden";
    toggle.setAttribute("aria-pressed", String(!line.hidden));
    run();
  });
  return { line, toggle, reset() { timer.reset(); run(); }, state(busy) { if (busy) timer.pause(); else timer.question(); run(); } };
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
      ? [h("p", { class: "field-hint", text: "Ohne Rechteprüfung gestartet (FISI_CLAUDE_UNSAFE=1): Claude darf in diesem Lauf alle Befehle ausführen und überall schreiben, auch außerhalb des Projektordners." + (reviews.has(key) ? " KI-Befunde für den Fahrplan gibt es dabei nicht." : "") })]
      : [segmented("permission", [["read", "Nur lesen"], ["edit", "Dateien ändern"]], "read", "Was Claude darf"),
         h("p", { class: "field-hint", text: "„Dateien ändern“ erlaubt Claude, Dateien in Deinem Projektordner zu schreiben. Andere Ordner und der Skill-Ordner bleiben gesperrt." }),
         reviews.has(key) ? h("p", { class: "field-hint", text: "Mit „Nur lesen“ und einer gewählten Datei kommen die Ergebnisse auch als KI-Befunde in den Fahrplan. Mit „Dateien ändern“ nicht, denn dann kann Claude sie schon selbst behoben haben." }) : null]),
    ...(key === "praesentation"
      ? [field("Folien", fileSelect("folien", backend.can.aiFiles === false ? [".md", ".txt"] : [".pdf", ".md", ".txt"], "Noch keine Folien"),
          { hint: "Oben in der Leiste wählst Du die Dokumentation, hier die Folien. So kann die KI beides vergleichen. PowerPoint vorher als PDF speichern." })]
      : []),
    ...(key === "fachgespraech"
      ? [segmented("ausschuss", [["keine", "Keine besondere Rolle"], ["kunde", "Kunde"], ["geschaeftsleitung", "Geschäftsleitung"],
          ["projektteam", "Projektteam / IT-Betrieb"]], "keine", "Rolle des Ausschusses in Deiner Präsentation"),
         segmented("rolle", [["gemischt", "Gemischt"], ["fachlich", "Fachlich-technisch"], ["wirtschaftlich", "Wirtschaftlich"],
          ["grundlagen", "Grundlagen"], ["kritisch", "Kritisch nachhakend"], ["vorschlagen", "Vorschlagen lassen"], ["kurz_wirtschaft", "Kurzrunde Wirtschaftlichkeit"]], "gemischt", "Prüferrolle"),
         h("p", { class: "field-hint", text: "Kurzrunde: Du hakst ab, was auf Deine Rechnung zutrifft, und übst höchstens fünf Fragen dazu, ohne Punkte." }),
         h("p", { class: "field-hint", text: "Nur Texteingabe. Am Ende gibt es Punkte und eine Note als unverbindliche Übungseinschätzung: keine Prognose, kein Bestehen." })]
      : []),
    more(field("Modell", model, { hint: "Leer lassen, wenn Du nichts Bestimmtes brauchst." })));
  if (key === "praesentation") form.addEventListener("change", updateFileNotes);
  const payload = () => ({ mode: key, file: state.file, ...collect(form) });
  const chat = conversation({ modeKey: key, getPayload: payload });
  const showPrompt = h("button", { type: "button", class: "btn", text: "Prompt anzeigen", onclick: async () => {
    if (!promptBox.hidden) { promptBox.hidden = true; showPrompt.textContent = "Prompt anzeigen"; return; }
    try { promptBox.textContent = await promptFor(await withChamber(payload())); promptBox.hidden = false; showPrompt.textContent = "Prompt ausblenden"; }
    catch (e) { toast(e.message); }
  } });
  const copyPrompt = h("button", { type: "button", class: "btn", text: "Prompt kopieren", onclick: async () => {
    try { await navigator.clipboard.writeText(await promptFor(await withChamber(payload()))); toast("Prompt kopiert"); }
    catch (e) { toast(e.message); }
  } });
  const status = claudeStatusLine();
  if (status) form.prepend(status);
  form.append(h("div", { class: "actions" }, start, chat.cancel, showPrompt, copyPrompt,
    h("span", { class: "actions-note", dataset: { fileNote: `m:${key}` } })));
  const clock = key === "fachgespraech" ? examClock() : null;
  if (clock) chat.composer.querySelector(".actions").append(clock.toggle);
  chat.onstate = on => { start.disabled = on || !hasClaude; start.classList.toggle("is-busy", on); clock?.state(on); };
  form.addEventListener("submit", ev => {
    ev.preventDefault();
    const p = payload();
    // The request now stands in the conversation; an emptied field cannot be sent twice or added to by mistake.
    chat.start(p, [p.file ? `Datei: ${p.file}` : "", p.request.trim()].filter(Boolean).join("\n") || "(ohne Anliegen gestartet)")
      .then(ok => { if (ok) request.value = ""; });
  });
  if (clock) form.addEventListener("submit", clock.reset);
  return h("div", { class: "detail-inner" },
    h("h2", { text: m.label }), h("p", { class: "lede", text: m.purpose ? m.purpose + "." : "" }), notForLine(m),
    h("p", { class: "aside-line", dataset: { chamber: "" }, text: chamberLine() }),
    hasClaude ? null : h("div", { class: "form" }, notice(backend.aiEnabled && !backend.aiEnabled() ? "KI ausgeschaltet. Unter „Deine Dateien“ kannst Du sie einschalten." : backend.texts.noClaude || "Claude Code wurde auf diesem Rechner nicht gefunden.",
      { sub: backend.texts.noClaude ? "" : "Du kannst den Prompt kopieren und in Claude einfügen. Die Aufgaben „Ohne KI“ funktionieren ohne Claude Code." })),
    form, promptBox, chat.talk, clock?.line, chat.composer);
}

// ------------------------------------------------------------------ list + detail scaffolding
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
  if (list) {
    list.classList.add("list");
    listKeys(list);
    if (state.view.startsWith("phase:")) {
      list.id = "phase-tools";
      const toggle = h("button", { type: "button", class: "link phase-menu", text: "Aufgaben und Werkzeuge",
        "aria-controls": list.id, "aria-expanded": "false" });
      const expand = on => {
        list.classList.toggle("expanded", on);
        toggle.setAttribute("aria-expanded", String(on));
      };
      toggle.addEventListener("click", () => expand(!list.classList.contains("expanded")));
      list.addEventListener("click", ev => {
        if (ev.target.closest(".row") && compactWindow.matches && ev.detail) {
          expand(false);
          toggle.focus();
        }
      });
      nodes.push(toggle);
    }
    nodes.push(list);
    if (["templates", "library"].includes(state.view)) {
      const back = h("button", { type: "button", class: "link list-back", text: "Zurück zur Auswahl", onclick: () => {
        main.classList.remove("reading");
        list.querySelector('[aria-selected="true"]')?.focus();
      } });
      nodes.push(back);
      list.addEventListener("click", ev => {
        if (!ev.target.closest(".row") || !compactWindow.matches) return;
        main.classList.add("reading");
        main.scrollTop = 0;
        back.focus();
      });
    }
  }
  main.classList.remove("reading");
  nodes.push(h("div", { class: "detail", role: list ? "tabpanel" : null, tabindex: list ? "0" : null }, detail));
  main.replaceChildren(...nodes);
  main.scrollTop = 0;   // in narrow windows .main scrolls, not .detail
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

// ------------------------------------------------------------------ view: phase
function paneFor(toolId) {
  if (toolId.startsWith("g:")) return guide.phasePane(toolId.slice(2));   // always fresh: progress changes elsewhere
  if (!state.panes.has(toolId)) {
    const [kind, key] = toolId.split(":");
    state.panes.set(toolId, kind === "a" ? buildActionPane(key) : buildModePane(key));
  }
  updateFileNotes();   // on every visit: the Projektakte may have been created since
  const pane = state.panes.get(toolId);
  // A cached action pane can outlive an edit to the Projektakte.
  for (const el of pane.querySelectorAll("input, select")) el.refreshProfile?.();
  $(".export-plan", pane)?.refreshPlan();
  return pane;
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

// ------------------------------------------------------------------ project change
// Storage has already changed. A failed read must never restore the previous project.
async function reloadProject(origin) {
  // Navigation during storage writes may have mounted data from the old project.
  // Detach it immediately, then reopen only if the user hasn't moved on again.
  const loading = h("div", { class: "detail-inner", text: "Projekt wird aktualisiert …" });
  if (!origin.isConnected) mount(null, loading);
  guide?.reset();
  state.markers.clear();
  state.panes.clear();
  state.files = [];
  setFile("");
  paintFiles();
  const [fileError, history] = await Promise.all([refreshFiles(), refreshHistory()]);
  if (loading.isConnected) redraw();
  return [fileError && "Dateiliste", history.error && "Verlauf"].filter(Boolean).join(" und ");
}

// ------------------------------------------------------------------ inspector
function setInspector(open) {
  $("#app").dataset.inspector = open ? "open" : "closed";
  $("#toggle-inspector").setAttribute("aria-pressed", open ? "true" : "false");
  if (open) loadPreview();
  syncPreviewOverlay();
}

// An overlay must not leave the editor or another input reachable underneath.
const compactWindow = window.matchMedia("(max-width: 900px)");
function syncPreviewOverlay() {
  const coversMain = compactWindow.matches && $("#app").dataset.inspector === "open";
  $("#main").inert = coversMain;
  if (coversMain) $("#close-inspector").focus();
}
compactWindow.addEventListener("change", syncPreviewOverlay);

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

let previewRequest = 0;
async function showPreview(path) {
  const request = ++previewRequest;
  const body = $("#insp-body");
  $("#insp-name").textContent = path || "Dateivorschau";
  $("#insp-meta").textContent = "";
  if (!path) {
    const pick = h("select", { class: "select", "aria-label": "Datei ansehen", onchange: ev => {
      setFile(ev.target.value);
      guide?.handPicked();
      body.focus();
    } }, ...[...$("#file").options].map(option => option.cloneNode(true)));
    pick.value = "";
    pick.disabled = !state.files.length;
    body.replaceChildren(h("div", { class: "insp-empty" }, h("strong", { text: "Datei ansehen" }),
      pick, h("p", { class: "aside-line", text: "Die Auswahl gilt auch für die Werkzeugleiste. Die Zuordnung im Fahrplan bleibt erhalten." })));
    return;
  }
  body.replaceChildren(h("div", { class: "insp-empty", text: "Datei wird geladen …" }));
  try {
    const f = await backend.readFile(path);
    if (request !== previewRequest || state.file !== path) return;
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
    if (request !== previewRequest || state.file !== path) return;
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

let fileRequest = 0;
async function refreshFiles() {
  const request = ++fileRequest;
  try {
    const files = await backend.listFiles();
    if (request !== fileRequest) return;
    state.files = files;
    paintFiles();
    paintChamber();
  } catch (e) {
    if (request !== fileRequest) return;
    toast(e.message);
    return e;
  }
}

/** The chamber stands in the sidebar and above every run, so nobody has to look for what a report was based on. */
async function paintChamber() {
  const request = fileRequest, key = await ownChamber();
  if (request !== fileRequest) return;
  state.chamber = key;
  const name = chamberName(state.info.profiles, key) || "Noch nicht festgelegt";
  $("#chamber-name").textContent = name;
  $("#chamber-button").title = `Kammer: ${name}. Ändern unter Deinen Angaben.`;
  for (const pane of state.panes.values()) pane.querySelectorAll("[data-chamber]").forEach(el => { el.textContent = chamberLine(); });
}
const chamberLine = () => `Kammer: ${chamberName(state.info.profiles, state.chamber) || "noch nicht festgelegt"}`;

function paintFiles() {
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
  $("#workspace-name").textContent = name;
  $("#project-label").textContent = backend.texts.project;
  $("#ai-note").hidden = backend.can.ai;
  $("#reload-files").hidden = !backend.can.projectFolder;
  $("#add-file").hidden = backend.can.projectFolder;
  $("#project-button").title = info.project_dir;
  $("#chamber-button").hidden = !backend.can.guide;
  const item = v => h("li", {}, h("button", { type: "button", class: "side-item", dataset: { view: v.view }, onclick: () => go(v.view) },
    icon(v.icon), h("span", { text: v.label }),
    v.view === "history" ? h("span", { class: "side-count", id: "count-history" }) : null));
  $("#nav-phases").replaceChildren(...views.filter(v => v.place === "phases").map(item), ...info.phases.map((p, i) => h("li", {},
    h("button", { type: "button", class: "side-item", dataset: { view: `phase:${p.key}` }, onclick: () => go(`phase:${p.key}`) },
      h("span", { class: "step", "aria-hidden": "true", text: String(i + 1) }), h("span", { text: p.label })))));
  $("#nav-material-list").replaceChildren(...views.filter(v => v.place === "material").map(item));
  markNav();
}

function markNav() {
  document.querySelectorAll("[data-view]").forEach(b => {
    if (b.dataset.view === state.view) b.setAttribute("aria-current", "page");
    else b.removeAttribute("aria-current");
  });
}

/** The view for an address: a phase or an entry of the list. An unknown address leads to the first phase. */
function findView(view) {
  const listed = views.find(v => v.view === view);
  if (listed) return listed;
  const p = (view.startsWith("phase:") && phase(view.slice(6))) || state.info.phases[0];
  return { view: `phase:${p.key}`, label: p.label, sub: p.hint, phase: p, show: () => viewPhase(p) };
}

function enter(target, isOpen) {
  const entering = Boolean(target.phase) && state.view !== target.view;
  if (state.view !== target.view) setInspector(false);
  state.view = target.view;
  $("#app").dataset.workspace = target.phase ? "phase" : target.view;
  $("#app").dataset.sidebar = "closed";
  $("#toggle-sidebar").setAttribute("aria-expanded", "false");
  $("#view-title").textContent = target.label;
  $("#view-sub").textContent = target.sub;
  document.title = `${target.label} · FISI-GUI`;
  $("#tb-file").hidden = !target.phase;
  history.replaceState(null, "", `?view=${encodeURIComponent(target.view)}`);
  markNav();
  Promise.resolve(target.show(isOpen)).catch(e => { if (isOpen()) toast(e.message); });
  if (entering) guide?.preselect(target.phase.key).catch(() => {});   // only on entering: a file picked by hand stays within the phase
}

const { go, redraw } = createNavigation({ find: findView, enter });

function bindChrome() {
  $("#file").addEventListener("change", ev => { setFile(ev.target.value); guide?.handPicked(); });
  $("#reload-files").addEventListener("click", async () => { if (!await refreshFiles()) toast("Dateiliste neu geladen"); });
  $("#add-file").addEventListener("click", () => go("setup"));
  $("#toggle-inspector").addEventListener("click", () => setInspector($("#app").dataset.inspector !== "open"));
  $("#close-inspector").addEventListener("click", () => { setInspector(false); $("#toggle-inspector").focus(); });
  $("#workspace-name").addEventListener("click", () => go("setup"));
  $("#project-button").addEventListener("click", () => go("setup"));
  $("#chamber-button").addEventListener("click", setChamber);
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
    if (ev.key !== "Escape" || ev.target.closest("dialog")) return;
    if ($("#app").dataset.sidebar === "open") side(false);
    else if ($("#app").dataset.inspector === "open" && !ev.target.closest("input, textarea, select")) { setInspector(false); $("#toggle-inspector").focus(); }
  });
}

(async function init() {
  try {
    backend = await loadBackend();
    createConversation = createConversations(backend, {
      prompt: promptFor, complete: withChamber, epoch: () => guide?.epoch, busy: setBusy, refresh: refreshHistory,
      unrestricted: () => Boolean(state.info.claude_unsafe),
      confirmProviderSwitch: message => window.confirm(message),
      review: async (data, view) => { if (guide) view.message(await guide.recordReview(data)); },
    });
    state.info = offered(await backend.state(), backend.can);
    if (backend.can.guide) {
      guide = createGuide({ backend, state, refreshFiles, mount, setFile, jumpTo,
        openTool, go, claudeStatusLine, rerender: () => go(state.view) });
      await guide.load();
    }
    historyView = createHistory({ backend, state, mount, setDetail, setFile, openTool, go, conversation, renderScriptResult });
    views = createViews({ backend, state, guide, historyView, go, mount, setDetail, setFile, setInspector,
      refreshFiles, reloadProject, renderChrome, claudeStatusLine });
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
})();
