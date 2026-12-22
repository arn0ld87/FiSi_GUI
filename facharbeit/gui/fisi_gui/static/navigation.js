// Which view is open, and who may still draw into it. Knows no view by name and does not touch the page itself.

/**
 * @typedef {Object} View
 * @property {string} view                          key, also the address: ?view=<key>
 * @property {string} label                         heading and sidebar entry
 * @property {string} sub                           line below the heading
 * @property {string} [icon]
 * @property {"phases"|"material"} [place]          group in the sidebar; without it the view has no entry there
 * @property {boolean} [available]                  false: this backend does not offer the view
 * @property {(isOpen: () => boolean) => unknown} show   draws the view. After every wait it asks isOpen() before it draws again.
 * @property {{ key: string }} [phase]              set for the pages of a phase only
 * @property {() => Promise<boolean>} [leave]       runs before another view opens. False: the view stays open.
 */

/**
 * @param {Object} o
 * @param {(view: string) => View} o.find           the view for a key; unknown keys lead to a fallback
 * @param {(target: View, isOpen: () => boolean) => void} o.enter   shows the target
 */
export function createNavigation({ find, enter }) {
  let current = null;
  let request = 0;   // the newest request to change the view: a click that a newer one has overtaken does nothing any more
  let shown = 0;     // the newest drawing: an older one must not draw into the page any more

  function open(target) {
    const mine = ++shown;
    current = target;
    enter(target, () => mine === shown);
  }

  function go(view) {
    const mine = ++request;
    const target = find(view);
    if (current?.leave && target.view !== current.view) {
      current.leave().then(ok => { if (ok && mine === request) open(target); });
      return;
    }
    open(target);
  }

  /** Draws the open view again without leaving it. */
  const redraw = () => open(find(current.view));

  return { go, redraw };
}
