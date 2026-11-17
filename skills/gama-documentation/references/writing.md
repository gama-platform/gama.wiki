# Writing and reviewing documentation

Use precise, direct language and terminology consistent with the application. Explain behavior and
reader actions with enough context to reproduce the result. Prefer a concrete explanation over
promotional adjectives or announcements about what a section will teach.
These are editorial principles, not forbidden-word rules: keep wording that serves the explanation.
Do not scan vocabulary, punctuation, emoji or Unicode to generate mandatory rewrites.

## Review the reader's task

Write documentation for an ordinary GAMA user. Use neutral wording and explain what the reader
needs to know or do. Describe a reproducible procedure, its result and the relevant conditions.
Use standard settings and portable examples. Mention platform, version or configuration
differences when they affect the result. Keep personal paths, workspaces and settings out of
general guidance.

Omit session and tool-use narratives from every deliverable, including commit messages and
edits to the skill. In commits, describe the change and why it matters. In the skill and its
references, write reusable guidance. In an audit or handover, record the finding, evidence and
open question directly.

For instructions, identify the starting state, prerequisites, actions and expected result.
For reference material, explain the concept, accepted values or inputs, behavior and limitations.
Use examples appropriate to the intended audience; do not force every page into a tutorial template.
Keep warnings and exceptions when they help the reader make a decision.

In incremental tutorials, make each code fence a complete teaching unit. It may be a runnable model
or a focused excerpt, but close every scope opened in the same fence. For excerpts, say which
declaration they belong to and whether they add to or replace earlier code. Repeat a short enclosing
declaration when that makes the example easier to follow; never leave a scope open for a later fence
to close. Link to the exact runnable GAMA model when one is available. If the wiki is the only
complete runnable reference, provide a cumulative listing at the appropriate point in the tutorial.

## Technical evidence

Ground every factual statement in the target GAMA source or in direct observation of the target
build. Recheck details and claims against current evidence before using them. Prefer direct
verification in the graphical interface for UI behavior and execution in graphical or headless
mode for model behavior. Record the build and observed result, or the source ref and relevant
file or symbol. Leave unsupported claims out and record the question as unresolved.

Check model paths and examples against the target release's library or source. Distinguish an
example found in source from one actually validated or executed. When possible, run a changed GAML
example through the available validator/application and inspect its result. If that is unavailable,
report that execution was not verified rather than silently claiming the example works.
Verify facets, keywords and operators through annotations, validators, generated references or
working models. Verify UI names and shortcuts in the relevant platform/build; shortcuts can differ
between systems. Check source-linked claims against the Git ref in the URL, not only a local path.

## Release and consistency

Use one explicit target release for current behavior. Keep historical versions when they explain
migration or provenance. Do not turn a development observation into a statement about a shipped
release. When changing behavior descriptions, inspect related pages, navigation, examples and image
captions for contradictions. Preserve useful history rather than globally replacing version strings.

For release notes and changelogs, describe changes that ship with the target release as available in
that release; do not present them as forthcoming. Focus on what users can do or observe, and omit
technical explanations that do not help them understand the change. Check whether a statement applies
to a group of related examples, projects or components before attributing it to only one member.

## Links and media

Follow [repository conventions](repository.md) for local wiki URLs and generated pages, and
[external links](external-links.md) for HTTP(S) inventories and checks. Prefer repository-hosted
illustrations when reuse is appropriate; inventory and verify remote media while it remains remote.
Do not download or rewrite external links automatically. Verify image content and media type before
mirroring. Missing illustrations can use a concrete `SCREENSHOT NEEDED` comment explaining the
required capture and intended path; a placeholder is unfinished work, not a valid illustration.
Use [diagram guidance](diagrams.md) to choose between Mermaid, screenshots and other illustrations.

## Line style

Wiki pages hold **one paragraph per line**: 219 of the 237 tracked pages contain no hard wrap at all, and
their prose lines run to several hundred characters. Do not introduce 80- or 100-character hard wraps in a
wiki page: they are the exception in this corpus, and they make every later edit touch lines it did not need
to change. Unwrap the continuation lines you wrote yourself as soon as you notice them.

The same holds for list items: 1940 of them run over 140 characters on a single line and only 143 carry a
continuation, so an item is one line, not a wrapped paragraph. Keep as they are what is not prose: table
rows, code and GAML blocks, image links, `SCREENSHOT NEEDED` comments and `>` note blocks. And do not
reflow paragraphs you are not otherwise editing: reflowing a page is a change of its own, never a side effect
of a prose edit. This is the line style of the documentation corpus; the reference files of this skill keep
their own wrapped form.

## Final review

Read surrounding paragraphs after editing, not just changed lines. Check headings and links,
meaningful image alternatives, accurate captions and consistent names. Preserve the existing
encoding and line endings; avoid unrelated formatting churn. Report factual uncertainty explicitly.
