# AGENTS.md

Guidance for coding agents working in this repository. Format: <https://agents.md>.
The detailed working method lives in one place, in the Agent Skills format
(<https://agentskills.io/specification>):

- canonical skill: `skills/gama-documentation/SKILL.md`
- references: `skills/gama-documentation/references/` (writing, screenshots, interface state)
- scripts: `skills/gama-documentation/scripts/`
- discovery pointers (three lines, never edited): `.claude/skills/gama-documentation/SKILL.md` for
  Claude Code, `.goose/skills/gama-documentation/SKILL.md` for goose

Read the canonical skill before changing documentation. The rest of this file is the short version.

## What this repository is

The GitHub wiki of the GAMA platform (`gama-platform/gama.wiki`): Markdown pages published as-is, plus
`resources/images/` for the illustrations. No build step, no test suite, no package manager. A "release"
is a dated label such as `2026-11`; the pages must describe the shipped application, not a development
state. License: GPL-3.0, as GAMA itself.

## Setup

- Any platform for the text work. The capture helpers under `skills/gama-documentation/scripts/` are
  PowerShell and target Windows (Win32 and WinRT APIs).
- Documentation work that shows the interface needs a GAMA installation and a way to drive it
  (accessibility, then a screen capture).
- Link checking against the source needs a checkout of `gama-platform/gama`: pass its path to
  `validatelinks.ps1` through `-Clone`.

## Before committing any page

Run from the repository root. The first four must report zero; the last two are review lists whose
existing entries are accepted.

```
powershell -File skills/gama-documentation/scripts/fence2.ps1          # balanced code fences
powershell -File skills/gama-documentation/scripts/pagelinks.ps1       # links to wiki pages
powershell -File skills/gama-documentation/scripts/imgs.ps1            # referenced images exist
powershell -File skills/gama-documentation/scripts/validatelinks.ps1 -Clone <path-to-gama-checkout>
powershell -File skills/gama-documentation/scripts/audit.ps1           # stale versions, announcements
powershell -File skills/gama-documentation/scripts/sweep2.ps1          # marketing and bold labels
powershell -File skills/gama-documentation/scripts/emoji.ps1           # emoji and astral characters
```

Some reports are expected and acceptable: project names containing "robust", and bold labels inside
blockquote notes. A new kind of report is not.

## Editing rules

- Files are **CRLF, UTF-8 without BOM**. Preserve both. A literal multi-line search often fails on them:
  edit through `scripts/mdedit.ps1`, which refuses to write unless the number of matches is exactly what
  was expected.
- Links between wiki pages are flat: `[Title](PageName)`, folders are not part of the URL. Links into the
  source repository must resolve against the checkout.
- Never edit generated pages by hand: `References/GAMLReferences/Statements.md`, `Operators*`, `BuiltIn*`,
  `DataTypes.md`, `FileTypes.md`, `UnitsAndConstants*`, `Exhaustive-list-of-GAMA-Keywords.md`. Fix the
  generator and say so in the commit message.
- Prose is neutral and descriptive: no announcements about what a section will do, no marketing
  adjectives, no emoji, no bold labels introducing a block, no en dash or em dash in place of a hyphen or
  a minus, no unjustified line breaks.
- Verify before asserting: menu labels, shortcuts, file paths, model names and class names come from the
  checkout, from GAMA's `about`, from `plugin.xml`, or from the running application.

## Commits

- One commit per nature: versions, links, model paths, prose, assets, new page.
- Stage explicit paths. `git add -u <path>` does not stage a new file: after adding an image, check
  `git ls-files <image>` or `git status --porcelain`, otherwise the page points at a file nobody pushed.
