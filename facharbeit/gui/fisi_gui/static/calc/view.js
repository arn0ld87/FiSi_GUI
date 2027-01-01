// Calculators: sliders and tables, results always from wirtschaftlichkeit.py.
// The numbers in the chart are read back from the script's own Markdown table, so there is one
// source of truth for every figure the learner copies into the documentation.

import { FileExistsError } from "../backend/backend.js";
import { field, h, input, mdEl, notice, row, tabs, toast } from "../ui.js";

/** German number for the script: no thousands separator, decimal comma. */
export const de = n => String(n).replace(".", ",");

/**
 * Typed number, same grammar as zahl() in the check scripts: comma is the decimal separator, a dot
 * followed by exactly three digits (and no comma) is a thousands separator, any other dot is decimal.
 * "0,30" and "0.30" are 0.3, "1.890,50" is 1890.5, "1.890" is 1890. null if it is not one number.
 */
export function parseNumber(text) {
  let s = String(text).trim();
  if (/^-?\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?:,\d+)?$/.test(s)) s = s.replace(/[ \u00a0\u202f]/g, "");
  let n;
  if (/^-?(?:[1-9]\d{0,2}(?:\.\d{3})+|\d+),\d+$/.test(s)) n = s.replace(/\./g, "").replace(",", ".");
  else if (/^-?[1-9]\d{0,2}(\.\d{3})+$/.test(s)) n = s.replace(/\./g, "");
  else if (/^-?\d+(\.\d+)?$/.test(s)) n = s;
  else return null;
  const v = Number(n);
  return Number.isFinite(v) ? v : null;
}

/** First "name-2.ext", "name-3.ext", … that is not in `existing`. */
export function freeName(name, existing) {
  const dot = name.lastIndexOf(".");
  const [stem, ext] = dot > 0 ? [name.slice(0, dot), name.slice(dot)] : [name, ""];
  let n = 2;
  while (existing.includes(`${stem}-${n}${ext}`)) n++;
  return `${stem}-${n}${ext}`;
}

/**
 * Saves a result without silently replacing a file of the same name. The backend decides whether the name
 * is taken (it cleans the path first, so "/a.md" is "a.md"); then `choose(name, suggestion)` decides:
 * { action: "replace" } | { action: "rename", name } | { action: "cancel" }. Returns the path, or null if cancelled.
 */
export async function saveResult(backend, name, text, choose) {
  let target = name;
  for (;;) {
    try {
      return await backend.saveFile(target, text, false);
    } catch (e) {
      if (!(e instanceof FileExistsError)) throw e;
    }
    const choice = await choose(target, freeName(target, await backend.listFiles()));
    if (choice.action === "replace") return backend.saveFile(target, text);
    if (choice.action !== "rename" || !choice.name.trim()) return null;
    target = choice.name.trim();
  }
}

/** Invalid fields of one calculator. check() tells the calculator whether it may run. */
export function inputGate(onInvalid) {
  const bad = new Map();
  return {
    set(key, message) { if (message) bad.set(key, message); else bad.delete(key); },
    check() {
      for (const key of [...bad.keys()]) if (key.isConnected === false) bad.delete(key);   // row was removed
      if (!bad.size) return true;
      onInvalid([...bad.values()][0]);
      return false;
    },
  };
}

export const invalidMessage = text => `„${String(text).trim()}“ ist keine Zahl. Beispiele: 0,30 oder 1.890,50.`;

/** "−1.234,56 €" / "1.234,56 €" → number; null if not a euro amount. */
export function euro(cell) {
  const m = String(cell).replace(/\*/g, "").trim().match(/^(-?[\d.]+(?:,\d+)?)\s*€$/);
  return m ? Number(m[1].replace(/\./g, "").replace(",", ".")) : null;
}

/** Rows of the first Markdown table in the script output, cells trimmed, separator row dropped. */
export function tableRows(stdout) {
  return stdout.split("\n").filter(l => l.startsWith("|") && !/^\|[-|\s]+\|$/.test(l))
    .map(l => l.slice(1, -1).split("|").map(c => c.trim()));
}

