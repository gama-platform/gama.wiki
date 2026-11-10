---
name: gama-documentation
description: Write and update the GAMA wiki documentation (gama-platform/gama.wiki) for a release, and capture the screenshots that illustrate it. Use for any prose, link, menu path, model path or image change in the wiki. Covers the publishable writing rules, the verified GAMA 2026-11 interface state (menus, items, accelerators, view names), the accessibility-driven screenshot workflow on Windows, verifying captures without vision through OCR and the accessibility tree, and the validators to run before committing.
compatibility: Windows with PowerShell 5.1 or later; a GAMA 2026-11 installation (scripts/launchgama3.ps1); an interface driver exposing menus and widgets (Hybrid Computer Use accessibility, or equivalent); WinRT OCR, included in Windows 10 and 11; a local clone of gama-platform/gama in tmp/gama for link and model path validation.
metadata:
  author: baptiste lesquoy
  version: "1.0"
  repository: gama-platform/gama.wiki
  spec: https://agentskills.io/specification
  license: unspecified, the repository carries no LICENSE file, ask the maintainer before redistributing
allowed-tools: shell write edit tree analyze hybridcomputeruse__AX hybridcomputeruse__GUI
---

# GAMA documentation (wiki)

Two sides, which belong together: **writing** describes the interface as it is, and every **image**
illustrates what the text around it says. A page is finished when both agree with the running
application.

Working context: repository `gama-platform/gama.wiki`, one branch per cleanup (for instance
`new-version-cleanup`), a release named after its label (for instance **2026-11**), and a local clone
of `gama-platform/gama` used as source of truth (here `tmp/gama`, never versioned).

## Which reference to load

| The job in front of you | Read |
|---|---|
| prose, wording, links, generated pages, commits | [references/writing.md](references/writing.md) |
| taking, finding or checking a screenshot | [references/screenshots.md](references/screenshots.md) |
| what a menu, item, shortcut or view should say | [references/interface-state.md](references/interface-state.md) |
| running a helper | [scripts/](scripts) |

Load only the one you need. The scripts are self-documented; `scripts/mdedit.ps1 -h` style help is in
each header comment.

## The five rules that survive everything else

1. **Verify before asserting.** Every path, menu label, facet, class name or shortcut goes through
   `tmp/gama`, `about`, `plugin.xml`, or the running application before it reaches a sentence. If a
   release is mentioned, its notes are checked too.
2. **Never publish an image you cannot check.** The model has no eyes here: confirm content through the
   accessibility tree (`/value`) and OCR (`scripts/ocr.ps1`, `scripts/grid.ps1`), not by assumption.
3. **Images follow four criteria**: clear (nothing competing in the frame), natural (default layout,
   default settings), complete (command and its whole answer), locatable (the interface context that
   tells where it was taken).
4. **Generated pages are not edited by hand** (`Statements.md`, `Operators*`, `BuiltIn*`, `DataTypes`,
   `FileTypes`, `UnitsAndConstants*`, `Exhaustive-list-of-GAMA-Keywords.md`): fix the generator and say
   so in the commit message.
5. **`tmp/` is never committed** (excluded through `.git/info/exclude`); stage explicit paths, and
   remember that `git add -u` silently skips a brand new image, leaving the page pointing at a file that
   is not in the repository.

Before any push: `scripts/fence2.ps1`, `scripts/pagelinks.ps1`, `scripts/imgs.ps1`,
`scripts/validatelinks.ps1`, `scripts/audit.ps1`, `scripts/sweep2.ps1`, `scripts/emoji.ps1` at zero, and
`git status --short` clean.

## Portability

This skill follows the open **Agent Skills** format, so the same folder works for Claude, goose, Codex
and any other client implementing it: a directory holding `SKILL.md` (YAML frontmatter + instructions),
`scripts/` and `references/`, as defined by the specification
(<https://agentskills.io/specification>, source
<https://github.com/anthropics/skills/tree/main/spec>).

- Field rules respected here: `name` (lowercase, digits and single hyphens, equal to the directory name,
  64 characters max), `description` (1 to 1024 characters, says what and when), optional `compatibility`
  (500 characters max), `metadata` (string map), `allowed-tools` (experimental). See
  <https://agentskills.io/specification> for the full table.
- Progressive disclosure: this entry file stays short, details live in `references/`, code in `scripts/`
  (<https://agentskills.io/specification#progressive-disclosure>, and the creators' guidance at
  <https://anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills>).
- **Claude / Claude Code**: skills are discovered in `.claude/skills/<name>/SKILL.md` for a project, in
  `~/.claude/skills/` for a user, or through the plugin marketplace described in
  <https://github.com/anthropics/skills>. A thin pointer lives at
  `.claude/skills/gama-documentation/SKILL.md`; the canonical text stays here. Background:
  <https://support.claude.com/en/articles/12512198-creating-custom-skills> and
  <https://docs.claude.com/en/api/skills-guide>.
- **OpenAI Codex, and the coding agents that read it** (Codex, goose, opencode, Zed, Cursor, Gemini CLI,
  Aider, Jules, Copilot, ...): the repository root carries an `AGENTS.md` following
  <https://agents.md>, which points here and states the commands an agent must run. Claude Code's
  equivalent memory file, `CLAUDE.md`, points to the same place.
- Keep the canonical copy in `.goose/skills/gama-documentation/` (that is where goose loads it) and edit
  only that one: `AGENTS.md`, `CLAUDE.md` and the `.claude/skills/` pointer are meant to stay short
  enough that they never need synchronising.
