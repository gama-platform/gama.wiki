# Migrating from GAMA 2025-06 to 2026-11

This page lists all breaking changes and deprecations between GAMA 2025-06 and 2026-11, with guidance on how to update your models.

For a complete list of all changes, see the [Changelog](Changelog).

## Before You Start

1. **Back up your models** before applying any changes.
2. **Run the auto-upgrade tool** on your models. Selecting projects, folders or `.gaml` files in the navigator and choosing **"Convert to GAMA 2026 syntax..."** in the contextual menu rewrites every `.gaml` and `.experiment` file below the selection to the new syntax (`diffuse`, `transition`, `with:` pairs, arrow braces, `do` parentheses, display and experiment names, etc.). Files are modified in place, so commit or back up first. The same converter can be run from the command line on a directory of models: `java gaml.compiler.transition.GamlFileProcessor <root> [--dry-run]` (with `--dry-run`, changes are only previewed, no file is written).
3. **Read the full Changelog** - [Major changes from 2025-06 to 2026-11](Changelog) covers everything listed here plus all new features and improvements.

## Additional migration topics in the repository guide

The repository's [GAMA 2026 Migration Guide](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md)
is the complete, maintained reference. In addition to the changes summarized below, it documents the
following topics in the same order as the guide:

| Topic | What to review |
|---|---|
| [Optional Copilot integration](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#optional-copilot-integration-and-pre-workbench-initialization) | Remove the former core feature/profile from custom builds and resolve the optional integration from its dedicated p2 site. |
| [Runtime baseline](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#1-jdk-25--eclipse-2026-03) and [binary saves](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#binary-serialization-compatibility) | Rebuild Java plugins for JDK 25 / Eclipse 2026-03; FST binary saves must be regenerated for Apache Fory. |
| [Classes, objects and persistent shell contexts](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#2-new-oop-constructs-in-gaml-class-and-object) | Use the new non-agent GAML classes where appropriate; review Java-backed class construction and persistent command contexts. |
| [Asynchronous file saving](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#6-asynchronous-file-saving) | Plugin save delegates must opt in and copy data before background work; never use an `IScope` from the worker. |
| [Experiment and simulation ownership](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#experiment-and-simulation-ownership) | Select the intended simulation explicitly and review experiment parameters, commands, actions and population access. |
| [Presentation variables and output locals](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#presentation-variables-in-experiments-migrate-to-output-locals) | Move presentation-only state into output locals and choose its owner and lifetime deliberately. |
| [Container argument types](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#explicit-container-types-for-built-in-action-arguments) and [nil versus empty](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#lists-and-maps-absence-is-not-emptiness-765) | Declare compatible graph/list/map types; distinguish an absent `nil` container from an explicitly empty one. |
| [Species attributes and grid matrices](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#species-attribute-brackets-and-grid-matrices) | Bracket reads are typed snapshots (lists for ordinary species, matrices for grids); assign results back to update agents. |
| [Display coordinates, maps, OBJ and charts](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#1-gaml-language-syntax-changes) | Review overlay coordinate units, viewport dimensions and mouse aliases, OpenGL map ordering, OBJ face geometry and dynamic chart legends. |
| [Execution controls and removed preferences](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#18-execution-controls-pause-resume-and-paused) | Use experiment-owned pause controls and `parallel:` / `group_parameter_sets:` instead of removed simulation preferences. |
| [Operator and data semantics](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#110-operator-and-data-semantics) | Check SQL/dataframe results, XML structure, Unicode indices, numeric and geometry semantics, matrices and random reproducibility. |
| [Interaction, packaging and clients](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#111-interaction-packaging-and-clients) | Review macOS camera modifiers, `.gamx` playable packages, server defaults and Python / TypeScript client API changes. |
| [Java extension APIs](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#2-java-annotations--import-path-changed) | Update annotation imports, temporary declarations and facet compilation contexts; review `IAgent`, population, `gama.api`, factory and casting changes. |
| [Plugin model packaging](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#8-contributing-models-from-a-plugin) | Replace the removed `gama.models` extension point with the conventional `models/<category>/` layout. |

## GAML Language Changes

### Experiment execution controls and pause state

**GAMA 2026-11:** execution control now belongs to the experiment agent. Simulation/model-species `pause` and `resume` remain compatible but are deprecated delegates; both keep their legacy `nil` return.

| Before | Replacement |
|---|---|
| `do pause();` in `global` or on a simulation | `ask experiment { do pause(); }` |
| `do resume();` in `global` or on a simulation | `ask experiment { do play(); }` |
| Reading simulation `paused` for scheduler pause | `experiment.is_paused` |
| Reading simulation `paused` for user hold | `simulation.is_on_user_hold` |
| `paused <- true;` (formerly ineffective) | `ask experiment { do pause(); }` |
| `paused <- false;` (formerly ineffective) | `ask experiment { do play(); }` |

Simulation `paused` is now **read-only and deprecated**. Its getter keeps the combined controller-pause/user-hold meaning. With an active controller, use
`experiment.is_paused or simulation.is_on_user_hold` to retain that meaning.
Assignments now fail validation instead of silently doing nothing. Both new attributes are read-only; `is_on_user_hold` is not a new independent simulation pause switch.

`experiment.status` returns the same strings as the server status query:
`RUNNING`, `PAUSED`, `NONE`. `is_paused` is equivalent to `status = "PAUSED"`;
`false` does not imply an active/running experiment when status is `NONE`.
A user panel can hold a simulation within its current cycle while the controller still reports `RUNNING`. `play` does not dismiss the panel; release its user control separately.

The experiment also exposes `step_once`, `step_back`, `synchronize`,
`desynchronize` and `reload`. Stepping, rewind and reload are asynchronous and deferred until the current experiment cycle finishes. `step_back` requires recording and an available recorder. Reload replaces agents: reacquire
`experiment` and `simulation` afterwards. Synchronization affects the shared platform-wide display-rendering flag, not synchronization between simulations or clients. Non-interactive headless controllers reject unsupported execution commands; headless server controllers support interactive control.

See [ExperimentAgent](ExperimentAgent) for complete signatures, examples, return values, controller limitations and existing maintenance commands. The syntax translator is not a substitute for choosing whether an old
`paused` read meant scheduler pause or user hold.

### Experiment and simulation contexts

Experiment attributes belong to the experiment controller; model populations belong to each simulation. Code in an experiment must select a simulation explicitly to create or access its agents. Unqualified population access from experiment context no longer silently uses the current simulation.

| Declaration inside an experiment | Default owner | When to specify an owner |
|---|---|---|
| `parameter` | Current simulation | Use `of: experiment` when `var:` refers to an experiment attribute. |
| `user_command` | Current simulation | Use `of: experiment` when the command should call experiment actions or update experiment attributes. |
| Experiment `action` | Experiment | Add `actions_context: simulation` to the experiment declaration when its directly declared actions should run against the current simulation. |

`actions_context: simulation` does not transfer action ownership or make the action run on every simulation. Select or iterate over `simulations` explicitly for multi-simulation operations. Names in parameters and commands resolve against the selected owner; add `experiment.` or `simulation.` when crossing between them.

The translator updates syntax but cannot decide which owner a model intended. Review experiment parameters, commands, actions and population access after conversion. See [ExperimentAgent](ExperimentAgent#experiment-and-simulation-contexts) for examples and [Defining user interaction](DefiningUserInteraction) for GUI commands.

### Experiment and display facets

The experiment execution mode and the display renderer now use distinct facet names:

| Before | In GAMA 2026-11 |
|---|---|
| `experiment main type: gui { ... }` | `experiment main mode: gui { ... }` |
| `display map type: 2d { ... }` | `display map renderer: 2d { ... }` |
| `display scene type: 3d { ... }` | `display scene renderer: 3d { ... }` |

Apply the matching change to display declarations wherever they appear. The syntax conversion tool updates these facets; see [Defining displays](DefiningDisplaysGeneralities) for their use.

### `diffuse` statement

The `diffuse` statement no longer accepts the `var:` facet.

| Before (2025-06) | After (2026-11) |
|---|---|
| `diffuse var: my_variable amount: 0.1` | `diffuse my_variable amount: 0.1` |

See [Diffusion](Diffusion).

### `transition` statement

The `transition` statement no longer accepts `to:` or `from:`.

| Before | After |
|---|---|
| `transition to: my_action` | `transition my_action` |
| `transition from: my_action` | `transition my_action` |

### `with:` pairs syntax

The `with:` facet no longer uses square brackets `[]` and double colons `::`. Use parentheses `()` and single colons `:`.

| Before | After |
|---|---|
| `create foo with: [size::2, color::red]` | `create foo with: (size: 2, color: red)` |

Note: the `with:` modifier in the global section follows the same rule. Nested `[...]` list expressions inside the argument list are untouched: `with: [values::[1, 2]]` becomes `with: (values: [1, 2])`.

### `do` and `invoke` statements

Parameter-less action calls now require an explicit (empty) argument list.

| Before | After |
|---|---|
| `do my_action;` | `do my_action();` |

The `returns` facet of `do` is removed. Call the action as an expression and assign directly.

| Before | After |
|---|---|
| `do some_action returns: result;` | `result <- some_action();` |

### Arrow (`->`) expressions - braces removed

The outer curly braces around the body of `->` expressions are no longer valid.

| Before | After |
|---|---|
| `int my_var -> { cycle * 2 };` | `int my_var -> cycle * 2;` |

### Display and experiment names - explicit `title:`

The name right after `display` or `experiment` must now be a valid identifier (no spaces or special characters); the human-readable label goes in the `title:` facet.

| Before | After |
|---|---|
| `display "3 Simulations" { ... }` | `display _3_Simulations title: "3 Simulations" { ... }` |
| `experiment "Hello World!" { ... }` | `experiment Hello_World title: "Hello World!" { ... }` |

### `action` declaration

Actions no longer use the deprecated declaration syntax. Actions are always declared at the top of the species block in GAML 2026-11.

### `let` and `set` statements

Let-variables now behave differently at the scope level. They are fully local and do not propagate to other agents.

The `let ... type: ...` and `set` forms are replaced by plain typed declarations and assignments:

| Before | After |
|---|---|
| `let x type: int value: 5;` | `int x <- 5;` |
| `set x value: 5;` (or `set x <- 5;`) | `x <- 5;` |

### `list of:` type syntax

| Before | After |
|---|---|
| `list of: int` | `list<int>` |
| `list of: my_species` | `list<my_species>` |

### `arg` statements in action bodies

Arguments are no longer declared with `arg` statements inside the action body; declare them in the action signature.

| Before | After |
|---|---|
| `int my_action { arg x type: int default: 1; ... }` | `int my_action (int x <- 1) { ... }` |

### `value` → `update`

The `value` facet on variable declarations is now `update`.

| Before | After |
|---|---|
| `int my_var value: 10` | `int my_var update: 10` |

### Grid attribute access as matrices

For a statically known grid species, typed attribute brackets read a spatial matrix and assign a matrix back to the grid. Grid `collect` also preserves the spatial shape. Replace the older string-based grid operators with:

| Before | After |
|---|---|
| `matrix<float> roads <- matrix_with(cell, "road");` | `matrix<float> roads <- cell[road];` |
| `cell set_values ("road", roads);` | `cell[road] <- roads;` |

`cell collect each.road` now returns a matrix for a statically known grid species. To collect a flat list instead, use `list(cell) collect each.road`. Reads are snapshots: assign a modified matrix back to update the agents. Matrix dimensions must match the grid. The same bracket syntax on an ordinary species reads or assigns a typed list in population order.

See [Optimizing Models](OptimizingModels#matrix-and-field-operations) for matrix-based calculations and the relevant constraints.

### `save` and `restore`

The `save_simulation()` action has been removed. The `Save` statement now uses `format:` instead of `type:`, and `attributes:` instead of `with:`.

| Before | After |
|---|---|
| `save_simulation()` | `save format: "json"` |
| `save to: "file.sim" type: "json"` | `save to: "file.sim" format: "json"` |
| `save to: "file.sim" with: [a, b]` | `save to: "file.sim" attributes: [a, b]` |

The `memorize` experiment mode has been removed. To preserve its state recording, use a GUI experiment with `record: true`. A GUI experiment that did not record needs only `mode: gui`. You can limit recording with an expression such as `record: every(10 #cycles)`. Changing `type:` to `mode:` does not convert the old `memorize` behavior automatically. Use `mode: batch` or `mode: test` for those execution modes. The legacy experiment `type:` facet is accepted with a deprecation warning; new and updated models should use `mode:`.

| Before | After |
|---|---|
| `experiment e type: memorize` | `experiment e mode: gui record: true` |
| `experiment e type: gui` (no recording) | `experiment e mode: gui` |

To add rewind to a GUI experiment without recording every cycle, use `experiment e mode: gui record: every(10 #cycles)`. `step_back` and the "Step back" control of the interface require recording. Batch experiments cannot be recorded.

See [Save and restore Simulations](Save-and-restore-simulations) for examples with `save`, `restore` and `record`.

## Statement & Display Changes

### Display facets

See [Defining Displays Generalities](DefiningDisplaysGeneralities).

| Deprecated | Replacement |
|---|---|
| `refresh_every` | use `refresh: every(n)` |
| `focus` | use `camera default target: the_agent;` in layer definitions (not available in Java2D) |
| `synchronized` | now a property of `output`, not per-view |
| `scale` | always displayed, facet removed |
| `draw_env` | use `axes` |
| `ambient_light`, `diffuse_light`, `draw_diffuse_light` | use [light statement](Statements#light) |
| `camera_pos`, `camera_location`, etc. | use [camera statement](Statements#camera) |
| `rotate` | removed |
| `draw_as_dem`, `dem` | use `elevation` |
| `lines` | use `border` |

### `image` → `picture`

The `image` layer has been renamed to `picture`.

| Before | After |
|---|---|
| `layer image` | `layer picture` |
| `image file: "bg.png"` | `picture "bg.png"` |

### `do` → action call without colon

| Before | After |
|---|---|
| `do action: my_action;` | `do my_action();` |

## Skill Changes

| Old name (deprecated) | New name | Notes |
|---|---|---|
| `skill_advanced_driving` / `advanced_driving` | `driving` | [Using Driving Skill](UsingDrivingSkill) |
| `skill_road` | `road_skill` | [Using Driving Skill](UsingDrivingSkill) |
| `skill_road_node` | `intersection` | [Using Driving Skill](UsingDrivingSkill) |
| `communicating` | `fipa` | [Using FIPA ACL](UsingFIPAACL) |

### Moving skill: `destination` removed

The `destination` variable has been removed from the moving skill. Use `destination:` facet on `goto` or `wander` actions.

See [Built-in Skills#moving](BuiltInSkills#moving).

### Driving skill variable renames

| Old | New |
|---|---|
| `max_speed` | `speed_max` |
| `actual_speed` | `current_speed` |
| `acceleration` | `speed_acceleration` |

## GAMA Operators

| Old operator | New operator |
|---|---|
| `with_optimizer_type` (graph, string) | `with_shortestpath_algorithm` (graph, string) |
| `as_json_string` | `to_json` |
| `is_clockwise`, `change_clockwise` (geometry) | removed (all geometries now clockwise) |
| `user_input` | `user_input_dialog` |

## Grid Operator Changes

- `buffer(shape, map)` → `buffer(shape, distance, number_of_segments)`
- `enlarged_by(shape, map)` → `enlarged_by(shape, distance, number_of_segments, end_cap)`
- `+` for shapes and maps → `+` with added parameters `(shape, distance, number_of_segments, end_cap)`

## Charts & Layout

### Chart layer font facets

Font size and style facets have been merged.

| Old | New |
|---|---|
| `tick_font_size`, `tick_font_style` | `tick_font: "12px Bold"` |
| `label_font_size`, `label_font_style` | `label_font: "12px Bold"` |
| `legend_font_size`, `legend_font_style` | `legend_font: "12px Bold"` |
| `title_font_size`, `title_font_style` | `title_font: "12px Bold"` |

### Layout

The `layout` facet on `Permanent` is now a standalone `layout` statement.

## Variable Facet Changes

| Old facet | New facet |
|---|---|
| `value: 10` on variable | `update: 10` |
| `size`, `fill_with` on container | `matrix_with(size, fill_with)` or `list_with(size, fill_with)` |
| `category`, `parameter` on variable | use `parameter` statement and `category` facet on `experiment` |

## Lights / Camera

### Light statement

| Old facet | New facet |
|---|---|
| `position` | `location` |
| `spot_angle` | `angle` |
| `color` | `intensity` |
| `draw_light` | `show` |
| `update` | `dynamic` |

See [Manipulate lights](ManipulateLight).

### Camera

All camera facets (`camera_pos`, `camera_location`, `camera_target`, etc.) are now handled by the `camera` statement.

## Save/Restore

### Save facet changes

| Old | New |
|---|---|
| `type: "json"` | `format: "json"` |
| `with: [a, b]` | `attributes: [a, b]` |

### Restore changes

Restore now uses the `restore` statement instead of a model loading action.

See [Save and restore Simulations](Save-and-restore-simulations).

## Playable models and editable project archives

Playable models now use `.gamx` and open in GAMA's player. Previously exported playable `.gamp` files must be renamed to `.gamx`; their archive format is unchanged. The `.gamp` extension now identifies editable project archives for importing into a modeling workspace, not playable-model documents.

See [Playable models](PlayableModels) for export, runtime compatibility, extra plugins and output recovery, or [Editable project archives](ProjectArchives) for project transfer. When reusing a workspace with another installation, follow [workspace repair](Troubleshooting#repair-a-workspace-after-switching-installations).

## Checklists

### Quick checklist (most common changes)

- [ ] `diffuse var: X` → `diffuse X`
- [ ] `transition to: X` → `transition X`
- [ ] `with: [a::1]` → `with: (a: 1)`
- [ ] `do X;` → `do X();` (parameter-less calls need parentheses)
- [ ] `-> { expr }` → `-> expr` (arrow braces removed)
- [ ] `display "My Title"` → `display My_Title title: "My Title"` (same for `experiment`)
- [ ] `save_simulation()` → `save format: "json"`
- [ ] `type:` → `format:` on save/restore
- [ ] `with:` (save) → `attributes:`
- [ ] `image` layer → `picture` layer
- [ ] `skill_advanced_driving` → `driving`
- [ ] `skill_road` → `road_skill`
- [ ] `skill_road_node` → `intersection`
- [ ] `communicating` → `fipa`
- [ ] `value:` → `update:` on variable declarations
- [ ] `do action: X` → `do X()`
- [ ] `do X returns: v` → `v <- X()`

### Complete change checklist

- [ ] **diffuse**: remove `var:` facet
- [ ] **transition**: remove `to:` / `from:` keywords
- [ ] **with: pairs**: replace `[]` with `()` and `::` with `:`
- [ ] **image → picture**: rename all image layers
- [ ] **do/invoke**: remove `action:` keyword, remove `returns:` facet, add `()` to parameter-less calls
- [ ] **arrow expressions**: remove braces around `->` bodies
- [ ] **display/experiment names**: use identifiers, move labels to `title:`
- [ ] **let/set**: replace with typed declarations and plain assignments
- [ ] **list of: T**: replace with `list<T>`
- [ ] **arg statements**: move action arguments into the signature
- [ ] **save/restore**: use `format:` and `attributes:`, remove `save_simulation()`
- [ ] **value → update**: replace `value:` facet with `update:`
- [ ] **save type**: replace `type:` with `format:` on save statement
- [ ] **save with**: replace `with:` with `attributes:` on save statement
- [ ] **skills**: rename skill declarations
  - [ ] `advanced_driving` → `driving`
  - [ ] `skill_road` → `road_skill`
  - [ ] `skill_road_node` → `intersection`
  - [ ] `communicating` → `fipa`
- [ ] **moving skill**: remove `destination` variable references
- [ ] **driving skill**: rename variables (`max_speed` → `speed_max`, etc.)
- [ ] **fipa skill**: replace `send` with `start_conversation`
- [ ] **database skill**: replace `timeStamp` with `gama.machine_time`
- [ ] **grid context**: replace `neighbours` with `neighbors`
- [ ] **operators**: update deprecated operator names
  - [ ] `with_optimizer_type` → `with_shortestpath_algorithm`
  - [ ] `as_json_string` → `to_json`
  - [ ] `user_input` → `user_input_dialog`
  - [ ] remove `is_clockwise`, `change_clockwise`
- [ ] **display facets**: update deprecated facets
  - [ ] `refresh_every` → `refresh: every(n)`
  - [ ] `focus` → `camera` in layer
  - [ ] `camera_*` → `camera` statement
  - [ ] `light_*` → `light` statement
  - [ ] `draw_as_dem` → `elevation`
  - [ ] `lines` → `border`
  - [ ] `empty` → `wireframe`
  - [ ] `bitmap` → `perspective` on draw
  - [ ] `rounded` → `squircle` on draw
  - [ ] chart font facets → merged into `tick_font`, `label_font`, etc.
  - [ ] `Permanent` layout/toolbar tabs → `layout` statement
  - [ ] `Solve` variable renames → `steps_size`
  - [ ] image layer `file`/`matrix` → direct or `field`/`mesh`
- [ ] **variable facets**: replace `value:` with `update:`
- [ ] **let variables**: review scope behavior
- [ ] **Matrix variable**: use `matrix_with()` / `list_with()` instead of `size` / `fill_with` facets

## Notes

- Models created in GAMA 2026-11 are **not** compatible with GAMA 2025-06.
- The auto-upgrade tool can fix most syntax changes but may not handle semantic changes (e.g., skill renames, operator name changes).
- For the full list of changes from GAMA 2025-06 to 2026-11, see the [Changelog](Changelog).
