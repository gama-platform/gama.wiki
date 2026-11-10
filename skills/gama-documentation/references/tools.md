# Portable tools and verification limits

Python 3.10+ and the standard library are sufficient for structural and link audits.
The optional [preference catalogue](preferences.md) uses the JDK parser (full JDK 17+). Run commands from the wiki root.
All tools are read-only with respect to pages/assets; only `--out` writes a requested report.
Use an output path under `tmp/` so the report is not scanned as documentation on the next run.

## Structural checks and local inventory

```sh
python skills/gama-documentation/scripts/docs.py check --out tmp/documentation-check.json
python skills/gama-documentation/scripts/docs.py check --tracked --out tmp/publication-check.json
python skills/gama-documentation/scripts/docs.py images --out tmp/images.json
```

Add `--hash` to include SHA-256 identities in the image inventory for review evidence.

`check` reports missing wiki pages, ambiguous flat names, unclosed fenced code blocks, missing local
attachments/images and referenced images outside the repository. `--tracked` also requires
referenced images to be in the Git index. Empty alt text and non-flat wiki URLs are review warnings.
`images` produces the same inventory, including unused resources and remote URLs; it does not gate
on structural errors. PDF resources appear in this inventory too. A candidate orphan is not proof
that deletion is safe. No image bytes or pixels are interpreted by these tools.

Exit codes: `check` returns 1 for structural errors, 2 for input/operational failure, 0 otherwise.
Read the JSON diagnostics and compare to the pre-edit state where the repository has existing errors.
Reports are factual work lists, not instructions to expand the requested scope.

## External links

See [external-links.md](external-links.md). Inventory is offline by default. `--check` explicitly
performs requests; `--url URL` can be repeated to check only affected URLs already in the inventory.
The report retains all URL locations, but unchecked URLs remain clearly marked.
HTTP checking does not validate page meaning, fragment targets or successful image rendering.

## Source links

The older `validatelinks.ps1` checks paths in a working checkout, not the Git ref in an external URL.
Use external HTTP checks as one signal. For version-specific claims, inspect the source at the named
tag/commit (for example `git show <ref>:<path>` in a suitable checkout); don't silently substitute
`main`. Record unavailable refs as unverified. These portable tools do not automate source-ref checks.

## Parser limits

The shared extractor covers common inline/reference Markdown, bare HTTP URLs, autolinks and
single-line HTML href/src/poster attributes. Comments, fenced/indented code and inline code are
excluded. It is not a Markdown renderer: multiline constructs, nested labels, unusual escaping,
HTML srcset and renderer-specific syntax require manual review. GitHub wiki publication is the
final authority on rendering and resource URL resolution. Filesystem checks preserve exact case by
comparing the inventory where relevant; check publication if paths differ only by case.

## Legacy helpers

`imageinventory.py` remains available for the old Markdown register and manual verdict table.
Prefer `docs.py images` for new machine-readable audits; do not confuse a legacy verdict with a
fresh inspection. The PowerShell capture/image helpers are optional Windows fallbacks documented
in `windows-capture-notes.md`; they are not portable prerequisites. Old structural PowerShell scripts
are superseded by `docs.py`. Vocabulary/emoji scanners have been removed: review writing in context.
`PreferencesFromSource.java` supersedes the regex-based `prefsfromcode.py`; see
[preferences.md](preferences.md) for the command, exported fields and source-only limitations.

## Tool regression checks

```sh
python -B -m unittest discover -s skills/gama-documentation/scripts/tests
```

Tests use temporary repositories, Java source fixtures and mocked HTTP responses; they do not
contact external sites. Java extraction tests require a full JDK and are skipped if it is absent.
