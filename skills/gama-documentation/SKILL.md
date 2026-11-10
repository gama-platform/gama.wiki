---
name: gama-documentation
description: Write and update the GAMA wiki documentation (gama-platform/gama.wiki) for a release, and capture the screenshots that illustrate it. Use for any prose, link, menu path, model path or image change in the wiki. Covers the publishable writing rules, the verified GAMA 2026-11 interface state (menus, items, accelerators, view names), the accessibility-driven screenshot workflow, verifying captures without vision through OCR and the accessibility tree, and the validators to run before committing.
license: GPL-3.0-only
compatibility: A checkout of gama-platform/gama somewhere on disk (the link checker takes its path); a GAMA installation to show the interface; PowerShell 5.1 or later on Windows for the capture helpers, which use Win32 and WinRT APIs. The prose and link validators only need a shell and the repository.
metadata:
  author: baptiste lesquoy
  version: "1.0"
  repository: gama-platform/gama.wiki
  spec: https://agentskills.io/specification
allowed-tools: shell write edit tree analyze hybridcomputeruse__AX hybridcomputeruse__GUI
---

# GAMA documentation (wiki)

Two sides, which belong together: **writing** describes the interface as it is, and every **image**
illustrates what the text around it says. A page is finished when both agree with the running
application.

Working context: repository `gama-platform/gama.wiki` (a GitHub wiki: Markdown published as it is, no
build step), one branch per cleanup (for instance `new-version-cleanup`), a release named after its
label (for instance **2026-11**), and a local checkout of `gama-platform/gama` as the source of truth
for names, paths and generators.

## Which reference to load

| The job in front of you | Read |
|---|---|
| prose, wording, links, generated pages, commits | [references/writing.md](references/writing.md) |
| taking, finding or checking a screenshot | [references/screenshots.md](references/screenshots.md) |
| what a menu, item, shortcut or view should say | [references/interface-state.md](references/interface-state.md) |
| running a helper | [scripts/](scripts) |

Load only the one you need. Each script documents its own parameters in a header comment.

## The five rules that survive everything else

1. **Verify before asserting.** Every path, menu label, facet, class name or shortcut comes from the
   `gama-platform/gama` checkout, from GAMA's `about`, from `plugin.xml`, or from the running
   application, before it reaches a sentence. If a release is mentioned, its notes are checked too.
2. **Never publish an image you cannot check.** An agent without vision here must confirm content
   through the accessibility tree (widget `/value`) and OCR (`scripts/ocr.ps1`, `scripts/grid.ps1`),
   never by assumption.
3. **Images follow four criteria**: clear (nothing competing in the frame), natural (default layout,
   default settings), complete (the command and its whole answer), locatable (enough surrounding
   interface to tell where it was taken).
4. **Generated pages are not edited by hand** (`Statements.md`, `Operators*`, `BuiltIn*`, `DataTypes`,
   `FileTypes`, `UnitsAndConstants*`, `Exhaustive-list-of-GAMA-Keywords.md`): fix the generator and say
   so in the commit message.
5. **Commit what the pages reference.** Stage explicit paths; after adding an image, check it is really
   tracked (`git ls-files <image>`). A page must never point at a file that is not in the repository.

Before any push, from the repository root. The four structural checks must report zero:
`scripts/fence2.ps1` (balanced fences), `scripts/pagelinks.ps1` (links to pages), `scripts/imgs.ps1`
(referenced images exist), `scripts/validatelinks.ps1 -Clone <checkout>` (links into the source).
`scripts/audit.ps1` and `scripts/sweep2.ps1` are review lists rather than gates: their current entries
(storytelling phrasings in tutorials, "robust" inside project names, bold labels inside blockquote
notes) are accepted, but a report of a kind not seen before must be examined. `scripts/emoji.ps1`
must be silent. `git status --short` must be clean.

## Portability

The folder follows the open **Agent Skills** format, so the same files serve Claude, goose, Codex and
any other client implementing it: a directory with `SKILL.md` (YAML frontmatter + instructions),
`scripts/` and `references/`, as defined by the specification
(<https://agentskills.io/specification>, source
<https://github.com/anthropics/skills/tree/main/spec>).

- Fields used here: `name` (lowercase, digits, single hyphens, equal to the directory name, 64
  characters max), `description` (1 to 1024 characters, says what and when), `license`,
  `compatibility` (500 characters max), `metadata` (string map), `allowed-tools` (experimental). The
  full table is in the specification.
- Progressive disclosure: this entry file stays short, the details live in `references/`, the code in
  `scripts/` (<https://agentskills.io/specification#progressive-disclosure>; creators' guidance at
  <https://anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills>).
- **This folder is the canonical copy**: `skills/gama-documentation/`. Nothing else holds documentation.
- **Claude Code** discovers project skills in `.claude/skills/<name>/SKILL.md`
  (<https://support.claude.com/en/articles/12512198-creating-custom-skills>,
  <https://docs.claude.com/en/api/skills-guide>): a pointer of three lines lives there. The same holds
  for **goose**, which loads `.goose/skills/`.
- **OpenAI Codex and the coding agents that read it** (Codex, goose, opencode, Zed, Cursor, Gemini CLI,
  Aider, Jules, Copilot, ...): the repository root carries `AGENTS.md` following
  <https://agents.md>, which states the commands an agent must run and points here. `CLAUDE.md` does the
  same for Claude Code's memory file.
- The pointers are meant to stay three lines long, so they never need synchronising. Edit only this
  folder.
