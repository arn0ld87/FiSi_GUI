// One active backend run across all panes. Each pane keeps its own resume identifiers.
// The prompt of a new run is built here, before the backend (ADR 0008); a follow-up only sends what the learner wrote.
export function createConversations(backend, { prompt, epoch, review, busy, refresh, delay = () => new Promise(resolve => setTimeout(resolve, 700)) }) {
  let active = null;

  return function createConversation(view) {
    let session = null, historyId = null;

    async function poll(run) {
      let since = 0, last;
      try {
        for (;;) {
          const snap = await backend.runStatus(run.id, since);
          since = snap.next;
          if (snap.session_id) session = snap.session_id;
          if (snap.history_id) historyId = snap.history_id;
          if (snap.events.length) {
            last = snap.events.at(-1);
            view.events(snap.events, true);
          }
          if (snap.done) {
            if (snap.exit_code || run.cancelled) last = null;
            if (snap.review && !run.cancelled && run.project === epoch()) await review(snap.review, view);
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

    async function start(payload, echo, followup = false) {
      if (active) { view.blocked(); return false; }
      if (followup && !session) return false;
      const run = { owner: view, project: epoch(), id: null, cancelled: false };
      active = run;
      busy(1);
      try {
        run.id = await backend.startRun(followup ? { ...payload, session_id: session, history_id: historyId, followup: true }
          : { ...payload, prompt: await prompt(payload) });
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
