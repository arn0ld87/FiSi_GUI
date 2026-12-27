import { asksForFindings, instruction, parseAnswer } from "./guide/ai-findings.js";

// One active backend run across all panes. Each pane keeps its own resume identifiers.
// The prompt of a new run is built here, before the backend (ADR 0008); a follow-up only sends what the learner wrote.
// A review also asks for findings here and reads them from the answer; `unrestricted` says that the AI may change files anyway.
export function createConversations(backend, { prompt, complete, epoch, review, busy, refresh, unrestricted = () => false, confirmProviderSwitch = () => false, delay = () => new Promise(resolve => setTimeout(resolve, 700)) }) {
  let active = null;

  return function createConversation(view) {
    let session = null, historyId = null;

    async function poll(run) {
      let since = 0, last, answer = "", failed = false;
      try {
        for (;;) {
          const snap = await backend.runStatus(run.id, since);
          since = snap.next;
          if (snap.invalidated || run.project !== epoch()) {
            session = historyId = last = null;
            if (snap.invalidated) view.error(new Error("Der Lauf wurde beendet, weil Projekt oder Verlauf inzwischen gewechselt wurden."));
            if (snap.done) break;
            await delay();
            continue;
          }
          if (snap.session_id) session = snap.session_id;
          if (snap.history_id) historyId = snap.history_id;
          if (snap.events.length) {
            last = snap.events.at(-1);
            for (const ev of snap.events) {
              if (ev.kind === "text" || (ev.kind === "result" && ev.text)) answer = ev.text;
              if (ev.is_error) failed = true;
            }
            view.events(snap.events, true);
          }
          if (snap.done) {
            if (snap.exit_code || run.cancelled) last = null;
            if (run.review && !snap.exit_code && !failed && !run.cancelled && run.project === epoch()) {
              await review({ ...run.review, rows: parseAnswer(answer) }, view);
            }
            break;
          }
          await delay();
        }
      } catch (error) {
        last = null;
        view.error(error);
      } finally {
        active = null;
        busy(-1);
        view.state(false, session, historyId, last);
        refresh();
      }
    }

    async function start(given, echo, followup = false) {
      if (active) { view.blocked(); return false; }
      if (followup && !session) return false;
      const run = { owner: view, project: epoch(), id: null, cancelled: false,
        review: !followup && !unrestricted() && asksForFindings(given) ? { mode: given.mode, file: given.file } : null };
      active = run;
      busy(1);
      try {
        const payload = complete ? await complete(given) : given;   // the chamber as it stands now, the same for prompt and run
        const req = followup ? { ...payload, session_id: session, history_id: historyId, followup: true }
          : { ...payload, prompt: await prompt(payload), ...(run.review ? { system: instruction } : {}) };
        if (run.project !== epoch()) throw new Error("Das Projekt wurde inzwischen gewechselt.");
        try { run.id = await backend.startRun(req); }
        catch (error) {
          if (!followup || error.code !== "provider-switch" || !error.receiver) throw error;
          if (!await confirmProviderSwitch(error.message) || run.project !== epoch()) {
            active = null;
            busy(-1);
            return false;
          }
          run.id = await backend.startRun({ ...req, confirmReceiver: error.receiver });
        }
      } catch (error) {
        active = null;
        busy(-1);
        view.error(error);
        return false;
      }
      if (!followup) {
        session = historyId = null;
        view.reset();
      }
      view.events([{ kind: "user", text: echo }]);
      view.state(true, session, historyId);
      void poll(run);
      return true;
    }

    return {
      start,
      followup: payload => start(payload, payload.request, true),
      load(entry) {
        session = entry.canResume === false ? null : entry.session_id || null;
        historyId = entry.id || null;
        view.events(entry.events || []);
        view.state(false, session, historyId, entry.exit_code === 0 ? entry.events?.at(-1) : null);
      },
      async cancel() {
        const run = active;
        if (!run?.id || run.cancelled || run.owner !== view) return;
        run.cancelled = true;
        try { await backend.cancelRun(run.id); }
        catch (error) { run.cancelled = false; view.error(error); }
      },
    };
  };
}
