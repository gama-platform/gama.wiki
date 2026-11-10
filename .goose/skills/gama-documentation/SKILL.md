---
name: gama-documentation
description: Write and update the GAMA wiki documentation (gama-platform/gama.wiki) for a release, and produce the screenshots that illustrate it. Use it for any prose, link, model path or image change in the wiki.
---

# GAMA documentation (wiki)

Two sides: **writing** (A) and **screenshots** (B). They belong together: a publishable page
describes the interface *as it is*, and every image illustrates what the text around it says.

Working context: repository `C:\Users\baptiste\Documents\GitHub\gama.wiki`, working branch
(e.g. `new-version-cleanup`), current release named after its label (e.g. **2026-11**). A local
clone of `gama-platform/gama` is the source of truth (here `tmp/gama`, never versioned).

---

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
| Path of a model | `tmp/gama/gama.library/models/<Category>/<Project>/models/<File>.gaml`, exact case |
| Keyword, facet, operator, statement type | the sources (`@operator`/`@statement`/`@facet`, `IKeyword`) or the generated pages |
| A GAML syntax in an example | a real library model that uses it |
| An experiment facet, present or removed (e.g. `record:`, no more `type: memorize`) | `GamlAdditions.java`, `ExperimentSpecies.java`, the validators |

Never document a feature that cannot be located in the code or in the application: report it as an
open point instead of guessing.

### Links and image paths

- The GitHub wiki is **flat**: link `[Page](PageName)`, not `[Page](Folder/Sub/PageName)`.
- A library model links to a blob URL:
  `https://github.com/gama-platform/gama/blob/main/gama.library/models/...` (spaces as `%20`).
  Check it really exists against the clone (`tmp/validatelinks.ps1`).
- Images must be local: `resources/images/<folder>/<file>.png`. Ban hotlinks to
  `user-images.githubusercontent.com` (they rot): download the image into `resources/`.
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
- `git add -u <paths>` or `git add <paths>` - **never** `git add -A` (`tmp/` must stay untracked; it
  is excluded through `.git/info/exclude`).
- Before pushing, the validator series (section B.6) must be at zero.
- The wiki files are CRLF. A multi-line `before` block in an editing tool usually fails to match on
  them: anchor on a single line, or edit through a PowerShell script that reads with
  `[IO.File]::ReadAllText`, replaces with `[regex]` on distinctive anchors, and writes back UTF-8
  without BOM keeping the file's own line separator (see `tmp/fix_uc.ps1`, `tmp/fix_menus.ps1`).
- `git add -u <path>` only stages files that Git already tracks: a brand new image stays untracked and
  the commit then references a file that is not in the repository, while `tmp/imgs.ps1` still reports
  zero (it looks at the disk, not at Git). After adding an image, check `git status --porcelain` shows
  nothing, or `git ls-files <image>` returns the name.

---

## B. Screenshots

### B.1 Quality criteria (the four rules)

1. **Clear**: the element the text talks about is the subject of the image; no stray panel, no
   random selection, no error text or leftover of a failed interaction in the visible area. An error
   in the console means the capture is thrown away.
2. **Natural**: default GAMA layout, ordinary use case. Do not resize, maximise views or change the
   perspective - *unless* that is exactly what the page explains (maximising a view, reordering
   layers, and so on).
3. **Complete**: the useful content is fully visible. Showing an interactive-console command means
   seeing **the typed command followed by the whole answer**. If the panel is too small, pick a
   shorter example (and only as a last resort maximise the view and say so in the caption).
4. **Locatable**: the reader must understand where the element sits in the general interface. Two
   steps: (a) capture the whole window with a **coloured box** (or an arrow) around the element;
   (b) from that same capture, take a tight **crop** of the area of interest when the detail matters
   more than the context. A "zoom on a button with no context" image is only acceptable when the
   text already explains where that button is.

