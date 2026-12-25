// The converted Markdown is the file saved and backed up, not the import dialog.
// Carry the converter's limitations with it as a bounded, machine-readable comment.
export function withConversionNotes(text, notes) {
  const marker = /^<!-- fisi:umgewandelt (?:PDF|DOCX) -->\r?\n/.exec(text);
  if (!marker || !Array.isArray(notes) || !notes.length) return text;
  const json = JSON.stringify(notes.filter(n => typeof n === "string").slice(0, 20).map(n => n.slice(0, 400)))
    .replaceAll("-", "\\u002d");
  return marker[0] + "<!-- fisi:konvertierung " + json + " -->\n" + text.slice(marker[0].length);
}
