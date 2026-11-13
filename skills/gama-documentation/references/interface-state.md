# Verified state of the interface (GAMA 2026-11)

Reference for the [gama-documentation skill](../SKILL.md): what the running application actually shows: menus, items, accelerators, view names. Re-verify every release. Load this file when that part of the job is in front of you; you do not need the other references.

## C. Verified state of the interface (GAMA 2026-11)

Observed in the running application on the capture workstation (dedicated workspace, default layout,
the display used for the frames). Re-verify at every release: this is the reference used to correct the
pages that describe the interface. Menu labels and accelerators are read from the accessibility tree of
that machine; the modifier a platform displays for the same chord can differ, so confirm them again
where you work.

- Menu bar: **File, Edit, Search, Views, Support** (no Run / Project / Window / Help menu).
- File: New (Alt+Shift+N), Open File..., Import..., Close Editor, Close All Editors, Save, Save As...,
  Save All, Move..., Rename..., Refresh, Clean and Validate All, Print..., Switch Workspace..., Restart GAMA,
  Play model..., Export as playable model..., Properties, Exit.
- Views: Reset Perspective (restart required)..., Show View..., Hide Toolbar, Show Status Bar,
  Hide/Show Editor Area.
- Navigator: Data (12), Demos (31), Recipes (33), Tests (37, "not yet run"), Tutorials (5),
  User (0). No *Library* node when it is empty. Each category line carries its own description:
  `Data | Models related to data management, 12 projects`, `Recipes | Focused GAMA features
  demonstrations, 33 projects`, `Tests | Automated and manual tests for GAMA features, 37 projects,
  not yet run`, `Tutorials | Step-by-step tutorials shipped with GAMA, 5 projects`. An expanded
  `.gaml` file exposes `Imports`, `Uses`, `Tags` and then one
  `Experiment <name> | Double-click to run` node per experiment (the run hint is grey text after the
  name, and the node carries a play triangle). Data files announce their shape inline:
  `ParameterSets.csv | 2x5 | with header | delimiter: ';' | float`,
  `bounds.shp | 1 object | null | 856m x 984m`, `README.md | Generic MD file`.
  The navigator publishes no tree item to accessibility - the window offers only radios, buttons and
  toolbars - so rows are reached by measured pixel clicks, and the filter field is the one text widget
  that does answer typing.
