"""Build the offline WKWebView frontend separately from the public web app."""
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
GUI = ROOT / "gui"
OUT = GUI / "build" / "ios"


def main():
    subprocess.run([sys.executable, GUI / "build_web.py", "--out", OUT], check=True)
    index = OUT / "index.html"
    html = index.read_text().replace("</head>", '<meta name="fisi-offline" content="true">\n</head>')
    html = html.replace("connect-src 'self' https:", "connect-src 'self'")
    html = html.replace("KI-Funktionen folgen.", "Offline-Version ohne KI.")
    if os.environ.get("FISI_IOS_PROBE") == "1":
        sys.path.insert(0, str(GUI))
        from fisi_gui import runner
        project = ROOT / "probelauf-8021x"
        file = "projektantrag.md"
        params = {"file": file}
        result = runner.run_script(ROOT / "abschlussarbeit", project, "check_antrag", params)
        expected = runner.history_entry(result, params)["result"]["report"]
        request = dict(action="check_antrag", params=params, files={file: (project / file).read_text()})
        data = json.dumps(dict(request=request, expected=expected))
        probe = Path(__file__).with_name("probe.js").read_text()
        (OUT / "probe.js").write_text(f"const fixture = {data};\n" + probe)
        html = html.replace('src="app.js"', 'src="probe.js"')
    index.write_text(html)


if __name__ == "__main__":
    main()
