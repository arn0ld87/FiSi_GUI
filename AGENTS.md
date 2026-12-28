# AGENTS.md

Entry point for coding agents in this repository. User-facing docs are in German; code, comments and commit messages are in English.

## What this is

FiSi GUI helps German IT trainees with their final IHK project. It is a user interface around the skill `abschlussarbeit`: rule-based checks run locally, AI is optional.

| Path | Content |
|---|---|
| `facharbeit/gui/` | Local Python server, web UI (`fisi_gui/static/`), web build (`build_web.py`) |
| `facharbeit/abschlussarbeit/` | The skill: check scripts, modes, references, templates. Has its own [AGENTS.md](facharbeit/abschlussarbeit/AGENTS.md) |
| `facharbeit/desktop/` | Tauri 2 shell for desktop |
| `facharbeit/probelauf-8021x/` | Fictional sample project, used by tests |
| `verified/` | Proven payback calculation in Rattle |
| `deploy/web/` | Hosting of the web version |

## Read first

- [CONTEXT.md](CONTEXT.md): terms to use in UI, code and docs
- [ARCHITECTURE.md](ARCHITECTURE.md) and [docs/adr](docs/adr/README.md): structure and decisions
- [API.md](API.md): HTTP API and the backend interface
- [CONTRIBUTING.md](CONTRIBUTING.md): workflow, commits, rules
- [docs/TESTING.md](docs/TESTING.md): which tests to run for which change
- [DESIGN.md](DESIGN.md): colours, type, components
- [SECURITY.md](SECURITY.md): data flow and protected assets

## Commands

```bash
python3 facharbeit/gui/tests/test_gui.py            # server tests, fake claude, no cost
python3 facharbeit/gui/build_web.py --serve 8080    # build and preview the web version
python3 facharbeit/gui/fisi-gui.py --project <dir>  # local server; use a copy of the sample project
```

## Rules

- Work on a branch and open a pull request. Never push to `main`.
- The repository is public. Never add real exam documents, personal data or keys, and never use `git add -f`: ignored paths may hold third-party data.
- The local server uses only the Python standard library; the UI has no build step ([ADR 0002](docs/adr/0002-web-core-no-build-own-origin.md)).
- Check scripts must also run in Pyodide: standard library only.
- The UI calls the server through `/api/...` strings. When an endpoint changes, update `server.py`, `static/backend/http.js` and `API.md` together.
- A new view needs its own module and one entry in `static/views.js` ([ADR 0007](docs/adr/0007-fixed-list-of-views.md)).
- Do not edit `facharbeit/abschlussarbeit/commands/` by hand. Change `modes/`, then run `python3 facharbeit/abschlussarbeit/scripts/gen_commands.py`.
- Never write "bestanden" or a similar verdict in UI texts. No finding does not mean passed.
- Pin GitHub Actions to a commit hash and keep workflow permissions at `contents: read`. Only the job `release` in `desktop-release.yml` may write; it builds nothing.
- When updating Pandoc or Typst in `facharbeit/abschlussarbeit/.github/install-export-tools.sh`, change version and checksum together.
- Do not start real AI runs without asking: they cost money. The tests never need them.
