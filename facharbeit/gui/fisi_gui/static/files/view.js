// "Deine Dateien": the project lives in the browser (web version).
import { FileExistsError, SkippedEntriesError } from "../backend/backend.js";
import { profileBlocks } from "../setup/profiles.js";
import { field, h, icon, input, notice, toast } from "../ui.js";
import { aiAccess } from "./ai-access.js";

// Two steps for everything that cannot be undone: the question replaces the button.
function confirmButton(label, question, yes, run) {
  const box = h("span", { class: "confirm" });
  const ask = () => box.replaceChildren(h("button", { type: "button", class: "link", text: label, onclick: () => {
    const go = h("button", { type: "button", class: "link", text: yes, onclick: run });
    box.replaceChildren(h("span", { text: `${question} ` }), go, " · ", h("button", { type: "button", class: "link", text: "Abbrechen", onclick: ask }));
    go.focus();
  } }));
  ask();
  return box;
}

/** @returns {import("../navigation.js").View} */
export function createFiles(app) {
  const { backend, state, guide, mount, refreshFiles, setFile, setInspector, reloadProject, go } = app;

  async function saveFile(path) {
    try {
      const url = URL.createObjectURL(new Blob([await backend.fileText(path)], { type: "text/plain;charset=utf-8" }));
      h("a", { href: url, download: path.split("/").pop() }).click();
      setTimeout(() => URL.revokeObjectURL(url), 10_000);
    } catch (e) { toast(e.message); }
  }

  function viewFiles(isOpen, warning = "") {
    async function finishProjectChange(message) {
      const missing = await reloadProject(msg);
      const problem = missing ? `${message}. Laden fehlgeschlagen: ${missing}. Bitte Seite neu laden.` : "";
      if (!msg.isConnected) return toast(problem || message);
      viewFiles(isOpen, problem);
      if (!problem) toast(message);
    }

    const msg = h("div", { "aria-live": "polite" });
    const list = h("div", { class: "env" });

    if (warning) msg.append(notice(warning, { error: true }));
    const draw = () => list.replaceChildren(...(state.files.length ? state.files.map(f => h("div", { class: "env-row file-row" }, icon("doc"),
      h("button", { type: "button", class: "link file-name", text: f, title: "Ansehen", onclick: () => { setFile(f); setInspector(true); } }),
      h("span", { class: "file-tools" },
        h("button", { type: "button", class: "link", text: "Herunterladen", "aria-label": `${f} herunterladen`, onclick: () => saveFile(f) }),
        confirmButton("Löschen", "Wirklich löschen?", "Löschen", async () => {
          try { await backend.removeFile(f); state.markers.delete(f); await refreshFiles(); draw(); msg.replaceChildren(notice(`Gelöscht: ${f}`)); }
          catch (e) { msg.replaceChildren(notice(e.message, { error: true })); }
        }))))
      : [h("p", { class: "aside-line", text: "Noch keine Datei. Füge oben Deinen Antrag oder Deine Dokumentation hinzu." })]));

    // Returns true when everything was stored; an existing file is only replaced after a click.
    const add = async (files, replace = false) => {
      const added = [];
      const notes = [];
      const converted = [];
      for (const file of files) {
        try {
          const res = await backend.addFile(file, replace, status => msg.replaceChildren(notice(status)));
          added.push(res.path);
          if (res.notes.length) converted.push(notice(`${file.name} → ${res.path}`, { sub: res.notes.join(" ") }));
        }
        catch (e) {
          const note = notice(e.message, { error: !(e instanceof FileExistsError) });
          if (e instanceof FileExistsError) {
            note.lastChild.append(h("p", {}, h("button", { type: "button", class: "link", text: "Durch die neue Fassung ersetzen", onclick: () => add([file], true) })));
          }
          notes.push(note);
        }
      }
      for (const path of added) state.markers.delete(path);   // old findings do not belong to the new text
      if (added.length) {
        await refreshFiles();
        setFile(added[0]);
        draw();
        const first = state.info.phases[0];
        const ok = notice(replace ? `Ersetzt: ${added[0]}` : `Hinzugefügt: ${added.join(", ")}`, { sub: "Oben in der Leiste ist die Datei schon gewählt." });
        ok.lastChild.append(h("p", {}, h("button", { type: "button", class: "link", text: `Weiter zu „${first.label}“`, onclick: () => go(`phase:${first.key}`) })));
        notes.unshift(ok, ...converted);
      }
      msg.replaceChildren(...notes);
      return added.length === files.length;
    };

    const picker = h("input", { type: "file", multiple: true, accept: ".docx,.pdf,application/pdf,.md,.txt,.csv,application/vnd.openxmlformats-officedocument.wordprocessingml.document,text/markdown,text/plain,text/csv", class: "file-input", id: "file-input",
      onchange: async ev => { await add([...ev.target.files]); ev.target.value = ""; } });
    const drop = h("label", { class: "drop", for: "file-input" }, picker, icon("folder"),
      h("span", { class: "drop-text" }, h("strong", { text: "Dateien auswählen" }), h("span", { text: "oder hierher ziehen. Möglich sind Word (.docx), PDF, .md, .txt und .csv." })));
    drop.addEventListener("dragover", ev => { ev.preventDefault(); drop.classList.add("is-over"); });
    drop.addEventListener("dragleave", () => drop.classList.remove("is-over"));
    drop.addEventListener("drop", ev => { ev.preventDefault(); drop.classList.remove("is-over"); add([...ev.dataTransfer.files]); });

    const text = h("textarea", { class: "textarea", name: "text", rows: "6", placeholder: "Text aus Word oder einem anderen Programm hier einfügen" });
    const name = input("name", { value: "mein-text.md", spellcheck: "false" });
    const paste = h("form", { class: "form", novalidate: true }, field("Dein Text", text, { wide: true }),
      h("div", { class: "fields" }, field("Speichern als", name, { hint: "Die Endung .md passt für Antrag und Dokumentation." })),
      h("div", { class: "actions" }, h("button", { type: "submit", class: "btn", text: "Text hinzufügen" })));
    paste.addEventListener("submit", async ev => {
      ev.preventDefault();
      if (await add([{ name: /\.[^./]+$/.test(name.value.trim()) ? name.value : `${name.value.trim()}.md`, text: text.value }])) text.value = "";
    });

    const wipe = confirmButton("Alles löschen …", "Alle Dateien und den ganzen Verlauf aus diesem Browser löschen?", "Alles löschen", async () => {
      try {
        await backend.clearProject();
        await finishProjectChange("Alles gelöscht");
      } catch (e) { msg.replaceChildren(notice(e.message, { error: true })); }
    });

    const projectBlock = [];
    if (guide) {
      const importer = async (file, replace = false, acceptSkipped = false) => {
        try {
          await backend.importProject(file, replace, acceptSkipped);
          await finishProjectChange("Projekt geladen");
        } catch (e) {
          const asks = e instanceof FileExistsError || e instanceof SkippedEntriesError;
          const note = notice(e.message, { error: !asks });
          if (e instanceof SkippedEntriesError) {
            note.lastChild.append(h("p", {}, h("button", { type: "button", class: "link", text: "Trotzdem laden", onclick: () => importer(file, replace, true) }),
              " · ", h("button", { type: "button", class: "link", text: "Abbrechen", onclick: () => { msg.replaceChildren(); toast("Nichts geändert"); } })));
          } else if (e instanceof FileExistsError) note.lastChild.append(h("p", {}, h("button", { type: "button", class: "link", text: "Vorhandenes Projekt ersetzen", onclick: () => importer(file, true, acceptSkipped) })));
          msg.replaceChildren(note);
        }
      };
      const pick = h("input", { type: "file", accept: ".json,application/json", class: "file-input", id: "project-input",
        onchange: ev => { const f = ev.target.files[0]; ev.target.value = ""; if (f) importer(f); } });
      projectBlock.push(h("h3", { text: "Projekt sichern und mitnehmen" }),
        h("p", { class: "aside-line", text: "Eine Datei mit allen Dateien, Deinem Fortschritt und dem Verlauf. Damit wechselst Du das Gerät oder sicherst Deinen Stand." }),
        h("div", { class: "actions" },
          h("button", { type: "button", class: "btn", text: "Projekt herunterladen", onclick: () => guide.exportProject().catch(e => toast(e.message)) }),
          h("label", { class: "btn", for: "project-input" }, pick, "Projekt laden …")));
    }
    const { berufe, kammern } = profileBlocks(state.info.profiles);
    draw();
    mount(null, h("div", { class: "detail-inner" },
      h("h2", { text: "Deine Dateien" }),
      h("p", { class: "lede", text: "Füge Deinen Projektantrag oder Deine Dokumentation hinzu. Danach prüfst Du sie in den Schritten unter „Weg zur Prüfung“." }),
      drop, msg,
      h("details", { class: "more" }, h("summary", { text: "Text einfügen, zum Beispiel aus Word" }), paste),
      h("h3", { text: "Hinzugefügte Dateien" }), list,
      ...projectBlock,
      ...(backend.aiSettings ? aiAccess(app, () => { if (isOpen()) viewFiles(isOpen); }) : []),
      h("h3", { text: "Wo liegen die Daten?" }),
      h("p", { class: "aside-line", text: "Dateien und Verlauf liegen nur in diesem Browser auf diesem Gerät. Es wird nichts hochgeladen. Der Browser kann den Speicher aber leeren, zum Beispiel nach längerer Pause: Behalte deshalb immer Deine Originaldatei." }),
      h("p", { class: "aside-line" }, wipe),
      h("h3", { text: "Berufsprofile" }), berufe, kammern,
      h("p", { class: "aside-line", text: `Regelstand: abschlussarbeit ${state.info.skill_version || ""}` })));
  }

  // Shares its address with setup/view.js; the backend decides which one is there.
  return { view: "setup", label: backend.texts.setup, sub: backend.texts.setupSub, available: !backend.can.projectFolder, show: isOpen => viewFiles(isOpen) };
}
