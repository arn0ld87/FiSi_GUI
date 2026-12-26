// The guided application form as plain data: fields <-> Markdown in the structure of the
// skill's template, so check_antrag reads it like any other application. No DOM here.

import { berufKey } from "../guide/profil.js";

export const PATH = "projektantrag.md";
export const EMPTY = "[[OFFEN]]";            // an empty field stays visible to the check

const heading = f => (f.ebene === 2 ? `## ${f.nr}. ${f.titel}` : `### ${f.nr} ${f.titel}`);
const escNr = nr => nr.replace(/\./g, "\\.");
const headRe = f => new RegExp(f.ebene === 2 ? `^## ${escNr(f.nr)}\\.? ` : `^### ${escNr(f.nr)}\\.? `);

/** German or English decimal -> number; "" and nonsense -> null. */
export function hours(text) {
  const t = String(text ?? "").trim().replace(/\s*h$/i, "");
  if (!/^\d{1,3}(?:[.,]\d{1,2})?$/.test(t)) return null;
  return Number(t.replace(",", "."));
}

export const fmtHours = n => (Number.isInteger(n) ? String(n) : n.toFixed(2).replace(/0$/, "").replace(".", ","));

/** Sum of the plan; rows without a valid number are counted as missing. */
export function sumPlan(rows) {
  let sum = 0;
  const missing = [];
  rows.forEach((r, i) => { const n = hours(r.stunden); if (n === null) missing.push(i); else sum += n; });
  return { sum: Math.round(sum * 100) / 100, missing };
}

/** Empty values for every field; the plan starts with the phases of the template. */
export function blank(data) {
  const values = {};
  for (const f of data.felder) {
    if (f.gruppe) continue;
    values[f.nr] = f.zeitplan ? { rows: f.zeitplan.map(p => ({ ...p, stunden: "" })), text: "" } : "";
  }
  return values;
}

const cell = s => String(s ?? "").replace(/\|/g, "\\|").replace(/\s+/g, " ").trim();

function planMarkdown(v) {
  const { sum, missing } = sumPlan(v.rows);
  const lines = ["| Phase | Tätigkeiten | Stunden |", "|---|---|---|"];
  for (const r of v.rows) {
    const n = hours(r.stunden);
    lines.push(`| ${cell(r.phase) || EMPTY} | ${cell(r.taetigkeiten)} | ${n === null ? EMPTY : fmtHours(n)} |`);
  }
  lines.push(`| **Summe** | | **${missing.length ? EMPTY : fmtHours(sum)}** |`);
  return [v.text.trim(), lines.join("\n")].filter(Boolean).join("\n\n");
}

/**
 * Fields -> Markdown. Also returns which line belongs to which field, so findings can be
 * shown at the field they concern.
 * @returns {{text: string, lines: string[]}} lines[i] = field number of line i+1 ("" for the head)
 */
export function compose(data, values) {
  const out = [...(values.kopf || data.kopf).trimEnd().split("\n"), ""];
  const owner = out.map(() => "");
  for (const f of data.felder) {
    const v = values[f.nr];
    const body = f.gruppe ? "" : f.zeitplan ? planMarkdown(v) : (String(v ?? "").trim() || EMPTY);
    const block = [heading(f), "", ...(body ? [...body.split("\n"), ""] : [])];
    out.push(...block);
    owner.push(...block.map(() => f.nr));
  }
  return { text: `${out.join("\n").trimEnd()}\n`, lines: owner };
}

function parsePlan(body, template) {
  const rows = [];
  const text = [];
  for (const line of body.split("\n")) {
    const m = line.trim().match(/^\|(.+)\|$/);
    if (!m) { if (!rows.length) text.push(line); continue; }
    const cells = m[1].split(/(?<!\\)\|/).map(c => c.replace(/\\\|/g, "|").trim());
    if (cells[0] === "Phase" || /^-+$/.test(cells[0]) || /summe/i.test(cells[0])) continue;
    const st = cells[2] === EMPTY ? "" : (cells[2] || "").replace(/\*/g, "");
    rows.push({ phase: cells[0] === EMPTY ? "" : cells[0], taetigkeiten: cells[1] || "", stunden: st });
  }
  return { rows: rows.length ? rows : template.map(p => ({ ...p, stunden: "" })), text: text.join("\n").trim() };
}

/**
 * Markdown written by compose (or edited by hand in the same structure) -> fields.
 * @returns {{values: Object, known: number}} known = how many headings were recognised
 */
export function parse(data, text) {
  const values = blank(data);
  const lines = String(text || "").replace(/\r\n/g, "\n").split("\n");
  const at = data.felder.map(f => ({ f, i: lines.findIndex(l => headRe(f).test(l)) }));
  let known = 0;
  // An own head (name, chamber, note) stays as it is; it only appears in values when it differs.
  const first = Math.min(...at.map(x => x.i).filter(i => i >= 0));
  const head = Number.isFinite(first) ? lines.slice(0, first).join("\n").trim() : "";
  if (head && head !== data.kopf.trim()) values.kopf = head;
  at.forEach(({ f, i }) => {
    if (i < 0) return;
    known++;
    if (f.gruppe) return;
    const next = at.map(x => x.i).filter(j => j > i).sort((a, b) => a - b)[0] ?? lines.length;
    const body = lines.slice(i + 1, next).join("\n").trim();
    values[f.nr] = f.zeitplan ? parsePlan(body, f.zeitplan) : (body === EMPTY ? "" : body);
  });
  return { values, known };
}

// "4 h" and "4" are the same entry in the hours column.
const squash = t => String(t ?? "").replace(/(\|\s*\**\d{1,3}(?:[.,]\d{1,2})?)\s*h(?=\**\s*\|\s*$)/gim, "$1").replace(/\s+/g, "");

/**
 * True when reading the text and writing it back keeps everything (up to whitespace). Only then may the
 * form rewrite the file; otherwise parts of an application it does not understand would be lost.
 */
export function isLossless(data, text) {
  const { values, known } = parse(data, text);
  return known > 0 && squash(compose(data, values).text) === squash(text);
}

/** The hour total for display: only when it agrees with the total of check_antrag, else null. */
export function shownTotal(sum, checkTotal) {
  return typeof checkTotal === "number" && Number.isFinite(checkTotal) && Math.abs(sum - checkTotal) < 0.005 ? sum : null;
}

// Findings without a line, by the place check_antrag names.
const PLACE = { Zeitplanung: "5", "Präsentationsmittel": "7" };

/** Field number -> findings on its lines. Findings without a line or place go to "". */
export function findingsByField(findings, lineOwner) {
  const by = {};
  for (const b of findings) {
    const nr = (b.zeile && lineOwner[b.zeile - 1]) || PLACE[b.stelle] || "";
    (by[nr] ||= []).push(b);
  }
  return by;
}

/** Hour limit from the same resolver as the checks; the default only for an absent entry. */
export function limitFor(profiles, beruf) {
  const key = berufKey(profiles, beruf) || profiles?.standard?.beruf || "fisi";
  const hit = (profiles?.berufe || []).find(p => p.key === key);
  return hit ? { stunden: hit.max_stunden, beruf: hit.kurz, fundstelle: hit.fundstelle } : null;
}
