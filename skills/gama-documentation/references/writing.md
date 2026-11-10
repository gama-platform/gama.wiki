# Writing the wiki

Reference for the [gama-documentation skill](../SKILL.md): voice, verification, links, generated pages and repository hygiene. Load this file when that part of the job is in front of you; you do not need the other references.

## A. Writing

### Voice and style (publishable)

- Neutral sentences, descriptive present tense. No announcements: "In this part, we will see...",
  "Let's simulate...", "This section is dedicated to explain...", "You will learn...".
- No leading bold labels (`**What it does**`, `**Key features**`, `**Why it matters**`), no bold
  inside link labels (`**[text](Page)**` -> `[text](Page)`).
- No emojis, no square bullets, and no en dash or em dash used in place of a hyphen, a minus sign or a
  plain dash.
- No arbitrary line breaks inside a paragraph: one sentence per line.
- No marketing: "powerful", "seamless", "cutting-edge", "state-of-the-art". Keep "robust" only in
  its technical sense.
- No stale novelty markers: "[Upcoming feature - available in Git version]", "not yet released",
  "next release will...". A shipped feature is documented in the present tense.
- Replace French guillemets `« »` with `" "` in English text (keep them inside French titles of a
  bibliography).
- One release serves as the reference. Do not let "2026-06" and "2026-11" both denote the stable
  version; `2025-06` only survives as the *origin* version (migration guide, version history).

### Verify before asserting

Every claim about the interface, a path or an element name must be checked:

| What is asserted | Where to verify |
|---|---|
| Menu names, item order, view names | the running application (side B), through the accessibility tree |
| Navigator categories and their content | `gama.workspace/.../ProjectCategory.java` + `gama.ui.navigator/plugin.xml` **and** the application (an empty category may be hidden) |
| Path of a model | `<gama-checkout>/gama.library/models/<Category>/<Project>/models/<File>.gaml`, exact case |
| Keyword, facet, operator, statement type | the sources (`@operator`/`@statement`/`@facet`, `IKeyword`) or the generated pages |
| A GAML syntax in an example | a real library model that uses it |
| An experiment facet, present or removed (e.g. `record:`, no more `type: memorize`) | `GamlAdditions.java`, `ExperimentSpecies.java`, the validators |

Never document a feature that cannot be located in the code or in the application: report it as an
open point instead of guessing.

### Links and image paths

- The GitHub wiki is **flat**: link `[Page](PageName)`, not `[Page](Folder/Sub/PageName)`.
- A library model links to a blob URL:
  `https://github.com/gama-platform/gama/blob/main/gama.library/models/...` (spaces as `%20`).
  Check it really exists against the clone (`scripts/validatelinks.ps1`).
- **Every image must be stored in this repository**: `resources/images/<folder>/<file>.<ext>`. A page
  never links to an image hosted elsewhere, not even to GitHub. The reason is measured, not theoretical:
  one audit found 46 hotlinked images across 17 pages, and six of them
  (`References/PlatformDocumentation/Preferences.md`) were already returning 404, so the published page was
  showing six broken images. Attachment URLs of the form `github.com/<owner>/<repo>/assets/...` and
  `github.com/user-attachments/assets/...` are the least reliable: they are signed redirects tied to the
  issue that carried them and they die without notice.
- Migration recipe, when `scripts/imageinventory.py` reports `hotlinked > 0`: download each URL, take the
  extension from the **bytes received** and never from the URL (a GitHub attachment can be a JPEG, a WebP
  or a video), store it under the folder already used by that page (or a new `camelCase` folder named after
  the page), name the file after what it shows rather than after the upload, rewrite the reference, then
  confirm with `scripts/imgs.ps1` (0) and `python scripts/imageinventory.py --check-links` (0 unreachable).
- An image that has to be captured later becomes a `SCREENSHOT NEEDED` marker, never a link to somebody
  else's server in the meantime.

- A missing image becomes a normalised comment, never a broken `![](...)`:

  ```
  <!-- SCREENSHOT NEEDED: resources/images/<dir>/<file>.png
       Shows: <what the capture must contain, in one concrete sentence>
       When the image is added, replace this comment with: ![<alt>](resources/images/<dir>/<file>.png)
  -->
  ```

### Generated files

Do not edit them by hand (changes are lost on regeneration):
`References/GAMLReferences/{Operators,Statements,BuiltIn*,DataTypes,FileTypes,UnitsAndConstants*,Exhaustive-list-of-GAMA-Keywords}*.md`
and `WikiOnly/Operators*.md`, `References/PluginDocumentation/Extension_*.md`.
Report the fix to the generator and list it in the inventory.

### Repository hygiene

- Group commits by nature: versions, links, model paths, prose, assets, new page.
- Stage explicit paths. `git add -u <path>` does not stage a new file: after adding an image, check
  `git ls-files <image>` or `git status --porcelain`, so that no page points at a file nobody pushed.
- Before pushing, the validator series (section B.6) must be at zero.
- The wiki files are CRLF. A multi-line `before` block in an editing tool usually fails to match on
  them: anchor on a single line, or edit through a PowerShell script that reads with
  `[IO.File]::ReadAllText`, replaces with `[regex]` on distinctive anchors, and writes back UTF-8
  without BOM keeping the file's own line separator : use `scripts/mdedit.ps1`, which refuses to write unless the number of matches is as expected.
- `git add -u <path>` only stages files that Git already tracks: a brand new image stays untracked and
  the commit then references a file that is not in the repository, while `scripts/imgs.ps1` still reports
  zero (it looks at the disk, not at Git). After adding an image, check `git status --porcelain` shows
  nothing, or `git ls-files <image>` returns the name.
