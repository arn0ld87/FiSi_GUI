// Guided application form: field by field, with what the IHK expects, typical objections of the
// examiners and a fictitious example. The learner writes; nothing is filled in for them.
import { FileChangedError, FileExistsError } from "../backend/backend.js";
import { freeName } from "../calc/view.js";
import { conflictNotice, createSaver } from "../editor/view.js";
import { AKTE, readAkte } from "../guide/akte.js";
import { plain, checklistGrade } from "../guide/plan.js";
import { NO_CHAMBER, isFisi, practiceApplies, profileFor } from "../guide/profil.js";
import { findingsOf, statusText } from "../findings.js";
import { PATH, blank, compose, findingsByField, fmtHours, hours, isLossless, limitFor, parse, shownTotal, sumPlan } from "./form.js";
import { field, h, mdEl, notice, row, tabs, toast } from "../ui.js";

const PAUSE_MS = 900;
const OWN_PATH = "projektantrag-gefuehrt.md";
const OWN_COPY = /^projektantrag-gefuehrt-(\d+)\.md$/;

export function createAntrag(ui) {
  const { backend, state, refreshFiles, mount } = ui;
  let data = null;
  let saver = null;   // of the open form; its text is written before anything else is shown

  async function load() {
    data ||= await backend.antragFields();
    const files = await backend.listFiles();
    let path = PATH;
    let values = blank(data);
    let blocked = null;   // a file the form cannot rewrite without losing text: it stays untouched
    const read = async p => {
      const text = await backend.openText(p);
      return { parsed: parse(data, text), ok: isLossless(data, text) };
    };
    if (files.includes(PATH)) {
      const r = await read(PATH);
      // A file in another structure is never overwritten; the guided form gets its own file.
      if (r.parsed.known >= 3 && r.ok) values = r.parsed.values;
      else { path = OWN_PATH; blocked = { path: PATH, files, values: r.parsed.values }; }
    }
    if (path !== PATH) {
      // The form's own file, or a later copy of it ("…-2.md"): the newest one it can rewrite safely wins,
      // so a copy made from the notice below is found again on the next visit.
      const own = files.filter(f => f === OWN_PATH || OWN_COPY.test(f))
        .sort((a, b) => Number(OWN_COPY.exec(b)?.[1] || 1) - Number(OWN_COPY.exec(a)?.[1] || 1));
      for (const candidate of own) {
        const r = await read(candidate);
        if (r.ok) { path = candidate; values = r.parsed.values; blocked = null; break; }
        if (candidate === OWN_PATH) blocked = { path: candidate, files, values: r.parsed.values };
      }
    }
    const akte = files.includes(AKTE) ? readAkte(await backend.fileText(AKTE)) : null;
    return { path, values, blocked, limit: limitFor(state.info.profiles, akte?.beruf.wert), profile: profileFor(state.info.profiles, akte) };
  }

  // What the form understood of the old file; the plan table starts anew, its hours cannot be trusted.
  function copyValues(values) {
    const copy = { ...values };
    for (const f of data.felder) if (f.zeitplan) copy[f.nr] = { ...blank(data)[f.nr], text: values[f.nr].text };
    return copy;
  }

  // The existing application has parts the form would lose when it rewrites the file: leave it alone.
  function viewBlocked({ blocked }, isOpen) {
    const { path, files, values } = blocked;
    const result = h("div", {});
    const go = h("button", { type: "button", class: "btn is-primary", text: "In einer neuen Datei weitermachen", onclick: async () => {
      go.disabled = true;
      let name = files.includes(OWN_PATH) ? freeName(OWN_PATH, files) : OWN_PATH;
      for (;;) {
        try { await backend.saveFile(name, compose(data, copyValues(values)).text, false); break; }
        catch (e) {
          if (!(e instanceof FileExistsError)) { toast(`Nicht gespeichert: ${e.message}`); go.disabled = false; return; }
          name = freeName(OWN_PATH, await backend.listFiles());   // always "…-N.md" of the form's own name, so load() finds it again
        }
      }
      await refreshFiles();
      result.replaceChildren(notice(`Fertig: „${name}“ ist neu angelegt. Die Datei „${path}“ ist unverändert.`),
        h("p", { class: "field-hint", text: `Fehlendes holst Du aus „${path}“ von Hand nach.` }),
        h("div", { class: "actions" }, h("button", { type: "button", class: "btn is-primary", text: "Formular öffnen", onclick: () => viewAntrag(isOpen).catch(e => toast(e.message)) })));
    } });
    mount(null, h("div", { class: "detail-inner" },
      h("h2", { text: "Antrag geführt" }),
      notice(`Das geführte Formular kann „${path}“ nicht sicher bearbeiten.`, { error: true }),
      h("p", { text: "Die Datei hat einen Aufbau, den das Formular nicht ganz versteht. Würde es sie speichern, gingen Texte oder Zahlen verloren. Deshalb fasst es sie nicht an: Deine Datei bleibt genau so, wie sie ist." }),
      h("p", { text: "Du hast zwei Wege:" }),
      h("ul", { class: "antrag-list" },
        h("li", { text: "Unter „Schreiben“ bearbeitest Du die Datei selbst. Dort bleibt alles erhalten." }),
        h("li", { text: "Oder Du machst in einer neuen Datei weiter. Sie enthält die Texte, die das Formular lesen konnte. Die Zeitplan-Tabelle beginnt neu, denn ihre Stunden stimmen nicht sicher. Deine alte Datei wird nicht geändert." })),
      h("div", { class: "actions" }, go), result));
  }

  async function viewAntrag(isOpen) {
    if (saver && !(await saver.flush())) return undefined;   // the form stays, with its message
    saver = null;
    const loaded = await load();
    if (!isOpen()) return undefined;
    if (loaded.blocked) return viewBlocked(loaded, isOpen);
    const { path, values, limit, profile } = loaded;
    const detail = h("div", { class: "detail-inner" });
    const list = h("div");
    const status = h("p", { class: "field-hint", role: "status", text: "" });
    let by = {};
    let checkTotal = null, refreshSum = () => {};
    let checkTimer = 0, seq = 0;

    const doc = () => compose(data, values);
    const counts = () => list.querySelectorAll(".row").forEach(r => {
      const n = (by[r.dataset.id.slice(2)] || []).length;
      const meta = r.querySelector(".row-meta");
      if (meta) { meta.textContent = n ? `${n}` : ""; meta.title = n ? `${n} ${n === 1 ? "Befund" : "Befunde"}` : ""; }
    });

    const conflict = h("div", { class: "conflict" });
    let over;   // the version the learner chose to replace; undefined: the one that was opened
    const own = saver = createSaver({
      path, delay: 600,
      read: () => doc().text,
      write: async (p, text) => { await backend.saveFile(p, text, true, over); over = undefined; },
      onState: (s, e) => {
        if (s === "saved") { conflict.replaceChildren(); refreshFiles(); }
        if (e instanceof FileChangedError) conflict.replaceChildren(conflictNotice(e, {
          keep: version => { over = version; own.flush(); },
          reload: () => { own.discard(); viewAntrag(isOpen).catch(err => toast(err.message)); },
        }));
        else if (s === "failed") toast(`Nicht gespeichert: ${e.message}`);
      },
    });
    async function check() {
      const mine = ++seq;
      const { text, lines } = doc();
      status.textContent = "Wird geprüft …";
      try {
        if (!profile.kammer) throw new Error(NO_CHAMBER);
        const r = await backend.checkText("check_antrag", text, profile);
        if (mine !== seq) return;
        if (!r.report || r.exit_code === 2) throw new Error(r.report?.fehler || r.stderr || r.meaning || "Die Prüfung konnte nicht ausgeführt werden.");
        checkTotal = r.report.gesamt_stunden;
        refreshSum();
        const found = r.report ? findingsOf(r.report, text) : [];
        by = findingsByField(found, lines);
        status.textContent = statusText(found.length, r.report?.profil, true);
        counts();
        renderFindings();
      } catch (e) {
        if (mine !== seq) return;
        checkTotal = null;
        refreshSum();
        by = {};
        counts();
        renderFindings();
        status.textContent = e.message;
      }
    }
    const changed = () => {
      own.touch();
      clearTimeout(checkTimer);
      checkTimer = setTimeout(check, PAUSE_MS);
    };

    let current = null;
    const findingsBox = h("div", { class: "antrag-findings", "aria-live": "polite" });
    function renderFindings() {
      if (!current) return;
      const mine = current.gruppe ? data.felder.filter(f => f.nr.startsWith(`${current.nr}.`)).flatMap(f => by[f.nr] || []) : (by[current.nr] || []);
      const general = by[""] || [];
      const block = (title, items) => (items.length
        ? [h("h3", { text: `${title} (${items.length})` }),
          h("ul", { class: "antrag-list" }, ...items.map(b => h("li", { text: b.befund })))]
        : []);
      findingsBox.replaceChildren(...block("Befunde in diesem Feld", mine), ...block("Befunde zum ganzen Antrag", general));
    }

    const questions = f => (f.prueffragen.length
      ? h("details", { class: "antrag-more" },
        h("summary", { text: `Fragen an Deinen Text (${f.prueffragen.length})` }),
        h("ul", { class: "antrag-list" }, ...f.prueffragen.map(q => h("li", { text: plain(q) }))))
      : null);
    // Collected at one chamber: only its own learners see them.
    const objectionsOf = f => f.beanstandungen[profile.kammer] || [];
    const objections = f => (objectionsOf(f).length
      ? h("details", { class: "antrag-more" },
        h("summary", { text: `Woran die Prüfer Deiner Kammer Anträge hier oft beanstanden (${objectionsOf(f).length})` }),
        ...(practiceApplies(state.info.profiles, profile) ? []
          : [h("p", { class: "field-hint", text: "Diese Liste wurde für FISI erhoben. Für Deinen Beruf ist sie ein Anhaltspunkt, keine Pflicht." })]),
        h("ul", { class: "antrag-list" }, ...objectionsOf(f).map(b => h("li", {},
          h("strong", { text: `${b.beanstandung}. ` }),
          h("span", { class: "field-hint", text: `${checklistGrade(b.stufe, !isFisi(state.info.profiles, profile))[0]}. ` }),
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
        const total = shownTotal(sum, checkTotal);   // no total rather than one the check does not confirm
        const over = total !== null && limit && total > limit.stunden;
        sumOut.className = `antrag-sum${over ? " is-over" : ""}`;
        sumOut.textContent = (total === null ? "Summe: erscheint, sobald die Prüfung sie bestätigt" : `Summe: ${fmtHours(total)} h`)
          + (limit ? ` · höchstens ${limit.stunden} h (${limit.beruf}, ${limit.fundstelle})` : "")
          + (missing.length ? ` · ${missing.length} Zeile(n) ohne gültige Stundenzahl` : "")
          + (over ? " · über dem Rahmen: Das ist ein Ablehnungsgrund." : "");
      };
      refreshSum = showSum;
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
      return h("div", { class: "frame stack" },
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
      const parts = [conflict, h("h2", { text: `${f.nr}. ${f.titel}` })];
      if (f.gruppe) {
        parts.push(h("p", { class: "field-hint", text: "Dieser Abschnitt besteht aus den Unterpunkten darunter in der Liste." }));
      } else {
        if (f.erwartung?.length) {
          parts.push(h("div", { class: "antrag-expect" }, h("h3", { text: "Was hier hinein gehört" }),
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
      parts.push(findingsBox, questions(f), objections(f), example(f), status);
      detail.replaceChildren(...parts.filter(Boolean));
      renderFindings();
    }

    const fields = tabs("Felder des Projektantrags", data.felder.map(f => {
      const r = row({ id: `a:${f.nr}`, title: `${f.nr} ${f.titel}`, sub: f.gruppe ? "Abschnitt" : f.zeitplan ? "Tabelle mit Summe" : "",
        meta: [""], iconName: "list", selected: false, onselect: () => show(f) });
      if (f.ebene === 3) r.classList.add("antrag-sub");
      return r;
    }));
    fields.classList.add("wrap-titles", "antrag-fields");
    list.append(fields, h("div", { class: "list-foot" },
      h("p", { class: "field-hint", text: `Wird automatisch als „${path}“ gespeichert. Unter „Schreiben“ kannst Du die ganze Datei bearbeiten.` }),
      h("button", { type: "button", class: "btn", text: "Als Markdown herunterladen", onclick: () => {
        const a = h("a", { href: URL.createObjectURL(new Blob([doc().text], { type: "text/markdown" })), download: path });
        a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
      } })));
    mount(list, detail);
    show(data.felder.find(f => f.nr === state.selected.antrag) || data.felder[0]);
    check();
  }

  return {
    view: "antrag-form", label: "Antrag geführt", icon: "list", place: "material", available: Boolean(backend.can.write),
    sub: "Projektantrag Feld für Feld, mit Erwartung der IHK und Live-Summe",
    show: viewAntrag,
    leave: async () => {   // a save still waiting must not land in the next project
      if (saver && !(await saver.flush())) return false;
      saver = null;
      return true;
    },
  };
}
