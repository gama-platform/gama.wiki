# CLAUDE.md

Agent tooling, not documentation. See [AGENTS.md](AGENTS.md) for the short version of the rules, and the
canonical skill:

- `.goose/skills/gama-documentation/SKILL.md` (entry point, Agent Skills format:
  <https://agentskills.io/specification>)
- `.goose/skills/gama-documentation/references/` (writing, screenshots, verified interface state)
- `.goose/skills/gama-documentation/scripts/` (validators and capture helpers)

Claude Code also discovers the skill through the pointer at
`.claude/skills/gama-documentation/SKILL.md`.

Before editing any page: read the skill, then follow its verification and validator rules. `tmp/` is a
scratch directory and must never be committed.
