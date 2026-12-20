// Which file the top bar preselects when a phase opens. Pure, so Node can test it.
const ROLE_OF_PHASE = { antrag: "antrag", doku: "doku", pruefen: "doku", abgabe: "doku" };

/**
 * @param {{phase: string, rollen: {antrag?: string, doku?: string}, files: string[], manual: boolean}} args
 *   manual: the user picked a file by hand since the phase opened
 * @returns {string|null} path to select, or null to leave the selection as it is
 */
export function fileForPhase({ phase, rollen, files, manual }) {
  if (manual) return null;
  const role = ROLE_OF_PHASE[phase];
  const file = role ? rollen?.[role] : "";
  return file && files.includes(file) ? file : null;
}
