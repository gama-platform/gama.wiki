---
name: gama-documentation
description: "Maintain the GAMA wiki: verify release-specific facts, write or revise pages, audit links and illustrations, and prepare documentation changes for review. Includes cross-platform Python structural checks and external-link inventories. Use for GAMA wiki work, not general source-code changes."
license: GPL-3.0-only
metadata:
  version: "2.1"
  repository: gama-platform/gama.wiki
---

# Maintain the GAMA documentation

Produce documentation that matches the intended release and that a reader can follow.
The workflow is independent of operating system, agent client and UI automation provider.
Project-specific conventions and dated observations belong in the references.
Portable audit tools require Python 3.10+. The preference source catalogue uses a full JDK 17+;
Git tracking and live network checks are optional.

## Establish the scope

Read the requested pages and inspect the working tree before editing. Preserve concurrent work.
Identify the target release and the code or installed build used as evidence; do not assume that
`main`, the local checkout and the shipped application describe the same version.
Read [the repository conventions](references/repository.md) for wiki paths and generated pages.

## Write and verify

- Base every factual claim on the relevant GAMA source or direct use of the target build. Prefer
  the graphical application for UI behavior and graphical or headless execution for GAML behavior.
  Verify before writing. If evidence is unavailable or conflicting, flag the point as unresolved
  and leave the claim out of the documentation.
- Keep session and tool-use narratives out of every deliverable, including wiki pages, captions,
  audits, handovers, summaries, commit messages and edits to this skill or its references.
  Commit messages describe the change and its purpose. Skill edits state reusable guidance.
- Write documentation for an ordinary GAMA user. Use a neutral, general approach and explain
  what the reader needs to know or do. Use standard settings and reproducible examples.
  Specify a platform, configuration or version when it affects the result.
- When documenting commands from the GAMA Developer Tools Eclipse plugin, state that the GAMA menu,
  dedicated toolbar buttons and wizards require that plugin. Describe them as recommended shortcuts
  where useful, and document the equivalent manual steps when the task can be done without them.
- Read the changed explanation as a reader: purpose, prerequisites, steps, expected result and
  relevant limitations. Use [writing guidance](references/writing.md) for prose and examples.
- For release notes and changelogs, describe what is available in the target release as available
  in that release. Keep each statement focused on its user-visible change and verify that its scope
  covers all related examples, projects or components.
- In incremental tutorials, make each code fence a complete teaching unit: it may be a runnable
  model or a focused excerpt, but close every scope opened in that fence. For excerpts, state which
  declaration they belong to and whether they add to or replace earlier code. Repeat a short enclosing
  declaration when that makes the example easier to follow; never leave a scope open for a later fence
  to close. Link the exact runnable GAMA model when it is available. If the wiki is the only complete
  runnable reference, provide a cumulative listing at the appropriate point in the tutorial.
- For simple conceptual, flow and sequence diagrams, prefer editable inline Mermaid over a raster
  diagram. Use [diagram guidance](references/diagrams.md) for scope, shared styling and rendering checks.
- Update related links, captions and navigation when a page or feature changes. Change generated
  documentation through its generator, not by editing the output.
- For images, use [the screenshot workflow](references/screenshots.md). Check both what the image depicts and whether it supports the text. Do not infer visual quality from OCR or accessibility. A sentence that names a route through the interface (**Support > ...**) counts as an illustration still owed until the menu or dialog is shown open. Capture with the **default settings** of the application unless the maintainer asks otherwise, and reset them first when the machine carries personal ones; the same file gives the reset procedure, the least invasive way to reach a single non-default preference without disturbing the user, and the state to check immediately before shooting. Callouts are optional: use a tightly fitted box only when a control could be hard to locate (for example, near an edge or in a long list), or to trace the parent entry that opens a documented submenu; keep both menus visible and never cover text or controls; leave obvious, centered dialog content unboxed, and draw arrows only when a relationship is not clear from the interface.
- For a documented UI path worth replaying, use [UI scenarios](references/ui-scenarios.md)
  to record actions, assertions, screenshot comparisons and affected wiki pages.
- Inventory external URLs, including remote images, using
  [the external-link workflow](references/external-links.md). A successful HTTP response alone
  does not prove that the content is correct; a restricted or timed-out response is not a dead link.
- When reviewing navigation, use [the page graph tool](references/tools.md#page-link-graph) to check which
  pages are reachable from the sidebar and inspect disconnected components.

For preference keys, labels, categories and flags, use the
[Java source catalogue](references/preferences.md) before reviewing the Preferences page.
Distinguish source declarations from the initialized registry and the visible UI.

For macOS, Linux or Windows, see the [portable tools](references/portable-tools.md) for
image edits, OCR, source-link checks and the native HCU desktop backend.

## Validate and deliver

Run commands from the wiki root; helper paths are relative to that root:

```sh
python skills/gama-documentation/scripts/docs.py check --out tmp/documentation-check.json
python skills/gama-documentation/scripts/docs.py images --out tmp/images.json
python skills/gama-documentation/scripts/sitegraph.py --out tmp/sitegraph.json --mermaid-out tmp/sitegraph.mmd --dot-out tmp/sitegraph.dot
python skills/gama-documentation/scripts/externallinks.py --out tmp/external-links.json
```

Before publication, use `check --tracked` after staging new illustrations and perform explicit
external checks for the affected URLs. See [tool behavior and limits](references/tools.md) for
network checks, reports, source-link verification and legacy tools.
Read the diagnostics. Resolve errors introduced by the change; report existing errors and unresolved
checks rather than treating a pre-existing repository backlog as a reason to rewrite unrelated pages.
A report with no errors is not proof that examples run, anchors resolve or prose is accurate.

Review the diff for unintended changes and preserve encoding and line endings.
State what changed, the evidence and checks used, and remaining limitations. Stage explicit paths
only when asked to prepare a commit; do not commit or push merely because a validator mentions it.

## Editorial judgment

No forbidden-word, emoji or Unicode scanners. Evaluate wording in context and preserve justified
technical terms, quotations and pedagogical explanations. Automated checks verify structural facts;
they do not decide how a sentence should be written.
