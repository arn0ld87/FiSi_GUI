// "Verlauf": earlier checks and conversations. Also owns the counter in the sidebar, which changes while other views are open.
import { chamberName } from "../guide/profil.js";
import { $, ACTION_ICON, fmtTime, h, markSelected, notice, row, sourceLabel, tabs, toast } from "../ui.js";

/** @returns {import("../navigation.js").View & { refresh: () => Promise<{ entries?: Object[], error?: Error }> }} */
export function createHistory({ backend, state, mount, setDetail, setFile, openTool, go, conversation, renderScriptResult }) {
  let historyRequest = 0;
  async function refreshHistory() {
    const request = ++historyRequest;
    const count = $("#count-history");
    try {
      const entries = await backend.history();
      if (request === historyRequest && count) count.textContent = entries.length ? String(entries.length) : "";
      return { entries };
    } catch (error) {
      if (request === historyRequest && count) count.textContent = "";
      return { error };
    }
  }

  /** Says whether the conversation still fits the files it was about. */
  function documentLine(entry) {
    const d = entry.dokument;
    if (!d) return null;
    if (d.stand === "aktuell") return h("p", { class: "aside-line", text: d.sub });
    const box = h("div", { class: "form" }, notice(d.titel, { sub: d.sub }));
    if (d.neu) box.append(h("div", { class: "actions" }, h("button", { type: "button", class: "btn", text: "Neues Gespräch mit der aktuellen Fassung",
      onclick: () => { setFile(entry.datei); openTool(`m:${entry.key}`); } })));
    return box;
  }

  function renderEntry(entry) {
    const inner = h("div", { class: "detail-inner" }, h("h2", { text: entry.label || entry.key }),
      h("p", { class: "lede history-meta", text: [entry.datei, fmtTime(entry.zeit), chamberName(state.info.profiles, entry.kammer), sourceLabel(entry)].filter(Boolean).join(" · ") }));
    if (entry.art === "script" && entry.result) {
      if (entry.reportOmitted) inner.append(notice("Der Prüfbericht war zu groß für den Verlauf. Für die vollständigen Befunde starte die Prüfung erneut."));
      else inner.append(renderScriptResult(entry.result, { file: entry.datei, time: entry.zeit }));
    } else {
      const chat = conversation({ modeKey: entry.key, permission: entry.permission || "read" });
      if (entry.truncated) inner.append(notice("Gespräch gekürzt. Teile des Gesprächs waren zu groß für den Verlauf und fehlen hier."));
      if (entry.session_id && entry.canResume === false) inner.append(notice("Der vollständige Gesprächskontext fehlt. Starte ein neues Gespräch."));
      const line = documentLine(entry);
      if (line) inner.append(line);
      chat.load(entry);
      inner.append(chat.talk, chat.cancel, chat.composer);
      if (entry.session_id && !state.info.claude) inner.append(h("p", { class: "aside-line", text: backend.texts.noClaudeResume || "Zum Fortsetzen fehlt Claude Code." }));
    }
    setDetail(inner);
  }

  async function viewHistory() {
    const list = h("div");
    mount(list, h("div", { class: "detail-inner" }));
    const { entries, error } = await refreshHistory();
    if (!list.isConnected) return;
    const failed = e => setDetail(h("div", { class: "detail-inner" }, notice(e.message, { error: true })));
    if (error) return failed(error);

    // The list belongs to this mount only, even when the user leaves and returns.
    let selection = 0;
    async function showEntry(summary) {
      const ticket = ++selection;
      markSelected(`h:${summary.id}`);
      setDetail(h("div", { class: "detail-inner", text: "Eintrag wird geladen …" }));
      let entry;
      try { entry = await backend.historyEntry(summary.id); }
      catch (e) {
        if (list.isConnected && ticket === selection) failed(e);
        return;
      }
      if (list.isConnected && ticket === selection) renderEntry(entry);
    }
    if (!entries.length) {
      list.replaceChildren(h("p", { class: "list-empty", text: "Noch kein Lauf in diesem Projekt." }));
      setDetail(h("div", { class: "detail-inner" }, h("h2", { text: "Verlauf" }),
        h("p", { class: "lede", text: backend.texts.historyWhere }),
        h("div", { class: "form" }, h("div", { class: "actions" }, h("button", { type: "button", class: "btn is-primary", text: "Zur ersten Prüfung", onclick: () => go("phase:antrag") })))));
      return;
    }
    const clear = h("div", { class: "list-note" });
    const ask = () => clear.replaceChildren(h("button", { type: "button", class: "link", text: "Verlauf leeren …", onclick: () => {
      clear.replaceChildren(h("span", { text: `Alle ${entries.length} Einträge löschen? ` }),
        h("button", { type: "button", class: "link", text: "Löschen", onclick: async () => { await backend.clearHistory().catch(e => toast(e.message)); if (list.isConnected) viewHistory(); } }),
        " · ", h("button", { type: "button", class: "link", text: "Abbrechen", onclick: ask }));
    } }));
    ask();
    list.replaceChildren(tabs("Verlauf", entries.map(e => row({ id: `h:${e.id}`, title: e.label || e.key, sub: [e.datei, e.kurz, chamberName(state.info.profiles, e.kammer), sourceLabel(e)].filter(Boolean).join(" · "),
      meta: [fmtTime(e.zeit)], iconName: e.art === "claude" ? "chat" : (ACTION_ICON[e.key] || "doc"), onselect: () => showEntry(e) }))), clear);
    showEntry(entries[0]);
  }

  return { view: "history", label: "Verlauf", icon: "clock", place: "material",
    sub: "Frühere Prüfungen und Gespräche dieses Projekts", show: viewHistory, refresh: refreshHistory };
}
