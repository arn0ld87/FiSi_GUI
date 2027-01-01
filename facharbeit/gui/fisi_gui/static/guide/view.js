// Screens of the guide: start questions, plan with one next step, phase steps, tasks, checklists, comparison.
// Only the web version has it (backend.can.guide). Facts go to projektakte.md, progress to its own store.
import { freshRun, optionStamp, profileContext, recordCheck } from "./check-proof.js";
import { locate, mergeFindings, reviews } from "./ai-findings.js";
import { AKTE, readAkte, writeFeld } from "./akte.js";
import { STUFE_LAIE, checklistFor, checklistGrade, addAnforderungen, anforderungenAus, checklistText, dayToIso, examOptions, exportCheckFor, exportGate, isGap, isoToDay, openTasks, plan, route, termine } from "./plan.js";
import { NO_CHAMBER, NO_PROFILE, chamberLabel, chamberName, chamberNotice, choiceNotice, chosenChamber, isFisi, profileFor } from "./profil.js";
import { fileForPhase } from "./preselect.js";
import { compare, findingKey, fingerprint } from "./tasks.js";
import { STUFE, field, fmtTime, h, icon, input, notice, toast } from "../ui.js";

const TEMPLATE = { antrag: "ihk-projektantrag.md", doku: "ihk-projektdokumentation.md" };
const ROLE_LABEL = { antrag: "Projektantrag", doku: "Projektdokumentation" };
const ROLE_OF_PHASE = { antrag: "antrag", doku: "doku", pruefen: "doku", abgabe: "doku" };
const CHECK_OF_ROLE = { antrag: "a:check_antrag", doku: "a:check_doc" };
const TEXT_SUFFIX = /\.(md|txt)$/i;

/**
 * @param {Object} ui backend, state and actions of app.js
 */
