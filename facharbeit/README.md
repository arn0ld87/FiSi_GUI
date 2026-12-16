# facharbeit

Arbeitsverzeichnis rund um den Claude-Skill `abschlussarbeit`. Der Skill begleitet FISI-Prüflinge (Fachinformatiker/-in Systemintegration, IHK zu Leipzig) bei Projektantrag, Projektdokumentation, Präsentation und Fachgespräch. Hier liegen der Skill selbst, seine Audits und Pläne sowie die Projektunterlagen, an denen er erprobt wird.

Das Repo ist privat. Es enthält Prüfungsunterlagen Dritter mit personenbezogenen Daten und Netzdetails und darf nicht veröffentlicht werden.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `abschlussarbeit/` | Der Skill: `SKILL.md`, `commands/` (die `/fisi-*`-Befehle), `references/`, `scripts/`, `templates/`, `tests/`, `evals/`. Git-Submodul, siehe unten. |
| `SKILL-AUDIT.md` | Audit des Skills in Version 1.2.0. |
| `REDTEAM-BEFUNDE.md` | Befunde zweier unabhängiger Prüfer zu Skripten und Regeltexten. |
| `IMPLEMENTATION-PLAN.md` | Wellenplan von 1.2.0 nach 2.0.0 mit dem aktuellen Stand und den offenen Entscheidungen. |
| `Projekt/` | Übungsprojekt Hyper-V: Projektantrag, Projektakte, Nutzwertanalyse, Messprotokolle, Netzkarte und der PDF-Bau unter `Projekt/bfwtest/pdf/`. |
| `max hähnel/` | Fremde Projektdokumentation (UltraFOCUS-Server), der Arbeitsstand liegt in `ueberarbeitung/`. |
| `pdf-abgabe/` | LaTeX-Projekt für die Abgabefassung: `hauptdokument.tex`, Kunden- und Administratordokumentation, `latexmkrc`, Prüfprotokolle. Hat eine eigene `README.md`. |
| `pruefbericht-antraege/` | Prüfbericht und Kurzfassung zu den beiden Beispielanträgen, als LaTeX und PDF. |
| `research/` | Rohmaterial der IHK-Recherche. |
| `Prompt-*.md`, `Pruefprompt-*.md` | Wiederverwendbare Arbeitsaufträge für Prüfung, Layout und PDF-Abgabe. |
| `Pruefbericht-Max2.md`, `Ergaenzung-Sprachpruefung-Max2.md` | Prüfberichte zu einer früheren Fassung der fremden Dokumentation. |
| `Projektantrag_Bsp*.pdf`, `3. Checkliste_…docx`, `punkte.pdf` | Beispielanträge und die Prüfer-Checkliste der IHK zu Leipzig als Referenz. |
| `*.zip` | Paketstände des Skills. |
| `skills/`, `skills-lock.json` | Zusätzliche Wissenschafts-Skills aus `KalarisLabs/research-agent-skills`; `skills-lock.json` hält Quelle und Commit fest. |
| `.agents/`, `.claude/`, `.roo/`, `.minimax/`, `.hermes/` | Dieselben Skills, installiert für die jeweiligen Agenten. |
| `.mcp.json`, `.mcp-servers/` | Projektlokale MCP-Server `typst-mcp` und `beautiful-pdf`. |
| `../docs/agents/` | Konfiguration für die Engineering-Skills (im Repo-Root), siehe unten. |

## Der Skill `abschlussarbeit`

`abschlussarbeit/` ist ein Git-Submodul mit eigener Historie, `README.md` und `CHANGELOG.md`. Sein Remote ist das private Repo `arn0ld87/abschlussarbeit-skill`; dieses Repo hält nur den Commit-Zeiger fest. Nach einem frischen Klon holt dieser Befehl den Skill:

```bash
git submodule update --init
```

Wer den Skill ändert, committet und pusht zuerst im Submodul und danach hier den neuen Zeiger.

Die installierte Fassung unter `~/.claude/skills/abschlussarbeit` ist ein Symlink auf diesen Ordner. Änderungen dort sind sofort live. Pflege, Tests und Paketbau beschreibt `abschlussarbeit/README.md`.

Die Befehle:

| Befehl | Zweck |
|---|---|
| `/fisi-plan` | Projekt und Dokument planen |
| `/fisi-write` | Beim Schreiben helfen |
| `/fisi-ihk` | Gegen die Vorgaben der IHK zu Leipzig prüfen |
| `/fisi-techcheck` | Fachlich-technisch prüfen |
| `/fisi-review` | Gesamtprüfung mit Kriterien und Schweregraden |
| `/fisi-redteam` | Widersprüche und Schwächen suchen |
| `/fisi-sources` | Quellen prüfen |
| `/fisi-fachgespraech` | Fachgespräch üben |
| `/fisi-export` | Exportieren |

Für alle Befehle gilt der Grundsatz des Skills: nichts erfinden. Fehlende Messwerte, Belege oder Vorgaben werden als Platzhalter markiert, und der Prüfling bleibt Autor.

## Arbeiten im Repo

- Issues liegen in GitHub Issues von `arn0ld87/FiSi_GUI` (öffentlich: keine Prüflingsdaten in Issues). Die Triage nutzt die Labels `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human` und `wontfix`.
- Die Regeln dazu stehen im Repo-Root in `docs/agents/issue-tracker.md`, `docs/agents/triage-labels.md` und `docs/agents/domain.md`. Das `CLAUDE.md` im Root verweist darauf.
- Ein `GLOSSARY.md` und `docs/adr/` gibt es noch nicht. Sie entstehen, sobald Begriffe oder Architekturentscheidungen festzuhalten sind.
- Änderungen laufen über Branch und Pull Request, nicht direkt auf `main`.
- Originaldateien von Prüflingen bleiben unverändert. Überarbeitungen liegen in eigenen Ordnern daneben.
