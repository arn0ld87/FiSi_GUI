// What the native views ask the shared modules. Plain data in, plain data out: Swift passes and
// receives JSON. Rules stay in the modules of the web UI; here they are only put together for a view.
import { freshRun, optionStamp, profileContext, recordCheck } from "./guide/check-proof.js";
import { offered } from "./backend/backend.js";
import { chartData, freeName, headline, invalidMessage, nwaCsv, parseNumber, postenLines, tableText, de } from "./calc/view.js";
import { clockText, createTimer } from "./clock.js";
import { checkFor, kindLabel } from "./editor/view.js";
import { compareWeight, findingsOf, interpret, statusText, WEIGHT, WEIGHT_ORDER, weightKey } from "./findings.js";
import { PATH, blank, compose, findingsByField, fmtHours, isLossless, limitFor, parse, shownTotal, sumPlan } from "./antrag/form.js";
import { asksForFindings, instruction, locate, mergeFindings, parseAnswer, prose, reviews } from "./guide/ai-findings.js";
import { AKTE, readAkte, writeFeld } from "./guide/akte.js";
import { STUFE_LAIE, checklistFor, checklistGrade, addAnforderungen, anforderungenAus, checklistText, examOptions, exportCheckFor, exportGate, isGap, openTasks, plain, plan, route, termine } from "./guide/plan.js";
import { fileForPhase } from "./guide/preselect.js";
import { NO_CHAMBER, chamberLabel, chamberName, chamberNotice, choiceNotice, isFisi, pageRule, profileFor } from "./guide/profil.js";
import { cleanProgress } from "./guide/progress.js";
import { compare, findingKey } from "./guide/tasks.js";
import { buildPrompt } from "./runs/prompt.js";
import { STUFE, fmtTime, sourceLabel } from "./ui.js";

const CAN = { ai: true, projectFolder: true, guide: true, write: true,
  actions: ["check_antrag", "check_doc", "check_pdf", "wirtschaftlichkeit", "export"] };
const ROLES = ["antrag", "doku"];
const OWN_PATH = "projektantrag-gefuehrt.md";
const OWN_COPY = /^projektantrag-gefuehrt-(\d+)\.md$/;
const TEXT_FILE = /\.(md|txt)$/i;
const plural = (n, one, many) => `${n} ${n === 1 ? one : many}`;
const num = n => (typeof n === "number" ? n.toLocaleString("de-DE", { maximumFractionDigits: 2 }) : String(n));
const copy = value => JSON.parse(JSON.stringify(value));

// ------------------------------------------------------------------ plan
const line = b => ({ zeile: b.zeile || null, text: `${b.zeile ? `Zeile ${b.zeile}: ` : ""}${b.befund}` });
const difference = (before, now) => {
  const d = compare(before, now);
  return { behoben: d.behoben.map(line), offen: d.offen.map(line), neu: d.neu.map(line) };
};

function runOf(progress, role, changed) {
  const lauf = progress.laeufe[role];
  if (!lauf || lauf.datei !== progress.rollen[role]) return null;
  return {
    datei: lauf.datei, zeit: fmtTime(lauf.zeit), geaendert: changed,
    aufgaben: openTasks(progress, role).map(t => ({ id: t.id, titel: `${t.abschnitt}: ${t.titel}`, grund: t.grund, handgriff: t.handgriff,
      gewicht: weightKey(t), hinweis: t.hilfsweise, luecke: isGap(t), befunde: t.befunde.map(line) })),
    ausgeblendet: lauf.befunde.filter(b => b.gewicht === "hinweis" && progress.ausgeblendet[findingKey(b)]).length,
    vergleich: lauf.vorher ? difference(lauf.vorher, lauf.befunde) : null,
  };
}

const openAi = (progress, file) => {
  const n = progress.ki.filter(b => b.status === "offen" && (!file || b.datei === file)).length;
  return n ? `Offene KI-Befunde im Fahrplan: ${n}.` : "";
};