export function createGuide(ui) {
  const { backend, state } = ui;
  let data = null;
  let progress = null;
  let paneReady = Promise.resolve();   // the step pane fills itself after mounting

  let epoch = 0;                       // bumped by reset(): a read that was started before it belongs to the old project
  const load = async () => {
    if (!data) data = await backend.guide();
    while (!progress) {
      const started = epoch;
      const loaded = await backend.progress();
      if (started === epoch && !progress) progress = loaded;
    }
  };
  const save = () => backend.saveProgress(progress).catch(e => toast(e.message));
  const optionStamps = new Map();
  const noteOptions = (action, file, params) => {
    if (!["check_antrag", "check_doc"].includes(action) || !file) return {};
    const stamps = { ...optionStamps.get(file), [action]: optionStamp(action, params) };
    optionStamps.set(file, stamps);
    return stamps;
  };
  const reset = () => { progress = null; preselected = ""; optionStamps.clear(); epoch++; };
  const text = async path => (path && state.files.includes(path) ? backend.fileText(path).catch(() => "") : "");

  async function checkProfile() {
    try {
      const files = await backend.listFiles();
      return profileContext(files.includes(AKTE) ? await backend.fileText(AKTE) : "", state.info.profiles);
    } catch { return null; }
  }
  async function checkState(path, profile) {
    if (!profile || !backend.checkState) return null;
    try { return { ...await backend.checkState(path), ...profile, optionStamps: optionStamps.get(path) }; }
    catch { return null; }
  }

  async function context() {
    await load();
    const akte = await text(AKTE);
    const geaendert = {};
    const profile = await checkProfile();
    for (const role of ["antrag", "doku"]) {
      const lauf = progress.laeufe[role];
      geaendert[role] = Boolean(lauf) && !freshRun(lauf, await checkState(lauf.datei, profile),
        role === "antrag" ? "check_antrag" : "check_doc");
    }
    return { akte, fakten: readAkte(akte), progress, guide: data, files: state.files, geaendert, phases: state.info.phases };
  }

  /** The project record as it is now, null if there is none. A failed read rejects: it must never look like an empty record. */
  async function openRecord() {
    await ui.refreshFiles();
    return state.files.includes(AKTE) ? backend.openText(AKTE) : null;
  }

  /** Writes the answers that differ from what the form showed; everything else in the record stays, whoever wrote it. */
  async function writeFacts(values, shown) {
    const before = await openRecord();
    let akte = before ?? (await backend.libraryDoc("templates", "projektakte.md")).text;
    for (const [key, value] of Object.entries(values)) if (before === null || value !== shown[key]) akte = writeFeld(akte, key, value);
    if (akte === before) return;
    await backend.saveFile(AKTE, akte, before !== null);
    await ui.refreshFiles();
  }

  // ---------------------------------------------------------------- pieces
  const tag = stufe => {
    const [label, why] = STUFE_LAIE[stufe] || [STUFE[stufe] || stufe, ""];
    return h("span", { class: "tag", title: why || `Stufe der Vorgabe: ${stufe}`, text: label });
  };

  function stepCard(step, phaseKey) {
    return h("section", { class: "next-step", "aria-label": "Nächster Schritt" },
      h("div", {}, h("h2", { class: "next-title" }, h("span", { text: "Nächster Schritt:" }), ` ${step.titel}`),
        step.warum ? h("p", { class: "next-why", text: step.warum }) : null),
      h("button", { type: "button", class: "btn is-primary", text: step.knopf, onclick: () => act(step, phaseKey) }));
  }

  /** Head of the plan: the next step in large type, below it the whole way, one cell per phase. */
  function planHead(ctx, phases, current) {
    const step = current?.next;
    const stations = route(phases, termine(ctx.fakten, data.fristen, state.info.profiles), new Date()).map((p, i) => {
      const li = h("li", {}, h("button", { type: "button", class: "station", "aria-current": p.current ? "step" : null,
        dataset: { done: String(p.erledigt), skipped: String(p.skipped) }, onclick: () => showPhase(p.key) },
        h("span", { class: "station-name" }, h("span", { class: "step", "aria-hidden": "true" }, p.erledigt && !p.skipped ? icon("check") : String(i + 1)), h("span", { text: p.label })),
        h("span", { class: "station-track", "aria-hidden": "true" }, p.steps.map(done => h("span", { dataset: { done: String(done) } }))),
        " ", h("span", { class: "station-status", text: p.status }),
        p.termin ? [" ", h("span", { class: "station-date", dataset: { open: String(p.termin.offen) } },
          h("span", { text: `${p.termin.vorschlag ? "Vorschlag: " : ""}${p.termin.text}` }), p.termin.rest ? [" ", h("strong", { text: p.termin.rest })] : null)] : null));
      li.style.setProperty("--steps", String(p.steps.length));   // set by script: the CSP forbids style attributes
      return li;
    });
    return h("div", { class: "next" },
      step ? stepCard(step, current.key)
        : notice("Alle Phasenschritte sind erledigt.", { sub: "Das ist kein Urteil über Deine Prüfung. Was die Kammer erwartet, steht in ihren Vorgaben." }),
      h("ol", { class: "route", "aria-label": "Alle Phasen" }, stations));
  }

  /** AI modes of a phase as buttons where the backend supports them. */
  function claudeBlock(phaseKey) {
    if (!backend.can.ai) return [];
    const phase = state.info.phases.find(p => p.key === phaseKey);
    const modes = (phase?.modes || []).map(k => state.info.modes.find(m => m.key === k)).filter(Boolean);
    if (!modes.length) return [];
    const open = key => { state.selected[phaseKey] = `m:${key}`; ui.go(`phase:${phaseKey}`); };
    return [h("section", { class: "frame claude-help" },
      h("h3", { text: `Unterstützung durch ${backend.texts.aiName}` }),
      h("p", { class: "aside-line", text: `${backend.texts.aiSubject} hilft Dir bei diesem Schritt: fragt nach, schreibt mit Dir, prüft. Entscheiden und abgeben tust Du.` }),
      ui.claudeStatusLine ? ui.claudeStatusLine() : null,
      h("div", { class: "actions" }, modes.map(m => h("button", { type: "button", class: "btn", text: m.label, title: m.purpose || "", onclick: () => open(m.key) }))))];
  }

  function exportHint(key) {
    if (key !== "abgabe") return [];
    const warnings = warning() ? [notice(warning())] : [];
    if (backend.can.actions.includes("export")) return warnings;
    return [...warnings, notice("Diese Version kann kein PDF erstellen.", {
      sub: "Den PDF-Export gibt es in den Apps für Mac, Windows und Linux. Unter Windows und Linux müssen dafür Python und Claude Code installiert sein. Lade Deine Texte unter „Deine Dateien“ einzeln herunter und leg sie dort in den Projektordner."
    })];
  }

  function datesBlock(ctx) {
    const rows = termine(ctx.fakten, data.fristen, state.info.profiles).map(t => {
      let where;
      if (t.herkunft === "eigen") where = h("span", { text: "Deine Angabe" });
      else if (t.herkunft === "quelle") where = h("span", {}, "Vorschlag laut ", h("a", { href: t.quelle.url, target: "_blank", rel: "noopener noreferrer", text: t.quelle.name }), ` (${t.quelle.stand})`);
      else where = h("span", { text: t.hinweis || "Trag den Tag ein, sobald Du ihn kennst." });
      where.className = "dates-where";
      return h("li", {}, h("span", { class: "dates-label", text: t.label }), " ",
        h("span", { class: `dates-day${t.wert ? "" : " is-open"}`, text: t.wert || "offen" }), " ", where);
    });
    return [h("h3", { text: "Termine" }),
      h("ul", { class: "frame dates" }, rows),
      h("p", { class: "aside-line" }, "Das Programm schätzt keine Frist. Was „offen“ ist, trägst Du ein. ",
        h("button", { type: "button", class: "link", text: "Angaben ändern", onclick: () => viewIntake() }))];
  }

  /** Asks for the chamber until it is set, and says so when the project file names another one. Nothing is changed here. */
  function chamberBlock(ctx, step) {
    const say = chamberNotice(state.info.profiles, ctx.fakten);
    return say ? [h("div", { class: "form" }, notice(say.text, { sub: say.sub }),
      step?.id === "fakt:kammerprofil" ? null      // the next step right below has the same button
        : h("div", { class: "actions" }, h("button", { type: "button", class: "btn is-primary", text: say.knopf, onclick: () => viewIntake("kammerprofil") })))] : [];
  }

  function checklistBlock(phaseKey, ctx) {
    const profiles = state.info.profiles, own = profileFor(profiles, ctx.fakten);
    const items = checklistFor(data, phaseKey, own.kammer);
    if (!items) return [];
    const fremd = profiles && !isFisi(profiles, own);
    const count = h("span", { class: "list-count" });
    const sync = () => { count.textContent = `${items.filter(i => progress.erledigt[i.id]).length} von ${items.length} abgehakt`; };
    sync();
    return [h("h3", { id: `checkliste-${phaseKey}` }, "Checkliste ", count),
      h("p", { class: "aside-line", text: fremd
        ? "Die Checkliste ist eine Referenz für FISI. Prüfe für Deinen Beruf, welche Vorgaben gelten."
        : "Diese Punkte hakst Du selbst ab. Das Prüfprogramm kann sie nicht sehen." }),
      h("div", { class: "checklist" }, items.map(item => h("label", { class: "check" },
        h("input", { type: "checkbox", checked: Boolean(progress.erledigt[item.id]), onchange: ev => {
          if (ev.target.checked) progress.erledigt[item.id] = true; else delete progress.erledigt[item.id];
          sync(); save();
        } }),
        fremd ? h("span", { class: "tag", title: checklistGrade(item.stufe, true)[1], text: checklistGrade(item.stufe, true)[0] })
          : tag(item.stufe), " ",   // first in the markup: the weight opens the spoken name, the stylesheet shows it on the right
        h("span", { class: "check-text" }, h("span", { title: `Wortlaut im Skill: ${item.text.replace(/\*\*|`/g, "")}` }, checklistText(item.text))))))];
  }

  const findingLine = (b, file) => {
    const label = `${b.zeile ? `Zeile ${b.zeile}: ` : ""}${b.befund}`;
    return h("li", {}, b.zeile && file
      ? h("button", { type: "button", class: "link", text: label, title: "In der Dateivorschau zeigen", onclick: () => ui.jumpTo(file, b.zeile) })
      : h("span", { text: label }));
  };

  function compareBlock(before, now, file) {
    const diff = compare(before, now);
    const part = (title, list, open) => h("details", { class: "more", open: open && list.length > 0 && list.length <= 20 },
      h("summary", { text: `${title}: ${list.length}` }), list.length ? h("ul", { class: "found-list" }, list.slice(0, 200).map(b => findingLine(b, file))) : null);
    return h("div", { class: "compare", "aria-label": "Vergleich mit der letzten Prüfung" },
      h("h3", { text: "Seit der letzten Prüfung" }),
      part("Behoben", diff.behoben, true), part("Noch offen", diff.offen, false), part("Neu", diff.neu, true));
  }

  function tasksBlock(role, ctx, filter = () => true) {
    const lauf = progress.laeufe[role];
    const out = [h("h3", { text: "Aufgaben aus der letzten Prüfung" })];
    if (!lauf || lauf.datei !== progress.rollen[role]) {
      out.push(h("p", { class: "aside-line", text: "Noch keine Prüfung dieser Datei. Danach stehen die gefundenen Aufgaben hier." }));
      return out;
    }
    if (ctx.geaendert[role]) out.push(notice("Datei, Prüfprofil oder Regeln sind nicht mehr auf dem geprüften Stand.", { sub: "Prüf sie erneut, dann siehst Du, was behoben ist." }));
    const tasks = openTasks(progress, role).filter(filter);
    const hidden = lauf.befunde.filter(b => b.gewicht === "hinweis" && progress.ausgeblendet[findingKey(b)]).length;
    out.push(h("p", { class: "aside-line", text: `Prüfung vom ${fmtTime(lauf.zeit)}, ${lauf.datei}. Eine Aufgabe ist erledigt, wenn die nächste Prüfung sie nicht mehr findet. Abhaken von Hand geht nicht.` }));
    if (!tasks.length) out.push(h("p", { class: "aside-line", text: "Die letzte Prüfung hat hier nichts mehr gefunden. Das ist kein Urteil über die Abgabe." }));
    out.push(h("div", { class: "tasks" }, tasks.map(t => h("details", { class: "task", id: `task-${t.id}`, dataset: { weight: t.gewicht } },
      h("summary", {}, h("span", { class: "task-title", text: `${t.abschnitt}: ${t.titel}` }), t.hilfsweise ? h("span", { class: "tag", text: "Hinweis" }) : null),
      h("div", { class: "task-body" },
        h("p", { text: t.grund }),
        h("p", {}, h("strong", { text: "So gehst Du vor: " }), t.handgriff),
        h("p", { class: "aside-line", text: "Fundstellen" }),
        h("ul", { class: "found-list" }, t.befunde.map(b => findingLine(b, lauf.datei))),
        t.hilfsweise ? h("p", {}, h("button", { type: "button", class: "link", text: "Diese Hinweise ausblenden", onclick: () => {
          for (const b of t.befunde) progress.ausgeblendet[findingKey(b)] = true;
          save(); ui.rerender();
        } })) : null)))));
    if (hidden) out.push(h("p", { class: "aside-line" }, `${hidden} ausgeblendete Hinweise. `,
      h("button", { type: "button", class: "link", text: "Wieder zeigen", onclick: () => {
        for (const b of lauf.befunde) delete progress.ausgeblendet[findingKey(b)];
        save(); ui.rerender();
      } })));
    if (lauf.vorher) out.push(compareBlock(lauf.vorher, lauf.befunde, lauf.datei));
    return out;
  }

  function roleChooser(role) {
    const files = state.files.filter(f => TEXT_SUFFIX.test(f) && f !== AKTE);
    const sel = h("select", { class: "select" }, h("option", { value: "", text: files.length ? "Datei wählen …" : "Noch keine Datei" }),
      files.map(f => h("option", { value: f, text: f })));
    sel.value = files.includes(progress.rollen[role]) ? progress.rollen[role] : "";
    const msg = h("div");
    const take = h("button", { type: "button", class: "btn is-primary", text: "Übernehmen", onclick: () => {
      if (!sel.value) { msg.replaceChildren(notice("Wähle zuerst eine Datei.", { error: true })); return; }
      progress.rollen[role] = sel.value;
      ui.setFile(sel.value);
      save(); ui.rerender();
    } });
    return h("section", { class: "form role-chooser", id: `rolle-${role}` },
      h("h3", { text: `Welche Datei ist ${role === "doku" ? "Deine" : "Dein"} ${ROLE_LABEL[role]}?` }),
      field("Datei", sel, { hint: "Noch keine? Leg eine Kopie der Vorlage an oder füg Deine eigene Datei hinzu." }),
      h("div", { class: "actions" }, take,
        h("button", { type: "button", class: "btn", text: "Vorlage anlegen", onclick: () => { state.selected.templates = TEMPLATE[role]; ui.go("templates"); } }),
        h("button", { type: "button", class: "btn", text: "Eigene Datei hinzufügen", onclick: () => ui.go("setup") })), msg);
  }

  async function abgleichBlock() {
    const box = h("div", { class: "abgleich", id: "abgleich" });
    const draw = () => {
      const rows = progress.abgleich.map(a => {
        const name = `ab-${a.id}`;
        return h("div", { class: "abgleich-row" }, h("p", {}, a.text, " ",
          h("button", { type: "button", class: "link", text: "Entfernen", "aria-label": `Entfernen: ${a.text}`, onclick: () => {
            progress.abgleich = progress.abgleich.filter(x => x.id !== a.id); save(); draw();
          } })),
          h("div", { class: "segmented", role: "radiogroup", "aria-label": `Stand: ${a.text}` },
            [["erfuellt", "erfüllt"], ["teilweise", "teilweise"], ["fehlt", "fehlt"]].map(([v, t]) =>
              h("label", {}, h("input", { type: "radio", name, value: v, checked: a.stand === v, onchange: () => { a.stand = v; save(); } }), h("span", { text: t })))));
      });
      const own = input("anforderung", { placeholder: "Eigene Anforderung ergänzen" });
      const add = h("form", { class: "actions", onsubmit: ev => {
        ev.preventDefault();
        const t = own.value.trim();
        if (!t) return;
        const id = fingerprint(t);
        if (!progress.abgleich.some(a => a.id === id)) progress.abgleich.push({ id, text: t, stand: "" });
        save(); draw();
      } }, own, h("button", { type: "submit", class: "btn", text: "Hinzufügen" }));
      let hint = null; // only one message at a time, however often the button is pressed
      const say = el => { hint?.remove(); hint = el; box.append(el); };
      const fetchBtn = h("button", { type: "button", class: "btn", text: "Anforderungen aus dem Antrag holen", onclick: async () => {
        const antrag = await text(progress.rollen.antrag);
        if (!antrag) { say(notice("Leg zuerst im Schritt „Antrag“ fest, welche Datei Dein Antrag ist.", { error: true })); return; }
        const found = anforderungenAus(antrag);
        if (!found.length) { say(notice("Im Antrag steht unter Überschriften wie Ziel, Anforderungen oder Ergebnis keine Aufzählung.", { sub: "Trag die Anforderungen dann unten selbst ein." })); return; }
        const added = addAnforderungen(progress.abgleich, found);
        save(); draw();
        if (!added) say(notice("Alle Anforderungen aus dem Antrag stehen schon in der Liste."));
      } });
      box.replaceChildren(h("h3", { text: "Antrag und Dokumentation vergleichen" }),
        h("p", { class: "aside-line", text: "Du entscheidest je Anforderung selbst, ob die Dokumentation sie erfüllt. Das Programm urteilt hier nicht." }),
        h("div", { class: "actions" }, fetchBtn), ...rows, add);
    };
    draw();
    return box;
  }

  // ---------------------------------------------------------------- actions
  async function act(step, phaseKey) {
    const z = step.ziel;
    if (z.art === "angaben") return viewIntake(z.feld);
    if (z.art === "bestaetigen") { progress.schritte[z.id] = true; await save(); return ui.rerender(); }
    if (z.art === "vorlage") { state.selected.templates = z.name; return ui.go("templates"); }
    if (z.art === "pruefung") {
      if (progress.rollen[z.rolle]) ui.setFile(progress.rollen[z.rolle]);
      return ui.openTool(CHECK_OF_ROLE[z.rolle]);
    }
    const target = z.art === "rolle" ? `rolle-${z.rolle}` : z.art === "aufgabe" ? `task-${z.id}` : z.art === "checkliste" ? `checkliste-${z.phase}` : "abgleich";
    const key = z.art === "checkliste" ? z.phase : z.art === "abgleich" ? "pruefen" : phaseKey;
    await showPhase(key);
    await paneReady;
    const el = document.getElementById(target);
    if (!el) return undefined;
    if (el.tagName === "DETAILS") el.open = true;
    el.scrollIntoView({ block: "start" });
    (el.querySelector("summary, select, button, input") || el).focus();
    return undefined;
  }

  // ---------------------------------------------------------------- screens
  async function viewIntake(focus = "", isOpen = () => true) {
    let f;
    try {
      await load();
      f = readAkte(await openRecord());
    } catch (e) {
      if (isOpen()) ui.mount(null, h("div", { class: "detail-inner" }, notice(e.message, { error: true })));
      return;
    }
    if (!isOpen()) return;
    const p = state.info.profiles;
    const beruf = h("select", { class: "select", name: "beruf" }, h("option", { value: "", text: "Noch nicht sicher" }),
      p.berufe.map(b => h("option", { value: b.name, text: `${b.kurz} · ${b.name}` })));
    beruf.value = p.berufe.some(b => b.name === f.beruf.wert) ? f.beruf.wert : "";
    // Nothing is preselected and nothing is guessed: the learner sets the chamber, the key goes to the project file.
    const stored = chosenChamber(p, f);
    const kammerprofil = h("select", { class: "select", name: "kammerprofil", required: true }, h("option", { value: "", text: "Bitte wählen" }),
      p.kammern.filter(k => k.key !== NO_PROFILE).map(k => h("option", { value: k.key, text: k.name })), h("option", { value: NO_PROFILE, text: chamberName(p, NO_PROFILE) }));
    kammerprofil.value = stored;
    const kammer = input("kammer", { value: f.kammer.wert, placeholder: "Name laut Einladung oder Merkblatt" });
    const kammerField = field("Name Deiner Kammer", kammer);
    const kammerNote = h("div", { class: "is-wide", "aria-live": "polite" });
    const syncChamber = () => {
      const key = kammerprofil.value, say = choiceNotice(p, f, key);
      kammerField.hidden = key !== NO_PROFILE;
      kammerNote.replaceChildren(...(say ? [notice(say.text, { sub: say.sub })] : []));
    };
    kammerprofil.addEventListener("change", syncChamber);
    syncChamber();
    const exams = examOptions(new Date());
    const pruefung = h("select", { class: "select", name: "pruefung" }, h("option", { value: "", text: "Noch nicht sicher" }),
      [...new Set([...exams, f.pruefung.wert].filter(Boolean))].map(o => h("option", { value: o, text: o })));
    pruefung.value = f.pruefung.wert;
    const betrieb = input("betrieb", { value: f.betrieb.wert, placeholder: "Name des Betriebs, leer lassen, wenn noch keiner feststeht" });
    const thema = input("thema", { value: f.thema.wert, placeholder: "Arbeitstitel genügt, leer lassen, wenn noch offen" });
    const date = key => input(key, { type: "date", value: dayToIso(f[key].wert) });
    const dates = { antragsfrist: date("antragsfrist"), abgabe: date("abgabe"), fachgespraech: date("fachgespraech") };
    const answers = () => ({ beruf: beruf.value, kammerprofil: kammerprofil.value, kammer: chamberLabel(p, f, kammerprofil.value, kammer.value), pruefung: pruefung.value, betrieb: betrieb.value, thema: thema.value,
      ...Object.fromEntries(Object.entries(dates).map(([k, el]) => [k, el.value ? isoToDay(el.value) : ""])) });
    const shown = { ...answers(), kammer: f.kammer.wert };
    const msg = h("div");
    const form = h("form", { class: "form", novalidate: true },
      h("div", { class: "fields" },
        field("Ausbildungsberuf", beruf),
        h("div", { class: "chamber-fields" }, field("Kammer (Pflicht)", kammerprofil, { hint: "Bestimmt Fristen, Umfang und Regeln jeder Prüfung. Steht Deine nicht in der Liste, nimm „Andere Kammer“: Dann prüft das Programm nur nach der Verordnung." }),
          kammerField, kammerNote),
        field("Prüfungstermin", pruefung, { hint: "Sommer- oder Winterprüfung, in der Du Dein Projekt abschließt." }),
        field("Betrieb", betrieb), field("Thema", thema, { wide: true })),
      h("h3", { text: "Termine, die Du schon kennst" }),
      h("div", { class: "fields" },
        field("Antragsfrist", dates.antragsfrist, { hint: "Leer lassen, wenn Du sie nicht kennst. Liegt für Deine Kammer eine Quelle vor, schlägt das Programm sie vor." }),
        field("Abgabetag", dates.abgabe, { hint: "Steht im Genehmigungsbescheid." }),
        field("Präsentation und Fachgespräch", dates.fachgespraech, { hint: "Steht in der Einladung." })),
      h("div", { class: "actions" }, h("button", { type: "submit", class: "btn is-primary", text: "Speichern und weiter" })),
      msg);
    form.addEventListener("submit", async ev => {
      ev.preventDefault();
      if (!kammerprofil.value) { msg.replaceChildren(notice(NO_CHAMBER, { error: true })); kammerprofil.focus(); return; }
      try {
        await writeFacts(answers(), shown);
        progress.gestartet = true;
        await save();
        ui.go("plan");
      } catch (e) { msg.replaceChildren(notice(e.message, { error: true })); }
    });
    ui.mount(null, h("div", { class: "detail-inner" },
      h("h2", { text: progress.gestartet ? "Deine Angaben" : "Wo stehst Du?" }),
      h("p", { class: "lede", text: "Wähle Deine Kammer. Alle weiteren Angaben kannst Du später in Deiner Projektakte (projektakte.md) ergänzen." }),
      form,
      h("p", { class: "aside-line", text: backend.can.projectFolder ? "Alles bleibt in Deinem Projektordner auf diesem Gerät." : "Alles bleibt in diesem Browser auf diesem Gerät." })));
    const el = focus && form.elements[focus];
    if (el) { el.scrollIntoView({ block: "center" }); el.focus(); }
  }

  async function viewPlan(isOpen) {
    ui.mount(null, h("div", { class: "detail-inner" }, h("p", { class: "aside-line", text: "Fahrplan wird geladen …" })));
    let ctx;
    try { ctx = await context(); } catch (e) { if (isOpen()) ui.mount(null, h("div", { class: "detail-inner" }, notice(e.message, { error: true }))); return; }
    if (!isOpen()) return;
    if (!progress.gestartet) { viewIntake("", isOpen); return; }
    const phases = plan({ ...ctx, profiles: state.info.profiles });
    const current = phases.find(p => !p.erledigt);
    const main = [];
    if (progress.ki.length) main.push(await reviewTasks());
    if (!isOpen()) return;
    if (current) main.push(...exportHint(current.key), ...checklistBlock(current.key, ctx));
    const cols = h("div", { class: `plan-cols${main.length ? " has-main" : ""}` }, main.length ? h("div", { class: "stack" }, main) : null,
      h("div", { class: "stack" }, datesBlock(ctx), current ? claudeBlock(current.key) : null));
    ui.mount(null, h("div", { class: "detail-inner is-plan" }, chamberBlock(ctx, current?.next), planHead(ctx, phases, current),
      h("p", { class: "aside-line", text: `Was erledigt ist, merkt sich ${backend.can.projectFolder ? "der Projektordner" : "dieser Browser"}.` }), cols));
  }

  async function recordReview({ rows, file, mode }) {
    const started = epoch;
    await load();
    if (started !== epoch) return "Das Projekt wurde gewechselt.";
    if (!rows) return "Die KI-Antwort enthält keine lesbare Aufgabenliste. Die Antwort bleibt im Verlauf.";
    if (!rows.length) return "Keine neuen KI-Befunde.";
    progress.ki = mergeFindings(progress.ki, rows, file, mode);
    await backend.saveProgress(progress);
    if (state.view === "plan") ui.rerender();
    return "KI-Befunde im Fahrplan aktualisiert.";
  }

  const warning = file => {
    const n = progress.ki.filter(b => b.status === "offen" && (!file || b.datei === file)).length;
    return n ? `Offene KI-Befunde im Fahrplan: ${n}.` : "";
  };

  async function reviewTasks() {
    const box = h("section", { class: "tasks" }, h("h3", { text: warning() || "Keine offenen KI-Befunde" }));
    const documents = new Map();
    for (const b of progress.ki) {
      if (!documents.has(b.datei)) documents.set(b.datei, await text(b.datei));
      const target = locate(documents.get(b.datei), b);
      const change = (label, status) => h("button", { class: "btn", type: "button", text: label, onclick: async () => {
        b.status = status;
        await save();
        ui.rerender();
      } });
      const open = b.status === "offen";
      box.append(h("details", { class: "task" },
        h("summary", { text: `KI-Befund · ${reviews.get(b.modus)} · Priorität ${b.prioritaet} · ${b.status} — ${b.befund}` }),
        h("div", { class: "task-body" },
        h("p", { text: [b.datei, b.kapitel, target.exact ? "Zeile " + target.line : ""].filter(Boolean).join(" · ") }),
        !b.zitat ? null   // often something that is missing in the text: there is no place to look for
          : !TEXT_SUFFIX.test(b.datei) ? notice("Bei PDF und Word gibt es keinen Sprung zur Textstelle.", { sub: "Such in der Datei nach Kapitel und Zitat." })
          : target.exact ? null : notice("Textstelle nicht mehr eindeutig auffindbar"),
        b.zitat ? h("blockquote", { text: b.zitat }) : null,
        h("p", { text: b.hinweis }),
        h("div", { class: "actions" },
          state.files.includes(b.datei) ? h("button", { class: "btn", type: "button",
            text: target.exact ? "Zur Textstelle" : target.line ? "Zum Kapitel" : "Datei öffnen", onclick: () => {
              const line = target.line || 1;
              if (!backend.can.write || !TEXT_SUFFIX.test(b.datei)) return ui.jumpTo(b.datei, line);
              state.selected.write = b.datei;
              state.finding = { file: b.datei, line };
              ui.go("write");
            } }) : notice("Datei nicht mehr vorhanden."),
          open ? change("Erledigt", "erledigt") : change("Wieder öffnen", "offen"),
          open ? change("Verwerfen", "verworfen") : null))));
    }
    return box;
  }

  async function showPhase(key) {
    if (state.view === `phase:${key}`) { ui.openTool(`g:${key}`); return; }
    state.selected[key] = `g:${key}`;
    ui.go(`phase:${key}`);
  }

  /** Selects the fixed file of a phase in the top bar when the phase opens, unless the user picks one meanwhile. */
  let preselected = "";   // the file preselect() put into the top bar; a file picked by hand is never cleared
  /** The user chose in the top bar: from now on the selection is theirs, even if it is the same file again. */
  const handPicked = () => { preselected = ""; };
  async function preselect(key) {
    const before = state.file;
    const view = state.view;
    await load();
    if (state.view !== view) return;
    const file = fileForPhase({ phase: key, rollen: progress.rollen, files: state.files,
      manual: state.file !== before, auto: Boolean(state.file) && state.file === preselected });
    if (file === null) return;
    if (file !== state.file) ui.setFile(file);
    preselected = file;
  }

  /** The step pane of one phase; fills itself once the context is there. */
  function phasePane(key) {
    const box = h("div", { class: "detail-inner" }, h("p", { class: "aside-line", text: "Wird geladen …" }));
    paneReady = (async () => {
      const ctx = await context();
      const p = plan({ ...ctx, profiles: state.info.profiles }).find(x => x.key === key);
      if (!p) return;
      const role = ROLE_OF_PHASE[key];
      // The bar above already names the phase, so the pane opens with what to do.
      const parts = p.next ? [h("div", { class: "next" }, stepCard(p.next, key))] : [h("h2", { text: p.label })];
      if (!p.next) parts.push(notice(p.skipped ? "Diese Phase hast Du übersprungen." : "In dieser Phase ist nichts mehr offen."));
      if (key === "antrag" && backend.can.write) {
        parts.push(h("button", { type: "button", class: "link", text: "Geführtes Antragsformular öffnen", onclick: () => ui.go("antrag-form") }));
      }
      parts.push(...exportHint(key), ...claudeBlock(key));
      parts.push(h("h3", { text: "Schritte" }), h("ol", { class: "frame step-list" }, p.steps.map(s => h("li", { dataset: { done: String(s.fertig) } },
        icon(s.fertig ? "check" : "none"), h("span", { text: s.titel }),
        s.selbst && s.fertig ? h("button", { type: "button", class: "link", text: "zurücknehmen", onclick: () => { delete progress.schritte[s.ziel.id || s.id]; save(); ui.rerender(); } }) : null))));
      if (p.steps.some(s => s.ziel.art === "rolle" && !s.fertig) || (role && progress.rollen[role])) {
        const r = p.steps.find(s => s.ziel.art === "rolle")?.ziel.rolle;
        if (r) parts.push(roleChooser(r));
      }
      if (role) parts.push(...tasksBlock(role, ctx, key === "doku" ? isGap : () => true));
      parts.push(...checklistBlock(key, ctx));
      if (key === "pruefen") parts.push(await abgleichBlock());
      parts.push(h("p", { class: "aside-line" }, h("button", { type: "button", class: "link",
        text: progress.phasen[key] ? "Phase wieder aufnehmen" : "Diese Phase brauche ich nicht", onclick: () => {
          if (progress.phasen[key]) delete progress.phasen[key]; else progress.phasen[key] = true;
          save(); ui.rerender();
        } })));
      box.replaceChildren(...parts);
    })().catch(e => box.replaceChildren(notice(e.message, { error: true })));
    return box;
  }

  /** After a check: remembers the run for its role and returns what changed since the last one. */
  async function afterRun(key, file, r, profile, started = epoch) {
    if (!["check_antrag", "check_doc"].includes(key) || !file || !r.report || !Array.isArray(r.report.befunde)) return null;
    await load();
    if (started !== epoch) return null;
    const outcome = recordCheck(progress, key, file, r, profile);
    if (!outcome) return notice("Kein gültiger Prüfnachweis. Der Fahrplan wurde nicht aktualisiert.");
    if (outcome.wrongRole) return notice("Diese Prüfung passt nicht zur festgelegten Rolle der Datei. Der Fahrplan wurde nicht aktualisiert.");
    const { role, vorher, befunde } = outcome;
    await save();
    if (!role) return null;
    const tasks = openTasks(progress, role).length;
    const box = h("div", { class: "form" }, notice(`Im Fahrplan stehen daraus ${tasks} ${tasks === 1 ? "Aufgabe" : "Aufgaben"}.`, { sub: "Befunde und offene Platzhalter sind dort nach Kapitel und Art gebündelt." }));
    box.firstChild.lastChild.append(h("p", {}, h("button", { type: "button", class: "link", text: "Zu den Aufgaben", onclick: () => showPhase(role === "antrag" ? "antrag" : "pruefen") })));
    if (vorher) box.append(compareBlock(vorher, befunde, file));
    return box;
  }

  /** Before an export: what the last check of this file says. null: nothing to ask. */
  async function exportCheck(file) {
    await load();
    const content = await text(file);
    const gate = exportGate(progress, file, await checkState(file, await checkProfile()));
    // "Check first" opens the check that fits the file: the application has its own.
    const ki = warning(file);
    return (gate || ki) && { art: "ki", ...gate, ki, pruefung: exportCheckFor(progress, file, content) };
  }

  async function exportProject() {
    await load();
    if (warning() && !window.confirm(warning() + " Projekt trotzdem herunterladen?")) return;
    const url = URL.createObjectURL(new Blob([await backend.exportProject()], { type: "application/json" }));
    h("a", { href: url, download: `fisi-projekt-${new Date().toISOString().slice(0, 10)}.json` }).click();
    setTimeout(() => URL.revokeObjectURL(url), 10_000);
  }

  /** @type {import("../navigation.js").View} */
  const planView = { view: "plan", label: "Fahrplan", icon: "plan", place: "phases",
    sub: "Dein Weg zur Prüfung, ein Schritt nach dem anderen", show: viewPlan };

  return { get epoch() { return epoch; }, recordReview, planView, viewIntake, phasePane, preselect, handPicked, afterRun, checkProfile, noteOptions, exportCheck, exportProject, reset, load };
}
