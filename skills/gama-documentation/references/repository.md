# GAMA wiki conventions

This checkout is `gama-platform/gama.wiki`: Markdown pages and local resources, with no site build.
Python tool reports use paths from the repository root. Keep generated audit reports under `tmp/`
(or another deliberately excluded tooling directory), not among publishable wiki pages.

## Publication paths

The wiki is flat: use `[Title](PageName)` even if the Markdown file lives in a subdirectory.
Duplicate page basenames are ambiguous. Local resource URLs follow this repository's root-relative
convention, for example `resources/images/navigation/model.png`. Preserve exact filename case for
publication on systems with case-sensitive paths. The tools do not validate heading fragments.

Prefer local illustrations with descriptive filenames, useful alt text and a caption when context
is needed. Existing images can live elsewhere under `resources/`; do not declare them missing just
because they are outside `resources/images/`. An unreferenced file is a review candidate, not an
automatic deletion: HTML, external consumers or unusual markup may still reference it.

## Generated documentation

Do not edit these outputs by hand:

- `References/GAMLReferences/Statements.md`, `Operators*`, `BuiltIn*`, `FileTypes*`,
  `UnitsAndConstants*`, `Exhaustive-list-of-GAMA-Keywords*`.
- `WikiOnly/Operators*.md`.
- `References/PluginDocumentation/Extension_*.md`.

`References/GAMLReferences/DataTypes.md` is maintained in the wiki. The current
`gama.documentation.transform.XmlToWiki.createAllWikis()` generator does not emit it. For the
generated files above, locate the corresponding generator or source annotation in the GAMA checkout.
Regenerate with the project's supported process and explain the source fix. If regeneration is
unavailable, report the required fix rather than patching generated pages as if the change were durable.

## Working tree

Inspect status and preserve changes made by the user or another agent. Preserve a file's current
line endings and UTF-8 encoding; do not normalize the repository as a side effect of a prose edit.
Before publication, check that every new referenced resource is included in the intended commit.
`docs.py check --tracked` tests the index, not whether a file has been committed or pushed.
Keep commits focused and stage explicit paths when commit preparation is requested.