Name the file after what it shows (`navigator_categories.png`, `user_command_inside_expe.png`); the
Markdown alt text describes the image, not the tool.

### B.2 Environment (Windows workstations)

- Installed GAMA: `C:\gama versions\Gama-2026-11` (Eclipse product, `Gama.exe`, bundled JDK).
- Capture screen: the **second monitor**, higher resolution (here `DISPLAY2`, 2560x1440, origin
  x = -2560). The primary one may be busy with other applications.
- Dedicated workspace for captures, outside the repository:
  `C:\Users\baptiste\gama-wiki-screenshots`.
- Never touch the user's workspace: leave *Remember* unticked in the workspace dialog and never save
  a change into a library model.

### B.3 Launching GAMA (verified pitfalls)

```
cd "C:\gama versions\Gama-2026-11"
start "" Gama.exe            # then Enter in the "GAMA Models Workspace" dialog
```

- **Do not pass `-data` on the command line.** `Gama.ini` already contains `-data @noDefault`; two
  `-data` arguments crash GAMA at the workspace choice with
  `IllegalStateException: Cannot change the location once it is set`
  (`WorkspaceManager.checkWorkspace:592`). The workspace is therefore chosen **in the dialog**.
- A folder created by hand is not a valid GAMA workspace: it needs the sentinel file
  `.gama_application_workspace` **and** the stamp file `.built_in_models_<millis>` whose name depends
  on the library's `lastModified`. Let GAMA create them, otherwise: "The workspace provided cannot be
  used. Please change it".
- Memory: `Gama.ini` asks for `-Xms4G -Xmx16G`. When free commit is low, the JVM dies silently
  (`Java was started but returned exit code=1`). Kill the orphan `Gama.exe`/`javaw.exe` processes of
  that installation folder, then relaunch passing `-vmargs` with **all** the ini flags and a smaller
  heap (`tmp/launchgama3.ps1` does this; `-Xms512m -Xmx3G` is enough).
- Closing the main window cleanly (`AX close`) is enough; otherwise kill the processes.

### B.4 Driving the interface (accessibility only)

The pixel input tool (`hybridcomputeruse__GUI`) may be unusable depending on the harness (its
`actions` parameter gets rejected). Everything therefore goes through `hybridcomputeruse__AX` +
keyboard:

- `mode: apps` lists the windows (`wN`); `mode: observe` with `window_ref` gives the tree (`rN`).
- **Refs expire as soon as the UI changes**: observe again before reusing an `rN` after any click or
  key that changed the display.
- Finding a model fast: `set_value` on the navigator `Search...` field filters the tree and, usefully,
  **gives refs to nodes** that were `addressable=false`. `set_value` with `""` restores the full tree
  (do it before any capture of the navigator).
- Opening a model: click the `.gaml` node then `RETURN` (a double-click is not needed).
- **Context menu without a right click: `SHIFT`+`F10`** on the focused element. This is the proper
  substitute for a right click (the menu appears as a `#32768` window, navigable with arrows +
  `RETURN`).
- Moving the active part: `F6` (useful to leave a text field before `CTRL+3`, otherwise typed text
  lands in the editor - an accidental edit of a library model must be closed without saving, then the
  file checked on disk).
- Menu bar: `click` on the `menuitem` (File/Edit/...) opens the menu; clicking a neighbouring
  `menuitem` walks across the menus; `ESCAPE` closes.
- **Icon-only toolbar buttons** (for instance the run button of the editor) are not exposed to
  accessibility (`addressable=false`), and the modeling perspective registers **no keyboard shortcut**
  to start an experiment. Once an experiment runs, the **Experiment** menu does provide them
  (Run Ctrl+P, Step Ctrl+Shift+P, Reload Ctrl+R, Close Ctrl+Shift+X).
