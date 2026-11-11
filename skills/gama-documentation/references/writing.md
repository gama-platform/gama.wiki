# Writing and reviewing documentation

Use precise, direct language and terminology consistent with the application. Explain behavior and
reader actions with enough context to reproduce the result. Prefer a concrete explanation over
promotional adjectives or announcements about what a section will teach.
These are editorial principles, not forbidden-word rules: keep wording that serves the explanation.
Do not scan vocabulary, punctuation, emoji or Unicode to generate mandatory rewrites.

## Review the reader's task

For instructions, identify the starting state, prerequisites, actions and expected result.
For reference material, explain the concept, accepted values or inputs, behavior and limitations.
Use examples appropriate to the intended audience; do not force every page into a tutorial template.
Keep warnings and exceptions when they help the reader make a decision.

## Technical evidence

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

## Links and media

Follow [repository conventions](repository.md) for local wiki URLs and generated pages, and
[external links](external-links.md) for HTTP(S) inventories and checks. Prefer repository-hosted
illustrations when reuse is appropriate; inventory and verify remote media while it remains remote.
Do not download or rewrite external links automatically. Verify image content and media type before
mirroring. Missing illustrations can use a concrete `SCREENSHOT NEEDED` comment explaining the
required capture and intended path; a placeholder is unfinished work, not a valid illustration.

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
