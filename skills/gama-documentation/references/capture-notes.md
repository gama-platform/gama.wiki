# Capture workstation notes

Dated operational evidence from the GAMA 2026-11 capture campaigns: what the tools really do when driving
the product. It is not a command reference — the commands are in [portable tools](portable-tools.md) and the
workflow in [screenshots](screenshots.md). Load this file when producing illustrations.

The notes come from **one** workstation. Anything that concerns the window system, the pointer, the
foreground or the screen geometry was observed there and has to be re-checked on your own platform;
everything about GAMA itself (labels, menus, dialogs, view behaviour) transfers as is.
Verify the labels again at every release: this file is evidence, not a specification.

## Placeholders: fill these in for your own machine

Never copy a path from another agent's notes. Record your values here, in your session log, and use the
names below everywhere else in this file:

| placeholder | meaning | how to choose it |
| --- | --- | --- |
| `<GAMA_INSTALL>` | the folder of the **installed release** being documented | the shipped build, not a source checkout; the two can disagree |
| `<GAMA_LAUNCHER>` | the executable that starts it inside `<GAMA_INSTALL>` | an application bundle launcher, a `.exe`, or the vendor script |
| `<CAPTURE_WORKSPACE>` | a workspace created for captures, **outside the repository** | never the machine owner's workspace; let GAMA create its sentinel files |
| `<CAPTURE_DISPLAY>` | the display the frames are taken from | record its size and origin so crops are measured, not guessed |
| `<GAMA_JDK>` | the Java runtime used to launch | the one bundled with the release; a system JVM of another version can fail silently |

The capture campaign also needs a scratch folder for raw frames (`<RAW_CAPTURES>`), kept out of the
repository and out of the published set.

## Quality criteria (the four rules)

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

## Environment

- Use `<GAMA_INSTALL>` of the documented release, and `<CAPTURE_WORKSPACE>` as the only workspace you
  open. Leave *Remember* unticked in the workspace dialog so the machine owner's last workspace is not
  disturbed, and never save a change into a library model.
- A folder created by hand is **not** a valid GAMA workspace: it needs the sentinel file
  `.gama_application_workspace` and the stamp file `.built_in_models_<millis>` whose name depends on the
  library's `lastModified`. Let GAMA create them, otherwise: "The workspace provided cannot be used.
  Please change it".
- Prefer a dedicated fixture project in that workspace, created through the interface, and reuse it
  across sessions (see the navigator capture recipe below).

## Launching GAMA (verified pitfalls)

```
<GAMA_LAUNCHER>            # then confirm the workspace dialog by selecting <CAPTURE_WORKSPACE>
```

- **Do not pass `-data` on the command line** when the product's launch configuration already contains
  `-data @noDefault`: two `-data` arguments crash GAMA at the workspace choice with
  `IllegalStateException: Cannot change the location once it is set`
  (`WorkspaceManager.checkWorkspace:592`). The workspace is therefore chosen **in the dialog**.
- The heap requested by the product's ini file can be large (several gigabytes). When the machine cannot
  commit it, the JVM dies **silently** (an exit code with no window and no log). Relaunch with a smaller
  heap through the portable launcher, which keeps the other VM arguments:

  ```sh
  python3 skills/gama-documentation/scripts/wiki_tools.py launch <GAMA_LAUNCHER> --ini <path/to/the/product.ini> --xms 512m --xmx 3g
  ```

- If a previous attempt left an orphaned process of that installation, kill it before relaunching.
- Closing the main window cleanly (the accessibility `close` action) is enough; otherwise kill the process.



## Getting the workbench on screen, and which dialogs are safe to click

Measured on a fresh workstation where none of this was pre-configured.

**Launch the executable, not the bundle.** `open -a <GAMA_LAUNCHER app>` goes through
LaunchServices, which on macOS re-assesses a downloaded bundle and can answer with
**"\"Gama\" is damaged and can't be opened. You should move it to the Trash."** (the installed bundle carried
`com.apple.quarantine`). That dialog has exactly one safe button: **Cancel**. Executing the product
executable inside the bundle starts the same application and is not assessed that way. Never click a
"Move to Trash" button a tool produced: it would delete the release under documentation.

**Do not pass `-data` on the command line.** A launch with `-data <capture workspace>` reaches
**"The workspace provided cannot be used. Please change it"**, even when the copy of the product .ini has
had its `-data` / `@noDefault` pair removed (the pair sits on **two lines**, so a single-line pattern
removes nothing). Let the application open its own chooser and answer it: the chooser writes the
workspace, creates `.metadata` and the `.gama_application_workspace` marker, and opens the workbench.
Reaching the workbench this way was verified end to end.