- **Starting an experiment**: expand the `.gaml` file in the navigator - it exposes child nodes `Tags`
  and `Experiment <name> | Double-click to run`. A double-click on that node runs the experiment (the
  hint is written in the label itself). In practice, sending two AX `click` actions on the node in the
  same batch works; `RETURN` on the node does nothing. The toolbar of the opened editor carries the
  same commands as icon-only buttons, so prefer the navigator node.
- The **menus of the menu bar are readable as text**: opening one with `click` on its `menuitem`
  publishes its items (labels *and* accelerators) in the accessibility tree, and each open menu is a
  separate window capturable with `tmp/capmenu.ps1`. Read the labels from the tree rather than from the
  picture: this is how the interface text in section C was obtained.
- Systematically record in the page the interface elements that were verified (exact menu names, item
  order, view names, displayed counters): this is what exposes wrong text.

### B.5 Taking the images

Three scripts (in `tmp/`, outside the repository):

```
# window, client area (no window borders) -> the default choice
powershell -File tmp/cap.ps1 -Title "<title or fragment>" -Out <out.png> -ClientOnly
# options: -Maximize, -Bx -2550 -By 0 -Bw 2540 -Bh 1400 (move/resize), -Top <px>, -FullScreen
# (without -ClientOnly the window frame is included: avoid)

# an open drop-down: captures the #32768 window at its exact size
powershell -File tmp/capmenu.ps1 -Out tmp/menu-file.png
powershell -File tmp/capmenu.ps1 -Out tmp/menu-file.png -List # geometry of every open menu

# cropping + annotation (box / arrow) of a capture
powershell -File tmp/imgops.ps1 -In src.png -Out dst.png -X 120 -Y 80 -W 900 -H 500
powershell -File tmp/imgops.ps1 -In src.png -Out dst.png -RectX 120 -RectY 80 -RectW 900 -RectH 500 -Thickness 6 -Color Red
powershell -File tmp/imgops.ps1 -In src.png -Out dst.png -ArrowFromX 200 -ArrowFromY 700 -ArrowToX 900 -ArrowToY 120
```

Practical rules:

- Always capture the **client area** (`-ClientOnly`): window borders render badly.
- Always move and enlarge the window on the second screen before capturing
  (`-Bx -2550 -By 0 -Bw 2540 -Bh 1440`): usable resolution about 2524x1341.
- For a local capture (menu, panel), rely on the geometry returned by `capmenu.ps1` rather than
  guessing coordinates.
- Check what is really displayed **with the accessibility tree**, not by eye: the content of a view is
  readable in its `treeitem`/`textbox /value`. A `scrollbar /value` of 0 while more content exists
  means the answer is cut off -> shorten the example or enlarge the area.
- Verify the PNG afterwards (dimensions, size):

  ```
  powershell -Command "Add-Type -AssemblyName System.Drawing; $i=[System.Drawing.Image]::FromFile('<abs.png>'); $i.Width.ToString()+'x'+$i.Height; $i.Dispose()"
  ```

### B.6 Checks before committing

```
powershell -File tmp/fence2.ps1         # balanced code fences          -> problems: 0
powershell -File tmp/pagelinks.ps1      # internal links to pages       -> BROKEN PAGE LINKS: 0
powershell -File tmp/imgs.ps1           # referenced images exist       -> MISSING_IMAGE_REFS: 0
powershell -File tmp/validatelinks.ps1  # blob/tree links against tmp/gama
powershell -File tmp/audit.ps1          # announcements, "upcoming", versions, TOCs, emojis
powershell -File tmp/sweep2.ps1         # bold labels, marketing words
powershell -File tmp/emoji.ps1          # emojis / characters outside the BMP
git status --short                      # clean; tmp/ never tracked (git ls-files tmp -> nothing)
```

### B.7 Known defects not to repeat