/** Only the table lines: what goes into the documentation. */
export const tableText = stdout => stdout.split("\n").filter(l => l.startsWith("|")).join("\n");

export function postenLines(rows) {
  return rows.filter(r => r.name.trim()).map(r => {
    const name = r.name.replace(/[:\n]/g, " ").trim();
    return r.art === "stunden" ? `${name}:${de(r.menge)}h*${de(r.satz)}` : `${name}:${de(r.betrag)}`;
  });
}

export function nwaCsv(alts, rows) {
  const cell = s => String(s).replace(/[;\n"]/g, " ").trim();
  return [["Kriterium", "Gewicht", ...alts.map(cell)].join(";"),
    ...rows.map(r => [cell(r.name), de(r.gewicht), ...r.punkte.map(de)].join(";"))].join("\n") + "\n";
}

/** Chart data per calculator, read from the script table. */
export function chartData(sub, stdout) {
  // The result row is always the last one; its label may also be a name the user typed.
  const rows = tableRows(stdout).slice(1);
  if (sub === "amort") return rows.map(r => ({ label: r[0], value: euro(r[2]) })).filter(d => d.value !== null);
  if (sub === "kosten") return rows.slice(0, -1).map(r => ({ label: r[0], value: euro(r[2]) })).filter(d => d.value !== null);
  if (sub === "nwa") {
    const head = tableRows(stdout)[0] || [];
    const total = rows.at(-1);
    if (!total) return [];
    return total.slice(2).map((c, i) => ({ label: (head[i + 2] || "").replace(/\s*\(P \/ TN\)$/, ""), value: parseNumber(c.replace(/\*/g, "")) }))
      .filter(d => d.value !== null);
  }
  return [];
}

/** The one figure the calculator is about, read from the script output; null if there is none to name. */
export function headline(sub, stdout) {
  const amort = /^Amortisationsdauer: ([^(\n]+)/m.exec(stdout);
  if (sub === "amort") return amort && ["Amortisationsdauer", amort[1].trim()];
  const strom = /= ([\d.,]+ €) pro Jahr/.exec(stdout);
  if (sub === "strom") return strom && ["Kosten im Jahr", strom[1]];
  const total = sub === "kosten" ? tableRows(stdout).at(-1)?.[2]?.replace(/\*/g, "").trim() : "";
  return total ? ["Kosten gesamt", total] : null;
}

const SVG = "http://www.w3.org/2000/svg";
function svgEl(tag, attrs, text) {
  const el = document.createElementNS(SVG, tag);
  for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, String(v));
  if (text !== undefined) el.textContent = text;
  return el;
}

/** Bar chart; bars below zero (amortisation balance) hang from the zero line. */
export function barChart(data, { title, unit = "" }) {
  const W = 640, H = 220, padL = 8, padB = 28, padT = 12;
  const svg = svgEl("svg", { viewBox: `0 0 ${W} ${H}`, class: "calc-chart", role: "img", "aria-label": title });
  if (!data.length) return svg;
  const max = Math.max(0, ...data.map(d => d.value)), min = Math.min(0, ...data.map(d => d.value));
  const span = max - min || 1, plotH = H - padT - padB;
  const y = v => padT + (max - v) / span * plotH;
  const step = (W - padL * 2) / data.length, bw = Math.max(2, Math.min(48, step * 0.7));
  svg.append(svgEl("line", { x1: padL, x2: W - padL, y1: y(0), y2: y(0), class: "calc-zero" }));
  const every = Math.ceil(data.length / 12);
  data.forEach((d, i) => {
    const x = padL + i * step + (step - bw) / 2, top = y(Math.max(0, d.value)), bottom = y(Math.min(0, d.value));
    const bar = svgEl("rect", { x, y: top, width: bw, height: Math.max(1, bottom - top), class: d.value < 0 ? "calc-bar is-neg" : min < 0 ? "calc-bar is-pos" : "calc-bar" });
    bar.append(svgEl("title", {}, `${d.label}: ${d.value.toLocaleString("de-DE", { maximumFractionDigits: 2 })}${unit}`));
    svg.append(bar);
    if (i % every === 0) svg.append(svgEl("text", { x: x + bw / 2, y: H - 8, class: "calc-label", "text-anchor": "middle" }, d.label.slice(0, 14)));
  });
  return svg;
}

export function createCalc(ui) {
  const { backend, state, refreshFiles, mount } = ui;

  const markInput = (el, gate, text) => {
    const v = parseNumber(text);
    el.setAttribute("aria-invalid", String(v === null));
    gate.set(el, v === null ? `${invalidMessage(text)} Ergebnis erst nach gültiger Eingabe.` : null);
    return v;
  };

  const slider = (label, value, { min, max, step, unit = "", hint = "" }, onchange, gate) => {
    const name = `${label}${unit ? ` in ${unit}` : ""}`;
    const num = input("", { inputmode: "decimal", value: de(value), class: "input calc-num", "aria-invalid": "false", "aria-label": name });
    const err = h("p", { class: "field-hint field-error", role: "alert", hidden: true });
    const range = h("input", { type: "range", min, max, step, value, class: "calc-range", "aria-label": `${label} (Regler)` });
    const set = v => { num.value = de(v); range.value = v; err.hidden = true; markInput(num, gate, num.value); onchange(v); };
    range.addEventListener("input", () => set(Number(range.value)));
    num.addEventListener("input", () => {
      const v = markInput(num, gate, num.value);
      err.hidden = v !== null;
      err.textContent = v === null ? invalidMessage(num.value) : "";
      if (v === null) gate.refresh(); else { range.value = v; onchange(v); }
    });
    const f = field(`${label}${unit ? ` (${unit})` : ""}`, h("div", { class: "calc-pair" }, range, num), { hint });
    f.append(err);
    return f;
  };

  // One run at a time; a newer input supersedes the waiting one.
  function liveRunner(out) {
    let timer = 0, seq = 0;
    const schedule = (params, csv) => {
      clearTimeout(timer);
      timer = setTimeout(async () => {
        const mine = ++seq;
        try {
          const r = await backend.calculate(params, csv);
          if (mine !== seq) return;
          out(r);
        } catch (e) { if (mine === seq) out({ error: e.message }); }
      }, 250);
    };
    schedule.cancel = () => { clearTimeout(timer); seq++; };   // a waiting or running calculation must not replace the error
    return schedule;
  }

  /** Gate of one calculator: while a field is invalid the old result is withdrawn and nothing runs. */
  function makeGate(res, run, go) {
    const gate = inputGate(message => { run.cancel(); res.invalid(message); });
    gate.refresh = go;
    return gate;
  }

  function resultBlock(sub, title, unit, fileName) {
    const box = h("div", { class: "calc-result", "aria-live": "polite" }, h("p", { class: "aside-line", text: "Wird gerechnet …" }));
    const summary = h("p", { class: "calc-summary", "aria-hidden": "true" });
    let last = "";
    const copy = h("button", { type: "button", class: "btn", text: "Tabelle kopieren", disabled: true, onclick: async () => {
      try { await navigator.clipboard.writeText(tableText(last)); toast("Tabelle kopiert"); } catch { toast("Kopieren ging nicht. Tabelle markieren und kopieren."); }
    } });
    const ask = h("div", { class: "calc-ask" });
    // Name taken: the learner decides, nothing is replaced before that. Escape cancels.
    const choose = (name, suggestion) => new Promise(resolve => {
      const done = choice => { ask.replaceChildren(); resolve(choice); };
      const other = input("", { value: suggestion, class: "input", "aria-label": "Neuer Dateiname" });
      const note = notice(`„${name}“ gibt es schon. Ersetzen oder unter anderem Namen speichern?`);
      note.lastChild.append(h("div", { class: "actions" },
        other,
        h("button", { type: "button", class: "btn", text: "Unter anderem Namen speichern", onclick: () => done({ action: "rename", name: other.value }) }),
        h("button", { type: "button", class: "btn", text: "Ersetzen", onclick: () => done({ action: "replace" }) }),
        h("button", { type: "button", class: "btn", text: "Abbrechen", onclick: () => done({ action: "cancel" }) })));
      note.addEventListener("keydown", e => { if (e.key === "Escape") done({ action: "cancel" }); });
      ask.replaceChildren(note);
      other.focus();
    });
    const save = h("button", { type: "button", class: "btn", text: `Als „${fileName}“ speichern`, disabled: true, onclick: async () => {
      try {
        const path = await saveResult(backend, fileName, `${last.trim()}\n\n[[QUELLE: Woher stammen die angenommenen Werte?]]\n`, choose);
        if (path === null) { toast("Nicht gespeichert. Die vorhandene Datei bleibt unverändert."); return; }
        await refreshFiles();
        toast(`Gespeichert unter Deinen Dateien: ${path}`);
      } catch (e) { toast(e.message); }
    } });
    const invalid = message => {
      summary.textContent = "";
      last = "";
      copy.disabled = save.disabled = true;
      box.replaceChildren(notice(message, { error: true }));
    };
    const show = r => {
      summary.textContent = "";
      if (r.error || r.exit_code !== 0) {
        last = "";
        copy.disabled = save.disabled = true;
        const lines = (r.stderr || r.stdout || "").trim().split("\n");
        box.replaceChildren(notice(r.error || lines.find(l => l.startsWith("Fehler:")) || lines.pop() || r.meaning, { error: true }));
        return;
      }
      last = r.stdout;
      copy.disabled = save.disabled = false;
      const data = chartData(sub, r.stdout);
      const main = headline(sub, r.stdout);
      if (main) summary.textContent = main.join(" · ");
      box.replaceChildren(...(main ? [h("dl", { class: "calc-head" }, h("dt", { text: main[0] }), h("dd", { text: main[1] }))] : []),
        ...(data.length ? [barChart(data, { title, unit })] : []), mdEl(r.stdout));
    };
    return { box, summary, actions: h("div", {}, h("div", { class: "actions" }, copy, save), ask), show, invalid };
  }

  function amort() {
    const p = { investition: 3710, einsparung: 385, laufend: 0, periode: "Monat" };
    const res = resultBlock("amort", "Saldo je Periode", " €", "amortisation.md");
    const run = liveRunner(res.show);
    const gate = makeGate(res, run, () => go());
    const go = () => gate.check() && run({ sub: "amort", investition: de(p.investition), einsparung: de(p.einsparung), laufend: de(p.laufend), periode: p.periode });
    const per = h("select", { class: "select", name: "periode" }, ["Monat", "Quartal", "Jahr"].map(v => h("option", { value: v, text: v })));
    per.addEventListener("change", () => { p.periode = per.value; go(); });
    go();
    return [res.summary, h("div", { class: "fields" },
      slider("Investition", p.investition, { min: 0, max: 50000, step: 10, unit: "€", hint: "Einmalige Kosten des Projekts" }, v => { p.investition = v; go(); }, gate),
      slider("Einsparung je Periode", p.einsparung, { min: 0, max: 5000, step: 5, unit: "€" }, v => { p.einsparung = v; go(); }, gate),
      slider("Laufende Zusatzkosten je Periode", p.laufend, { min: 0, max: 2000, step: 1, unit: "€", hint: "z. B. Lizenz, Strom, Wartung" }, v => { p.laufend = v; go(); }, gate),
      field("Periode", per)), res.box, res.actions];
  }

  function strom() {
    const p = { watt: 180, preis: 0.32, stunden: 8760 };
    const res = resultBlock("strom", "", "", "stromkosten.md");
    const run = liveRunner(res.show);
    const gate = makeGate(res, run, () => go());
    const go = () => gate.check() && run({ sub: "strom", watt: de(p.watt), preis: de(p.preis), stunden: de(p.stunden) });
    go();
    return [res.summary, h("div", { class: "fields" },
      slider("Leistung", p.watt, { min: 1, max: 2000, step: 1, unit: "W" }, v => { p.watt = v; go(); }, gate),
      slider("Preis je kWh", p.preis, { min: 0.05, max: 0.8, step: 0.01, unit: "€", hint: "Preis aus der Stromrechnung des Betriebs; netto oder brutto einheitlich" }, v => { p.preis = v; go(); }, gate),
      slider("Betriebsstunden im Jahr", p.stunden, { min: 1, max: 8760, step: 1, unit: "h", hint: "Dauerbetrieb: 8760" }, v => { p.stunden = v; go(); }, gate)), res.box, res.actions];
  }

  function editableTable(columns, rows, onchange, newRow, gate) {
    const body = h("tbody");
    const draw = () => body.replaceChildren(...rows.map((r, i) => h("tr", {},
      ...columns.map(c => h("td", {}, c.cell(r, i, () => onchange(), gate))),
      h("td", {}, rows.length > 1 ? h("button", { type: "button", class: "btn", text: "Entfernen", onclick: () => { rows.splice(i, 1); draw(); onchange(); } }) : null))));
    draw();
    return h("div", { class: "calc-table" },
      h("table", { class: "sheet-table" }, h("thead", {}, h("tr", {}, ...columns.map(c => h("th", { text: c.label })), h("th", {}))), body),
      h("button", { type: "button", class: "btn", text: "Zeile hinzufügen", onclick: () => { rows.push(newRow()); draw(); onchange(); } }));
  }

  const textCell = (get, set, label) => (r, i, changed) => {
    const el = input("", { value: get(r), "aria-label": `${label} Zeile ${i + 1}` });
    el.addEventListener("input", () => { set(r, el.value); changed(); });
    return el;
  };
  const numCell = (get, set, label) => (r, i, changed, gate) => {
    const el = input("", { value: de(get(r)), inputmode: "decimal", class: "input calc-num", "aria-label": `${label} Zeile ${i + 1}`, "aria-invalid": "false" });
    el.addEventListener("input", () => {
      const v = markInput(el, gate, el.value);
      if (v === null) gate.refresh(); else { set(r, v); changed(); }
    });
    return el;
  };

  function kosten() {
    const rows = [
      { name: "Prüfling", art: "stunden", menge: 40, satz: 15, betrag: 0 },
      { name: "Fachgespräche", art: "stunden", menge: 4, satz: 55, betrag: 0 },
      { name: "Hardware", art: "betrag", menge: 0, satz: 0, betrag: 1890 },
    ];
    const res = resultBlock("kosten", "Kosten je Posten", " €", "projektkosten.md");
    const run = liveRunner(res.show);
    const gate = makeGate(res, run, () => go());
    const go = () => {
      if (!gate.check()) return;
      const posten = postenLines(rows);
      if (!posten.length) { res.show({ error: "Mindestens einen Posten mit Namen eintragen." }); return; }
      run({ sub: "kosten", posten: posten.join("\n") });
    };
    const art = (r, i, changed) => {
      const sel = h("select", { class: "select", "aria-label": `Art Zeile ${i + 1}` },
        h("option", { value: "stunden", text: "Stunden × Satz" }), h("option", { value: "betrag", text: "Betrag" }));
      sel.value = r.art;
      sel.addEventListener("change", () => { r.art = sel.value; changed(); });
      return sel;
    };
    go();
    return [editableTable([
      { label: "Posten", cell: textCell(r => r.name, (r, v) => { r.name = v; }, "Posten") },
      { label: "Art", cell: art },
      { label: "Stunden / Menge", cell: numCell(r => r.menge, (r, v) => { r.menge = v; }, "Stunden") },
      { label: "Satz (€)", cell: numCell(r => r.satz, (r, v) => { r.satz = v; }, "Satz") },
      { label: "Betrag (€)", cell: numCell(r => r.betrag, (r, v) => { r.betrag = v; }, "Betrag") },
    ], rows, go, () => ({ name: "", art: "stunden", menge: 1, satz: 0, betrag: 0 }), gate),
    h("p", { class: "field-hint", text: "Bei „Stunden × Satz“ zählen Stunden und Satz, bei „Betrag“ nur der Betrag. Kalkulatorische Sätze mit Quelle angeben." }),
    res.box, res.actions];
  }

  function nwa() {
    const alts = ["Alternative A", "Alternative B"];
    const rows = [
      { name: "Kosten", gewicht: 40, punkte: [6, 8] },
      { name: "Sicherheit", gewicht: 35, punkte: [9, 6] },
      { name: "Wartungsaufwand", gewicht: 25, punkte: [7, 7] },
    ];
    const res = resultBlock("nwa", "Nutzwert je Alternative", "", "nutzwertanalyse.md");
    const run = liveRunner(res.show);
    const sum = h("p", { class: "field-hint" });
    const gate = makeGate(res, run, () => go());
    const go = () => {
      const total = rows.reduce((s, r) => s + r.gewicht, 0);
      const ok = Math.abs(total - 100) <= 0.01 && rows.every(r => r.gewicht > 0);
      sum.textContent = `Summe der Gewichte: ${de(Math.round(total * 100) / 100)} % (muss 100 % ergeben, jedes Gewicht größer als 0)`;
      sum.classList.toggle("field-error", !ok);
      if (!gate.check()) return;
      run({ sub: "nwa", skala: "1-10" }, nwaCsv(alts, rows));
    };
    const tableBox = h("div");
    const drawTable = () => {
      const scoreCols = alts.map((a, j) => ({ label: a, cell: numCell(r => r.punkte[j], (r, v) => { r.punkte[j] = v; }, a) }));
      tableBox.replaceChildren(editableTable([
        { label: "Kriterium", cell: textCell(r => r.name, (r, v) => { r.name = v; }, "Kriterium") },
        { label: "Gewicht (%)", cell: numCell(r => r.gewicht, (r, v) => { r.gewicht = v; }, "Gewicht") },
        ...scoreCols,
      ], rows, go, () => ({ name: "", gewicht: 0, punkte: alts.map(() => 5) }), gate));
    };
    const altNames = h("div", { class: "fields" }, ...alts.map((a, j) => {
      const el = input("", { value: a });
      el.addEventListener("input", () => { alts[j] = el.value || `Alternative ${j + 1}`; drawTable(); go(); });
      return field(`Name Alternative ${j + 1}`, el);
    }));
    drawTable();
    go();
    return [altNames, tableBox, sum,
      h("p", { class: "field-hint", text: "Punkte von 1 (schlecht) bis 10 (sehr gut). Gewichte und Punkte begründest Du in der Doku selbst." }),
      res.box, res.actions];
  }

  const CALCS = [
    { key: "amort", label: "Amortisation", sub: "Ab wann rechnet sich das Projekt?", split: true, build: amort },
    { key: "kosten", label: "Projektkosten", sub: "Posten mit Stunden und Sätzen", build: kosten },
    { key: "nwa", label: "Nutzwertanalyse", sub: "Alternativen nach gewichteten Kriterien", build: nwa },
    { key: "strom", label: "Stromkosten", sub: "Betriebskosten im Jahr", split: true, build: strom },
  ];

  function viewCalc(selected) {
    const list = h("div");
    const detail = h("div", { class: "detail-inner is-wide" });
    const open = c => {
      state.selected.calc = c.key;
      detail.replaceChildren(h("h2", { text: c.label }), h("p", { class: "lede", text: c.sub }),
        notice("Die Zahlen rechnet das Prüfskript nach. Die Annahmen dahinter musst Du in der Doku begründen und belegen."),
        h("div", { class: `calc stack${c.split ? " is-split" : ""}` }, c.build()));
      list.querySelectorAll(".row").forEach(b => {
        const on = b.dataset.id === `c:${c.key}`;
        b.setAttribute("aria-selected", String(on));
        b.tabIndex = on ? 0 : -1;
      });
    };
    list.append(tabs("Rechner", CALCS.map(c => row({ id: `c:${c.key}`, title: c.label, sub: c.sub, iconName: "coins", selected: false, onselect: () => open(c) }))));
    mount(list, detail);
    open(CALCS.find(c => c.key === selected) || CALCS[0]);
  }

  return {
    view: "calc", label: "Rechner", icon: "coins", place: "material", available: Boolean(backend.can.write),
    sub: "Amortisation, Kosten und Nutzwertanalyse mit Reglern",
    show: () => viewCalc(state.selected.calc),
  };
}
