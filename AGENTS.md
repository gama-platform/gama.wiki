# AGENTS.md

Guidance for coding agents working in this repository. Format: <https://agents.md>.
The detailed working method lives in a skill, in the Agent Skills format
(<https://agentskills.io/specification>):

- canonical skill: `.goose/skills/gama-documentation/SKILL.md`
- references: `.goose/skills/gama-documentation/references/` (writing, screenshots, interface state)
- scripts: `.goose/skills/gama-documentation/scripts/`
- Claude Code discovery pointer: `.claude/skills/gama-documentation/SKILL.md`

Read the canonical skill before changing documentation. The rest of this file is the short version.

## What this repository is

The GitHub wiki of the GAMA platform (`gama-platform/gama.wiki`): Markdown pages published as-is, plus
`resources/images/` for the illustrations. No build step, no test suite, no package manager. A "release"
is a dated label such as `2026-11`; the pages must describe the shipped application, not a development
state.

## Setup

- Windows, PowerShell 5.1 or later. The helpers in `scripts/` are `.ps1`.
- `tmp/` at the repository root is a scratch area (a clone of `gama-platform/gama`, screenshots,
  one-off scripts). It is excluded through `.git/info/exclude` and must never be committed.
- Documentation work that shows the interface needs a GAMA installation and a way to drive it
  (`scripts/launchgama3.ps1`, then accessibility).

## Before committing any page

Run from the repository root; each must report zero.

```
powershell -File .goose/skills/gama-documentation/scripts/fence2.ps1          # balanced code fences
powershell -File .goose/skills/gama-documentation/scripts/pagelinks.ps1       # links to wiki pages
powershell -File .goose/skills/gama-documentation/scripts/imgs.ps1            # referenced images exist
powershell -File .goose/skills/gama-documentation/scripts/validatelinks.ps1   # links into gama-platform/gama
powershell -File .goose/skills/gama-documentation/scripts/audit.ps1           # stale versions, announcements
powershell -File .goose/skills/gama-documentation/scripts/sweep2.ps1          # marketing and bold labels
powershell -File .goose/skills/gama-documentation/scripts/emoji.ps1           # emoji and astral characters
```

Some known reports are acceptable (project names containing "robust", blockquote labels); a new kind of
report is not.

## Editing rules

- Files are **CRLF, UTF-8 without BOM**. Preserve both. A literal multi-line search often fails on them:
  edit through `scripts/mdedit.ps1` (refuses to write unless the match count is exactly as expected).
- Links between wiki pages are flat: `[Title](PageName)`, folders are not part of the URL. Links into the
  source repository must resolve against the local clone.
- Never edit generated pages by hand: `References/GAMLReferences/Statements.md`, `Operators*`, `BuiltIn*`,
  `DataTypes.md`, `FileTypes.md`, `UnitsAndConstants*`, `Exhaustive-list-of-GAMA-Keywords.md`. Fix the
  generator and say so in the commit message.
- Prose is neutral and descriptive: no announcements ("in this section we will see"), no marketing
  ("powerful", "seamless"), no emoji, no bold labels ("**Key features**"), no en dash or em dash in place
  of a hyphen or minus, no unjustified line breaks.
- Verify before asserting: menu labels, shortcuts, file paths, model names and class names come from the
  clone, from GAMA's `about`, from `plugin.xml`, or from the running application.

## Commits

- One commit per nature: versions, links, model paths, prose, assets, new page.
- Stage explicit paths. `git add -A` is forbidden (it would add `tmp/`). Note that `git add -u <path>`
  does not stage a new file: after adding an image, check `git ls-files <image>` or `git status --porcelain`.
- Do not push `tmp/`, nor a page pointing at an image that is not in the repository.