- Capturing with the navigator search filter still active (the tree shows a single branch).
- Capturing a view that was maximised by accident (the view's expand button left clicked).
- Capturing a console that still holds an error line or a failed command.
- Relying on an interface element "being visible" without having found it in the accessibility tree.
- Editing a generated file; typing into the editor believing one is talking to the command palette.

### B.8 Verifying an image without eyes

The model has no vision here: a PNG cannot be read back. Never publish an image whose content was not
checked by another channel. Three complementary scripts, all in `tmp/`:

```
# OCR of a whole image (Windows.Media.Ocr through WinRT, nothing to install)
powershell -File tmp/ocr.ps1 -Path shot.png [-Contains txt] [-MinY 700 -MaxY 1200]

# OCR of a tile grid: answers "where is this text?" when no API gives coordinates
powershell -File tmp/grid.ps1 -In shot.png -Tile 420 -Scale 3 [-X0 -X1 -Y0 -Y1] [-Contains Expression]

# pane geometry (UIA BoundingRectangle, in the DPI-virtualised space)
powershell -File tmp/uirect2.ps1 -MinW 300 -MinH 150    # -DumpAll, or -NameLike Actions
```

- `grid.ps1` prints one line per tile that contains text: one call locates a view, a tab, a status
  label. Then crop that region and OCR it before publishing.
- OCR handles menus and dialogs well (13 px text), small console or editor text badly. Fix: crop, then
  `-Scale 3..5 -Gray` (nearest neighbour, luma). Below 3x it mostly fails. `-Invert` helps only on dark
  themes; the GAMA console is light, inverting it loses everything.
- Expect about one wrong character per word on small fonts: use OCR to confirm **presence, order and
  completeness**, never to transcribe. Transcription comes from the accessibility tree.
- The exact content of a widget is readable as `/value` in `observe` (console buffer, inspector fields,
  editor text). That is the authority; screenshots only prove layout and colour.
- UIA names are exposed inconsistently for SWT: `uirect2.ps1 -DumpAll` returned `[Actions]`,
  `[location]`, `[cell83]` where `observe` was needed elsewhere. Try both, keep the cheaper.
- Convert before mixing channels: UIA coordinates are virtualised (divide by the scaling factor, 1.5
  here), `GetWindowRect` in a DPI-aware script is physical, and `imgops.ps1` works in pixels of the
  captured image.
- MSAA (`oleacc` / `AccessibleObjectFromWindow`) returns `E_NOINTERFACE` on this application: do not
  retry that route.
- In a `cmd` chain, `timeout /t` fails ("input redirection is not supported"); wait with
  `ping -n <seconds+1> 127.0.0.1 >nul`.

### B.9 Reliable input recipes

- `tmp/ptr.ps1` (SetCursorPos + mouse_event) sends real mouse events at **physical screen** coordinates
  and prints the resulting pointer position. It aborts with `POS_MISMATCH` / `ABORT_POS` when something
  else owns the pointer (typically the user working on the machine): never trust an action whose
  reported position differs from the requested one.
- Image to screen for the second monitor: `screen = image + winrect.Left + winrect.Top` offsets (here
  `-2568,-8`). Forgetting the offset clicks the primary monitor.
- `AX act` `click` on a ref requires the live pointer to be inside the target window, otherwise
  `point_owner_mismatch` and nothing is sent: move the pointer first
  (`ptr.ps1 -X .. -Y .. -MoveOnly`), then use the refs.
- Launching an experiment: select the node with a real click, `SHIFT`+`F10`, then `click` the `Run...`
  menuitem. A keyboard-opened menu publishes its items with labels and refs under `menu "Context"`,
  which a mouse-opened menu does not always do. Two `AX click` actions on the
  `Experiment <name> | Double-click to run` node often work but are not reliable; a genuine
  `ptr.ps1 -Click -Dbl` is better than two AX clicks, and the context menu beats both.
- Starting a second experiment closes the first through a `Closing experiment` dialog (`Yes` / `No`).
  It is a top-level window of its own: `apps` lists it, and `observe` gives its buttons refs.
- Text entry into the interactive console: `AX type` **with** a `ref` inserts reliably; without a ref the
  widget must already be focused. `set_value` changes the display but the following ENTER is swallowed,
  so `set_value` cannot submit a command. Read `/value` back after each step to confirm the buffer.
- `AX type` may report `desktop_input_failed` while having typed the text (repeating it then duplicates
  the line). Check `/value` before retrying any input.
- Menu bar menus can be opened with a real click; `capmenu.ps1 -List` gives one line per open menu
  (`left,top - right x bottom`), so item height = height / number of items is enough to hit a given
  entry. Confirm by OCR of `capmenu.ps1 -Index 0`.
- Icon-only controls (run buttons of the experiment toolbar) are invisible to every channel: no name, no
  geometry. Reach the command through the menu bar instead, or locate the control by what changes in the
  status text (`grid.ps1`) after a click.
- Tooltips and hover states are not reproducible: `SetCursorPos` + delay produced no tooltip window, and
  `cap.ps1` activates the window, which dismisses it. Pass `-NoFocus` to capture without touching
  foreground state, and budget time: prefer documenting a tooltip in words over chasing it.
- To capture two open menus together (parent + submenu), capture with `cap.ps1 -FullScreen -NoFocus` and
  crop the union of the geometries reported by `capmenu.ps1 -List`.

### B.10 When the workbench stops painting

Symptom: every capture of the client area is blank (only title bar and menu bar are drawn) while
`observe` still reports the complete tree of views and the editor content. It happened right after
answering `Yes` to a `Closing experiment` dialog. `RedrawWindow` on the window and all its children
(`tmp/winst.ps1 -Action refresh`), `ShowWindow` minimize/restore, and `-Maximize` did not restore
painting. Do not keep capturing blank frames and do not publish them: verify the tree is still there
with `observe` (which proves it is a repaint problem, not a lost UI), then restart GAMA with
`tmp/launchgama3.ps1` and re-do the setup. Keep captures cheap and incremental for this reason: a
restart costs the whole navigation state.

---

## C. Verified state of the interface (GAMA 2026-11)

Observed in the running application (capture workspace, default layout, second monitor at high
resolution). Re-verify at every release: this is the reference used to correct the pages that describe
the interface.

- Menu bar: **File, Edit, Search, Views, Support** (no Run / Project / Window / Help menu).
- File: New (Alt+Shift+N), Open File..., Import..., Close Editor, Close All Editors, Save, Save As...,
  Save All, Move..., Rename..., Refresh, Clean and Validate All, Print..., Switch Workspace..., Restart GAMA,
  Play model..., Export as playable model..., Properties, Exit.
- Views: Reset Perspective (restart required)..., Show View..., Hide Toolbar, Show Status Bar,
  Hide/Show Editor Area.
- Navigator: Data (12), Demos (31), Recipes (33), Tests (37, "not yet run"), Tutorials (5),
  User (0). No *Library* node when it is empty. An expanded `.gaml` file exposes `Tags` and
  `Experiment <name> | Double-click to run`.
- Views open by default: Models, Interactive console (`gaml>`), Validation ("0 errors,
  42 warnings, 2 190 others"), Outline, Navigation, plus the welcome page "Select a model in the
  navigator...", which advertises the shortcuts New Ctrl+N, Documentation Ctrl+Shift+D and
  Show Key Assist Ctrl+Shift+L.
- Status bar: a `MEM <n>%` button (memory).
- Interactive console: with no running experiment it answers "No active experiment. Start an
  experiment before evaluating a command."; `?distance_to` prints the operator documentation with its
  signatures.

### Running an experiment (Simulation perspective)

Launching an experiment switches the same window to the perspective titled
`Simulation:<model>:<experiment>` and changes the menu bar to **File, Edit, Search, Experiment,
Agents, Views, Support**. A button "Open modeling perspective" appears in the toolbar to go back.

- Views of the perspective: the display (here `map`), **Parameters**, **Console**.
- **Experiment**: Run Experiment (Ctrl+P), Step Experiment (Ctrl+Shift+P), Reload Experiment (Ctrl+R),
  Stop at First Error, Treat Warnings Like Errors, Display Errors and Warnings, Simulations...,
  Close Experiment (Ctrl+Shift+X).
- **Agents**: Actions, Inspect experiment, Browse simulations..., then one entry per simulation
  (`Simulation 0`, ...). That entry opens: Actions, Inspect simulation, the user commands of the agent
  each labelled `Apply <command name>` (for instance "Apply Create an agent"), and the hosted
  populations as `Population of <species>` (for instance "Population of cell").
- Status bar: the `MEM <n>%` button remains, next to the experiment controls and the cycle-delay
  control described in `MenusAndCommands.md`.

Verified against `Recipes/User Interaction/models/User Command.gaml` (experiment `Displays`), which is
the model `MenusAndCommands.md` and `DefiningUserInteraction.md` point to.

### Views menu, both perspectives

- Modeling: Switch to Simulation Perspective, Reset Perspective (restart required)..., Show View...,
  Hide Toolbar, Show Status Bar, Hide/Show Editor Area.
- Simulation: Parameters, Add Monitor, Manage Outputs..., Layout Displays..., Switch to Modeling
  Perspective, Show View..., Hide Toolbar, Show Status Bar, Hide/Show Editor Area.
- The interactive console exists in the Modeling perspective too (a tab `Interactive console` stacked
  with `Validation`) and in the Simulation perspective (stacked with `Console`). Its header reads
  `Interacting with simulation Simulation 0`; the prompt line carries the placeholder "Enter a GAML
  expression and press Enter. Type ?keyword for documentation. Use Up/Down to browse history."
- A statement is accepted as well as an expression: `create cell(...) number: 1;` answers `[cell(1)]`.
  The documentation printed by `?keyword` is wrapped in separator lines and leaks literal `<pre></pre>`
  tags (cosmetic defect of the console renderer, not a documentation problem).

### Agent pop-up menu inside a display

Right-clicking a display opens a two level menu (verified on the map of `User Command.gaml`):

- On empty ground: `Presentation`, `World`.
- On an agent: `Presentation`, `World`, `Browse agents...`, `Agents`, `<species>` (the clicked agent,
  here `cell`).
- The `World` entry opens exactly the submenu of `Agents > Simulation 0`: Actions, Inspect simulation,
  `Apply Create an agent`, `Apply Create agents`, `Population of cell`.
- The `<species>` entry opens: Actions, Inspect, Focus on all displays, Highlight on all displays,
  Focus on this display, `Apply change color`, `Apply change shape`, Kill.

### Agent inspector (what it does NOT do)

`Agents > Simulation 0 > Inspect simulation`, or `Inspect` in the pop-up menu of an agent, opens a tab
named `Inspect_ [<agent>]` (several agents merge into one tab, `Inspect_ [cell83, Simulation 0]`). It
lists the attributes as labelled fields (`location` with editable x/y/z, `name`, `index`, `shape`,
`host`, then the user attributes) and ends with a section labelled `Actions` that stayed closed and
empty on click. **No user command is offered as a button in the inspector**, which contradicts the older
wording of `DefiningUserInteraction.md`: commands are reachable from the pop-up menu of the display and
from the `Agents` menu only. `AgentInspectView.java` contains a single
`createLeftLabel(attributes, "Actions", "", false)` and no reference to user commands, which confirms the
observation. Experiment-scope `user_command`s are rendered in the **Parameters** view instead, as
buttons, with optional `category:` and `color:` facets (see
`Recipes/User Interaction/models/Parameters and Commands.gaml`, experiment `Show Parameters`).

`#user_location` evaluates to `{0, 0, 0}` when the command is not called from a click in a display:
agents created by such a call appear at the origin of the world, not at a random location.