**Read the frame, then click; do not click from memory.** Coordinates are in the screenshot's own pixel
space. One click sent at a remembered coordinate landed on whatever window had come forward, and a
`CMD+A` typed into the wrong application selected a whole chat. The sequence that works is
screenshot -> look at the frame -> act on what is visible in *that* frame.

**Bring the target forward first.** A window belonging to a background application cannot be driven by
pixels: it is not where the frame says it is. `open -a` is unsafe (above) and `activate` by title is
refused while the window inventory is incomplete (it usually is: helper processes of other applications
fail `AXWindows` with `AX -25204`, which makes `inventory_complete` false and blocks the title route).
What worked was activating the window whose ref the same connection issued, and, failing that, asking the
user to click the Dock icon once.

**Full screen is worth taking.** `^⌘F` on the workbench moves it to its own Space and clears the desktop
of every other window; the application then prints its own notice in the editor area, "You have gone full
screen. Use the Toggle Full Screen Command (^⌘F) to deactivate." with a "Do not show again" check box.
That notice belongs to the product, not to the window manager, and it occupies the centre of the frame, so
a capture of the empty workbench either dismisses it or crops around it.

### The verbs, and where each one goes

| need | route | why |
|---|---|---|
| a frame | `<cli> call GUI --args '{"actions":[{"type":"screenshot"}]}'` | the in-process server can capture; it prints the PNG path |
| input (click, key, type) | `<cli> batch <file>`, records `{"tool":"GUI","args":{"actions":[...]}}` | the daemon owns the desktop; `call` refuses input while it is up ("Start the MCP server with --attach") |
| labels, menus, dialog text | `batch` with `{"tool":"AX","args":{"mode":"observe","app":"<App>"}}` | text beats OCR, and it catches a label that is only visible when a menu is open |
| a button in that same tree | `observe` and `act` in **one** batch | refs are renumbered per connection; a ref from another process is `stale_ref`, and `activate` by title is blocked by the incomplete inventory |

Three argument shapes that are rejected until learned: an AX `click` or `set_value` step needs a **ref**,
not a `query` (queries belong to `find`); a `wait` step takes `timeout_ms`, `window`, `gone`, `state`; the
GUI action types are `click`, `double_click`, `move`, `drag`, `scroll`, `type`, `keypress`, `wait` -
`{"type":"key"}` is rejected, `key` is a CLI *subcommand* (`gui key CTRL+S`).

Resolution is worth measuring before publishing anything: a frame came back at 1186x768, the display's
point size, while the campaign's published captures are 1186-1900 px wide. A capture at that size is
usable for a view or a dialog crop, and must be judged for legibility as any other.

## Two servers, three gates (measured on a second workstation)

The HCU binary can run two ways at once, and mixing them up explains most "it worked yesterday"
reports:

- an **in-process server**, which is what an MCP client spawns inside its own process;
- a **daemon** (`... serve --socket <path>`), which owns the desktop.

While a daemon is up, the in-process server **refuses to send input** and says so
("A computer-use daemon serves this desktop ... Start the MCP server with `--attach <socket>`").
The CLI's own verbs (`call`, `batch`, `gui`, `apps`, `observe`, `act`) go to the daemon, so when a
daemon exists, drive through the CLI - or start the MCP server with `--attach <socket>` - and not
through the in-process tools.

There are three independent permissions, each with its own error. Read them apart; none implies
another. A machine routinely passes one and fails two:

| what you asked | if it works | if it does not |
|---|---|---|
| a frame (`gui screenshot`) | `{"ok":true, "screenshot_returned":true}` and, through the CLI, a PNG file whose path is printed | a frame of the wrong thing, or nothing |
| input (click, key, type) | `{"ok":true, "input_emitted":true}` | `permission_denied` - "GUI BATCH REJECTED BEFORE INPUT: event-posting permission is required" |
| the control tree (`apps`, `observe`, `find`) | window and control refs | `runtime_error` - "Accessibility permission is unavailable. Enable Accessibility for Computer Use Provider." |

Two traps inside those errors:

- **`gui_frame_stale` is not a permission problem.** It means the connection has not taken a
  screenshot yet, and the daemon checks that *before* the permission. Sequence the calls in one
  `batch` (a screenshot record, then the input records) and the input reaches the permission check.
- **The action names inside `--json` are the action types**: `click`, `double_click`, `move`, `drag`,
  `scroll`, `type`, `keypress`, `wait`. `gui key CTRL+S` is a *subcommand* of the CLI, not an action:
  writing `{"type":"key"}` fails with `invalid_argument` on `actions[0].type`.

