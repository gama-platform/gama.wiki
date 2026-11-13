# Capture workstation notes

Dated operational evidence from the GAMA 2026-11 capture campaigns: what the tools really do when driving
the product. It is not a command reference: the commands are in [portable tools](portable-tools.md) and the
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
   (a) is **the illustration**; (b) is a **companion** that may only be published next to it. A bare
   menu, a bare toolbar strip, a bare view is never an illustration of a state, however sharp its
   pixels: what a reader learns from a 222x316 picture of a context menu is that some menu exists.
   When a page already has a whole-window picture, do not replace it with a crop of the same subject -
   the crop is what was missing, not what was there.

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



## Reaching the workbench

- Launch the product executable inside the installation rather than the bundle through the
  platform's application launcher. A bundle that still carries a download quarantine attribute can be
  refused by the platform's security assessment with a message that the application "is damaged" and
  should be moved to the Trash. Cancel is the only safe answer there: the other button deletes the
  release under documentation. On macOS `open -a` takes the assessed route and the executable under
  `Contents/MacOS/` does not.
- Do not pass a workspace on the command line (`-data`). The build rejects it - "The workspace provided
  cannot be used. Please change it" - even when a copy of the product `.ini` has had its `-data` /
  `@noDefault` pair deleted; that pair occupies two lines, so a single-line pattern removes neither.
  Answer the application's own chooser instead, which writes the workspace, its `.metadata` and the
  `.gama_application_workspace` marker and opens the workbench.
- Two dialogs belong to that choice and both are worth knowing before driving it: the chooser itself,
  with a "GAMA Workspace" field, a **Remember** check box, **Browse...**, **Cancel** and **OK**; and, for a
  folder that exists without the marker, a confirmation titled **New Workspace** offering **No** and
  **Yes**. Pictures of this dialog from older releases show a "Clone existing workspace" control that
  the current release does not have.
- Full-screen the workbench before shooting: the application gains a desktop of its own, other windows
  stop intruding, and every frame contains only GAMA. `^⌘F` toggles it on macOS. GAMA then prints its
  own notice in the editor area ("You have gone full screen...", with a "Do not show again" box);
  dismissing that box writes a preference, so crop around it or ask first.

## Driving the desktop tools

- One desktop has one owner. While a capture daemon owns it, the in-process server of the same toolchain
  refuses to send input and says so, although reading still works: route input through the verb that
  attaches to the daemon. That verb takes a list of `{"tool": ..., "args": ...}` records, so an entire
  sequence - frame, click, key, type, confirmation frame - travels over one connection.
- Screen capture, input and the control tree are three separate platform permissions with three separate
  failures. A successful frame proves nothing about clicks. Check each with a single call before planning
  work that depends on it, and restart the tool's provider process after changing a grant. Where the
  platform identifies applications by code signature, an ad-hoc signed build loses its grant silently when
  it is rebuilt: the entry remains enabled while every call is refused, and it has to be removed and added
  again rather than merely re-ticked.
- **An accepted action is not an action that reached the right window.** The tools report input as
  emitted; they do not say which widget consumed it. Before any sequence, confirm the target is the active
  window (list the windows and check the one marked active), and confirm no dialog is open. A modal left
  standing from a previous step swallows every click, and hours can go by concluding that a button "does
  nothing" when in fact nothing was ever delivered to the window underneath. `ESCAPE` closes what the frame
  shows as a dialog; re-read the frame afterwards rather than assuming it did.
- Take a frame, look at it, then act on coordinates taken from that same frame. Coordinates belong to the
  frame; a click sent from memory reaches whichever window came forward in the meantime, and a key
  combination sent without checking selects text in someone else's application.
- Element references are renumbered per connection. Issue the observation and the action that uses its
  references in one batch; a reference carried over from another process is rejected as stale. Selecting a
  window by title is refused while any application reports an incomplete window inventory, which is common
  while browsers run helper processes - activate by reference from the same batch instead.
- Shapes that the tools accept, which the error messages do not always make obvious: in an accessibility
  `act` step, `click` and `set_value` require a reference, not a query (queries belong to `find`); `wait`
  takes `timeout_ms`, `window`, `gone` and `state`; the pixel action types are `click`, `double_click`,
  `move`, `drag`, `scroll`, `type`, `keypress` and `wait` - `key` exists only as a subcommand.
