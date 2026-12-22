// Professions and chambers of the skill as page blocks, for both views under ?view=setup.
import { h } from "../ui.js";

export function profileBlocks(p) {
  return {
    berufe: h("table", { class: "sheet-table" },
      h("thead", {}, h("tr", {}, h("th", { text: "Beruf" }), h("th", { text: "Fachrichtung" }), h("th", { class: "num", text: "Projektrahmen" }), h("th", { text: "Fundstelle" }))),
      h("tbody", {}, p.berufe.map(b => h("tr", {}, h("td", { text: b.kurz }), h("td", { text: b.name.replace(/^Fachinformatiker\/-in Fachrichtung /, "") }),
        h("td", { class: "num", text: b.max_stunden ? `höchstens ${b.max_stunden} h` : "" }), h("td", { text: b.fundstelle }))))),
    kammern: h("div", { class: "form" }, p.kammern.map(k => h("p", { class: "aside-line" }, h("strong", { text: `${k.name}: ` }), k.hinweis))),
  };
}
