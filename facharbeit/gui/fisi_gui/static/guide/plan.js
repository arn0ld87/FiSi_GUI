// The way to the exam as steps. Every phase offers its first open step, the plan the first open one of all.
import { freshRun } from "./check-proof.js";
import { findingKey, fingerprint, tasksOf } from "./tasks.js";
import { berufKey, chamberOf, chosenChamber } from "./profil.js";

const DAY = /^(\d{1,2})\.(\d{1,2})\.(\d{4})$/;

/** @returns {Date|null} only for a real calendar day written as DD.MM.YYYY */
export function parseDay(text) {
  const m = DAY.exec((text || "").trim());
  if (!m) return null;
  const d = new Date(Date.UTC(+m[3], +m[2] - 1, +m[1]));
  return d.getUTCDate() === +m[1] && d.getUTCMonth() === +m[2] - 1 ? d : null;
}
export const isoToDay = iso => iso.split("-").reverse().join(".");
export const dayToIso = text => { const d = parseDay(text); return d ? d.toISOString().slice(0, 10) : ""; };
export const daysUntil = (day, today) => Math.round((day - Date.UTC(today.getFullYear(), today.getMonth(), today.getDate())) / 86_400_000);

/** Exams a learner can still be heading for, the running one included. */
export function examOptions(today) {
  const y = today.getFullYear();
  return [...(today.getMonth() < 2 ? [`Winter ${y - 1}/${String(y).slice(2)}`] : []),
    `Sommer ${y}`, `Winter ${y}/${String(y + 1).slice(2)}`, `Sommer ${y + 1}`, `Winter ${y + 1}/${String(y + 2).slice(2)}`, `Sommer ${y + 2}`]
    .filter(o => !(o === `Sommer ${y}` && today.getMonth() > 7));
}

/**
 * Dates of the plan. A day is either the learner's own entry or comes with its source.
 * Anything the source only gives roughly stays "offen"; the rough wording is shown as a remark.
 */
const sourcedCalendar = (fakten, fristen, profiles) => (!fakten.beruf?.wert || berufKey(profiles, fakten.beruf.wert) === "fisi")
  && Object.hasOwn(fristen, chamberOf(fakten)) ? fristen[chamberOf(fakten)] : null;

export function termine(fakten, fristen, profiles) {
  const exam = /^(Sommer|Winter) (\d{4})/.exec(fakten.pruefung.wert);
  const known = exam ? sourcedCalendar(fakten, fristen, profiles)?.[exam[1].toLowerCase()] : null;
  const row = (key, label, vorschlag, hinweis) => {
    const eigen = fakten[key].wert;
    if (eigen) return { key, label, wert: eigen, herkunft: "eigen", hinweis: "" };
    if (vorschlag) return { key, label, wert: vorschlag, herkunft: "quelle", hinweis, quelle: known.quelle };
    return { key, label, wert: "", herkunft: "offen", hinweis, quelle: hinweis && known ? known.quelle : undefined };
  };
  return [
    row("antragsfrist", "Antrag einreichen bis", known ? `${known.antrag}${exam[2]}` : "", ""),
    row("abgabe", "Dokumentation abgeben", "", known ? `Bei Deiner Kammer ${known.abgabe}. Der genaue Tag steht im Genehmigungsbescheid.` : "Der Tag steht im Genehmigungsbescheid."),
    row("fachgespraech", "Präsentation und Fachgespräch", "", known ? `Bei Deiner Kammer ${known.fachgespraech}. Den Tag nennt die Einladung.` : "Den Tag nennt die Einladung."),
  ];
}

const daysLeft = n => (n > 1 ? `noch ${n} Tage` : n === 1 ? "morgen" : n === 0 ? "heute" : n === -1 ? "war gestern" : `war vor ${-n} Tagen`);
const DATE_OF_PHASE = { antrag: ["antragsfrist", "antrag-eingereicht"], abgabe: ["abgabe", "abgegeben"], fachgespraech: ["fachgespraech", ""] };

/**
 * The way to the exam as one line: every phase with its date, the first one still ahead of the learner with the days left.
 * @param {ReturnType<typeof plan>} phases
 * @param {ReturnType<typeof termine>} dates
 * @param {Date} today
 */
