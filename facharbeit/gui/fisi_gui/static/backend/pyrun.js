// Starts Pyodide and hands one check after the other to fisi_gui/webrun.py.
// Used by the worker and by the Node test, so both run the same code.

/**
 * @param {Function} loadPyodide
 * @param {string} indexURL  folder with the Pyodide files
 * @param {ArrayBuffer|Uint8Array} archive  skill/python.zip
 * @returns {Promise<(request: {action: string, params: Object, files: Object<string,string>}) => {entry?: Object, error?: string}>}
 */
export async function startPython(loadPyodide, indexURL, archive) {
  const py = await loadPyodide({ indexURL });
  py.unpackArchive(archive, "zip", { extractDir: "/app" });
  py.runPython("import sys; sys.path.insert(0, '/app'); sys.executable = 'python3'");
  const runJson = py.pyimport("fisi_gui.webrun").run_json;
  return request => JSON.parse(runJson(JSON.stringify({ skill_dir: "/app/skill", project_dir: "/projekt", ...request })));
}
