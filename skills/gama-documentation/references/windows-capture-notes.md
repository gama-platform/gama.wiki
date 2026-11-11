Historical record. The PowerShell scripts cited below were removed. For current commands, see [portable tools](portable-tools.md).

# Legacy Windows capture notes

Historical environment-specific notes, not prerequisites or commands for every agent.
Use only with compatible tools and independently verified paths/builds.

# Screenshots of GAMA 2026-11

Reference for the [gama-documentation skill](../SKILL.md): environment, driving the interface, capturing, and verifying images without eyes. Load this file when that part of the job is in front of you; you do not need the other references.

All paths below are relative to this skill folder (`skills/gama-documentation/`). The helper scripts live in `scripts/`. The validators walk the repository, so run them with the working directory set to the repository root.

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
  heap (`scripts/launchgama3.ps1` does this; `-Xms512m -Xmx3G` is enough).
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
  accessibility (`addressable=false`), and no key **launches** an experiment when none is open: use the
  `Experiment <name> | Double-click to run` node of the navigator. Once one is open, however, the
  display-wide filter of `GamaKeyBindings` answers `Ctrl+P` (run/pause), `Ctrl+Shift+P` (step),
  `Ctrl+Shift+X` (close) in any perspective; `Ctrl+R` and `Ctrl+Shift+R` (reload, relaunch) are
  deliberately ignored while the modelling perspective is active. See the table in
  [interface-state](interface-state.md).
- **Starting an experiment**: expand the `.gaml` file in the navigator - it exposes child nodes `Tags`
  and `Experiment <name> | Double-click to run`. A double-click on that node runs the experiment (the
  hint is written in the label itself). In practice, sending two AX `click` actions on the node in the
  same batch works; `RETURN` on the node does nothing. The toolbar of the opened editor carries the
  same commands as icon-only buttons, so prefer the navigator node.
- The **menus of the menu bar are readable as text**: opening one with `click` on its `menuitem`
  publishes its items (labels *and* accelerators) in the accessibility tree, and each open menu is a
  separate window capturable with `scripts/capmenu.ps1`. Read the labels from the tree rather than from the
  picture: this is how the interface text in section C was obtained.
- Systematically record in the page the interface elements that were verified (exact menu names, item
  order, view names, displayed counters): this is what exposes wrong text.

### B.5 Taking the images

Three helpers (in `scripts/`):

```
# window, client area (no window borders) -> the default choice
powershell -File scripts/cap.ps1 -Title "<title or fragment>" -Out <out.png> -ClientOnly
# options: -Maximize, -Bx -2550 -By 0 -Bw 2540 -Bh 1400 (move/resize), -Top <px>, -FullScreen
# (without -ClientOnly the window frame is included: avoid)

# an open drop-down: captures the #32768 window at its exact size
powershell -File scripts/capmenu.ps1 -Out <out.png>
powershell -File scripts/capmenu.ps1 -Out <out.png> -List  # geometry of every open menu

# cropping + annotation (box / arrow) of a capture
powershell -File scripts/imgops.ps1 -In src.png -Out dst.png -X 120 -Y 80 -W 900 -H 500
powershell -File scripts/imgops.ps1 -In src.png -Out dst.png -RectX 120 -RectY 80 -RectW 900 -RectH 500 -Thickness 6 -Color Red
powershell -File scripts/imgops.ps1 -In src.png -Out dst.png -ArrowFromX 200 -ArrowFromY 700 -ArrowToX 900 -ArrowToY 120
```

Practical rules:

- Always capture the **client area** (`-ClientOnly`): window borders render badly.
- Look at the finished image, do not trust the accessibility tree alone. A view can be collapsed to a
  few pixels, a search filter can still be applied, or a hover tooltip can sit on top of the text the
  image is supposed to show, and every one of those still reads as a healthy tree. A published capture of
  the interactive console was accepted that way with the input hint covering half of the answer: the
  tooltip follows the pointer, so move it away from the area and capture without activating the window
  (`-NoFocus`).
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
powershell -File scripts/fence2.ps1         # balanced code fences          -> problems: 0
powershell -File scripts/pagelinks.ps1      # internal links to pages       -> BROKEN PAGE LINKS: 0
powershell -File scripts/imgs.ps1           # referenced images exist       -> MISSING_IMAGE_REFS: 0
powershell -File scripts/validatelinks.ps1 -Clone <gama-checkout>  # links into the source
git status --short                      # clean working tree
```

### B.7 Known defects not to repeat

- Capturing with the navigator search filter still active (the tree shows a single branch).
- Capturing a view that was maximised by accident (the view's expand button left clicked).
- Capturing a console that still holds an error line or a failed command.
- Relying on an interface element "being visible" without having found it in the accessibility tree.
- Editing a generated file; typing into the editor believing one is talking to the command palette.

### B.8 Verifying an image without eyes

The model has no vision here: a PNG cannot be read back. Never publish an image whose content was not
checked by another channel. Three complementary scripts, all in `scripts/`:

```
# OCR of a whole image (Windows.Media.Ocr through WinRT, nothing to install)
powershell -File scripts/ocr.ps1 -Path shot.png [-Contains txt] [-MinY 700 -MaxY 1200]

# OCR of a tile grid: answers "where is this text?" when no API gives coordinates
powershell -File scripts/grid.ps1 -In shot.png -Tile 420 -Scale 3 [-X0 -X1 -Y0 -Y1] [-Contains Expression]

# pane geometry (UIA BoundingRectangle, in the DPI-virtualised space)
powershell -File scripts/uirect2.ps1 -MinW 300 -MinH 150    # -DumpAll, or -NameLike Actions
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
- `scripts/oscheck.ps1 -Root resources\images` audits the whole image folder at once: it OCRs the
  title-bar band of every picture and reports those whose title betrays another operating system or an
  old installation (a macOS capture reads `/Applications/GAMA<version>.app/...`), plus those where no
  GAMA title was found. This is how seven screenshots still showing the macOS chrome and the
  `Library models` navigator of GAMA 1.8 were located inside `runningExperiments/`, and why the pages
  describing them say `Experiment ready`, `Experiment: N cycles elapsed` and `Highlight` instead of what
  2026-11 shows. The WinRT types resolve lazily, so the first image of a run can come back empty: ignore
  its line, or run the folder twice. Treat it as a screen, not as an oracle: OCR of a pale title bar can
  miss a version marker, so a capture you have seen to be old may still be missing from the report, and
  the `no-gama-title` count is dominated by legitimate crops. Build the work list with it, then look at
  the pictures before deciding anything about an image.
- `scripts/imageinventory.py` is the register of everything that must be true about the illustrations.
  Run it from the repository root:

  ```
  python skills/gama-documentation/scripts/imageinventory.py --verdicts .goose/inventory/image-verdicts.md \
         --oscheck <output of oscheck.ps1> --out .goose/inventory/image-register.md
  ```

  For all external links and remote images, also use [external-links.md](external-links.md).

  It reports, per image: the pages that reference it, its pixel size, whether it is referenced but
  absent, present but referenced by nothing, hotlinked from another site instead of being stored in
  `resources/images`, and whether anyone has looked at it. Two files come out of it and both are kept
  under version control: the register (`.goose/inventory/image-register.md`, regenerated, never edited
  by hand) and the verdicts (`.goose/inventory/image-verdicts.md`, the list of what was concluded and
  why, edited by hand). Verdicts are the memory of the review: an image absent from that table has not
  been examined, and the summary line `still unchecked` says how much of the work is left. Anything
  under `.goose/` is a dot folder, so it is tracked in git without becoming a published wiki page.
- MSAA (`oleacc` / `AccessibleObjectFromWindow`) returns `E_NOINTERFACE` on this application: do not
  retry that route.