export function route(phases, dates, today) {
  const current = phases.find(p => !p.erledigt);
  let counted = false;   // only one date counts down, the others would compete with it
  return phases.map(p => {
    const steps = p.steps.map(s => s.fertig);
    const done = steps.filter(Boolean).length;
    const status = p.skipped ? "übersprungen" : p.erledigt ? "nichts mehr offen" : `${done} von ${steps.length} Schritten`;
    const [feld, abgehakt] = DATE_OF_PHASE[p.key] || [];
    const date = dates.find(d => d.key === feld);
    let termin = null;
    if (date) {
      const day = parseDay(date.wert);
      const past = p.erledigt || p.steps.some(s => s.id === abgehakt && s.fertig);
      const rest = day && !past && !counted ? daysLeft(daysUntil(day, today)) : "";
      if (rest) counted = true;
      termin = { text: day && abgehakt ? `bis ${date.wert}` : date.wert || "Termin offen", offen: !date.wert, vorschlag: date.herkunft === "quelle", rest };
    }
    return { key: p.key, label: p.label, steps, status, skipped: p.skipped, erledigt: p.erledigt, current: p === current, termin };
  });
}

// The checklists are written for the skill, with status codes and source keys. The guide shows
// them in plain words; the wording of the skill stays the source and is shown on hover.
export const STUFE_LAIE = {
  "V": ["Pflicht", "Vorgabe der IHK oder der Prüfungsverordnung"],
  "V (soll)": ["Soll-Vorgabe", "Vorgabe der IHK; abweichen nur mit gutem Grund"],
  "V/NV": ["Pflicht", "Pflicht der IHK; die Einzelheiten sind nicht sicher belegt, im IHK-Portal nachsehen"],
  "P-A": ["Ablehnungsgrund", "Darauf achten die Prüfer; fehlt es, kann der Antrag abgelehnt werden"],
  "P-H": ["Prüfer achten darauf", "Fehlt es, bekommst Du einen Hinweis der Prüfer"],
  "P-H/P-A": ["Prüfer achten darauf", "Fehlt es, gibt es einen Hinweis; im schlimmen Fall wird der Antrag abgelehnt"],
  "P": ["Prüfer achten darauf", "Übliche Praxis der Prüfer"],
  "E": ["Empfehlung", "Nicht vorgeschrieben, macht die Arbeit aber besser"],
  "A": ["Andere IHK", "Gilt bei einer anderen IHK, nur zum Vergleich"],
  "NV": ["Nicht belegt", "Nicht sicher belegt; beim Prüfungsausschuss nachfragen"],
};

/** The points of a phase: the general list, with the wording and weight of the chosen chamber where it has its own, then its further points. */
export function checklistFor(guide, phase, kammer) {
  const general = guide.checklisten[phase], own = guide.checklisten_kammer?.[kammer]?.[phase] || [];
  return general && [...general.map(i => own.find(o => o.id === i.id) || i), ...own.filter(o => !general.some(i => i.id === o.id))];
}

/** The checklists were collected for FISI; for another profession the labels must not imply a verified duty. */
export function checklistGrade(stufe, fremd) {
  if (fremd && stufe !== "E") return ["Geltung prüfen", "Bezug: Checkliste für FISI. Prüfe für Deinen Beruf, welche Vorgabe gilt."];
  return STUFE_LAIE[stufe] || [stufe, ""];
}

const INLINE = { "P-A": "ein Ablehnungsgrund", "P-H": "ein Hinweis der Prüfer", "E": "Empfehlung:", "V": "Pflicht:", "NV": "nicht sicher belegt" };
export const REFERENCE = { "ihk-anforderungen": "IHK-Anforderungen", "dokumentarten": "Dokumentationsarten", "qualitaetspruefung": "Qualitätsprüfung" };

