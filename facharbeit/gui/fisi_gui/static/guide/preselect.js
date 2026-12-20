// Which file the top bar preselects when a phase opens. Pure, so Node can test it.
const ROLE_OF_PHASE = { antrag: "antrag", doku: "doku", pruefen: "doku", abgabe: "doku" };

/**
 * @param {{phase: string, rollen: {antrag?: string, doku?: string}, files: string[], manual: boolean, auto?: boolean}} args
 *   manual: the user picked a file by hand since the phase opened
 *   auto: the current selection was preselected by an earlier phase, not picked by hand
 * @returns {string|null} path to select ("" clears the selection), or null to leave it as it is
 */
export function fileForPhase({ phase, rollen, files, manual, auto = false }) {
  if (manual) return null;
  const role = ROLE_OF_PHASE[phase];
  if (!role) return null;
  const file = rollen?.[role];
  if (file && files.includes(file)) return file;
  // The documentation preselected elsewhere must not be checked as the application (or the other way round).
  return auto ? "" : null;
}