- Check the size of the desktop before planning any menu or dialog capture. Compare the frame the tool
  returns with the panel's native resolution: a laptop reporting 2880x1864 Retina while every frame comes
  back 1186x768 is running a "larger text" scaled preset, and tools that capture in points rather than
  physical pixels will deliver menu text too small to read. Ask for the largest scaled resolution (the
  display settings' "More Space" end of the range) before shooting; it changes the reader's own screen, so
  it is a request, not a setting to change unasked.
- Review the finished file, not the frame it came from. After the last crop, frame and arrow, open the
  published image and read its labels at 1:1: text that cannot be read, a menu title cut in half, a last
  item missing from the list or a red frame sitting outside the image are all reasons to redo the capture.
  Place frames from the crop with a margin of at least 8 px, never by arithmetic on the original frame, and
  keep the whole element - including the bar or title it belongs to - inside the crop.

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

### Shoot text with `zoom`, not with the desktop frame

A desktop frame is taken in *points*, not in physical pixels: on the machine used for these notes a
2880x1864 Retina panel comes back 1186x768. Menu items, dialog labels and console text are unreadable at
that scale, and no amount of cropping recovers detail that was never captured. The action that does is
`zoom` with a `region`:

```sh
# the region is in desktop (point) coordinates, [x0, y0, x1, y1], and it must be the only action
printf '[{"tool":"GUI","args":{"actions":[{"type":"zoom","region":[852,637,975,768]}]}}]' > /tmp/z.json
<the desktop tool> batch /tmp/z.json --text      # through the batch verb, not the single-call one
```

- **Magnification comes from the size of the region**, and the output is capped near 1366x768. A region
  123 points wide comes back 721 px across (~6x, crisp); a region spanning the whole desktop comes back
  barely larger than the desktop frame and is no clearer. So shoot a control, a menu, a view - not the
  window - and take the surrounding context from a separate, deliberate full-window shot.
- **Crop before the zoom, never after.** Choosing the region in desktop coordinates is what earns the
  resolution; cropping the returned file afterwards throws most of it away (a 1366x768 zoom cropped to
  268x288 is worse than the same crop taken as a 118-point region).
- **The region must lie inside the desktop.** Asking for a row below the last one returns nothing at all,
  with no error to read - a missing file, not a complaint.
- Send `zoom` **alone** in its own call and through the batch verb; asked of the single-call route it
  silently answers with the whole desktop frame, which looks like success.
- Read labels off the zoom, and never off a downsampled frame. A page was "corrected" from a nine-pixel
  label that turned out to be read wrongly; the zoom showed the original text had been right all along.
  When a picture and a page disagree, re-measure the picture before editing the page.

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
- Publishing the detail without the host. Three images were taken this way on 2026-11-12 (a context
  menu at 222x316, a layer menu at 721x768, two toolbar strips 26 points tall), and all three were
  withdrawn the same day: they were sharp, and useless. Two of them had also been written over older
  whole-window pictures, which were blurrier but showed where the thing was.
- Slicing the subject: a region that starts mid-toolbar or ends mid-menu. Frame the whole element with
  a margin, including the bar it belongs to, and read the result before publishing.
- Capturing a view that was maximised by accident (the view's expand button left clicked).
- Capturing a console that still holds an error line or a failed command.
- Relying on an interface element "being visible" without having found it in the accessibility tree.
- Publishing an image under a caption that describes another state. A picture of a layer's menu does not
  belong where the text promises the menu of the display itself: restore the file that did, and give the new
  one a name that says what it shows.
- Taking a label, a value or a line of code from a downsampled frame and editing a page to match it.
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

- Press the experiment toolbar by accessibility ref, not by pixel. Its buttons carry their tooltips as
  names - `Runs or pauses the current experiment (⌘P)`, `Advance the experiment step by step`,
  `Reloads the current experiment (⌘R)`, `Closes the current experiment (⇧⌘X)` - so `find` on role
  `button` returns them and `act` clicks them. A pixel click on a control of a window that is not key is
  spent activating the window and does not reach the button: the tell-tale is a uniformly dimmed
  workbench. If everything looks grey, look for a modal dialog first - a
  `Do you want to close experiment '<x>' of model '<y>' ?` box left unanswered blocks the whole window
  while staying behind other applications.
- To change the Models view filter, double-click inside the field to select the word and type the new
  one; a `type` that only appends leaves a filter that matches nothing. Press `Return` afterwards: the
  tree refreshes on the key, not on the text. Sections of the parameters view open on their own `>>`
  glyph; the two round buttons of the header toggle *all* of them and can collapse what you just opened.
- Never send text to a widget you have not read back. The pencil at the far left of the experiment
  toolbar (x≈11, y≈51) is the perspective toggle: it switches to the modelling perspective (accessibility
  names it `Open modeling perspective`) and the editor of the last opened model takes focus, so a `type`
  aimed at a search box goes into the source instead. The same position in the modelling perspective
  carries the reverse button, `Open simulation perspective`. Library models are read from inside the
  installed bundle - the window title of a running one shows the path
  `.../configuration/org.eclipse.osgi/<n>/0/.cp/models/...` - and the capture workspace holds no `.gaml`,
  so such an edit cannot reach disk, but it does dirty the editor. After a stray keystroke: undo, compare
  the affected lines against the jar's copy (`unzip -p <plugin jar> 'models/<path>'`), and confirm no save
  dialog appeared.
- **Reaching the macOS menus.** The menu bar is auto-hidden: park the pointer on the topmost pixel row
  (`move` to x anywhere, y=1) and wait four to five seconds, and it slides in and stays in the desktop
  capture. Menu titles then take ordinary pixel clicks (with an experiment running the bar reads
  `Gama File Edit Search Experiment Agents Views Support`; `Agents` ≈ x 230, `Views` ≈ x 268, both at
  y≈13). Accessibility is the wrong tool here: the entries appear with role `generic` under a single
  `menubar`, and an accessibility click on one completes without opening anything. Once a menu is open,
  a submenu needs the pointer held on its parent row for three to five seconds, and a second `click` on
  the menu title closes the menu instead of re-opening it. Native menus are separate windows, so crop the
  figure from a full-desktop screenshot rather than a window-scoped observation.
- **Publish nothing that was enlarged on the way in.** A crop of a `zoom` result is an upscale of a
  region the tool already interpolated, and it reads as blur in the wiki. Take the full-desktop screenshot
  and crop that, at 1:1. Text that is too small to read at 1:1 is a framing problem (crop tighter), not a
  reason to upscale.
- A keystroke that is accepted is not a keystroke that arrived. Text sent to a widget through the desktop
  tool can lose close to half of its characters while every call reports success, and a small icon button
  (the cross that clears a filter field) can sit exactly under the pointer and never answer a click. Read
  the content back - the widget's `/value` in `observe`, or a `zoom` of the field - after every entry, and
  correct it one `BACKSPACE` at a time, verifying between presses, rather than re-sending the word.
- Give every frame its own file name. A screenshot or zoom call returns an image each time, so a campaign
  that reuses one output directory overwrites `shot-01.png, shot-02.png, …` on every call: the good frame
  of the third pass is gone by the twelfth. Copy a frame out under a name that says what it shows as soon
  as it is worth keeping.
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
  Change appearance through the preferences of the product: **Support > Preferences** on Linux and
  Windows, and on macOS the menu that carries the name of the product, **Settings...** (`Cmd+,`) - the
  Support menu there holds Documentation, the extension commands and the update commands, but neither
  Preferences nor About. Note that `Follow the theme of the OS` wins over `Theme to apply`: with follow
  enabled and a light system theme, the application is already light and nothing needs changing. The
  appearance of the editor is set in the **Theme** tab, whose two colour tables are independent of the
  interface theme: a dark background typed into the *light* table yields a light application with an
  unreadable editor, and **Revert to defaults** (which warns that a restart follows immediately) is the
  way back.
- **Do not reposition windows by enumerating untitled windows**: SWT/Eclipse keeps many invisible helper
  windows with an empty title and they all move together. Target the window whose ref you obtained from the
  accessibility tool, or set the geometry of the one window you actually opened.

## Operating the native menus and the Models view (2026-11)

- **Keep the whole menu cascade inside one input session.** A native menu survives only as long as the
  pointer stream is continuous: opening `Agents`, then hovering `Simulation 0`, then a population, then an
  agent works in a single batch of actions, while the same steps issued as separate calls let the menu
  dismiss between them (the batch reports success and the next frame shows an ordinary workbench). Read the
  row positions from the screenshot that ends the batch, then run the next batch.
- **Re-activate Gama before pixel input.** `open -a /Applications/Gama.app` immediately before a call is
  enough to make its window frontmost; without it, clicks and keystrokes land on whatever raised itself
  (Goose's own window, or GitHub Desktop during a push), and the tool reports success for input delivered
  to the wrong application. Screenshot first, check the title bar, then act.
- **The Models view filter is not accessible**, so it can only be driven by pixels, and its dark circle at
  the right of the field is a *case* toggle, not a clear button: clicking it leaves the text in place.
  To replace a filter: click the field, `Cmd+A`, type the new word, `Return`. Typing loses characters
  regularly (`Balls` arrived as `Ball`, `RegressionBa`), so read the field back from the screenshot before
  judging the tree empty; a shorter word usually matches anyway.
- **Row positions come from the frame, never from memory.** A submenu of the Agents menu sits one row lower
  than the entry that opened it, and hovering a few pixels below the last row closes the whole menu.