/** Skill wording -> wording for learners. Unknown codes stay visible, a test watches for them. */
export function checklistText(text) {
  return text
    .replace(/\*\*/g, "")
    .replace(/\s*\(nicht im L-CL-Katalog[^)]*\)/g, "")                        // note for maintainers
    .replace(/\(Pflicht ist V, die Feldliste selbst ist NV – vom Prüfling aus dem Portal holen\)/g,
      "(welche Felder es gibt, zeigt das IHK-Portal)")
    .replace(/`check_antrag\.py`/g, "Antragsprüfung hier im Programm")
    .replace(/`([\w-]+)\.md`(?: (?:§ ?\d+|[A-Z]\.\d+))?/g,
      (_, name) => `„Nachschlagen“ → ${REFERENCE[name] || name}`)
    .replace(/\bVO § ?\d+/g, "Prüfungsverordnung")
    .replace(/\s*\(L-[A-Z0-9]+(?: Nr\. \d+)?\)/g, "")
    .replace(/, L-[A-Z0-9]+;/g, ";")
    .replace(/ist \[(P-A|P-H|E|V|NV)\]/g, (_, c) => `ist ${INLINE[c].replace(/:$/, "")}`)
    .replace(/\[(E|V)\] (\S)/g, (_, c, next) => `${c === "E" ? "empfohlen" : "Pflicht"}: ${next}`)
    .replace(/\[P-H\] (\S)/g, "Prüfer achten darauf: $1")
    .replace(/`/g, "");
}

/** One line of free text (e.g. from the application) for display: skill wording and markdown ticks removed. */
export const plain = text => checklistText(text).replace(/`/g, "");

const visible = (progress, role) => (progress.laeufe[role]?.befunde || []).filter(b => !(b.gewicht === "hinweis" && progress.ausgeblendet[findingKey(b)]));
export const openTasks = (progress, role) => tasksOf(visible(progress, role));

/**
 * What the learner should know before `file` is exported (#93).
 * @param {string} hash  fingerprint of the file as it is now
 * @returns {null|{art: "ungeprueft"}|{art: "geaendert"|"offen", anzahl: number, zeit: string, ohnePlan?: true}}  null: checked, unchanged, nothing open.
 *   `ohnePlan`: the file has no role in the plan, so its findings are not listed there as tasks.
 */
export function exportGate(progress, file, current) {
  const role = Object.keys(progress.rollen).find(r => progress.rollen[r] === file) ||
    Object.keys(progress.laeufe).find(r => !progress.rollen[r] && progress.laeufe[r]?.datei === file);
  const known = (run, action) => typeof current === "string" ? run.hash === current : freshRun(run, current, action);
  if (!role) {
    const other = unplanned(progress, file);
    if (!other) return { art: "ungeprueft" };
    const hidden = (other.hinweise || []).filter(k => progress.ausgeblendet[k]).length;
    const rest = { anzahl: Math.max(0, other.anzahl - hidden), zeit: other.zeit, ohnePlan: true };
    if (!known(other, other.pruefung)) return { art: "geaendert", ...rest };
    return rest.anzahl ? { art: "offen", ...rest } : null;
  }
  const run = progress.laeufe[role];
  if (!run || run.datei !== file) return { art: "ungeprueft" };
  const { zeit } = run;
  const anzahl = visible(progress, role).length;
  if (!known(run, role === "antrag" ? "check_antrag" : "check_doc")) return { art: "geaendert", anzahl, zeit };
  return anzahl ? { art: "offen", anzahl, zeit } : null;
}

const unplanned = (progress, file) => (Object.hasOwn(progress.weitere || {}, file) ? progress.weitere[file] : null);
const CHECKS = ["check_antrag", "check_doc"];

/**
 * The last check of a file that has no role in the plan. Hints are kept by key, so hiding one in the plan
 * also takes it out of the count before an export.
 */
export function unplannedRun(befunde, content, pruefung, zeit = new Date().toISOString()) {
  const run = { hash: fingerprint(content), zeit, anzahl: befunde.length };
  const hinweise = befunde.filter(b => b.gewicht === "hinweis").map(findingKey);
  if (hinweise.length) run.hinweise = hinweise;
  if (CHECKS.includes(pruefung)) run.pruefung = pruefung;
  return run;
}

/**
 * Which check "Check first" opens before an export: the one the file had last, else the one of its role,
 * else the application check when the file looks like one (name, or its first heading of level 1).
 */