/** Everything the plan and the phases show. `texts`: path -> text of the files that matter here. */
function overview({ progress: raw, guide, files, phases, texts, profiles, states = {}, context = null }) {
  const progress = cleanProgress(raw);
  const fakten = readAkte(texts[AKTE] || "");
  const geaendert = Object.fromEntries(ROLES.map(r => {
    const lauf = progress.laeufe[r];
    const current = states[lauf?.datei];
    return [r, Boolean(lauf) && !freshRun(lauf, current && context ? { ...current, ...context } : null,
      r === "antrag" ? "check_antrag" : "check_doc")];
  }));
  const list = plan({ fakten, progress, guide, files, geaendert, phases, profiles });
  const dates = termine(fakten, guide.fristen, profiles);
  const own = profileFor(profiles, fakten);
  return {
    kammer: { key: own.kammer, name: chamberName(profiles, own.kammer), hinweis: profiles ? chamberNotice(profiles, fakten) : null },
    gestartet: progress.gestartet, rollen: progress.rollen,
    fakten: Object.fromEntries(Object.entries(fakten).map(([k, v]) => [k, v.wert])),
    etappen: list.map(p => ({ key: p.key, label: p.label, schritte: p.steps, naechster: p.next, erledigt: p.erledigt, uebersprungen: p.skipped })),
    strecke: route(list, dates, new Date()),
    termine: dates,
    checklisten: Object.fromEntries(Object.keys(guide.checklisten).map(phase => [phase, checklistFor(guide, phase, own.kammer).map(i => {
      const [stufe, warum] = profiles ? checklistGrade(i.stufe, !isFisi(profiles, own))
        : (STUFE_LAIE[i.stufe] || [STUFE[i.stufe] || i.stufe, ""]);
      return { id: i.id, stufe, warum, text: checklistText(i.text), wortlaut: i.text.replace(/\*\*|`/g, ""), erledigt: Boolean(progress.erledigt[i.id]) };
    })])),
    laeufe: Object.fromEntries(ROLES.map(r => [r, runOf(progress, r, geaendert[r])])),
    kiTitel: openAi(progress) || (progress.ki.length ? "Keine offenen KI-Befunde" : ""),
    ki: progress.ki.map((b, index) => {
      const target = locate(texts[b.datei] || "", b);
      const readable = TEXT_FILE.test(b.datei);
      return { index, titel: b.befund, art: `${reviews.get(b.modus)} · Priorität ${b.prioritaet} · ${b.status}`, status: b.status, datei: b.datei,
        ort: [b.datei, b.kapitel, target.exact ? `Zeile ${target.line}` : ""].filter(Boolean).join(" · "), zitat: b.zitat, hinweis: b.hinweis,
        zeile: target.line || null, genau: target.exact, vorhanden: files.includes(b.datei),
        bemerkung: !b.zitat ? "" : !readable ? "Bei PDF und Word gibt es keinen Sprung zur Textstelle. Such in der Datei nach Kapitel und Zitat."
          : target.exact ? "" : "Textstelle nicht mehr eindeutig auffindbar" };
    }),
    abgleich: progress.abgleich,
  };
}

/** One change of the progress; returns the new progress. */
function change({ progress: raw, art, id = "", wert = "", an = true }) {
  const p = cleanProgress(raw);
  const flag = (map, key) => { if (an) map[key] = true; else delete map[key]; };
  if (art === "gestartet") p.gestartet = true;
  else if (art === "schritt") flag(p.schritte, id);
  else if (art === "punkt") flag(p.erledigt, id);
  else if (art === "etappe") flag(p.phasen, id);
  else if (art === "rolle") p.rollen[id] = wert;
  else if (art === "ki") p.ki[Number(id)].status = wert;
  else if (art === "hinweise") {          // id: role, wert: task ("" = all, only to show them again)
    const found = wert ? openTasks(p, id).find(t => t.id === wert)?.befunde || [] : p.laeufe[id]?.befunde || [];
    for (const b of found) flag(p.ausgeblendet, findingKey(b));
  } else if (art === "abgleich-neu") addAnforderungen(p.abgleich, [wert]);
  else if (art === "abgleich-weg") p.abgleich = p.abgleich.filter(a => a.id !== id);
  else if (art === "abgleich-stand") { const a = p.abgleich.find(x => x.id === id); if (a) a.stand = wert; }
  else throw new Error(`Unbekannte Änderung: ${art}`);
  return p;
}

function requirements({ progress: raw, text }) {
  const progress = cleanProgress(raw);
  const found = anforderungenAus(text);
  return { gefunden: found.length, neu: addAnforderungen(progress.abgleich, found), progress };
}

/** Answers of the start questions into the project file. Values equal to what the form showed stay as they are. */
function facts({ akte, neu, werte, gezeigt }) {
  let text = akte;
  for (const [key, value] of Object.entries(werte)) if (neu || value !== gezeigt[key]) text = writeFeld(text, key, value);
  return text;
}

// ------------------------------------------------------------------ checks
/** After a check: remembers it for its role. `aufgaben` null: the file is not part of the plan. */
function afterRun({ progress: raw, action, file, result, context }) {
  const progress = cleanProgress(raw);
  const outcome = recordCheck(progress, action, file, result, context);
  if (!outcome || outcome.wrongRole || !outcome.role) return { progress, aufgaben: null, etappe: "", vergleich: null };
  const { role, vorher, befunde } = outcome;
  return { progress, aufgaben: openTasks(progress, role).length, etappe: role === "antrag" ? "antrag" : "pruefen",
    vergleich: vorher ? difference(vorher, befunde) : null };
}

/** Before an export: what the last check says; null: nothing to ask. Wording as in app.js (exportQuestion). */
function exportQuestion({ progress: raw, file, text, current, context }) {
  const progress = cleanProgress(raw);
  const gate = exportGate(progress, file, current && context ? { ...current, ...context } : null);
  const ki = openAi(progress, file);
  if (!gate && !ki) return null;
  const n = gate ? plural(gate.anzahl, "Befund", "Befunde") : "";
  const [titel, sub] = !gate ? ["Offene KI-Befunde", "Du entscheidest, ob Du trotzdem exportierst."]
    : gate.art === "ungeprueft" ? ["Für diese Datei liegt kein Prüfergebnis vor.", "Offene Platzhalter und Rechenfehler stünden unverändert im Export."]
      : gate.art === "geaendert" ? ["Datei, Prüfprofil oder Regeln sind nicht mehr auf dem geprüften Stand.", `Die Prüfung vom ${fmtTime(gate.zeit)} zeigte ${n}. Ob sie noch gelten, zeigt erst eine neue Prüfung.`]
        : [`Die letzte Prüfung zeigt noch ${n}.`, `${gate.ohnePlan ? "" : "Sie stehen als Aufgaben im Fahrplan. "}Der Export übernimmt den Text so, wie er ist.`];
  return { titel, sub, ki, pruefung: exportCheckFor(progress, file, text) };
}

const COVER = { abgrenzung: "Abgrenzung", schnittstellen: "Schnittstellen", alternativen: "Alternativen",
  wirtschaftlichkeit: "Wirtschaftlichkeit", testdoku: "Testdokumentation", kundendoku: "Kundendokumentation",
  intern_extern: "Intern oder extern", mengengeruest: "Mengengerüst", praesentationsmittel: "Präsentationsmittel" };

function factsOf(report) {
  const out = [];
  const add = (label, wert, zusatz = "") => out.push({ label, wert, zusatz });
  if (typeof report.gesamt_stunden === "number") add("Gesamtstunden", `${num(report.gesamt_stunden)} h`, report.rahmen_stunden ? `von ${num(report.rahmen_stunden)} h Rahmen` : "");
  if (typeof report.doku_stunden === "number") add("Dokumentation", `${num(report.doku_stunden)} h`);
  if (typeof report.woerter === "number") add("Wörter", num(report.woerter));
  if (typeof report.seiten_geschaetzt === "number") add("Seiten", num(report.seiten_geschaetzt), "geschätzt");
  if (typeof report.seiten_textteil === "number") add("davon Textteil", num(report.seiten_textteil), "geschätzt");
  if (typeof report.seiten === "number") add("Seiten", num(report.seiten));
  if (typeof report.mb === "number") add("Dateigröße", `${num(report.mb)} MB`);
  if (typeof report.woerter_quelle === "number") add("Wörter in der Quelle", num(report.woerter_quelle));
  return out;
}

/** The result of a local action as the view shows it. Wording as in app.js (renderScriptResult). */
function result({ ergebnis: r, datei, zeit, stand }) {
  const report = r.report;
  const checked = report && Array.isArray(report.befunde);
  const isCheck = ["check_antrag", "check_doc", "check_pdf"].includes(r.action);
  const out = { zustand: "none", titel: "", sub: "", grundlage: report?.grundlage || "", kennzahlen: [], hinweise: [], befunde: [], filter: [], phasen: [], stichworte: [], text: "", roh: "", warnung: null };
  if (checked) {
    const view = interpret(report, r.exit_code);
    const n = report.befunde.length;
    const scope = r.action === "check_antrag"
      ? "Da hier nur Rechnung, Rahmen und Stichworte geprüft wurden, lass Ziele, Begründungen und Wirtschaftlichkeit über „IHK-Vorgaben prüfen“ mit KI inhaltlich prüfen."
      : "Kein Urteil über die Abgabe. Was nicht geprüft wurde, steht im Prüfvermerk.";
    out.zustand = view.stateKey;
    out.titel = n === 0 ? "Kein Befund der geprüften Art" : plural(n, "Befund", "Befunde");
    out.sub = n === 0 ? scope : report.exit_grund ? `${report.exit_grund.replace(/^./, c => c.toUpperCase())}.` : "";
    out.kennzahlen = factsOf(report);
    out.hinweise = report.quelle?.warnungen || [];
    out.befunde = view.sorted.map(b => ({ gewicht: weightKey(b), art: WEIGHT[weightKey(b)].label, befund: b.befund || "", zeile: b.zeile || null, stelle: b.stelle || "",
      regel: b.regel || "", stufe: b.stufe ? STUFE[b.stufe] || b.stufe : "", zusatz: (b.hinweise || []).map(k => report.hinweistexte?.[k] || k) }));
    out.filter = WEIGHT_ORDER.filter(w => view.counts[w]).map(w => ({ gewicht: w, label: `${WEIGHT[w].label} ${view.counts[w]}` }));
    if (r.action === "check_antrag") {
      out.phasen = (report.phasen || []).map(p => ({ zeile: p.zeile ?? null, text: p.text || "", stunden: typeof p.stunden === "number" ? `${num(p.stunden)} h` : "" }));
      out.stichworte = Object.entries(report.abdeckung || {}).map(([k, v]) => ({ label: COVER[k] || k, wert: v ? "Hinweis gefunden" : "kein Hinweis gefunden" }));
    }
  } else if (isCheck) {
    out.titel = "Nichts geprüft";
    out.sub = report?.fehler || (r.stderr || "").trim() || r.meaning;
  } else if (r.exit_code === 0) {
    out.zustand = "ok";
    out.titel = r.action === "export" ? "Export geschrieben" : "Gerechnet";
    out.sub = r.action === "export" ? r.meaning : "";
    out.warnung = r.warning || null;
    if (r.action === "export") out.roh = (r.stdout || "").trim(); else out.text = r.stdout || "";
  } else {
    out.titel = r.action === "export" ? "Nichts exportiert" : "Nichts berechnet";
    out.sub = r.meaning;
    out.roh = ((r.stderr || "").trim() || (r.stdout || "").trim()).slice(0, 2000);
  }
  // State of the built file (fisi_gui/exports.py), as in outputState() of app.js.
  const a = r.ausgabe;
  if (a && (r.exit_code === 0 || a.alt || r.action === "check_pdf")) {
    out.ausgabe = ausgabe(a);
  }
  const cap = s => (s.length > 20000 ? `${s.slice(0, 20000)}\n… (gekürzt)` : s);
  out.vermerk = [["Datei", datei || "–"], ["Profil", report?.profil || report?.kammer_name || "–"], ["Prüfskript", r.action === "export" ? "export.sh" : `${r.action}.py`],
    ["Regelstand", `abschlussarbeit ${stand || ""}`.trim()], ["Zeitpunkt", fmtTime(zeit)], ["Befunde", checked ? String(report.befunde.length) : "–"],
    ["Ergebnis", r.meaning], ["Nicht geprüft", r.not_checked || "–"]].map(([label, wert]) => ({ label, wert }));
  out.technik = [Object.entries(r.env || {}).map(([k, v]) => `${k}=${v}`).join("\n"), r.cmd.map(a => (/\s/.test(a) ? `"${a}"` : a)).join(" "),
    `Exit-Code ${r.exit_code}`, cap((r.stdout || "").trim()), cap((r.stderr || "").trim())].filter(Boolean).join("\n\n");
  out.marken = checked ? Object.fromEntries(interpret(report, r.exit_code).markers) : {};
  return out;
}

function ausgabe(a) {
  return { datei: a.datei, stand: a.stand, titel: `${a.titel}: ${a.datei}`, sub: a.sub + (a.zeit ? ` Gebaut am ${fmtTime(a.zeit)} aus ${a.quelle}.` : ""), hinweis: a.hinweis || "",
    bereiche: (a.bereiche || []).map(b => ({ label: b.teil, wert: b.ab === b.bis ? `Seite ${b.ab}` : `Seite ${b.ab} bis ${b.bis}` })) };
}

/** Parts and target of an export before it is built. */
const exportPlan = p => ({ ziel: p.ziel, teile: p.teile, stand: p.stand.stand === "fehlt" ? null : ausgabe(p.stand) });

/** Live check of unsaved text: status line and one mark per finding. */
function draft({ ergebnis: r, text }) {
  if (!r.report) return { status: (r.stderr || r.stdout || r.meaning).trim().split("\n").pop(), marken: [] };
  const found = findingsOf(r.report, text).map((b, i) => ({ ...b, hinweise: r.report.befunde?.[i]?.hinweise || [] }));
  return { status: statusText(found.length, r.report.profil), marken: found.sort((a, b) => compareWeight(a, b) || (a.zeile || Infinity) - (b.zeile || Infinity))
    .map(b => ({ zeile: b.zeile, gewicht: weightKey(b), art: WEIGHT[weightKey(b)].label, text: [b.befund, ...b.hinweise.map(k => r.report.hinweistexte?.[k] || k)].join("\n") })) };
}

// ------------------------------------------------------------------ guided application
function antragFields({ data, profiles, profil }) {
  const fremd = !isFisi(profiles, profil);
  return { fremd, felder: data.felder.map(f => ({ nr: f.nr, titel: f.titel, ebene: f.ebene, gruppe: f.gruppe, zeitplan: Boolean(f.zeitplan),
    erwartung: (f.erwartung || []).map(plain), beispiel: f.beispiel || "",
    prueffragen: (f.prueffragen || []).map(plain),
    beanstandungen: (f.beanstandungen?.[profil.kammer] || []).map(b => ({ titel: b.beanstandung, stufe: checklistGrade(b.stufe, fremd)[0], pruefen: plain(b.pruefen) })) })) };
}

/** What the form makes of a file: its values and whether it may write the file back. */
const antragRead = ({ data, text }) => { const { values, known } = parse(data, text); return { werte: values, bekannt: known, sicher: isLossless(data, text) }; };

/** Files of the form itself, newest copy first. */
const antragOwn = files => files.filter(f => f === OWN_PATH || OWN_COPY.test(f))
  .sort((a, b) => Number(OWN_COPY.exec(b)?.[1] || 1) - Number(OWN_COPY.exec(a)?.[1] || 1));

/** Values for a new file: the plan table starts anew, its hours cannot be trusted. */
function antragCopy({ data, werte }) {
  const values = copy(werte);
  for (const f of data.felder) if (f.zeitplan) values[f.nr] = { ...blank(data)[f.nr], text: werte[f.nr].text };
  return values;
}

function antragCheck({ data, werte, ergebnis: r }) {
  if (!r.report) return { summe: null, status: r.stderr || r.meaning || "", felder: {} };
  const { text, lines } = compose(data, werte);
  const found = findingsOf(r.report, text);
  const by = findingsByField(found, lines);
  return { summe: typeof r.report?.gesamt_stunden === "number" ? r.report.gesamt_stunden : null, status: statusText(found.length, r.report?.profil, true),
    felder: Object.fromEntries(Object.entries(by).map(([k, v]) => [k, v.map(b => b.befund)])) };
}

function antragSum({ zeilen, summe, profiles, beruf }) {
  const { sum, missing } = sumPlan(zeilen);
  const limit = limitFor(profiles, beruf);
  const total = shownTotal(sum, summe);
  const over = Boolean(total !== null && limit && total > limit.stunden);
  return { ueber: over, text: (total === null ? "Summe: erscheint, sobald die Prüfung sie bestätigt" : `Summe: ${fmtHours(total)} h`)
    + (limit ? ` · höchstens ${limit.stunden} h (${limit.beruf}, ${limit.fundstelle})` : "")
    + (missing.length ? ` · ${plural(missing.length, "Zeile", "Zeilen")} ohne gültige Stundenzahl` : "")
    + (over ? " · über dem Rahmen: Das ist ein Ablehnungsgrund." : "") };
}

// ------------------------------------------------------------------ calculators
/** Typed text -> parameters of the script. Throws with a message for the learner. */
function calcRequest({ art, felder = {}, posten = [], alternativen = [], kriterien = [] }) {
  const read = text => { const v = parseNumber(text); if (v === null) throw new Error(`${invalidMessage(text)} Ergebnis erst nach gültiger Eingabe.`); return v; };
  if (art === "kosten") {
    const rows = posten.map(p => (p.art === "stunden" ? { ...p, menge: read(p.menge), satz: read(p.satz) } : { ...p, betrag: read(p.betrag) }));
    const lines = postenLines(rows);
    if (!lines.length) throw new Error("Mindestens einen Posten mit Namen eintragen.");
    return { params: { sub: "kosten", posten: lines.join("\n") }, csv: null };
  }
  if (art === "nwa") return { params: { sub: "nwa", skala: "1-10" },
    csv: nwaCsv(alternativen, kriterien.map(k => ({ name: k.name, gewicht: read(k.gewicht), punkte: k.punkte.map(read) }))) };
  const params = { sub: art };
  for (const [key, value] of Object.entries(felder)) params[key] = key === "periode" ? value : de(read(value));
  return { params, csv: null };
}

function calcResult({ art, ergebnis: r }) {
  if (r.exit_code !== 0) {
    const lines = (r.stderr || r.stdout || "").trim().split("\n");
    return { fehler: lines.find(l => l.startsWith("Fehler:")) || lines.pop() || r.meaning, kopf: null, balken: [], tabelle: "", text: "" };
  }
  const main = headline(art, r.stdout);
  return { fehler: null, kopf: main ? { label: main[0], wert: main[1] } : null, balken: chartData(art, r.stdout), tabelle: tableText(r.stdout), text: r.stdout };
}

// ------------------------------------------------------------------ runs with Claude
function startRun({ prompts, request, unrestricted }) {
  const review = !unrestricted && asksForFindings(request);
  return { prompt: buildPrompt(prompts, request), system: review ? instruction : null, befunde: review };
}

function recordReview({ progress: raw, antwort, file, mode }) {
  const progress = cleanProgress(raw);
  const rows = parseAnswer(antwort);
  if (!rows) return { progress, geaendert: false, meldung: "Die KI-Antwort enthält keine lesbare Aufgabenliste. Die Antwort bleibt im Verlauf." };
  if (!rows.length) return { progress, geaendert: false, meldung: "Keine neuen KI-Befunde." };
  progress.ki = mergeFindings(progress.ki, rows, file, mode);
  return { progress, geaendert: true, meldung: "KI-Befunde im Fahrplan aktualisiert." };
}

let timer = createTimer();
function clock(what) {
  if (what === "reset") timer = createTimer();
  else if (what === "pause") timer.pause();
  else if (what === "question") timer.question();
  return clockText(timer.read());
}

/** Shown facts ("kammer": "IHK …") back in the form of readAkte(). */
const asFacts = werte => Object.fromEntries(["kammer", "kammerprofil"].map(k => [k, { wert: werte[k] || "", status: "" }]));
const API = {
  isReview: mode => reviews.has(mode),
  offered: info => offered(info, CAN), cleanProgress, overview, change, requirements, facts,
  examOptions: () => examOptions(new Date()), readAkte: text => Object.fromEntries(Object.entries(readAkte(text)).map(([k, v]) => [k, v.wert])),
  checkContext: ({ profiles, akte }) => profileContext(akte, profiles),
  checkOptions: ({ action, params }) => optionStamp(action, params),
  profile: ({ profiles, akte }) => profileFor(profiles, akte ? readAkte(akte) : null),
  noChamber: () => NO_CHAMBER, chamberName: ({ profiles, key }) => chamberName(profiles, key),
  choiceNotice: ({ profiles, akte, key }) => choiceNotice(profiles, asFacts(akte), key),
  chamberLabel: ({ profiles, akte, key, eigen }) => chamberLabel(profiles, asFacts(akte), key, eigen),
  pageRule: ({ profiles, profile }) => pageRule(profiles, profile),
  fileForPhase: args => fileForPhase(args), afterRun, exportQuestion, exportPlan, result, draft,
  checkFor: ({ path, rollen }) => checkFor(path, rollen), kindLabel: ({ path, rollen }) => kindLabel(path, rollen),
  antragPath: () => PATH, antragBlank: data => blank(data), antragFields, antragRead, antragOwn, antragCopy, antragCheck, antragSum,
  antragText: ({ data, werte }) => compose(data, werte).text, freeName: ({ name, files }) => freeName(name, files),
  calcRequest, calcResult, startRun, recordReview, prose: ({ text, partial }) => prose(text, partial), clock, fmtTime, sourceLabel: e => sourceLabel(e) || "",
};

/** The only entry: name and JSON in, `{ok}` or `{error}` as JSON out. */
export function call(name, json) {
  try { return JSON.stringify({ ok: API[name](JSON.parse(json)) ?? null }); }
  catch (e) { return JSON.stringify({ error: e.message }); }
}
