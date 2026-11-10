# Verified state of the interface (GAMA 2026-11)  Reference for the [gama-documentation skill](../SKILL.md): what the running application actually shows: menus, items, accelerators, view names. Re-verify every release. Load this file when that part of the job is in front of you; you do not need the other references. 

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
