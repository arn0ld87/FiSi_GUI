export const WEIGHT = {
  immer: { severity: "error", label: "zählt immer", icon: "alert" },
  strict: { severity: "warning", label: "zählt bei „streng“", icon: "strict" },
  hinweis: { severity: "info", label: "Hinweis", icon: "note" },
};
export const WEIGHT_ORDER = Object.keys(WEIGHT);
export const weightKey = b => Object.hasOwn(WEIGHT, b.gewicht) ? b.gewicht : "hinweis";
export const compareWeight = (a, b) => WEIGHT_ORDER.indexOf(weightKey(a)) - WEIGHT_ORDER.indexOf(weightKey(b));

/** The rules that made this result, not the ones installed now: an old entry in the history keeps its own. */
export function rulesOf(r) {
  if (r.action === "export") return "–";   // an export applies no rules
  const own = r.report?.regelstand;
  if (own) return `${own.datum}, ${String(own.sha256).slice(0, 16)}`;
  const line = /^Regelstand: (.+)$/m.exec(r.stderr || "");   // calculators write no report
  return line ? line[1].replace("sha256 ", "") : "nicht festgehalten";
}

export function normalize(items, max = Infinity) {
  const str = v => typeof v === "string" ? v.slice(0, max) : "";
  return (Array.isArray(items) ? items : []).filter(b => b && typeof b === "object" && !Array.isArray(b))
    .map(b => ({ regel: str(b.regel), befund: str(b.befund), zeile: Number.isInteger(b.zeile) && b.zeile > 0 ? b.zeile : null,
      stelle: str(b.stelle), gewicht: weightKey(b), stufe: str(b.stufe), abschnitt: str(b.abschnitt) }));
}

export function interpret(report, exit = report.exit_code) {
  const sorted = [...report.befunde].sort((a, b) => compareWeight(a, b) || (a.zeile || Infinity) - (b.zeile || Infinity));
  const counts = Object.fromEntries(WEIGHT_ORDER.map(w => [w, 0]));
  const markers = new Map();
  for (const b of sorted) {
    const weight = weightKey(b);
    counts[weight]++;
    if (b.zeile > 0 && !markers.has(b.zeile)) markers.set(b.zeile, weight);
  }
  const stateKey = exit === 1 ? (counts.immer ? "immer" : "strict") : "ok";
  return { sorted, counts, markers, stateKey };
}

export function statusText(count, profile, application = false) {
  const label = count ? `${count} ${count === 1 ? "Befund" : "Befunde"}${application ? " im ganzen Antrag" : ""}. Kein Befund heißt nie „bestanden“.`
    : "Keine Befunde. Das heißt nicht „bestanden“.";
  return label + (profile ? ` Geprüft als: ${profile}.` : "");
}

/** Chapters are the highest heading level that occurs more than once; code blocks do not count. */
export function chapters(text) {
  const found = [];
  let fence = "";
  text.split(/\r\n|\n|\r/).forEach((line, i) => {
    const f = line.match(/^ {0,3}(`{3,}|~{3,})/);
    if (f) {
      if (!fence) fence = f[1];
      else if (f[1][0] === fence[0] && f[1].length >= fence.length) fence = "";
      return;
    }
    const m = !fence && heading(line);
    if (m) found.push({ level: m.level, title: m.title.replace(/[*_`]/g, ""), line: i + 1 });
  });
  const level = [1, 2, 3, 4, 5, 6].find(l => found.filter(x => x.level === l).length > 1);
  return found.filter(x => x.level === level);
}

function chapterAt(list, line) {
  if (!line) return "Ganzes Dokument";
  let title = "Vor dem ersten Kapitel";
  for (const c of list) { if (c.line > line) break; title = c.title; }
  return title;
}

/** Findings of a report with their chapter, reduced to what tasks need. */
export function findingsOf(report, text) {
  const list = chapters(text);
  const all = normalize(report.befunde);
  // check_antrag only counts placeholders; here they are work to do like any other.
  if (!all.some(b => b.regel === "platzhalter.offen") && Array.isArray(report.platzhalter)) {
    const lines = text.split(/\r\n|\n|\r/);
    // Older reports have no line numbers. A line may hold several identical placeholders:
    // each occurrence is used once, in reading order.
    const used = new Map();
    const free = (l, i, open) => l.split(open).length - 1 > (used.get(`${i}|${open}`) || 0);
    let from = 0;
    for (const p of report.platzhalter) {
      const open = `[[${p.typ}`;
      const fits = (l, i) => free(l, i, open) && l.includes(p.text.slice(0, 30));
      let at = Number.isInteger(p.zeile) && p.zeile > 0 && p.zeile <= lines.length
        ? p.zeile - 1 : lines.findIndex((l, i) => i >= from && fits(l, i));
      if (at < 0) at = lines.findIndex(fits);
      if (at >= 0) { from = at; used.set(`${at}|${open}`, (used.get(`${at}|${open}`) || 0) + 1); }
      all.push({ regel: "platzhalter.offen", befund: `[[${p.typ}]] ${p.text}`.trim(), zeile: at < 0 ? null : at + 1, stelle: "", gewicht: "strict", stufe: "" });
    }
  }
  return all.map(b => ({ ...b, abschnitt: chapterAt(list, b.zeile) }));
}
/** ATX heading without regex backtracking: a long line of spaces stays linear (red-team 2026-12). */
function heading(line) {
  const m = line.match(/^(#{1,6})[ \t]+(.*)$/);
  if (!m) return null;
  let title = m[2].trimEnd();
  const bare = title.replace(/#+$/, "");
  if (bare !== title && (bare === "" || /[ \t]$/.test(bare))) title = bare.trimEnd();
  return title ? { level: m[1].length, title } : null;
}
