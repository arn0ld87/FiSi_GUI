# Contributing / Mitmachen

Contributions are welcome in German or English. The skill content itself stays German, because the exam is German.

Beiträge sind auf Deutsch oder Englisch willkommen. Die Inhalte des Skills bleiben deutsch.

## The most useful contribution: a chamber profile

Each IHK publishes its own leaflets on page limits, deadlines and formal requirements, some also a grading rubric. Covered today: IHK Leipzig and the 16 chambers with the most FISI candidates, for Systems Integration only. Dates go stale and other specialisations are missing, so corrections help as much as new chambers. To add yours, follow `profiles/README.md`. In short:

1. Use publicly available documents of the chamber only. Record URL and retrieval date in the section “Quellen” of `references/kammer-<key>.md`.
2. Do not commit the chamber's documents themselves. Commit your own extract with citations.
3. Give every requirement a source and a status (V, V (soll), P, E, A, NV). No source means NV.
4. If the chamber publishes a rubric for the documentation, add the section “Bewertungsraster Dokumentation”. Read the weights in the chamber's own document for Systems Integration, never in a summary, and do not copy the wording of its grade levels.
5. Add the chamber to `profiles/profile.json` and run the tests.

## Rules that apply to every change

- **Nothing is invented.** No made-up requirements, numbers, sources or examiner practice. The examples in `examples/` are fictional and labelled as such.
- **No real personal or company data** in fixtures, examples or test runs. No secrets, no private file paths.
- **One place per fact.** Chamber and regulation values live in `references/ihk-anforderungen.md` (Leipzig), `references/kammer-<key>.md` (other chambers) and `profiles/profile.json`, mode workflows in `modes/`. `commands/` is generated: run `python3 scripts/gen_commands.py`, never edit by hand.
- **Scripts use the Python standard library only**, make no network calls and keep the exit-code contract (0 no finding, 1 finding, 2 nothing checked).
- **A bug fix comes with a regression test** in `tests/test_scripts.py`, including a counter-example that must not trigger.

## Before you open a pull request

```bash
python3 tests/test_scripts.py
python3 scripts/gen_commands.py --check
shellcheck scripts/*.sh .github/bundle/*.sh
```

CI runs the same checks plus a red-team suite. It rejects invisible Unicode characters, instructions hidden in HTML comments, secrets, private paths and unpinned GitHub Actions. If it flags your change, that is the reason.

Add an entry to `CHANGELOG.md`. Commit messages follow Conventional Commits (`fix(check_antrag): …`).

## Reporting a problem

- A wrong or outdated exam requirement: open an issue with the source (URL, date) that shows the correct value.
- A security problem in the scripts or workflows: please use GitHub's private vulnerability reporting on this repository instead of a public issue.
