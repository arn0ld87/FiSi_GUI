// The fixed list of views (ADR 0007). A new view needs its own module, one import and one line here; app.js stays as it is.
import { createAntrag } from "./antrag/view.js";
import { createCalc } from "./calc/view.js";
import { createEditor } from "./editor/view.js";
import { createFiles } from "./files/view.js";
import { createLibrary, createTemplates } from "./library/view.js";
import { createSetup } from "./setup/view.js";

/**
 * The views this backend offers, in the order of the sidebar.
 * @param {Object} app     backend, state and actions of app.js; guide (null without one) and historyView already exist there
 * @returns {import("./navigation.js").View[]}
 */
export function createViews(app) {
  return [
    app.guide?.planView,
    createAntrag(app),
    createEditor(app),
    createCalc(app),
    createTemplates(app),
    createLibrary(app),
    app.historyView,
    createFiles(app),
    createSetup(app),
  ].filter(v => v && v.available !== false);
}
