// Guided application form: field by field, with what the IHK expects, typical objections of the
// examiners and a fictitious example. The learner writes; nothing is filled in for them.
import { AKTE, readAkte } from "../guide/akte.js";
import { checklistText, STUFE_LAIE } from "../guide/plan.js";
import { findingsOf } from "../guide/tasks.js";
import { PATH, blank, compose, findingsByField, fmtHours, hours, limitFor, parse, sumPlan } from "./form.js";

const PAUSE_MS = 900;
const plain = t => checklistText(t).replace(/`/g, "");

export function createAntrag(ui) {
  const { h, field, notice, backend, state, toast, refreshFiles, mount, row, mdEl } = ui;
  let data = null;

  async function load() {
    data ||= await backend.antragFields();
    const files = await backend.listFiles();
    let path = PATH;
    let values = blank(data);
    if (files.includes(PATH)) {
      const parsed = parse(data, await backend.fileText(PATH));
      // A file in another structure is never overwritten; the guided form gets its own file.
      if (parsed.known >= 3) values = parsed.values; else path = "projektantrag-gefuehrt.md";
      if (path !== PATH && files.includes(path)) values = parse(data, await backend.fileText(path)).values;
    }
    const akte = files.includes(AKTE) ? readAkte(await backend.fileText(AKTE)) : null;
    return { path, values, limit: limitFor(state.info.profiles, akte?.beruf.wert) };
  }

  async function viewAntrag() {
    const { path, values, limit } = await load();
    const detail = h("div", { class: "detail-inner" });
    const list = h("div", { "aria-label": "Felder des Projektantrags" });
    const status = h("p", { class: "field-hint", role: "status", text: "" });
    let by = {};
    let saveTimer = 0, checkTimer = 0, seq = 0;

    const doc = () => compose(data, values);
    const counts = () => list.querySelectorAll(".row").forEach(r => {
      const n = (by[r.dataset.id.slice(2)] || []).length;
      const meta = r.querySelector(".row-meta");
      if (meta) meta.textContent = n ? `${n}` : "";
    });

    async function save() {
      try { await backend.saveFile(path, doc().text); await refreshFiles(); }
      catch (e) { toast(`Nicht gespeichert: ${e.message}`); }
    }
    async function check() {
      const mine = ++seq;
      const { text, lines } = doc();
      status.textContent = "Wird geprüft …";
      try {
        const r = await backend.checkText("check_antrag", text);
        if (mine !== seq) return;
        const found = r.report ? findingsOf(r.report, text) : [];
        by = findingsByField(found, lines);
        status.textContent = found.length ? `${found.length} Befunde im ganzen Antrag. Kein Befund heißt nie „bestanden“.`
          : "Keine Befunde. Das heißt nicht „bestanden“.";
        counts();
        renderFindings();
      } catch (e) { if (mine === seq) status.textContent = e.message; }
    }
    const changed = () => {
      clearTimeout(saveTimer); clearTimeout(checkTimer);
      saveTimer = setTimeout(save, 600);
      checkTimer = setTimeout(check, PAUSE_MS);
    };

    let current = null;
    const findingsBox = h("div", { class: "antrag-findings", "aria-live": "polite" });
    function renderFindings() {
      if (!current) return;
      const mine = current.gruppe ? data.felder.filter(f => f.nr.startsWith(`${current.nr}.`)).flatMap(f => by[f.nr] || []) : (by[current.nr] || []);
      const general = by[""] || [];
      const block = (title, items) => (items.length
        ? [h("h3", { class: "calc-label", text: `${title} (${items.length})` }),
          h("ul", { class: "antrag-list" }, ...items.map(b => h("li", { text: b.befund })))]
        : []);
      findingsBox.replaceChildren(...block("Befunde in diesem Feld", mine), ...block("Befunde zum ganzen Antrag", general));
    }

    const objections = f => (f.beanstandungen.length
      ? h("details", { class: "antrag-more" },
        h("summary", { text: `Woran die Prüfer Anträge hier oft beanstanden (${f.beanstandungen.length})` }),
        h("ul", { class: "antrag-list" }, ...f.beanstandungen.map(b => h("li", {},
          h("strong", { text: `${b.beanstandung}. ` }),
          h("span", { class: "field-hint", text: `${(STUFE_LAIE[b.stufe] || [b.stufe])[0]}. ` }),
          plain(b.pruefen)))))
      : null);
    const example = f => (f.beispiel
      ? h("details", { class: "antrag-more" },
        h("summary", { text: "Fiktives Beispiel ansehen" }),
        h("p", { class: "field-hint", text: "Erfundener Betrieb, erfundene Zahlen. Es zeigt Aufbau und Tiefe, nicht Deinen Text: nicht abschreiben." }),
        mdEl(f.beispiel))
      : null);

    function planEditor(f) {
      const v = values[f.nr];
      const sumOut = h("p", { class: "antrag-sum", "aria-live": "polite" });
      const showSum = () => {
        const { sum, missing } = sumPlan(v.rows);
        const over = limit && sum > limit.stunden;
        sumOut.className = `antrag-sum${over ? " is-over" : ""}`;
        sumOut.textContent = `Summe: ${fmtHours(sum)} h${limit ? ` von höchstens ${limit.stunden} h (${limit.beruf}, ${limit.fundstelle})` : ""}`
          + (missing.length ? ` · ${missing.length} Zeile(n) ohne gültige Stundenzahl` : "")
          + (over ? " · über dem Rahmen: Das ist ein Ablehnungsgrund." : "");
      };
      const body = h("tbody");
      const drawRows = () => {
        body.replaceChildren(...v.rows.map((r, i) => {
          const inp = (key, label, attrs = {}) => {
            const el = h("input", { class: "input", value: r[key], "aria-label": `${label}, Zeile ${i + 1}`, ...attrs });
            el.addEventListener("input", () => { r[key] = el.value; el.setAttribute("aria-invalid", String(key === "stunden" && el.value !== "" && hours(el.value) === null)); showSum(); changed(); });
            return el;
          };
          return h("tr", {},
            h("td", {}, inp("phase", "Phase")),
            h("td", {}, inp("taetigkeiten", "Tätigkeiten")),
            h("td", {}, inp("stunden", "Stunden", { inputmode: "decimal", class: "input calc-num" })),
            h("td", {}, h("button", { type: "button", class: "btn", text: "Entfernen", "aria-label": `Zeile ${i + 1} entfernen`,
              onclick: () => { v.rows.splice(i, 1); drawRows(); showSum(); changed(); } })));
        }));
      };
      drawRows();
      showSum();
      return h("div", {},
        h("table", { class: "sheet-table antrag-plan" },
          h("thead", {}, h("tr", {}, ...["Phase", "Tätigkeiten", "Stunden", ""].map(t => h("th", { text: t })))), body),
        h("div", { class: "actions" }, h("button", { type: "button", class: "btn", text: "Zeile hinzufügen",
          onclick: () => { v.rows.push({ phase: "", taetigkeiten: "", stunden: "" }); drawRows(); showSum(); } })),
        sumOut,
        h("p", { class: "field-hint", text: "Puffer und Dokumentation zählen mit. Die Summe rechnet das Programm, im Antrag steht sie in der letzten Zeile." }));
    }

    function show(f) {
      current = f;
      state.selected.antrag = f.nr;
      list.querySelectorAll(".row").forEach(b => { const on = b.dataset.id === `a:${f.nr}`; b.setAttribute("aria-selected", String(on)); b.tabIndex = on ? 0 : -1; });
      const parts = [h("p", { class: "lede", text: `${f.nr}. ${f.titel}` })];
      if (f.gruppe) {
        parts.push(h("p", { class: "field-hint", text: "Dieser Abschnitt besteht aus den Unterpunkten darunter in der Liste." }));
      } else {
        if (f.erwartung?.length) {
          parts.push(h("div", { class: "antrag-expect" }, h("h3", { class: "calc-label", text: "Was hier hinein gehört" }),
            h("ul", { class: "antrag-list" }, ...f.erwartung.map(e => h("li", { text: plain(e) })))));
        }
        if (f.zeitplan) parts.push(planEditor(f));
        else {
          const ta = h("textarea", { class: "input antrag-text", rows: 8, spellcheck: "true", "aria-label": `${f.titel}: Dein Text` });
          ta.value = values[f.nr];
          ta.addEventListener("input", () => { values[f.nr] = ta.value; changed(); });
          parts.push(field("Dein Text", ta, { hint: "Schreib in Deinen eigenen Worten. Leer gelassene Felder meldet die Prüfung als offen." }));
        }
      }
      parts.push(findingsBox, objections(f), example(f), status);
      detail.replaceChildren(...parts.filter(Boolean));
      renderFindings();
    }

    list.append(...data.felder.map(f => {
      const r = row({ id: `a:${f.nr}`, title: `${f.nr} ${f.titel}`, sub: f.gruppe ? "Abschnitt" : f.zeitplan ? "Tabelle mit Summe" : "",
        meta: [""], iconName: "list", selected: false, onselect: () => show(f) });
      if (f.ebene === 3) r.classList.add("antrag-sub");
      return r;
    }), h("div", { class: "list-foot" },
      h("p", { class: "field-hint", text: `Wird automatisch als „${path}“ gespeichert. Unter „Schreiben“ kannst Du die ganze Datei bearbeiten.` }),
      h("button", { type: "button", class: "btn", text: "Als Markdown herunterladen", onclick: () => {
        const a = h("a", { href: URL.createObjectURL(new Blob([doc().text], { type: "text/markdown" })), download: path });
        a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
      } })));
    mount(list, detail);
    show(data.felder.find(f => f.nr === state.selected.antrag) || data.felder[0]);
    check();
  }

  return { viewAntrag };
}