- Views open by default: Models, Interactive console (`gaml>`), Validation ("0 errors,
  42 warnings, 2 190 others"), Outline, Navigation, plus the welcome page "Select a model in the
  navigator...", which advertises the shortcuts New Ctrl+N, Documentation Ctrl+Shift+D and
  Show Key Assist Ctrl+Shift+L.
- Status bar: a `MEM <n>%` button (memory).
- Interactive console: with no running experiment it answers "No active experiment. Start an
  experiment before evaluating a command."; `?distance_to` prints the operator documentation with its
  signatures.

### Keyboard shortcuts worth using instead of clicking

`GamaKeyBindings` installs a display-wide filter, so these work whatever has the focus, the modelling
perspective included. They save a click plus a round of image analysis:

| Keys | Effect |
| --- | --- |
| `Ctrl+P` | the product binds it to Run Experiment, but with the GAML editor in front on macOS it prints: the printing dialog answers "Cannot print: there are no printers available." Observe which command wins before telling a reader to use it |
| `Ctrl+Shift+P` | one step of the frontmost experiment |
| `Ctrl+R` | reload it (ignored while the modelling perspective is active, issue #2741) |
| `Ctrl+Shift+R` | relaunch it (same restriction) |
| `Ctrl+Shift+X` | close all the experiments |
| `Esc` | toggle fullscreen on a display |
| `Ctrl+T` | show or hide the toolbar of a display |
| `Ctrl+F` | find in a view holding a text widget (console, editor) |
| `F6` | move to the next part |
| `Shift+F10` | context menu of the focused element |
| `Alt+Shift+N` | New |
| `Ctrl+N` / `Ctrl+Shift+D` | new model / GAMA documentation, as advertised by the welcome page |

Four absences, checked in the sources rather than guessed, so that no time is spent hunting a key:

- **Preferences has no accelerator.** No `<keyBinding>` exists in the product and the `Support` menu shows
  none on its items. `Support > Preferences` stays a click, and the dialog reuses the window title
  `<workspace> - Preferences - Gama`. To reach a non-default value without that click (and without
  disturbing the user's store), assign the preference from GAML instead: see
  [screenshots](screenshots.md).
- **Nothing launches an experiment from the keyboard** when none is open: the bindings above act on the
  *frontmost* experiment and do nothing when there is none. Use the `Experiment <name> | Double-click to
  run` node of the navigator.
- `Ctrl+Shift+H` is still printed as the hint of the navigator search field, but its handler is commented
  out in `GamaKeyBindings`: pressing it does nothing. Set the value of the field instead, which also makes
  the filtered nodes addressable.
- The Eclipse quick access (`Ctrl+3`) opens only when the focus is not in a text field: nothing happened
  with the GAML editor focused. Move the focus with `F6` first, as the [capture notes](capture-notes.md) explain.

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


### States that have been reproduced in the application (2026-11, light theme, fresh workspace)

How to get the interface into the shape an illustration needs, verified by doing it:

- **Run an experiment.** Filter the navigator to the model, select the `Experiment <name> | Double-
  click to run` node, press `SHIFT`+`F10` and choose **Run...**. The label promises a double-click;
  two quick clicks are unreliable and the editor's run button is icon-only, so the context menu is
  the path that works. A real `double_click` on that node does open the experiment, and then the
  workbench waits: see the batch bullet below.
- **Run a batch experiment, and start it.** A batch does not begin when it is opened. Double-clicking
  its experiment node loads it into the simulation perspective with the status field reading
  **Batch ready. Click run to begin.** and the information bar `Experiment: 0 cycle elapsed`; the
  parameters view then holds three collapsed sections - `Parameters to explore`, `Batch experiment`,
  and `Exploration experiment` or `Calibration experiment` after the method - which expand on their
  `>>` glyph even before the run, so the *plan* lines (stop condition, sampling, space) are readable
  while the *result* lines (fitness, best set) are not. Nothing advances
  until **Run** (the green triangle of the experiment toolbar) is pressed. A capture of a batch taken
  before that click documents a stopped experiment - the cycle counter and any fitness are absent.
  Once running, the bar names the simulation being stepped,
  `Simulation 77: 22 cycles elapsed [00:00:22]`, turns teal, and the toolbar shows **Pause** where
  **Run** was while **Step** greys out. When the batch ends the bar goes black and reads
  `Experiment: <c> cycles elapsed`, and **Run**, **Step** and the delay slider are *withdrawn*, not
  greyed: only **Synchronize**, **Reload** and **Close** remain, at the positions Run/Step/slider used to
  occupy. `Ctrl+Shift+R` did not relaunch a finished batch whose editor tab was in front; nor did the
  reload or restart buttons - a finished batch is re-run by closing the experiment and double-clicking
  its node again.
- **The status field is a journal, and is not accessible.** The wide field at the right of the
  experiment toolbar holds one message and its own arrow opens a timestamped history of every message
  it showed, newest first. Neither the field nor its rows appear in the accessibility tree (`find` on
  role `combo box` and on the text `Idle` return nothing), so it must be driven by measured pixels: the
  arrow sits at the right edge of the field (x≈1099, y≈51 on a 1186-wide window). Its buttons are not
  what they look like: the magnifier is *Search GAML reference* (named so by accessibility) and the bin
  runs the **garbage collector** - tooltip `Memory used: 102M over 14564M. Click to free unused
  memory` - posting `Memory after garbage collection: 287M` as a new row; neither clears the journal.
  Batch messages observed: `Initializing simulations`, `Instantiating agents`,
  `Disposing Simulation <n>`, `<parameter> -: <value>`, `<n> simulations finished | <r> running |
  <w> waiting`, `Batch over. <n> runs, <m> simulations.` The field's icon is a clock at rest and a
  green pair of arrows while stepping. Field and rows clip their text at the panel width.
- **The information bar opens a panel, and the delay slider runs backwards from what users expect.** The
  arrow at the right of the bar (x≈207, y≈51 on a 1186-wide window) opens `SimulationPopupMenu`: one row
  per agent with a clock - the experiment, then each simulation - giving `Durations: cycle 67ms; average
  26ms; total 8873`. Hovering the bar for eight seconds produces no tooltip: the durations live in that
  panel, not in a tooltip, and the same is true of the buttons (only ~1 in 6 hovers shows a tooltip at
  all, so capture tooltips by hovering twice and comparing, or fall back to the accessibility names).
  With a batch running four simulations in parallel the panel was seen holding one row for the experiment
  and one per live simulation, each with its own coloured disc, so the per-simulation rows are confirmed,
  not inferred. The cycle-delay slider is at its **right** end for no delay (the default, 0) and must be
  dragged **left** to slow the experiment; at the left end this model paced one cycle per second
  (`cycle 887ms`). That floor is what a `step` may not go below, which makes it a control on the reading
  of the visualisation rather than on the simulation, and the same value can be set on the experiment in
  the model. The bar is teal at times and black at others - both were seen while an experiment was
  running - so do not document the colour as a state machine until the rule is pinned down. The third
  circular button is **Synchronize** (`Synchronizes the experiment with its outputs`), not a restart;
  `Restart` is not a command of this release.
- **The toolbar collapses, and its buttons move.** When nothing is stepping, run, step and the delay
  slider are withdrawn from the toolbar rather than greyed out, and the remaining `Synchronize`, `Reload`
  and `Close` slide left into their positions. Measured at the loaded state, run ≈ x 234, step ≈ 256,
  slider 270-335, the three circular buttons ≈ 345/365/385; on a finished batch the same three sat at
  ≈ 236/260/273. A click aimed from memory of the first layout therefore hits the wrong control, which is
  how a `Close` was taken for a `Reload`. Re-measure the toolbar from the current frame before any click
  on it.
- **Status circles of the navigator.** `VirtualContent.DESCRIPTORS` maps the highest problem severity
  of a resource to the overlay: no problem **or** information -> green (`overlay.ok`), warning ->
  orange (`overlay.warning`), error -> red (`overlay.error`), closed project -> grey, model with live
  validation switched off -> the "paused" overlay. Severity propagates upwards: a single error anywhere
  turns its project's circle red and the folders above it as well, and one warning is enough to lose the
  green, so a red category node says only that *something* below it fails. Red means a compilation error,
  orange warnings, green nothing reported.
- **A red and a green circle side by side** requires a project of the `User` category, built through
  the interface: right-click `User` > `New... > Project...` (dialog "New GAMA Project": `Project
  name:`, `Group (optional):`, `Configure as a test project (located in the 'Tests' directory of the
  workspace)`, `Create a new model file`), which yields `includes/` + `models/`; then right-click the
  project > `New... > Model...` for the first model, and duplicate it with `Copy` / `Paste` (the
  `Name Conflict` dialog proposes the next name). Type the error in the editor of the copy and save:
  Validation then reports exactly one error ("Block definition does not begin or end correctly") on
  that file only, and the two circles differ.
- **Project context menu** (a project node): `New...`, `Import...`, `Export...`, `Reveal in OS`,
  `Properties`, `Rename...`, `Copy`, `Paste`, `Delete`, `Close Project`, `Refresh`,
  `Clean and update workspace...`, `Configure`, `Local history...`. A **model file** node instead
  offers `Imported by...` and `Export as playable model...` and no `New...`; a **library category**
  offers only `New...`-free items and greys out `Copy`, `Paste`, `Delete` and `Refresh`.
- **Delete dialog** is titled `Delete Resources`, asks "Remove project '<name>' from the workspace?",
  shows `Project location:` and a `Preview >` button, and its box `Delete project contents on disk
  (cannot be undone)` is **unchecked by default**.
- **New GAML file wizard**, page "New model": two tabs, **Model** and **Standalone experiment**. The
  Model tab has `Name:` (model name), `Container:` with a browse button, `File name:`, `Skills:`,
  `Control:` (default `reflex`), and the collapsible sections **Advanced**, **Attributes**,
  **Documentation**. The Attributes section lists the built-in `agent`/`model` attributes (Name /
  Type / From) with `Add...`, `Remove`, a `Redefine` box and `Name`, `Type`, `Initial value`,
  `Update` editors. There is no "empty versus skeleton" choice on this page.
- **Navigator view menu** (the `...` control at the right of the filter field, unreadable by
  accessibility, reachable by a measured pixel click): `Show:` `Metadata`, `Hidden files`,
  `Model elements`, `Plugin`, `Modification date` (then `Most recent first`), and `Search in:`
  `Only titles`. The `Model elements` box is what adds the **Contents** node to a model, and all of
  these are hidden preferences (`pref_navigator_display_*`, `.hidden()`), so they are reachable
  nowhere else.
- **The filter field is labelled `Search...`**, filters as you type over project names, model names
  and tags, shows a cross to clear itself, and expands what it keeps.
- **Preferences view**: eight tabs (`Interface`, `Theme`, `Editors`, `Execution`, `Displays`,
  `Network`, `Data and Operators`, `Advanced`), collapsible named groups, one line per preference
  with a Yes/No pair, a slider plus its numeric field, a text field with `+ - x`, a combo, a colour
  chip, and a cross to drop the line from the view; the bottom bar holds `Revert to defaults`,
  `Advanced...`, `Import...`, `Export to GAML`, `Export to preferences`, `Cancel`, `Save`. The entry
  point is **Support > Preferences** on every OS.
- **Interactive console**: the attachment to a running experiment is printed in the console body
  (`Interacting with simulation Simulation 0`, or `Interacting with platform gama` without one), not
  in the header; the reminder of the three inputs is the tooltip of the prompt line and the
  `Console help` entry of the view menu; with no experiment the answer begins with `> `.

## The views the release registers (read from the installed plugin.xml)

Source: every `org.eclipse.ui.views` contribution in the `plugin.xml` of the `gama.*` plugins of the
installed build (`gama.api`/`gama.ui.*`, 2026.11.0). This is the authoritative list of what **Views > Show
View** can offer; a view absent from it is not a view of this release, whatever an older manual says.

| plugin | view label | class |
|---|---|---|
| gama.ui.navigator | Models | `gama.ui.navigator.view.GamaNavigator` |
| gama.ui.editor | Outline | `gama.ui.views.GamaOutlineView` |
| gama.ui.editor | Validation | `org.eclipse.ui.internal.views.markers.SyntaxErrors` |
| gama.ui.editor | Templates | `gaml.compiler.ui.templates.TemplatesView` |
| gama.ui.editor | Navigation | `gama.ui.views.GamaMinimapView` |
| gama.ui.shared | Interactive console | `gama.ui.shared.views.InteractiveConsoleView` |
| gama.ui.shared | Tests | `gama.ui.shared.views.TestView` |
| gama.ui.experiment | Console | `gama.ui.experiment.views.console.ConsoleView` |
| gama.ui.experiment | Server Console | `gama.ui.experiment.views.console.ServerConsoleView` |
| gama.ui.experiment | Errors | `gama.ui.experiment.views.ErrorView` |
| gama.ui.experiment | Parameters | `gama.ui.experiment.views.inspectors.ExperimentParametersView` |
| gama.ui.experiment | Inspector | `gama.ui.experiment.views.inspectors.AgentInspectView` |
| gama.ui.experiment | Monitors | `gama.ui.experiment.views.inspectors.MonitorView` |
| gama.ui.experiment | Browser | `gama.ui.experiment.views.inspectors.PopulationInspector` |
| gama.ui.experiment | User Control | `gama.ui.shared.views.UserControlView` |
| gama.ui.display.java2d | Display | `gama.ui.display.java2d.AWTDisplayView` |
| gama.ui.display.opengl4 | 3D | `gama.ui.display.opengl4.view.OpenGLDisplayView` |
| gama.ui.export | Home | `gama.ui.export.launcher.LauncherHomeView` |

Consequences already used on the pages: the navigator of the documentation is the **Models** view (never
"Project Explorer"/"Package Explorer"); the errors of a running experiment belong to the **Errors** view of
`gama.ui.experiment`, distinct from **Validation** (which is the marker view of the modelling perspective);
inspectors and monitors are two views, not one; a Java2D display and an OpenGL display are different
contributions of the same class of output ("Display" and "3D").

## What the shipped library actually contains (read from `gama.library` jar, 2026-11)

Extracting `models/` from the library jar of the installed build gives **four** top-level folders:
`Data`, `Demos`, `Recipes`, `Tutorials` (325 `.gaml` files). This is what a `import "<Category>/..."` path
must start with, and what a page may tell a reader to open.

It is not the same list as the categories of the Models view (Data, Demos, Recipes, Tests, Tutorials, User):
`Tests` and `User` are view categories fed by other sources, not folders of the library. A page that sends
the reader to `Toy Models`, `GAML Syntax`, `Model Exploration`, `Case Studies`, `Modeling` or
`Visualization and User Interaction` names the **pre-2026-11** structure, which
`Changelog.md` records as replaced ("8 top-level categories ... replaced by 4 main categories plus a new
`recipes/` folder") - verified against the jar, not against the changelog alone.

## What the shipped library contains

The `models/` tree of the `gama.library` bundle of this release has four top-level folders - `Data`,
`Demos`, `Recipes`, `Tutorials` - holding 325 `.gaml` files. Those four names are the ones a page uses
when it sends a reader to the models of the library itself.

They are not the whole of what the release ships, and a page must not say they are. Every installed
plugin may contribute its own `models/` tree, and here 21 of them do: 631 `.gaml` files in total, of
which 306 come from outside `gama.library` (`gama.core` 103, `gama.api` 8, and one folder per extension -
`maths` and `network` 24 each, `database` 19, `physics` 19, `dataframe` 14, `bdi` and `stats` 15 each,
`fipa` and `serialize` 13 each, `batch` 6, `traffic` 6, `image` 8, `osm` and `pedestrian` 4 each,
`geopackage` and `kml` 3 each, `gml` and `rds` 2 each, `sound` 1). Counting only `*.jar` misses them: two
of these plugins are installed as unpacked directories beside the jars. The contributing folders use the
same category names (`Recipes/Define Batch Experiments`, `Tests/Batch Tests`), so a reader can be sent to
a recipe or a test that `gama.library` does not contain - and the page has to say that the model comes
with an extension, because it disappears when the extension is not installed.

They are not the categories of the Models view (Data, Demos, Recipes, Tests, Tutorials, User): `Tests`
and `User` are view categories fed from elsewhere, not folders of `gama.library` - `Tests` is filled by
the `models/Tests` trees of the extensions.

A page that sends the reader to `Toy Models`, `GAML Syntax`, `Model Exploration`, `Case Studies`,
`Modeling` or `Visualization and User Interaction` names the structure this release replaced: the
changelog records eight top-level categories giving way to four plus a new `recipes/` folder.

## The menu bar of the modelling perspective, read on screen (2026-11, macOS)

Observed by opening each menu of the installed build on a fresh workspace. The bar reads
`Gama · File · Edit · Search · Views · Support` - no Run, Project, Window or Help.

| menu | entries, in order |
|---|---|
| Gama (application) | About Gama · **Settings...** `Cmd+,` · Services ▸ · Hide Gama `Cmd+H` · Hide Others `Cmd+Opt+H` · Show All · Quit Gama `Cmd+Q` |
| Edit | Undo `Cmd+Z` · Redo `Cmd+Shift+Z` · Cut `Cmd+X` · Copy `Cmd+C` · Paste `Cmd+V` · Delete · Select All `Cmd+A` · Find |
| Views | Window ▸ · Reset Perspective (restart required)... · **Show View... ▸** · Hide Toolbar · Show Status Bar · Hide/Show Editor Area |
| Views ▸ Show View... | Console · Interactive Console · Server Console · Models · Navigation · Outline · Validation · Other... `Cmd+Shift+Q` |
| Support | Documentation... `Cmd+Shift+D` · Install GAMA extensions... ▸ · Install third-party extensions... · Check for updates... · Manage extensions... · Toggle Command Descriptions · Show Command Shortcuts... `Cmd+Shift+L` |

Three consequences for the documentation:

- The preferences and the About dialog are **not** in the Support menu on macOS: the system moves them
  to the application menu, where the entry is labelled **Settings...**. A page that tells a reader to
  open "Support > Preferences" is wrong on this platform.
- The Views menu holds **Show View...**, not the views themselves; on a quiet workbench the submenu
  lists only the seven entries above. The views of a running experiment (Display, Parameters, Console,
  Monitors, Inspector, Browser, User Control) and commands tied to a simulation - the `Add Monitor`
  entry of the Views menu, which the product contributes under a "simulation ready" condition - appear
  only while a simulation runs. Capture them from a running experiment, not from this state.
- `File` and `Search` were not opened successfully (the click kept landing after the menu had closed);
  their contents are still to be read on screen. The application's own description of them is in
  `gama.ui.shared`, and the earlier menu-contribution reading lists File as New, Open File, Import,
  Save, Clean and Validate All, Restart GAMA, Play model, Export as playable model, Properties, Exit.

## The workspace dialogs, read on screen (2026-11, macOS)

Launch shows a splash ("GAMA 2026-11", "26 GAMA extensions loaded", the project URL, "© UMMISCO")
behind a modal titled **GAMA Models Workspace**: the line "Choose a Workspace to store your models,
settings, etc.", the line "Your workspace is where settings and files of your Gama models will be
stored.", a **GAMA Workspace** combo box pre-filled with the last workspace and a menu of recent ones,
a **Remember** check box, **Browse...**, **Cancel** and **OK**. There is no "Clone existing workspace"
control; older pictures show one.

Confirmations that can come after it, both with **No** and **Yes**:

- **New Workspace** - "The directory '<path>/.gama_application_workspace' exists but is not identified
  as a GAMA workspace. Would you like to use it anyway ?"
A workspace GAMA accepts contains `.metadata` and a `.gama_application_workspace` marker directory.
On a workspace created by GAMA itself the workbench opens on the empty-editor hint ("Select a model in
the navigator, create a new model file or consult the documentation to get started !", with Show Key
Assist `Cmd+Shift+?`, New `Cmd+N`, Documentation `Cmd+Shift+D`); no welcome page was observed opening
by itself.

## Agent menus and the inspector (2026-11, verified on Demos/Multi-Level Usage/Balls, Groups and Clouds.gaml)

- Right-clicking an agent drawn in a display opens `Presentation >`, `World >`, `Browse agents...`, a greyed
  `Agents` header, and one entry per agent under the cursor (`group19009`). That entry's submenu is the
  individual agent menu: under `Actions`, **Inspect**, **Focus on all displays**, **Highlight on all
  displays**, **Focus on this display**, **Kill**; under `Micro-populations`, one `Population of <species>`
  entry per species the agent hosts (`Population of ball_in_group`). The page listing the predefined
  actions must therefore hold five, not four.
- The same individual menu is reachable from `Agents > Simulation 0 > Population of <species> > Agents >
  <group of fifty> > <agent>`, and the population submenu also offers `Browse <species> population...`.
- **`Inspect` opens a window only when the agent survives the click.** On this model, whose groups are
  created and dissolved every few cycles, choosing Inspect on a running experiment produced no inspector at
  all, from either route; pausing the experiment first opened it immediately, as a tab named
  `Inspect: {group19009}` with one field per attribute (typed: point as `x`/`y` boxes, colour as a swatch
  with its components, geometry as its points, agent reference as `ball(254666)`, list of agents as names)
  plus an `Actions` row holding a `Select...` drop-down.