### When a granted permission stops being honoured (macOS)

TCC identifies an application by its code signature. A provider that is **ad-hoc signed**
(`codesign -dv` reports `Signature=adhoc`) and rebuilt gets a new identity, and the entry the user
ticked in System Settings silently stops matching - the switch stays on, the calls keep being
refused. What worked, in this order:

```sh
<provider> daemon stop
pkill -f <provider-executable>                       # every instance, one per client session
tccutil reset Accessibility <provider bundle id>      # drop the dead entry
# then, in System Settings > Privacy & Security > Accessibility: add the .app itself, not a copy,
# and not a path under /private/var/folders/.../AppTranslocation/
<provider> call AX --args '{"mode":"apps"}'           # the check: window refs, not an error
```

Launch the app under test as a bundle (`open -a`) rather than from a background shell: an app started
from a non-GUI parent may never bring its window forward, and while input and accessibility are
refused there is no way to raise it. The screen may also be smaller than the frame the application
restored, in which case the window exists but is off-screen - visible in the process list, absent from
the capture.

## Driving the interface (accessibility)

Use the accessibility tool (`hcu__AX` where available; see [portable tools](portable-tools.md) for the CLI
route). Read labels from the tree, not from the picture.

- `mode: apps` lists the windows (`wN`); `mode: observe` with a `window_ref` gives the tree (`rN`).
- **Refs expire as soon as the UI changes**: observe again before reusing an `rN` after any click or key
  that changed the display.
- **Activate the window before any `click`** on a ref, otherwise the action is refused with
  `point_owner_mismatch` and nothing is sent.
- Finding a model fast: `set_value` on the navigator `Search...` field filters the tree and, usefully,
  **gives refs to nodes** that were `addressable=false`. `set_value` with `""` restores the full tree
  (do it before any capture of the navigator).
- Opening a model: click the `.gaml` node then `RETURN` (a double-click is not needed).
- **Context menu without a right click: `SHIFT`+`F10`** on the focused element. This is the proper
  substitute for a right click, and a keyboard-opened menu publishes its items with labels and refs,
  which a mouse-opened menu does not always do.
- Moving the active part: `F6` (useful to leave a text field before the quick-access shortcut, otherwise
  typed text lands in the editor - an accidental edit of a library model must be closed without saving,
  then the file checked on disk).
- Menu bar: `click` on the `menuitem` (File/Edit/...) opens the menu; clicking a neighbouring `menuitem`
  walks across the menus; `ESCAPE` closes. **Keyboard navigation of menus (`DOWN`/`RIGHT`) is not
  reliable through accessibility**: a batch can land on the wrong window when focus has moved and the
  expected item never appears. Drive menus with clicks.
- **Icon-only toolbar buttons** (for instance the run button of the editor) are often not exposed to
  accessibility (`addressable=false`), and no key **launches** an experiment when none is open: use the
  `Experiment <name> | Double-click to run` node of the navigator. Once one is open, however, the
  display-wide filter of `GamaKeyBindings` answers the run/pause/step/close chords in any perspective;
  reload and relaunch are deliberately ignored while the modelling perspective is active. See the table in
  [interface-state](interface-state.md).
- **Starting an experiment**: expand the `.gaml` file in the navigator - it exposes child nodes `Tags`
  and `Experiment <name> | Double-click to run`. The hint says double-click, and a genuine double click
  works; two single clicks in one batch are unreliable, and `RETURN` on the node does nothing. The
  context menu (`SHIFT`+`F10` then `Run...`) is the most reproducible route.
- The **menus of the menu bar are readable as text**: opening one publishes its items (labels *and*
  accelerators) in the accessibility tree. Read the labels from the tree rather than from the picture:
  this is how the state recorded in [interface-state](interface-state.md) was obtained.
- Systematically record in the page the interface elements that were verified (exact menu names, item
  order, view names, displayed counters): this is what exposes wrong text.

## Taking the images

```sh
# raw frame of the current desktop, or of the window you then crop
python3 skills/gama-documentation/scripts/wiki_tools.py desktop gui screenshot
# measure on that frame, then crop and annotate in one call
python3 skills/gama-documentation/scripts/wiki_tools.py image <RAW_CAPTURES>/raw.png out.png --crop X Y W H \
    --box X Y W H --arrow X1 Y1 X2 Y2 --color red --width 6
python3 skills/gama-documentation/scripts/wiki_tools.py size out.png --glob '*.png'
```

Practical rules:

- Capture the region you can justify. A full-window frame is what lets the reader locate a control; a
  client-area frame drops window chrome (and, on platforms where the menu bar belongs to the frame, drops
  the menu bar too - check before assuming the subject is in the image).
- Look at the finished image, do not trust the accessibility tree alone. A view can be collapsed to a
  few pixels, a search filter can still be applied, or a hover tooltip can sit on top of the text the
  image is supposed to show, and every one of those still reads as a healthy tree. A published capture of
  the interactive console was accepted that way with the input hint covering half of the answer: the
  tooltip follows the pointer, so move it away from the area and capture without changing the foreground
  state.
- Set the window geometry on `<CAPTURE_DISPLAY>` before capturing, and record it; usable resolution follows
  from it. Crops are measured on the frame you have just looked at, never from a remembered offset.
- For a local capture (menu, panel), rely on the geometry the tool returns rather than guessing coordinates.
- Check what is really displayed **with the accessibility tree**, not by eye: the content of a view is
  readable in its `treeitem`/`textbox /value`. A `scrollbar /value` of 0 while more content exists
  means the answer is cut off -> shorten the example or enlarge the area.
- Verify the PNG afterwards (dimensions, file size): `wiki_tools.py size`.

## Checks before committing

```sh
python3 -B skills/gama-documentation/scripts/docs.py check --tracked --out tmp/documentation-check.json
python3 -B skills/gama-documentation/scripts/docs.py images --out tmp/images.json
python3 -B skills/gama-documentation/scripts/externallinks.py --out tmp/external-links.json
python3 skills/gama-documentation/scripts/wiki_tools.py source-links --clone ../gama
git status --short                      # only the paths of this batch
```

`docs.py check` covers balanced fences, internal page links and referenced images. See
[tools](tools.md) for what each report does and does not prove.

## Known defects not to repeat