export function exportCheckFor(progress, file, content) {
  if (progress.rollen.antrag === file) return "check_antrag";
  if (progress.rollen.doku === file) return "check_doc";
  const last = unplanned(progress, file)?.pruefung;
  if (CHECKS.includes(last)) return last;
  const name = file.split("/").pop();
  const title = /^# +(.*)$/m.exec(content)?.[1] || "";
  return /antrag/i.test(name) || /^projektantrag\b/i.test(title) ? "check_antrag" : "check_doc";
}
// Filling gaps belongs to writing, everything else to checking.
export const isGap = task => ["platzhalter", "leeres_feld", "teil", "kapitel"].includes(task.kind);

const hasFile = (ctx, name) => ctx.files.some(f => f.split("/").pop() === name);

/**
 * @typedef {Object} Step
 * @property {string} id
 * @property {string} titel
 * @property {string} warum
 * @property {string} knopf
 * @property {Object} ziel       what the button does
 * @property {boolean} fertig
 * @property {boolean} [selbst]  the learner may tick it off
 */

/** @returns {Step[]} */
function steps(key, ctx) {
  const { fakten, progress, guide } = ctx;
  const own = id => Boolean(progress.schritte[id]);
  const fact = (feld, titel, warum) => ({ id: `fakt:${feld}`, titel, warum, knopf: "Angabe eintragen", ziel: { art: "angaben", feld }, fertig: Boolean(fakten[feld].wert) });
  const confirm = (id, titel, warum, knopf) => ({ id, titel, warum, knopf, ziel: { art: "bestaetigen", id }, fertig: own(id), selbst: true });
  const template = (id, name, titel, warum) => ({ id, titel, warum, knopf: "Vorlage öffnen", ziel: { art: "vorlage", name }, fertig: own(id) || hasFile(ctx, name), selbst: true });
  const role = (r, titel, warum) => ({ id: `datei:${r}`, titel, warum, knopf: "Datei festlegen", ziel: { art: "rolle", rolle: r }, fertig: ctx.files.includes(progress.rollen[r]) });
  const check = (r, was) => {
    const lauf = progress.laeufe[r];
    const alt = Boolean(lauf) && (ctx.geaendert[r] || (progress.rollen[r] && lauf.datei !== progress.rollen[r]));
    return { id: `pruefung:${r}`, titel: alt ? `${was} erneut prüfen` : `${was} prüfen lassen`,
      warum: alt ? "Die Datei, das Profil oder die Prüfregeln sind nicht mehr auf dem geprüften Stand. Prüfe erneut." : "Das Prüfprogramm findet Lücken und Rechenfehler in wenigen Sekunden.",
      knopf: "Zur Prüfung", ziel: { art: "pruefung", rolle: r }, fertig: Boolean(lauf) && !alt };
  };
  const task = (r, pick) => {
    const open = openTasks(progress, r).filter(pick);
    const t = open[0];
    return { id: `aufgaben:${r}`, titel: t ? `${t.abschnitt}: ${t.titel}` : "Gefundene Aufgaben erledigen",
      warum: t ? `${t.grund}${open.length > 1 ? ` Danach warten noch ${open.length - 1} weitere Aufgaben.` : ""}` : "",
      knopf: "Aufgabe ansehen", ziel: { art: "aufgabe", id: t?.id },
      fertig: Boolean(progress.laeufe[r]) && !t };   // without a check nothing has been looked for yet
  };
  const list = (phase, titel) => {
    const items = checklistFor(guide, phase, chamberOf(fakten));
    const open = items.filter(i => !progress.erledigt[i.id]).length;
    return { id: `checkliste:${phase}`, titel, warum: `Das Prüfprogramm kann nicht alles sehen. Noch ${open} von ${items.length} Punkten offen.`,
      knopf: "Checkliste öffnen", ziel: { art: "checkliste", phase }, fertig: open === 0 };
  };

  if (key === "antrag") return [
    { ...fact("kammerprofil", "Deine Kammer festlegen", "Fristen, Umfang und Regeln unterscheiden sich von Kammer zu Kammer. Das Programm rät sie nicht. Ohne sie startet keine Prüfung."),
      knopf: "Kammer festlegen", fertig: Boolean(ctx.profiles ? chosenChamber(ctx.profiles, fakten) : chamberOf(fakten)) },
    fact("betrieb", "Betrieb für das Projekt klären", "Das Projekt muss echt sein und in einem Betrieb stattfinden. Ohne Betrieb gibt es kein Thema."),
    fact("thema", "Thema finden", "Such ein Problem im Betrieb, das Du in der erlaubten Zeit selbst lösen kannst. Ein Arbeitstitel reicht."),
    ...(termine(fakten, guide.fristen, ctx.profiles)[0].wert ? [] : [sourcedCalendar(fakten, guide.fristen, ctx.profiles)
      ? fact("pruefung", "Prüfungstermin eintragen", "Daraus ergibt sich, bis wann der Antrag eingereicht sein muss.")
      : fact("antragsfrist", "Antragsfrist eintragen", "Die Frist nennt Dir Deine Kammer, meist im Merkblatt oder in der Einladung. Das Programm schätzt sie nicht.")]),
    role("antrag", "Projektantrag anlegen", "Nimm die Vorlage oder Deine eigene Datei. Die Vorlage sagt Dir in jedem Feld, was hineingehört."),
    check("antrag", "Antrag"), task("antrag", () => true), list("antrag", "Checkliste für den Antrag durchgehen"),
    confirm("antrag-eingereicht", "Antrag einreichen", "Reiche den Antrag im Portal Deiner Kammer ein und heb Dir die Bestätigung auf.", "Ja, ist eingereicht"),
  ];
  if (key === "durchfuehrung") return [
    confirm("genehmigt", "Auf die Genehmigung warten", "Fang erst an, wenn der Antrag genehmigt ist. Bei einer Ablehnung nennt Dir der Bescheid, wie es weitergeht.", "Ja, ist genehmigt"),
    fact("abgabe", "Abgabetag eintragen", "Er steht im Genehmigungsbescheid."),
    template("tagebuch", "projekttagebuch.md", "Projekttagebuch anlegen", "Schreib jeden Tag auf, was Du wie lange gemacht hast. Daraus entstehen später Zeitvergleich und Umsetzungskapitel."),
    { ...confirm("ausgangswert", "Ausgangswerte messen", "Miss vor dem Umbau, was besser werden soll, und trag es ins Projekttagebuch ein. Danach ist der alte Zustand weg und Dein Vergleich nicht mehr belegbar.", "Ja, ist festgehalten"),
      fertig: own("ausgangswert") || own("durchgefuehrt") },   // projects already carried out are not sent back
    template("testprotokoll", "testprotokoll.md", "Testprotokoll anlegen", "Halte Tests fest, während Du sie machst, mit Datum, Ergebnis und Screenshot. Nachträglich lassen sie sich nicht belegen."),
    confirm("durchgefuehrt", "Projekt durchführen und abnehmen lassen", "Arbeite nach Deinem Zeitplan. Weichst Du ab, notiere warum.", "Ja, ist abgeschlossen"),
  ];
  if (key === "doku") return [
    role("doku", "Dokumentation anlegen", "Nimm die Vorlage oder Deine eigene Datei. Schreib auf der Grundlage von Tagebuch und Testprotokoll."),
    check("doku", "Dokumentation"), task("doku", isGap), list("doku", "Checkliste zum Inhalt durchgehen"),
  ];
  if (key === "pruefen") return [
    role("doku", "Dokumentation festlegen", "Ohne Datei kann nichts geprüft werden."),
    check("doku", "Dokumentation"), task("doku", () => true),
    { id: "abgleich", titel: "Antrag und Dokumentation vergleichen", warum: "Alles, was Du im Antrag angekündigt hast, muss in der Dokumentation vorkommen oder begründet fehlen.",
      knopf: "Abgleich öffnen", ziel: { art: "abgleich" }, fertig: progress.abgleich.length > 0 && progress.abgleich.every(a => a.stand === "erfuellt" || a.stand === "teilweise") },
  ];
  if (key === "abgabe") return [
    check("doku", "Dokumentation"), list("abgabe", "Formale Checkliste durchgehen"),
    confirm("abgegeben", "Dokumentation abgeben", "Prüfe die fertige PDF Seite für Seite, bevor Du sie hochlädst, und heb Dir die Bestätigung auf.", "Ja, ist abgegeben"),
  ];
  return [
    fact("fachgespraech", "Termin eintragen", "Er steht in der Einladung Deiner Kammer."),
    list("fachgespraech", "Präsentation vorbereiten"),
    template("fragenkatalog", "fachgespraech-fragenkatalog.md", "Eigene Fragen sammeln", "Überleg Dir zu jeder Entscheidung die Frage „Warum so und nicht anders?“ und schreib Deine Antwort auf."),
    confirm("geprobt", "Präsentation laut proben", "Stopp die Zeit und lass Dir von jemandem Fragen stellen.", "Ja, habe ich geprobt"),
  ];
}

