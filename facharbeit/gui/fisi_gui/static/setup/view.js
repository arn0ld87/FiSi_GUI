// "Einrichtung": the project is a folder on this computer (local version).
import { offered } from "../backend/backend.js";
import { field, h, icon, input, notice } from "../ui.js";
import { profileBlocks } from "./profiles.js";

const TOOLS = [
  ["claude", "Claude Code", "Alle Aufgaben „Mit Claude“. Ohne Claude Code kannst Du den Prompt kopieren."],
  ["pandoc", "pandoc", "DOCX, ODT, RTF und HTML lesen; jeder Export."],
  ["typst", "typst", "Export als PDF."],
  ["pdftotext", "pdftotext", "PDF-Dateien mit Textebene prüfen."],
  ["pdfinfo", "pdfinfo", "Antrag und Nachweisblatt in die Abgabe-PDF einbinden."],
  ["mmdc", "mermaid-cli", "Mermaid-Diagramme beim Export zeichnen."],
];

/** @returns {import("../navigation.js").View} */
export function createSetup({ backend, state, mount, reloadProject, renderChrome, claudeStatusLine }) {
  function viewSetup() {
    const info = state.info;
    const path = input("path", { value: info.project_dir, spellcheck: "false" });
    const msg = h("div");
    const submit = h("button", { type: "submit", class: "btn is-primary", text: "Ordner übernehmen" });
    const form = h("form", { class: "form" },
      field("Pfad des Projektordners", path, { wide: true, hint: "Der Ordner mit Deinem Antrag und Deiner Dokumentation. Er darf nicht im Skill-Ordner liegen. Im Finder: Ordner wählen, ⌥⌘C kopiert den Pfad." }),
      h("div", { class: "actions" }, submit), msg);
    form.addEventListener("submit", async ev => {
      ev.preventDefault();
      submit.disabled = true;
      try {
        state.info = offered(await backend.setProject(path.value.trim()), backend.can);
        renderChrome();
        const missing = await reloadProject(msg);
        msg.replaceChildren(notice(`Projektordner: ${state.info.project_dir}`, {
          error: Boolean(missing), sub: missing ? `Laden fehlgeschlagen: ${missing}. Bitte Seite neu laden.` : `${state.files.length} Dokumente gefunden.`,
        }));
      } catch (e) {
        msg.replaceChildren(notice(e.message, { error: true }));
      } finally { submit.disabled = false; }
    });
    const found = { claude: Boolean(info.claude), ...info.tools };
    const env = h("div", { class: "env" }, TOOLS.map(([key, name, what]) =>
      h("div", { class: "env-row", dataset: { found: String(found[key]) } }, icon(found[key] ? "check" : "none"),
        h("span", { class: "env-name", text: name }),
        h("span", { class: "env-what", text: `${found[key] ? "Gefunden." : "Nicht gefunden."} ${what}` }))));
    const { berufe: profiles, kammern } = profileBlocks(info.profiles);
    mount(null, h("div", { class: "detail-inner" },
      h("h2", { text: "Einrichtung" }),
      h("p", { class: "lede", text: "Wo Deine Unterlagen liegen und welche Programme die Oberfläche auf diesem Rechner gefunden hat." }),
      h("h3", { text: "Projektordner" }), form,
      h("h3", { text: "Programme" }), env, claudeStatusLine(),
      h("p", { class: "aside-line", text: "Markdown-Dateien lassen sich ohne jedes dieser Programme prüfen." }),
      h("h3", { text: "Berufsprofile" }), profiles,
      kammern,
      h("h3", { text: "Skill" }),
      h("p", { class: "aside-line", text: `abschlussarbeit ${info.skill_version || ""} · ${info.skill_dir}` })));
  }

  // Shares its address with files/view.js; the backend decides which one is there.
  return { view: "setup", label: backend.texts.setup, sub: backend.texts.setupSub, available: Boolean(backend.can.projectFolder), show: viewSetup };
}
