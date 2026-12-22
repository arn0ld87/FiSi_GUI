// Time the learner spends answering in the oral exam practice. Stands still while the AI writes.
export const EXAM_MINUTES = 15;   // recommended minimum of the Fachgespräch (references/ihk-anforderungen.md, status E)

export function createTimer(now = Date.now) {
  let total = 0, turn = 0, since = null;
  const pause = () => {
    if (since === null) return;
    const spent = Math.max(0, now() - since);   // a clock set back must not count negative time
    total += spent;
    turn += spent;
    since = null;
  };
  return {
    pause,
    question() { pause(); turn = 0; since = now(); },
    reset() { total = turn = 0; since = null; },
    read() {
      const open = since === null ? 0 : Math.max(0, now() - since);
      return { total: total + open, turn: turn + open, running: since !== null };
    },
  };
}

export const clockTime = ms => `${Math.floor(ms / 60000)}:${String(Math.floor(ms / 1000) % 60).padStart(2, "0")}`;

export const clockText = ({ total, turn }) => (total >= EXAM_MINUTES * 60000
  ? `Antwortzeit ${clockTime(total)}. Im echten Gespräch wäre jetzt etwa Schluss. Schreib „Auswertung“, dann bekommst Du sie.`
  : `Antwortzeit ${clockTime(total)}, diese Frage ${clockTime(turn)}. Das Gespräch dauert etwa ${EXAM_MINUTES} Minuten, die Fragen eingerechnet.`);