/** @returns {{key: string, label: string, steps: Step[], next: Step|null, erledigt: boolean}[]} */
export function plan(ctx) {
  return ctx.phases.map(p => {
    const all = steps(p.key, ctx);
    const skipped = Boolean(ctx.progress.phasen[p.key]);
    const next = skipped ? null : all.find(s => !s.fertig) || null;
    return { key: p.key, label: p.label, steps: all, next, erledigt: !next, skipped };
  });
}

/** Lines of the proposal worth comparing: list items and table rows under aims, requirements and results. */
export function anforderungenAus(text) {
  const out = [];
  const add = value => { if (value && !value.includes("[[") && !out.includes(value)) out.push(value); };
  const cells = line => line.trim().replace(/^\|/, "").replace(/\|$/, "").split(/(?<!\\)\|/).map(c => plain(c.replace(/\\\|/g, "|")).trim());
  const AIMS = /ziel|anforderung|soll|ergebnis|deliverable/i;
  const PRIORITY = /^(?:[\d.]+\s*)?(?:muss|soll|kann|pflicht|optional|wunsch)\b/i;  // grouping words, not topics
  let counting = false;   // the heading itself names aims, or is a priority group inside such a section
  let base = 0;           // level of the enclosing section that names aims; headings below it do not replace it
  let header = null;      // header cells of the table being read
  for (const line of text.replace(/<!--[\s\S]*?-->/g, "").split(/\r\n|\n|\r/)) {
    const head = line.match(/^(#{1,6})\s+(.+)$/);
    if (head) {
      const level = head[1].length;
      const inside = base && level > base;
      if (inside) counting = AIMS.test(head[2]) || PRIORITY.test(head[2]);
      else { counting = AIMS.test(head[2]); base = counting ? level : 0; }
      header = null;
      continue;
    }
    if (!counting) continue;
    if (/^\s*\|/.test(line)) {
      if (/^\s*\|[\s:|-]+\|?\s*$/.test(line)) continue;           // separator row
      const row = cells(line);
      if (!header) { header = row; continue; }
      const filled = row.filter(Boolean);
      if (/^[A-Za-zÄÖÜ]{0,3}\d+(?:\.\d+)*[.)]?$/.test(row[0] || "") && row.length > 1) {
        const find = re => header.findIndex((h, i) => i > 0 && re.test(h));
        const di = find(/anforderung|beschreibung|kriterium/i);
        const ti = find(/zielwert|soll|messgr|ma(?:ß|ss)/i);
        const desc = row[di > 0 ? di : 1];
        const target = ti > 0 && ti !== di && row[ti] && !row[ti].includes("[[") ? ` (${row[ti]})` : "";
        add(desc && `${row[0]}: ${desc}${target}`);
      } else add(filled.join(" · "));
      continue;
    }
    header = null;
    const item = line.match(/^\s*(?:[-*+]|\d+[.)])\s+(?:\[[ xX]\]\s+)?(.+)$/);
    if (item) add(plain(item[1]).trim());
  }
  return out;
}

/** Adds requirement lines to the comparison list; lines already there (by fingerprint) are skipped. Returns how many were new. */
export function addAnforderungen(abgleich, texts) {
  let added = 0;
  for (const text of texts) {
    const id = fingerprint(text);
    if (abgleich.some(a => a.id === id)) continue;
    abgleich.push({ id, text, stand: "" });
    added += 1;
  }
  return added;
}
