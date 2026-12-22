// The fixed list of views (ADR 0007). A new view needs its own module, one import and one line here; app.js stays as it is.
import { createAntrag } from "./antrag/view.js";
import { createCalc } from "./calc/view.js";
import { createEditor } from "./editor/view.js";

/**
 * The views this backend offers, in the order of the sidebar.
 * @param {Object} app     backend, state and actions of app.js
 * @param {Object} parts   the guide's view (null without a guide) and the views that still live in app.js
 * @returns {import("./navigation.js").View[]}
 */
export function createViews(app, { plan, own }) {
  return [
    plan,
    createAntrag(app),
    createEditor(app),
    createCalc(app),
    ...own,
  ].filter(v => v && v.available !== false);
}