- In a `cmd` chain, `timeout /t` fails ("input redirection is not supported"); wait with
  `ping -n <seconds+1> 127.0.0.1 >nul`.

### B.9 Reliable input recipes

- `scripts/ptr.ps1` (SetCursorPos + mouse_event) sends real mouse events at **physical screen** coordinates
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
(`scripts/winst.ps1 -Action refresh`), `ShowWindow` minimize/restore, and `-Maximize` did not restore
painting. Do not keep capturing blank frames and do not publish them: verify the tree is still there
with `observe` (which proves it is a repaint problem, not a lost UI), then restart GAMA with
`scripts/launchgama3.ps1` and re-do the setup. Keep captures cheap and incremental for this reason: a
restart costs the whole navigation state.


## Mechanics verified on the Windows workstation (2026-11)

These are the concrete behaviours of the tools on this machine, learned by failing rather than by
reading the documentation of the tools.

### Capture

- `cap.ps1 -ClientOnly` **drops the menu bar**: on Windows the menu bar belongs to the non-client
  area of the shell, so a client-area capture never shows `File / Edit / Search / Views / Support`.
  Use the full-window mode (no `-ClientOnly`) whenever the menu bar is part of the message, and
  accept a few pixels of border.
- `capmenu.ps1 -List` prints the geometry of the open menus but **does not write the `-Out` file**.
  To capture a menu: open it, read its rectangle with `-List`, then take a `cap.ps1 -FullScreen
  -NoFocus` and crop on that rectangle.
- Move and size the workbench onto the capture monitor first (`-Bx -2560 -By 0 -Bw 2560 -Bh 1440`),
  and capture the *client* region when the subject is inside a view.
- Tooltips do appear and are capturable: park the pointer with `ptr.ps1` on the target, wait a few
  seconds, then capture with `-NoFocus` (activating the window dismisses the tooltip). Budget time
  for this; it is slower than every other kind of capture.
- After a capture, move the pointer away from the subject: a tooltip left hovering over the area
  silently becomes part of the published image.

### Driving the interface

- Send `activate` on the window ref **before** any `click`, otherwise the batch fails with
  `point_owner_mismatch` and emits nothing.
- Never put a `type` action in the same batch as a `keypress`: the queued key makes the text input
  fail (`desktop_input_failed`). Send the text in its own batch and read the `/value` back before
  retrying — a reported failure may still have typed the text.
- Prefer the keyboard over unreachable pixels: `SHIFT`+`F10` opens the context menu and publishes
  its items with refs in the accessibility tree (a menu opened with the mouse often does not),
  `LEFT`/`RIGHT` collapse and expand tree nodes, `END` and `CTRL`+`HOME` jump inside the tree.
- Icon-only toolbar buttons are `addressable=false`: no name, no ref, no click. Reach the command
  through the view's own menu (the `...` control), through the menu bar, or by keyboard.
- The navigator's filter field is the practical way to make deep nodes addressable: filtering
  re-renders the tree and exposes refs for items that were invisible to accessibility, and it also
  expands what it keeps. Clear it (set the value to `""`) before any capture of the whole tree.

### Things not to do

- **Do not edit the Windows registry (`HKCU\Software\JavaSoft\Prefs\gama`) to change the look of
  the application.** GAMA preferences do live there and are shared by every version and workspace of
  that user, which makes the edit effective — and it is still the wrong tool: it bypasses the restart
  logic of `ThemeHelper`, it silently diverges from what a user sees, and it is easy to leave the
  machine in a state its owner did not choose. Change appearance through `Support > Preferences`
  (note that `Follow the theme of the OS` wins over `Theme to apply`: with follow enabled and a light
  system theme, the application is already light and nothing needs changing).
- **Do not reposition windows by enumerating untitled windows** (`EnumWindows` + empty title +
  `MoveWindow`): SWT/Eclipse keeps many invisible helper windows with an empty title and they all
  move together. Target the window whose ref you obtained from the accessibility tool, or set the
  geometry of the one window you actually opened.
