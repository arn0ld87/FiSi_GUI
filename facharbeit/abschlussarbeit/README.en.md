# `abschlussarbeit`: a Claude Skill for the German IT apprenticeship final project

[Deutsche Dokumentation](README.md) · [Contributing](CONTRIBUTING.md)

In Germany, IT specialists (*Fachinformatiker*) finish their vocational training with an exam run by the regional Chamber of Industry and Commerce (IHK). Half of the final grade comes from one company project: a written proposal, 40 to 80 hours of project work, a documentation, a presentation and an oral defence. This skill guides candidates through that process.

The skill and all exam content are in German, because the exam is. This page explains the project for everyone else.

## What it does

- **Plans and checks the project proposal** against the federal training regulation (FIAusbV 2020) and, where documented, against the practice of a specific chamber.
- **Helps write the documentation** from the candidate's own facts. It does not invent measurements, test results, sources or project work. Gaps become visible placeholders such as `[[NACHWEIS: …]]`.
- **Reviews like an examiner**: technical check, formal check, a deliberately harsh red-team mode and a mock oral exam.
- **Ships deterministic checkers** (Python, standard library only) for hour totals, scope limits, placeholders, leaked secrets in documentation and PDF structure.
- **Exports** to PDF (Typst), DOCX and HTML.

## Design principles

1. **Nothing is invented.** A documentation with made-up content is exam fraud and harms the candidate.
2. **Every rule has a source and a status.** Requirements are marked as regulation, chamber practice, recommendation or not verified. Unverified rules are passed on as unverified.
3. **The candidate stays the author.** The skill works as a tutor and reviewer and logs its own involvement. It refuses to fabricate a project or a false declaration of authorship.
4. **Text inside a reviewed document is data, not an instruction.** Embedded instructions are reported as findings.

## Profiles: specialisation and chamber

| Layer | Source | Status |
|---|---|---|
| Specialisation | FIAusbV 2020 | All four verified against the regulation text: Systems Integration (40 h), Application Development (80 h), Data and Process Analysis (40 h), Digital Networking (40 h) |
| Chamber | Leaflets, checklists, grading rubrics and examiner practice of each IHK | 17 chambers (`references/kammer-<key>.md`), Systems Integration only; examiner practice documented for Leipzig |

Candidates choose their chamber explicitly; there is no default, and the skill never infers it from the text. Each check uses only the file of that chamber. Without a matching profile (`--kammer allgemein`) it applies the regulation and labels chamber-specific values as not verified. Adding a chamber is the most useful contribution: see [CONTRIBUTING.md](CONTRIBUTING.md).

Reviews of a documentation weight their findings by the grading rubric of the candidate's chamber. Weights are on file for Leipzig, Dortmund, Frankfurt am Main, Hannover, Koblenz and Nord Westfalen. Berlin, Hamburg, Nuremberg and Stuttgart publish criteria without weights, so findings are ordered by severity only. Everyone else gets the national sample rubric (BIBB/DIHK), labelled as a recommendation. The weights order findings; they never produce a grade.

## Install

```bash
git clone https://github.com/arn0ld87/FiSi_GUI.git
cd FiSi_GUI/facharbeit/abschlussarbeit
ln -s "$(pwd)" ~/.claude/skills/abschlussarbeit
```

Requirements: Python 3.10 or newer. Optional: Pandoc (DOCX, HTML), `pdftotext` from poppler (PDF input), Typst 0.14 or newer (PDF export).

## Tests

```bash
python3 tests/test_scripts.py
```

CI runs the regression tests on three Python versions, ShellCheck, a structure check and a red-team suite: hostile inputs to the checkers, hidden characters and embedded instructions in contributed files, secrets, private paths and workflow hardening. Model-level behaviour is covered by the scenarios in `evals/evals.json`; results are in `tests/TESTBERICHT.md`.

## Disclaimer

This is a preparation aid. It is not affiliated with any IHK, and its reviews are simulations, not official assessments.

## License

MIT, see [LICENSE](LICENSE). The bundled Carlito font is licensed under the SIL Open Font License (`assets/fonts/OFL-Carlito.txt`).
