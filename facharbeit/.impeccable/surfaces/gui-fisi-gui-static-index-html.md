---
version: 1
slug: "gui-fisi-gui-static-index-html"
primary_target: "gui/fisi_gui/static/index.html"
related_targets: []
---

# Surface brief: FISI-Oberfläche (gui/fisi_gui/static)

Scope: the whole local web interface of the skill `abschlussarbeit`. Visitor mode: Operate.

Audience and job: exam candidates without terminal experience who prepare application, documentation, submission and oral exam. Task per session: pick the phase, pick a file, run a check or a Claude mode, understand each finding, know what is still open.

Constraints: Python standard library server, no build step, strict CSP (no inline script or style, no remote sources), German copy, works without Claude Code for the local checks. Must not certify: no "passed" state anywhere.

Unresolved: none.

## Direction contract

THESIS: A native-feeling Mac window that guides along the path to the exam and states for every check what was examined and what was not. It refuses the admin-dashboard arrangement of a menu of tools above a raw log.

OWN-WORLD: macOS window conventions (source-list sidebar, unified toolbar, inspector, segmented controls, sheets) in system type; chamber-print dark blue as the one accent for selection and primary actions; neutral window greys; severity colours red, amber, green-grey only on findings. Light and dark follow the system. Signature: the Prüfvermerk, a ruled footer block on every result naming file, profile, rule set, exit meaning and "nicht geprüft".

STORY: The candidate sees five phases, understands which tools belong to the current one, runs a check, reads findings as a list tied to lines, and believes the tool because it never claims more than it checked.

FIRST VIEWPORT: Left sidebar 240 px: five numbered phases, then Vorlagen, Nachschlagen, Verlauf, project folder at the foot. Toolbar: phase title, file picker, primary action. Centre: tools of the phase as a list with one selected, below its form and the result with findings. Right inspector 400 px: file preview with line numbers, finding markers in the gutter.

FORM: user-pinned direction, seed: none (pinned) "Es soll schon nach einer Nativen Mac App aussehen aber auch seriös nach IHK"; window split chosen on the decision page (sidebar variant). Earlier rolls: seed:c52f5d07d6ad5b74.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