- Capturing with the navigator search filter still active (the tree shows a single branch).
- Capturing a view that was maximised by accident (the view's expand button left clicked).
- Capturing a console that still holds an error line or a failed command.
- Relying on an interface element "being visible" without having found it in the accessibility tree.
- Editing a generated file; typing into the editor believing one is talking to the command palette.

## Verifying an image without eyes

If the model has no vision, a PNG cannot be read back. Never publish an image whose content was not
checked by another channel. OCR is one channel, the accessibility tree another:

```sh
python3 skills/gama-documentation/scripts/wiki_tools.py ocr shot.png --boxes
python3 skills/gama-documentation/scripts/wiki_tools.py ocr shot.png --tile 420 --scale 3 --contains 'Validation'
python3 skills/gama-documentation/scripts/wiki_tools.py ocr <RAW_CAPTURES> --band 72 --scale 3 --pattern 'GamaRel_1[.]8|<a known stale marker>'
```

- The tiled form answers "where is this text?": one call locates a view, a tab, a status label. Then crop
  that region and OCR it before publishing.
- OCR handles menus and dialogs well (13 px text), small console or editor text badly. Fix: crop, then
  `--scale 3..5 --gray` (nearest neighbour, luma). Below 3x it mostly fails. `--invert` helps only on dark
  themes; the GAMA console is light, inverting it loses everything.
- Expect about one wrong character per word on small fonts: use OCR to confirm **presence, order and
  completeness**, never to transcribe. Transcription comes from the accessibility tree.
- The exact content of a widget is readable as `/value` in `observe` (console buffer, inspector fields,
  editor text). That is the authority; screenshots only prove layout and colour.
- Accessibility names are exposed inconsistently for SWT: some panels appear only by role, others by label.
  Try both channels, keep the cheaper.
- Convert before mixing channels: accessibility coordinates are in the desktop space (which may be scaled),
  the screenshot file is in image pixels, and the annotation tool works in the pixels of that file. Record
  the scale factor of your display once and reuse it.
- The folder form of `ocr --band` audits a whole image folder at once: it reads the title-bar band of every
  picture and reports those whose title betrays another operating system or an old installation, plus those
  where no GAMA title was found. This is how screenshots still showing the chrome and the
  `Library models` navigator of GAMA 1.8 were located inside `runningExperiments/`, and why the pages
  describing them said `Experiment ready`, `Experiment: N cycles elapsed` and `Highlight` instead of what
  2026-11 shows. Treat it as a screen, not as an oracle: OCR of a pale title bar can miss a version marker,
  so a capture you have seen to be old may still be missing from the report, and the no-title count is
  dominated by legitimate crops. Build the work list with it, then look at the pictures before deciding
  anything about an image.
- `scripts/imageinventory.py` is the register of everything that must be true about the illustrations.
  Run it from the repository root:

  ```sh
  python3 skills/gama-documentation/scripts/imageinventory.py --verdicts .goose/inventory/image-verdicts.md \
         --out .goose/inventory/image-register.md
  ```

  It reports, per image: the pages that reference it, its pixel size, whether it is referenced but absent,
  present but referenced by nothing, hotlinked from another site instead of being stored in
  `resources/images`, and whether anyone has looked at it. Two files come out of it and both are kept under
  version control: the register (`.goose/inventory/image-register.md`, regenerated, never edited by hand)
  and the verdicts (`.goose/inventory/image-verdicts.md`, the list of what was concluded and why, edited by
  hand). Verdicts are the memory of the review: an image absent from that table has not been examined, and
  the summary line `still unchecked` says how much of the work is left. Anything under `.goose/` is a dot
  folder, so it is tracked in git without becoming a published wiki page.

## Reliable input recipes

- Pointer input goes through the desktop tool (`click`, `move`, `key`, `type`, or a JSON batch). Send the
  pointer where you need it and **check the position it reports**: never trust an action whose reported
  position differs from the requested one - something else owns the pointer (typically the person working
  on the machine).
- Image to screen coordinates for a second display needs that display's origin added. Forgetting the offset
  clicks the wrong screen.
- Launching an experiment: select the node with a real click, `SHIFT`+`F10`, then `click` the `Run...`
  menuitem. A genuine double click on the `Experiment <name> | Double-click to run` node works better than
  two single clicks; the context menu beats both for reproducibility.
- Starting a second experiment closes the first through a `Closing experiment` dialog (`Yes` / `No`).
  It is a top-level window of its own: `apps` lists it, and `observe` gives its buttons refs.
- Text entry into the interactive console: `type` **with** a `ref` inserts reliably; without a ref the
  widget must already be focused. `set_value` changes the display but the following ENTER is swallowed, so
  `set_value` cannot submit a command. Read `/value` back after each step to confirm the buffer.
- `type` may report a failure while having typed the text (repeating it then duplicates the line). Check
  `/value` before retrying any input.
- Never put a `type` action in the same batch as a `keypress`: the queued key makes the text input fail.
  Send the text in its own batch and read the value back before retrying.
- Menu bar menus can be opened with a real click; measure the opened menu, and item height = height / number
  of items is enough to hit a given entry. Confirm by OCR of the frame.
- Icon-only controls (the `...` menu of a view, the run buttons of the experiment toolbar) can be invisible
  to every channel: no name, no geometry. Reach the command through the menu bar or by keyboard; when the
  control itself is the subject, a measured pixel click is the only route - and the caption must then say
  what was clicked.
- Tooltips do appear and are capturable, but they are the least reproducible state: park the pointer on the
  target, wait a few seconds, then capture **without** changing the foreground state (activating the window
  dismisses the tooltip). Budget time for this; when it will not come, document the tooltip in words rather
  than staging a picture of it. After a capture, move the pointer away from the subject: a tooltip left
  hovering over the area silently becomes part of the published image.
- To capture two open menus together (parent + submenu), take a full-screen frame and crop the union of the
  geometries you measured.
- A menu is not addressable as a window of its own on every platform: capture the window that owns it.

## When the workbench stops painting

Symptom: every capture of the client area is blank (only the title bar and menu bar are drawn) while
`observe` still reports the complete tree of views and the editor content. It happened right after
answering `Yes` to a `Closing experiment` dialog. Forcing a redraw of the window and its children, and
minimize/restore, did not bring painting back. Do not keep capturing blank frames and do not publish them:
verify the tree is still there with `observe` (which proves it is a repaint problem, not a lost UI), then
restart GAMA and redo the setup. Keep captures cheap and incremental for this reason: a restart costs the
whole navigation state.

## Things not to do

- **Do not edit the operating system's preference store (registry keys, dotfiles) to change the look of the
  application.** GAMA preferences do live in the user node of the Java runtime, which makes such an edit
  effective - and it is still the wrong tool: it bypasses the restart logic of `ThemeHelper`, it silently
  diverges from what a user sees, and it is easy to leave the machine in a state its owner did not choose.
  Change appearance through `Support > Preferences` (note that `Follow the theme of the OS` wins over
  `Theme to apply`: with follow enabled and a light system theme, the application is already light and
  nothing needs changing).
- **Do not reposition windows by enumerating untitled windows**: SWT/Eclipse keeps many invisible helper
  windows with an empty title and they all move together. Target the window whose ref you obtained from the
  accessibility tool, or set the geometry of the one window you actually opened.
