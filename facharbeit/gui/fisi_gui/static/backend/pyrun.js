// Starts Pyodide and hands one check after the other to fisi_gui/webrun.py.
// Used by the worker and by the Node test, so both run the same code.

/**
 * @param {Function} loadPyodide
 * @param {string} indexURL  folder with the Pyodide files
 * @param {ArrayBuffer|Uint8Array} archive  skill/python.zip
 * @returns {Promise<(request: {action: string, params: Object, files: Object<string,string>}|{convert: "docx", data: ArrayBuffer}) => {entry?: Object, text?: string, notes?: string[], error?: string}>}
 */
export async function startPython(loadPyodide, indexURL, archive) {
  const py = await loadPyodide({ indexURL });
  py.unpackArchive(archive, "zip", { extractDir: "/app" });
  py.runPython("import sys; sys.path.insert(0, '/app'); sys.executable = 'python3'");
  const webrun = py.pyimport("fisi_gui.webrun");
  return request => (request.convert
    ? JSON.parse(webrun.convert_json(JSON.stringify({ convert: request.convert, data: toBase64(request.data) })))
    : JSON.parse(webrun.run_json(JSON.stringify({ skill_dir: "/app/skill", project_dir: "/projekt", ...request }))));
}

/** Bytes to base64 without Node's Buffer, so the worker and the test share it. */
function toBase64(data) {
  const bytes = data instanceof Uint8Array ? data : new Uint8Array(data);
  let bin = "";
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode(...bytes.subarray(i, i + 0x8000));
  return btoa(bin);
}
