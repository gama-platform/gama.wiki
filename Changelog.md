# Changelog

## Major changes from 2025-06 to 2026-11

This major release follows the 2025-06 stable release. For modelers, the main changes are: faster simulations (spatial queries, matrix operations, and data serialization), a new `dataframe` type for manipulating tabular data directly in GAML, a class system for defining custom data structures, a cleaner GAML syntax, new geospatial capabilities (GeoPackage import/export, raster grid writing), extended chart customization, and a set of new plugins (neural network inference, optimization solvers, ROS robotics, gamepad input).

For developers, this release also brings reworked external client libraries (Python and TypeScript/JavaScript) to drive GAMA programmatically from outside the platform, a headless server with command-queue management, and a reworked batch experiment architecture.

### Highlights

- **Faster simulations** - spatial queries, matrix/field computations, string operations, and data serialization are all significantly quicker than in 2025-06. Saving and restoring simulation state is now much faster thanks to a new binary format.
- **New `dataframe` type** - manipulate tabular data (pivot, join, group-by, filter) directly in GAML with full static typing. Example models are included in the library.
- **New class system** - define your own object types with attributes, methods, inheritance, and composition. Objects can be stored in variables, lists, maps, and passed between agents.
- **Named lambda parameters** - name the current element in an iterator and nest operations with a different name at each level.
- **Cleaner GAML syntax** - long-deprecated constructs have been removed (`with: [a::1]`, `do action:`, `let/set`, `list of: T`, arrow braces, etc.) and replaced with more readable, unambiguous alternatives.
- **OpenGL4 renderer** - an alternative to the existing OpenGL renderer, with equivalent functionality in this release.
- **Updated interface** - a refreshed visual style with thinner, more consistent icons and an updated splash screen.
- **Optional GitHub Copilot extension** - add a code assistant to the GAML editor by installing the Copilot extension.
- **Reorganized model library** - the example model library has been restructured into a clearer hierarchy (Demos, Recipes, Data, Tutorials) so it is easier to find what you are looking for.
- **Two new tutorials** - Forager reinforcement learning and SIR sensitivity analysis. Both tutorials include example GAML models in the GAMA model library.
- **New geospatial capabilities** - GeoPackage import/export, raster grid writing via `GamaGridFile`, and improved grid pathfinding.
- **Improved charts** - new color palettes, font controls, grid/axis customization, series styling, and a pluggable chart engine for easier extension.
- **New plugins** - ONNX neural network inference, MILP optimization solvers, ROS robotics integration, gamepad input, LLM integration, PMML, Flooding, and graphical modeling.
- **Reworked external client libraries** - the Python library (`pip install gama-client`) has been completely reworked (v2.0, breaking changes), and the TypeScript/JavaScript library has been fully refactored (v2.1). Both now offer a clean, typed API to control GAMA headless from external programs.
- **More robust headless server** - command-queue management, status listening, logging, and a new extension point for custom commands.

### Detailed changes

<details>
 <summary>This release of GAMA contains new features and fixes, including:</summary>

*   **Performance:**
    *   Spatial queries (grid and quadtree) are significantly faster, especially in models with many agents ([#1265](https://github.com/gama-platform/gama/pull/1265), [#1225](https://github.com/gama-platform/gama/pull/1225), [#1233](https://github.com/gama-platform/gama/pull/1233), [#1247](https://github.com/gama-platform/gama/pull/1247)).
    *   The Java Vector API speeds up existing element-wise numeric-matrix operations such as `+`, `-`, `*`, `/`, scalar powers, `abs`, `sin` and `cos`, plus selected field calculations. New matrix-scalar comparisons and matrix-valued `ifelse` also have vectorized implementations; model expressions need no special vector type or setting ([matrix and field optimizations](https://github.com/gama-platform/gama/commit/025ac546241c138f11ec4a87d034e5db602b0e4d), [new matrix operations](https://github.com/gama-platform/gama/commit/b16056b3d2b5fabe6b8c93ad1c37d934a7dd9720)).
    *   String operations (concatenation, matching) in hot loops are faster due to regex caching ([#1093](https://github.com/gama-platform/gama/pull/1093)).
    *   Saving and restoring simulation state is much faster thanks to a new binary serialization format ([#1234](https://github.com/gama-platform/gama/pull/1234)).
    *   Simulation initialization avoids unnecessary memory allocations ([#1276](https://github.com/gama-platform/gama/pull/1276), [#1125](https://github.com/gama-platform/gama/pull/1125), [#1120](https://github.com/gama-platform/gama/pull/1120)).
    *   Grid pathfinding (BFS) is faster ([#1247](https://github.com/gama-platform/gama/pull/1247)).
    *   Repeated data saving to the same file is faster (file resolution cached) ([#1103](https://github.com/gama-platform/gama/pull/1103)).

*   **Data types & operators:**
    *   New `dataframe` type with pivot, join, group-by and full static typing ([#1006](https://github.com/gama-platform/gama/pull/1006), [#1007](https://github.com/gama-platform/gama/pull/1007), [#1071](https://github.com/gama-platform/gama/pull/1071)).
    *   Added matrix operations including `shift`, scalar comparisons that produce matrices, and matrix-valued `ifelse`. Grid attributes can be read and assigned as typed spatial matrices with `cell[attribute]` and `cell[attribute] <- matrix`; grid `collect` also preserves spatial structure. These operations support matrix-based grid calculations and replace the older string-based `matrix_with(grid, "attribute")` and `set_values` forms; see the [migration guide](Migrating-from-2025-06#grid-attribute-access-as-matrices) ([matrix and grid operations](https://github.com/gama-platform/gama/commit/c19ceffafa), [matrix operation implementations](https://github.com/gama-platform/gama/commit/b16056b3d2b5fabe6b8c93ad1c37d934a7dd9720)).
    *   Named lambda parameters allow nested iterations to refer to the current element at each level, for example `agents collect(a: a.my_list sum(b: b.my_value))` ([container operator examples](https://github.com/gama-platform/gama/blob/main/gama.core/src/gama/gaml/operators/Containers.java)).
    *   Expanded slicing for lists and matrices: `slice` supports inclusive endpoints, negative indices and forward or reverse steps; `sublist` and `submatrix` select explicit indices, including repeated indices for lists, while `submatrix` also supports ranges ([container operators](https://github.com/gama-platform/gama/blob/main/gama.core/src/gama/gaml/operators/Containers.java)).
    *   Missing string operators implemented ([#760](https://github.com/gama-platform/gama/pull/760)).
    *   Fixed negative dates and antiquity handling ([#1199](https://github.com/gama-platform/gama/pull/1199), [#1022](https://github.com/gama-platform/gama/pull/1022)).
    *   Fixed `every` operator drift with calendar-based durations (`#month`, `#year`) ([#1025](https://github.com/gama-platform/gama/pull/1025)).
    *   Added `text` property to files for easy text reading ([#1044](https://github.com/gama-platform/gama/pull/1044)).
    *   Added `skills` attribute to species for programmatic skill inspection ([#1030](https://github.com/gama-platform/gama/pull/1030)).
    *   Fixed `binomial` operator edge cases and added guards ([#744](https://github.com/gama-platform/gama/pull/744)).
    *   Various maths and stats operator fixes ([#1135](https://github.com/gama-platform/gama/pull/1135), [#1134](https://github.com/gama-platform/gama/pull/1134)).

*   **Modeling & simulation:**
    *   Experiment and simulation scopes are explicit in GAMA 2026-11. An experiment no longer reads or modifies a simulation's species populations implicitly: select a simulation when working with its agents. Parameters and user commands declared in an experiment target the current simulation by default; add `of: experiment` when they should control experiment-level values or actions. Experiment actions can opt into the current simulation with `actions_context: simulation`, which is useful for adapters and comodels. This makes ownership clear when an experiment manages several simulations; commands still target one selected simulation unless the model explicitly iterates over `simulations`. See [experiment and simulation contexts](ExperimentAgent#experiment-and-simulation-contexts) and [user commands in GUI experiments](DefiningUserInteraction).
    *   Experiment declarations now use `mode:` (for example, `mode: gui`) and displays use `renderer:` (for example, `renderer: 2d`). These facets make the experiment's execution mode distinct from its display renderer; update models that used `type:` for these choices. See [the migration guide](Migrating-from-2025-06#experiment-and-display-facets) and [display examples](DefiningDisplaysGeneralities).
    *   New SPARQL query operator for querying RDF data ([#768](https://github.com/gama-platform/gama/pull/768)).
    *   New stats tools for model analysis ([#977](https://github.com/gama-platform/gama/pull/977)).
    *   Fixed exploration facets (sensitivity analysis, calibration) ([#1009](https://github.com/gama-platform/gama/pull/1009)).
    *   Reworked batch experiment architecture - more reliable, better reproducibility controls, and a pluggable design for custom output handling ([#1252](https://github.com/gama-platform/gama/pull/1252), [#731](https://github.com/gama-platform/gama/pull/731)).
    *   Pedestrian skill: fixed issues and added new features ([#1161](https://github.com/gama-platform/gama/pull/1161)).
    *   Physics engine: generic joint support for complex mechanical systems ([#748](https://github.com/gama-platform/gama/pull/748)).
    *   Fixed overlapping and spatial queries for geometries outside the world shape ([#1200](https://github.com/gama-platform/gama/pull/1200)).
    *   Various GAML compilation and runtime fixes ([#1236](https://github.com/gama-platform/gama/pull/1236), [#1238](https://github.com/gama-platform/gama/pull/1238), [#1280](https://github.com/gama-platform/gama/pull/1280)).

*   **Geospatial & data I/O:**
    *   Dataframe file operators support tabular import and export with CSV, JSON, XLSX, Parquet and Avro.
    *   GeoPackage import and export support ([#1246](https://github.com/gama-platform/gama/pull/1246)).
    *   Raster grid writing: save `GamaGridFile` to disk using GeoTools ([#1216](https://github.com/gama-platform/gama/pull/1216)).
    *   Improved file caching with proper invalidation ([#1130](https://github.com/gama-platform/gama/pull/1130)).

*   **Charts & visualization:**
    *   Reworked chart architecture with a pluggable engine - easier to extend and customize ([#1226](https://github.com/gama-platform/gama/pull/1226)).
    *   New chart customization: color palettes (Swiss, Warm Amber, Mineral, Vivid, Tableau 10, Neon, Pastel, Qualitative, Diverging, Basic, Pivot-based, Random), font controls (title, labels, ticks), grid/axis colors, line thickness, series styling, marker visibility ([#1226](https://github.com/gama-platform/gama/pull/1226)).
    *   New `x_min`, `x_max`, `y_min`, `y_max` facets for single-bound axis control ([#1028](https://github.com/gama-platform/gama/pull/1028)).
    *   New `y2_tick_values_visible` facet for second Y axis ([#1205](https://github.com/gama-platform/gama/pull/1205)).
    *   Fixed chart legend customization and visibility issues ([#1186](https://github.com/gama-platform/gama/pull/1186), [#1194](https://github.com/gama-platform/gama/pull/1194), [#1224](https://github.com/gama-platform/gama/pull/1224)).
    *   Fixed histogram chart dataset binding ([#1230](https://github.com/gama-platform/gama/pull/1230)).
    *   Fixed `series_label_position: onchart` ignoring `color` facet for bar chart labels ([#1027](https://github.com/gama-platform/gama/pull/1027)).

*   **OpenGL / 3D rendering:**
    *   Introduced OpenGL4 as an alternative display renderer alongside the existing OpenGL renderer. It provides equivalent functionality in this release and a separate implementation for future rendering work.
    *   Removed unintended yellow tint from textured meshes in OpenGL4 ([#1267](https://github.com/gama-platform/gama/pull/1267)).
    *   Lighting now correctly applied to OpenGL textures; OpenGL4 light/camera statements accepted ([#1268](https://github.com/gama-platform/gama/pull/1268)).
    *   Fixed antialias preference being forced after first step ([#1197](https://github.com/gama-platform/gama/pull/1197)).
    *   Fixed keystone overlay rendering at half screen size on HiDPI displays ([#1096](https://github.com/gama-platform/gama/pull/1096)).
    *   Fixed keystone mode freezing on macOS ([#1034](https://github.com/gama-platform/gama/pull/1034)).
    *   Fixed rotated text flickering in 3D displays ([#1023](https://github.com/gama-platform/gama/pull/1023)).

*   **Editor & UI:**
    *   Refreshed the interface with thinner, more consistent icons and an updated splash screen.
    *   Added a JSON/GeoJSON source editor and a GIS viewer for GML files.
    *   Added "Extract Action" refactoring to the GAML editor ([#1046](https://github.com/gama-platform/gama/pull/1046)).
    *   Interactive console now keeps a permanent execution context between experiments ([#1045](https://github.com/gama-platform/gama/pull/1045)).
    *   Console can keep its contents between experiments (new preference) ([#660](https://github.com/gama-platform/gama/pull/660)).
    *   Improved Garbage Collect button with memory info display ([#1255](https://github.com/gama-platform/gama/pull/1255)).
    *   Fixed `if`/`else` folding hiding the else clause in the editor ([#1116](https://github.com/gama-platform/gama/pull/1116)).
    *   Fixed inconsistent multi-pane layout on Windows (stale sash containers) ([#985](https://github.com/gama-platform/gama/pull/985)).
    *   Fixed ghost "imported file" errors in editor after model run ([#1019](https://github.com/gama-platform/gama/pull/1019)).
    *   Fixed User Model Library filled with unexpected projects ([#1219](https://github.com/gama-platform/gama/pull/1219)).
    *   Fixed models library loading on new workspace ([#1189](https://github.com/gama-platform/gama/pull/1189)).
    *   Fixed deleted workspaces appearing in dropdown ([#1048](https://github.com/gama-platform/gama/pull/1048)).
    *   Fixed "Add Monitor" from Views menu when monitors are in Parameters view ([#1026](https://github.com/gama-platform/gama/pull/1026)).
    *   Fixed "Add an experiment to the model" inserting template before last line ([#1029](https://github.com/gama-platform/gama/pull/1029)).
    *   Fixed `#mouse_click` event not recognized in event layer ([#1191](https://github.com/gama-platform/gama/pull/1191)).
    *   Fixed simulation parameter min/max button enabling in UI ([#1178](https://github.com/gama-platform/gama/pull/1178), [#1190](https://github.com/gama-platform/gama/pull/1190)).
    *   Fixed Synchronize button state on experiment reload ([#1206](https://github.com/gama-platform/gama/pull/1206)).
    *   Fixed synchronized output affecting other experiments ([#1173](https://github.com/gama-platform/gama/pull/1173)).
    *   Synchronize model commands with experiment cycles ([#1266](https://github.com/gama-platform/gama/pull/1266)).
    *   Fixed Windows splash text and navigator search clipping ([#1285](https://github.com/gama-platform/gama/pull/1285)).
    *   Optimized quick-access matching ([#1235](https://github.com/gama-platform/gama/pull/1235)).
    *   Fixed failed startup simulations: preserve error display and reset perspective on next launch ([#1114](https://github.com/gama-platform/gama/pull/1114)).
    *   Show terminal boundary in the launch experiment overlay ([#1113](https://github.com/gama-platform/gama/pull/1113)).
    *   `gama.ui.devtools` revivals: GAMA menu, Clean & Rebuild, config checker, up-to-date wizards ([#1270](https://github.com/gama-platform/gama/pull/1270)).

*   **Class & GAML language:**
    *   New class system: define custom object types with attributes, methods, inheritance, and composition ([#1193](https://github.com/gama-platform/gama/pull/1193), [#1155](https://github.com/gama-platform/gama/pull/1155), [#1192](https://github.com/gama-platform/gama/pull/1192)).
    *   Disallowed `reflex`, `aspect`, and `init` blocks in class definitions (these are species-only constructs) ([#1193](https://github.com/gama-platform/gama/pull/1193)).
    *   Fixed runtime bugs in instances of classes ([#1155](https://github.com/gama-platform/gama/pull/1155)).
    *   Handle `Class` as parent of `Species` gracefully ([#1192](https://github.com/gama-platform/gama/pull/1192)).
    *   Disallowed aspect and attribute name collisions in species ([#1196](https://github.com/gama-platform/gama/pull/1196)).
    *   Migrated standalone GAML tests to annotations for better maintainability ([#1241](https://github.com/gama-platform/gama/pull/1241)).

*   **Development & CI:**
    *   Introduced `gama.api` to separate public platform interfaces from internal core implementation and support a more modular architecture.
    *   Dependencies diet (removal of unused dependencies) ([#1139](https://github.com/gama-platform/gama/pull/1139)).
    *   Generate documentation in a deterministic order ([#1147](https://github.com/gama-platform/gama/pull/1147)).
    *   Dependencies graph generation & web UI for developers ([#1142](https://github.com/gama-platform/gama/pull/1142)).
    *   CI: Maven dependency cache, build cache, security hardening ([#1088](https://github.com/gama-platform/gama/pull/1088), [#1086](https://github.com/gama-platform/gama/pull/1086), [#1090](https://github.com/gama-platform/gama/pull/1090), [#1077](https://github.com/gama-platform/gama/pull/1077)).
    *   CI: Mac signing scripts, updated zip with JDK script ([#1078](https://github.com/gama-platform/gama/pull/1078), [#1080](https://github.com/gama-platform/gama/pull/1080), [#1085](https://github.com/gama-platform/gama/pull/1085), [#1083](https://github.com/gama-platform/gama/pull/1083)).
    *   Linux/Wayland: warning on GUI startup ([#1138](https://github.com/gama-platform/gama/pull/1138)).

</details>

***

### Classes and Objects in GAML (new)

GAMA 2026-11 introduces a full object-oriented class system. You can now define your own data types with attributes, methods, inheritance, and composition, without creating agents. Objects are ordinary GAML values: they can be stored in variables, put in lists or maps, passed as arguments, and returned from actions.

In agent-based modeling, you often need entities that exist purely to represent data (a point, a segment, a configuration, a set of related parameters) or to group functions together. These are not real simulation entities: they do not move, do not interact spatially, and do not need to be scheduled cycle by cycle. Modeling them as agents is possible but wasteful: every agent carries the overhead of spatial indexing, scheduling, and lifecycle management. The new class system lets you represent such entities as lightweight objects: no spatialization by default, no scheduling, no agent overhead. This makes models cleaner (you only create agents for things that truly behave) and faster (less memory, fewer spatial queries, lighter scheduling).

- `class` block defines a pure data/logic type (no agent, no population)
- Attributes declared with the same `<type> <name> <- <default>` syntax as species variables
- Constructor call: `ClassName(attr1: v1, attr2: v2)` - only listed attributes are overridden
- Methods (actions) with typed parameters and return values
- Inheritance: a class can extend another class
- Composition: a class attribute can be of another user-defined class type
- Objects in collections: `list<my_class>`, `map<string, my_class>`, etc.

A class is declared with the `class` statement:

```gaml
class point2d {
    float x <- 0.0;
    float y <- 0.0;

    float distance_to(point2d other) {
        return sqrt((x - other.x) ^ 2 + (y - other.y) ^ 2);
    }
}
```

Instances are created and used like any other value:

```gaml
global {
    init {
        point2d p1 <- point2d(x: 3.0, y: 4.0);
        point2d p2 <- point2d(x: 6.0);       // y stays 0.0 (default)
        write "distance = " + p1.distance_to(p2);

        list<point2d> pts <- [point2d(x: 1.0, y: 0.0), point2d(x: 4.0, y: 0.0)];
        write "gap = " + pts[0].distance_to(pts[1]);
    }
}
```

See the full tutorial on [Class Definition](ClassDefinition) for a step-by-step guide, and the [example models in the library](https://github.com/gama-platform/gama/tree/260f9b0584/gama.library/models/Recipes/Define%20Classes) (Classes 01 to 05 + Showcase).

***

### GAMA Server (headless mode)

The headless server (`gama-server`) has received significant improvements in this release, making it more reliable and easier to integrate into external workflows:

*   **Command-queue management** - a new preference (`pref_server_command_queue_size`, int, default 50) controls the maximum number of pending commands, preventing memory issues when sending many requests rapidly ([#1154](https://github.com/gama-platform/gama/pull/1154)).
*   **Status listening** - clients can now subscribe to server status updates (experiment started, finished, error) in real time ([#1278](https://github.com/gama-platform/gama/pull/1278)).
*   **New `gama.server_command` extension point** - plugins can register custom commands that are available over the WebSocket protocol ([#1129](https://github.com/gama-platform/gama/pull/1129)).
*   **Desktop server console** - the GUI includes a server console for viewing server messages and connected clients, changing the port, and starting, stopping or restarting the server. Its menu also controls startup and exchange logging; the desktop server remains disabled by default.
*   **Server regression tests** - automated tests cover server command handling, error cases and lifecycle behavior.
*   **Crash resilience** - ensures an answer is always sent back to the client even when a command crashes, and performs complete cleanup of experiments on error ([#1154](https://github.com/gama-platform/gama/pull/1154)).
*   **Server logging** - new preferences (`pref_server_log`: bool, default false; `pref_server_log_directory`: string path, default `~/.gama/server-logs`) for enabling server-side logging and choosing the log directory ([#1154](https://github.com/gama-platform/gama/pull/1154)).
*   **Various stability fixes** ([#1068](https://github.com/gama-platform/gama/pull/1068), [#1149](https://github.com/gama-platform/gama/pull/1149)).

***

### External libraries & tools

The [gama.clients](https://github.com/gama-platform/gama.clients) repository provides client libraries to control GAMA headless from external programs - ideal for automation scripts, web dashboards, or integrating GAMA into larger data pipelines. Both libraries communicate over WebSockets with a running `gama-server` instance and handle the JSON protocol transparently. No GAMA installation is required on the client side.

#### Python - `gama-client` (v2.0)

**Install:** `pip install gama-client`

The Python library existed in v1.x but has been **completely reworked** for this release (v2.0, breaking changes from 1.x):

- **Simplified API** - a clean synchronous client (`GamaSyncClient`) as the default entry point, plus async and awaitable variants for advanced use cases.
- **Removed `nest_asyncio` dependency** - no more event-loop hacks; the library works cleanly in any Python environment.
- **New commands** - `ask` (call an action on a specific agent), `validate`, `describe`, `download`, `upload`, `exit`.
- **Seed control** - `load` and `reload` now accept a `seed` parameter for reproducible runs.
- **Better error handling** - timeouts, connection errors, and runtime GAML errors are properly surfaced without crashing the client.
- **Performance improvements** - reduced per-message overhead (shared counter instead of UUID generation), fixed a memory leak in the command loop, and optimized the listening loop.
- **Full test suite** - unit tests covering all commands, error cases and edge cases.

```python
from gama_client.sync_client import GamaSyncClient

with GamaSyncClient() as client:
    client.load("my_model.gaml")
    client.play()
    result = client.expression("length(agents)")
    print(result)
```

#### TypeScript / JavaScript - `gama-client` (v2.1)

**Install:** `npm install gama-client` (or use the local build)

The TypeScript library has also been **fully refactored** (v1 to v2, breaking changes):

- **Clean typed API** - all methods return properly typed `GamaMessage` responses; public types are exposed through the package entry point.
- **Browser support** - automatically falls back to the browser's native WebSocket when running in a web page (no Node.js required).
- **Robust experiment lifecycle** - `stop()` properly resolves once the experiment is gone, distinguishes interrupted runs from deliberate pauses, and no longer adopts another session's state.
- **Safer agent references** - `ask()` validates agent reference format and arguments before sending.
- **Full test suite** - on par with the Python library, covering all protocol interactions.

```typescript
import { GamaClient } from "gama-client";

const client = new GamaClient("ws://localhost:6868");
await client.connect();
await client.load("my_model.gaml");
await client.play();
const result = await client.expression("length(agents)");
console.log(result.content);
```

#### Reinforcement learning - `gama-gymnasium` (optimized) and `gama-pettingzoo` (first release)

Two companion libraries bridge GAMA with the Python reinforcement learning ecosystem:

- **gama-gymnasium** ([repository](https://github.com/gama-platform/gama-gymnasium)) - exposes a GAMA model as a [Gymnasium](https://www.gymnasium.dev/) environment so you can plug any RL algorithm (PPO, SAC, DQN, ...) from Stable-Baselines3 or RLlib directly into your simulation. This release brings performance optimizations and improved stability for long training runs.
- **gama-pettingzoo** ([repository](https://github.com/gama-platform/gama-pettingzoo)) - first stable release. Exposes a GAMA model as a [PettingZoo](https://pettingzoo.farama.org/) multi-agent environment, enabling multi-agent reinforcement learning (MARL) where multiple learners interact with the same GAMA world.

Both libraries communicate over the same WebSocket protocol as `gama-server` and require no additional GAMA-side setup beyond running a model in server mode.

***

### Changes that can impact models

The GAML syntax has been modernized in this release. Several long-deprecated constructs are **no longer valid** and will cause compilation errors, and a number of skills, statements, operators and facets have been renamed or reworked. The most common changes:

- `with:` pairs now use parentheses and single colons: `with: [size::2]` -> `with: (size: 2)`
- Parameter-less action calls require an explicit argument list: `do my_action;` -> `do my_action();` (the `action:` and `returns:` facets are removed)
- Arrow expressions no longer use braces: `int x -> { cycle * 2 };` -> `int x -> cycle * 2;`
- `display` / `experiment` names must be valid identifiers, with the label moved to `title:`
- `let` / `set`, `list of: T`, `arg` statements and the `value:` facet are replaced by plain typed declarations, `list<T>` and the `update:` facet
- `save_simulation()` is removed; `save` now uses `format:` and `attributes:`
- The `image` layer is renamed to `picture`
- Skill renames: `advanced_driving` -> `driving`, `skill_road` -> `road_skill`, `skill_road_node` -> `intersection`, `communicating` -> `fipa`
- Operator renames: `as_json_string` -> `to_json`, `user_input` -> `user_input_dialog`, `with_optimizer_type` -> `with_shortestpath_algorithm`
- Experiment execution controls: simulation `pause` / `resume` / `paused` are deprecated in favor of the experiment agent (`experiment.is_paused`, `simulation.is_on_user_hold`)

**The complete list of breaking changes, with before/after examples and a migration checklist, is available in the [Migration Guide](Migrating-from-2025-06).** GAMA also ships a converter that fixes most of these syntax changes automatically: select the models in the navigator and choose "Convert to GAMA 2026 syntax..." in the contextual menu (see the guide for usage and for the command-line form).

***

### Preferences

The preferences system has been reorganized and expanded. Preferences exposed to GAML are available as variables of the built-in `platform` species (e.g. `platform.pref_chart_line_thickness`). Below is a summary of the changes between 2025-06 and 2026-11:

#### New preference tabs / groups

| Tab | Group | Description |
|---|---|---|
| **Theme** | UI, Editor | New color themes for the GAMA interface. Choose a theme to change the overall look of menus, editors, and displays. Available themes: Swiss, Warm Amber, Mineral, Vintage. |
| **Displays** | Default Chart Properties | New group with 16 chart-related preferences (see below). |

#### New preferences (27 added)

All new preferences can be read and set from GAML via the `platform` species.

**Charts (Displays tab):**

| Preference key | Type | Range / Values | Default | Description |
|---|---|---|---|---|
| `pref_chart_background_color` | color | any valid GAMA color | cream paper | Background color of charts. Only used when `pref_chart_match_display_bg` is false. |
| `pref_chart_color_palette` | string | "Swiss", "Warm Amber", "Mineral", "Vivid (12 distinct colors)", "Tableau 10 (10 distinct colors)", "Neon (8 vibrant colors)", "Pastel (10 soft colors)", "Qualitative (9 colors - ColorBrewer)", "Diverging (11 colors - ColorBrewer)", "Basic (5 colors)", "Based on pivot color (9 colors)", "Random" | Swiss | Default color palette for chart series. |
| `pref_chart_continue_drawing` | bool | true / false | true | Continue to draw charts when in Modeling perspective (not just during experiment). |
| `pref_chart_grid_color` | color | any valid GAMA color | rgb(210, 215, 220) | Color of axes and grid lines in charts. |
| `pref_chart_label_font` | string | any font name (e.g. "SansSerif", "Monospaced") | SansSerif | Font family for axis labels. |
| `pref_chart_label_font_size` | int | 6 to 24 | 11 | Font size for axis labels (pixels). |
| `pref_chart_line_thickness` | float | 0.5 to 10.0 | 2.0 | Default thickness of series lines in charts. |
| `pref_chart_match_display_bg` | bool | true / false | true | If true, chart background follows the display background color (disables `pref_chart_background_color`). |
| `pref_chart_pivot_color` | color | any valid GAMA color | rgb(31, 120, 180) | Base color used to generate the 9-color palette when "Based on pivot color" is selected. |
| `pref_chart_series_style` | string | "line", "spline", "step", "dot", "area", "bar" | line | Default rendering style for chart series. |
| `pref_chart_show_gridlines` | bool | true / false | true | Whether to display grid lines on charts. |
| `pref_chart_show_markers` | bool | true / false | true | Whether to display data point markers on line/spline/step charts. |
| `pref_chart_text_color` | color | any valid GAMA color | rgb(44, 62, 80) | Color of text (titles, labels, ticks) in charts. |
| `pref_chart_title_font` | string | any font name | SansSerif | Font family for chart titles. |
| `pref_chart_title_font_size` | int | 8 to 36 | 14 | Font size for chart titles (pixels). |

**Displays / OpenGL:**

| Preference key | Type | Range / Values | Default | Description |
|---|---|---|---|---|
| `pref_display_mesh_max_cells` | int | 0 to unlimited (0 = no limit) | 2,000,000 | Maximum number of cells for a field displayed in OpenGL. Larger fields are downsampled. Set to 0 to disable downsampling. |

**Editors:**

| Preference key | Type | Range / Values | Default | Description |
|---|---|---|---|---|
| `pref_editor_recompile_delay` | int (ms) | 0 to 3000 | 0 | Delay before auto-recompilation after editing a model file. 0 = immediate. |
| `pref_editor_validation_delay` | int (ms) | 0 to 3000 | 0 | Additional delay before validation/error checks run after recompilation. |

**Execution / Tests:**

| Preference key | Type | Range / Values | Default | Description |
|---|---|---|---|---|
| `pref_isolated_tests` | bool | true / false | false | Run tests in a separate headless process to avoid cross-contamination with the main GAMA instance. |
| `pref_test_timeout` | int (seconds) | 1 to unlimited | 10 | Maximum time allowed for a single test experiment before it is aborted. |
| `pref_tests_use_ui_console` | bool | true / false | false | Route test output to the UI console instead of a separate log. |

**Interface:**

| Preference key | Type | Range / Values | Default | Description |
|---|---|---|---|---|
| `pref_keep_console` | bool | true / false | true | Keep console contents between experiments (do not clear on reload). |

**Network / Server mode:**

| Preference key | Type | Range / Values | Default | Description |
|---|---|---|---|---|
| `pref_enable_server` | bool | true / false | false | Start the desktop GAMA server when the application opens. Enable it in **Preferences > Network > Server mode** when a desktop client needs WebSocket access. |
| `pref_server_command_queue_size` | int | 1 to unlimited | 50 | Maximum number of simultaneous commands an experiment can accept through GAMA server. Prevents memory issues when sending many requests rapidly. |
| `pref_server_log` | bool | true / false | false | Log all GAMA server exchanges (commands and responses) to a file. |
| `pref_server_log_directory` | string (path) | any valid filesystem path | `~/.gama/server-logs` | Directory where server exchange logs are written. Requires restart to take effect. |

**Advanced:**

| Preference key | Type | Range / Values | Default | Description |
|---|---|---|---|---|
| `pref_cast_container_contents` | bool | true / false | (build flag) | If true, elements of a container are cast to its declared type on access. If false, no verification is performed (faster but may lead to runtime errors). |

#### Removed preferences (3)

| Preference key | Reason |
|---|---|
| `pref_optimize_path_computation` | Path computation optimization is now always enabled. |
| `pref_run_tests` | Replaced by the more granular test preferences (`pref_start_tests`, `pref_user_tests`, `pref_failed_tests`, `pref_test_timeout`). |
| `pref_synchronize_quadtree` | Quadtree synchronization is now handled automatically. |

#### New methods on `GamaPreferences`

- `setNewPreferences(Map<String,Object>)` - programmatically set multiple preferences at once (useful for server mode or testing).
- `revertToDefaultValues(Map<String,Object>)` - reset specific preferences to their defaults.
- `ORDER_OF_PREFERENCES` - canonical display order of tabs: Interface, Theme, Modeling, Runtime, Displays, Network, External, Experimental.

***

### Plugins

Plugins extend GAMA with additional skills, operators, UI views, or example models. See the [plugin installation guide](InstallingPlugins) for details on how to install and manage them. In this release, four new plugins are introduced (ONNX, Solvers/MILP, ROS, Gamepad) and four existing ones have been updated (LLM, Graphical Modeling, PMML, Flooding).

#### LLM (updated)

Integrates Large Language Models into GAMA simulations. Agents can send prompts to an LLM, receive structured responses, and use them to drive their behavior. Useful for building social simulations where agents make "intelligent" decisions, or for natural-language interaction with the model.

**Changes in this release:** Thread-synchronized memory operations (safe multi-agent access to shared LLM context), improved error handling when the LLM service is unavailable, and enhanced 3D visualization in the SE (Societal Evolution) use-case model.

Examples: SE use-case model with 3D display.

[Repository](https://github.com/gama-platform-plugins/gama.plugin.llm)

#### ONNX (new)

Allows agents to load and run pre-trained neural network models (in ONNX format) directly inside the simulation, without any external service. You define a skill that wraps an ONNX model, then call it from GAML like any other action - pass input tensors, get output tensors back. This is useful for perception tasks (image classification, object detection), prediction, or any ML inference that needs to run at agent speed.

A `skill` + a set of operators to load models, feed inputs, and read outputs. No Python or external runtime needed - inference happens natively in the JVM via the ONNX Runtime.

Examples: Example models demonstrating model loading and inference within a simulation.

[Repository](https://github.com/gama-platform-plugins/gama.plugin.onnx)

#### Solvers / MILP (new)

Provides Mixed Integer Linear Programming (MILP) solving capabilities inside GAMA. Agents or the global block can formulate optimization problems (maximize/minimize a linear objective subject to linear constraints, with some integer variables) and solve them directly in the simulation. Useful for resource allocation, scheduling, routing, and any combinatorial optimization that needs to be embedded in an agent-based model.

Operators to build constraint programs, set objective functions, and retrieve optimal solutions. Integrates a MILP solver accessible from GAML.

[Repository](https://github.com/gama-platform-plugins/gama.plugin.solvers)

#### Graphical Modeling (updated)

Provides a live one-way diagram view of your GAML model in the editor. As you write or modify code, the diagram updates to show the structure: species, their attributes, actions, and how display layers are organized. It is read-only (you cannot edit the model from the diagram), but it helps understand complex models at a glance.

**Changes in this release:** Editable snapshots (save and restore diagram states), refined palette for better readability, and color-coded display layer bodies to distinguish different views.

[Repository](https://github.com/gama-platform-plugins/gama.graphical.modeling)

#### PMML (updated)

Allows agents to load and apply PMML (Predictive Model Markup Language) models - a standard XML format for machine learning models produced by tools like R, Python (scikit-learn, H2O), or commercial platforms. Agents can make predictions using these models without any external service.

**Changes in this release:** Syntax reworked to use variables instead of getter operators (the old skill-based approach is removed). Example models updated for GAMA 2026 syntax.

[Repository](https://github.com/gama-platform-plugins/gama.plugin.across-lab)

#### Flooding (updated)

Provides a ready-to-use flooding simulation model. Agents represent water cells that spread based on terrain elevation, simulating flood dynamics over a digital elevation model. Useful for disaster planning, hydrology studies, and education.

**Changes in this release:** Updated for GAMA 2026 syntax compatibility.

[Repository](https://github.com/gama-platform-plugins/gama.plugin.across-lab) (same repo as PMML)

#### ROS (new)

Integrates the Robot Operating System (ROS) with GAMA. Agents can communicate with ROS nodes, receive sensor data, and send control commands. This enables co-simulation between GAMA (for high-level planning, multi-agent coordination) and ROS/Gazebo (for low-level robot control and physics).

A skill for ROS communication, operators to publish/subscribe on ROS topics, and example models demonstrating Gazebo/RViz interaction.

Examples: Ground-truth location tracking model, loop model with full path display, Gazebo/RViz interaction examples.

[Repository](https://github.com/projet-tango/gama.plugin.ros)

#### Gamepad (new)

Allows you to control GAMA simulations using a game controller (Xbox, PlayStation, or any standard gamepad). Map buttons and axes to simulation actions: pause/resume, step forward/backward, change parameters, trigger agent behaviors. Useful for presentations, interactive demos, or hands-on teaching sessions where a mouse/keyboard is less convenient.

A skill + operators to read gamepad state (buttons, axes, triggers) from within GAML, and to map inputs to simulation actions.

[Repository](https://github.com/gama-platform-plugins/gama.plugin.gamepad)

#### GitHub Copilot (optional)

An optional GAMA extension adds GitHub Copilot as a code assistant in the GAML editor. It is installed separately and is not part of the default GAMA product. See the [extension installation guide](InstallingPlugins).

***

### Model library reorganization

The GAMA model library has been **restructured** in this release to provide a clearer, more intuitive hierarchy. The old structure (8 top-level categories: `Case Studies`, `Data`, `GAML Syntax`, `Model Exploration`, `Modeling`, `Toy Models`, `Tutorials`, `Visualization and User Interaction`) has been replaced by 4 main categories plus a new `recipes/` folder:

| Category | Purpose | What you will find here |
|---|---|---|
| **Demos** | Complete, runnable simulations showcasing GAMA capabilities | Ant foraging, Boids, Cellular Automata, Comodels (flood+evacuation, plant+weather, urban+traffic), Epidemiology, Games, Learning (KNN, KMeans), Life (Game of Life, Particle Life), Pedestrian, Predator-Prey, Procedural City, Segregation, Soccer, Sugarscape, Traffic, Urban Growth, Waterflow, and more. These are "toy" models meant to be explored and modified. |
| **Recipes** | Focused examples demonstrating specific GAML features or techniques | One folder per feature: Define Classes (new), Define Experiments, Define Simulations, Define Species, Define Variables, Loop And Iterations, Scheduler, Spatial Topology, System (shell, clipboard, threads), User Interaction, Visualization, Charts, Benchmarks, Networking, Data Types. Each contains small, self-contained models that isolate one concept. |
| **Data** | Examples of importing and exporting data | Data Importation (CSV, GeoPackage, XML, shapefiles, rasters, images, graphs), Data Exportation (CSV, GeoJSON, GeoTIFF, PNG, SHP, XML, text), Files (zip/unzip), Utils. |
| **Tutorials** | Step-by-step guided models for learning GAMA | Incremental Model (build a model from scratch in 7 steps), Predator Prey Tutorial, Road Traffic (7 progressive models), Luneray flu (6 progressive models), SIR Analysis (sensitivity analysis with LHS, Morris, Sobol, stochastic methods). |
| **recipes/** (new top-level) | Short examples to get started | A lighter-weight set of examples for the most common tasks: Define Classes, Define Experiments, Define Multiple Simulations, Define Species. Designed as a first entry point for new users. |

The old structure mixed concerns: "Toy Models" contained both simple demos and complex comodels, "GAML Syntax" was a catch-all for language features, and "Visualization and User Interaction" mixed display examples with interaction patterns. The new structure separates by **intent**: do you want to see a complete simulation (Demos), learn one specific feature (Recipes), work with data (Data), or follow a guided tutorial (Tutorials)?

Many existing models were simply **moved** to their new location and updated for the new syntax - they are not new content. The list below contains only the **truly new models** (66 files) that did not exist in 2025-06, with direct links to the source at commit [260f9b0](https://github.com/gama-platform/gama/commit/260f9b0584):

#### Data & I/O (new)

| Model | Description |
|---|---|
| [Save to XML](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Data/Data%20Exportation/models/Save%20to%20XML.gaml) | Export simulation data to XML format. |
| [CSV File Import to matrix](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Data/Data%20Importation/models/CSV%20File%20Import%20to%20matrix.gaml) | Load a CSV file into a GAMA matrix. |
| [Create Agents from CSV](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Data/Data%20Importation/models/Create%20Agents%20from%20CSV.gaml) | Instantiate agents from rows of a CSV file. |
| [GeoPackage File Import](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Data/Data%20Importation/models/GeoPackage%20File%20Import.gaml) | Import vector layers from a GeoPackage file. |
| [GeoPackage Layers](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Data/Data%20Importation/models/GeoPackage%20Layers.gaml) | Browse and display multiple layers from a GeoPackage. |
| [XML File Import](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Data/Data%20Importation/models/XML%20File%20Import.gaml) | Parse and use data from an XML file. |
| [Zip And Unzip Files](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Data/Files/models/Zip%20And%20Unzip%20Files.gaml) | Create and extract zip archives from within a model. |

#### Demos (new)

| Model | Description |
|---|---|
| [Ant Foraging Tests](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Ants%20(Foraging%20and%20Sorting)/models/Ant%20Foraging%20Tests.gaml) | Test suite for the ant foraging skill. |
| [Cellular Automaton Generator](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Cellular%20Automata/models/Cellular%20Automaton%20Generator.gaml) | Interactive cellular automaton rule explorer. |
| [Clock With Sound](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Clock/models/Clock%20With%20Sound.gaml) | Analog clock display with ticking sound. |
| [Boids Comodel (sub-model)](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Comodels/City%20Boids/Experiment_comodel/boids_comodel.gaml) | Boids sub-model for the City Boids comodel. |
| [City Comodel (sub-model)](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Comodels/City%20Boids/Experiment_comodel/city_comodel.gaml) | City sub-model for the City Boids comodel. |
| [Ant Comodel (sub-model)](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Comodels/Co-AntPreyPredator/ant_comodel.gaml) | Ant sub-model for the mixed-behavior comodel. |
| [PP Comodel (sub-model)](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Comodels/Co-AntPreyPredator/pp_comodel.gaml) | Prey-predator sub-model for the mixed-behavior comodel. |
| [Hydro Comodel (sub-model)](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Comodels/Flood%20and%20Evacuation/Experiment_comodel/hydro_comodel.gaml) | Hydrology sub-model for flood evacuation. |
| [Plant Comodel (sub-model)](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Comodels/Plant%20Growth%20and%20Weather/Experiment_comodel/plant_comodel.gaml) | Plant growth sub-model. |
| [Weather Comodel (sub-model)](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Comodels/Plant%20Growth%20and%20Weather/Experiment_comodel/weather_comodel.gaml) | Weather sub-model. |
| [Plant Weather Comodel](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Comodels/Plant%20Growth%20and%20Weather/Plant%20Weather%20Comodel.gaml) | Plant growth influenced by weather conditions. |
| [Simple Comodel Controller](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Comodels/Plant%20Growth%20and%20Weather/Simple%20Comodel%20Controler.gaml) | Minimal comodel controller example. |
| [Urban Comodel (sub-model)](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Comodels/Urban%20and%20Traffic/Experiment_comodel/urban_comodel.gaml) | Urban sub-model for traffic comodel. |
| [K Nearest Neighbours](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Learning/models/K%20Nearest%20Neighbours.gaml) | KNN classification demo with agents. |
| [Life Using Matrices](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Life/Life%20Using%20Matrices.gaml) | Conway's Game of Life implemented with matrices. |
| [Life with time](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Life/Life%20with%20time.gaml) | Game of Life with temporal dynamics. |
| [Particle Life](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Demos/Life/Particle%20Life.gaml) | Particle-based life simulation with attraction/repulsion. |

#### Recipes (new)

| Model | Description |
|---|---|
| [Agent Execution Benchmark](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Benchmarks/models/Agent%20Execution.gaml) | Benchmark: agent action execution speed. |
| [Containers and Allocation Benchmark](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Benchmarks/models/Containers%20and%20Allocation.gaml) | Benchmark: container operations and memory allocation. |
| [Displays and Charts Benchmark](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Benchmarks/models/Displays%20and%20Charts.gaml) | Benchmark: display rendering and chart updates. |
| [Matrix Computation Benchmark](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Benchmarks/models/Matrix%20Computation.gaml) | Benchmark: matrix arithmetic performance. |
| [Spatial Queries Benchmark](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Benchmarks/models/Spatial%20Queries.gaml) | Benchmark: spatial query performance (grid, quadtree). |
| [Ant Foraging Tests (Charts)](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Charts/models/Ant%20Foraging%20Tests.gaml) | Chart examples using ant foraging data. |
| [Map Usage Examples](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Data%20Types%20And%20Structures/Map%20Usage%20Examples.gaml) | Various uses of the `map` type. |
| [Classes - 01 - Definition and Instantiation](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Define%20Classes/Classes%20-%2001%20-%20Class%20Definition%20and%20Instantiation.gaml) | Basic class definition and object creation. |
| [Classes - 02 - Attributes and Actions](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Define%20Classes/Classes%20-%2002%20-%20Attributes%20and%20Actions.gaml) | Class attributes and method calls. |
| [Classes - 03 - Inheritance](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Define%20Classes/Classes%20-%2003%20-%20Inheritance.gaml) | Class inheritance and polymorphism. |
| [Classes - 04 - Virtual Classes](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Define%20Classes/Classes%20-%2004%20-%20Virtual%20Classes.gaml) | Abstract (virtual) classes. |
| [Classes - 05 - Advanced Features](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Define%20Classes/Classes%20-%2005%20-%20Advanced%20Features.gaml) | Generics, interfaces, and advanced OOP. |
| [Classes and Objects Showcase](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Define%20Classes/Classes%20and%20Objects%20Showcase.gaml) | Comprehensive class system demo. |
| [Random Number Generators](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Define%20Simulations/Random%20Number%20Generators.gaml) | Configure and use different RNGs. |
| [Reduce](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Loop%20And%20Iterations/Reduce.gaml) | The `reduce` operator for list folding. |
| [Scan](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Loop%20And%20Iterations/Scan.gaml) | The `scan` operator for cumulative operations. |
| [Test if Web Address is Reachable](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Networking/models/Test%20if%20Web%20Address%20is%20Reachable.gaml) | HTTP connectivity check from a model. |
| [Shell Context - 01 - First Commands](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/System/Shell%20Context%20-%2001%20-%20First%20Commands.gaml) | Basic shell command execution. |
| [Shell Context - 02 - Directory and Variables](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/System/Shell%20Context%20-%2002%20-%20Directory%20and%20Variables.gaml) | Shell working directory and environment variables. |
| [Shell Context - 03 - Errors and Background Commands](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/System/Shell%20Context%20-%2003%20-%20Errors%20and%20Background%20Commands.gaml) | Shell error handling and background processes. |
| [Shell Context - 04 - One Shell per Agent](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/System/Shell%20Context%20-%2004%20-%20One%20Shell%20per%20Agent.gaml) | Independent shell sessions per agent. |
| [Keyboard Combinations](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/User%20Interaction/models/Keyboard%20Combinations.gaml) | Detect keyboard shortcuts (Ctrl+key, etc.). |
| [Keyboard Fireworks](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/User%20Interaction/models/Keyboard%20Fireworks.gaml) | Visual fireworks triggered by key presses. |
| [Mouse Garden](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/User%20Interaction/models/Mouse%20Garden.gaml) | Interactive garden grown by mouse movements. |
| [Grid Rendering](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Visualization/models/Grid%20Rendering.gaml) | Render a grid (matrix) as a display layer. |

#### Tutorials & Analysis (new)

| Model | Description |
|---|---|
| [SIR](https://github.com/gama-platform/gama/blob/main/gama.library/models/Tutorials/SIR%20Analysis/models/SIR.gaml) | Basic SIR epidemic model. |
| [SIR_Betad](https://github.com/gama-platform/gama/blob/main/gama.library/models/Tutorials/SIR%20Analysis/models/SIR_Betad.gaml) | SIR with beta-distributed parameters (sensitivity). |
| [SIR_LHS](https://github.com/gama-platform/gama/blob/main/gama.library/models/Tutorials/SIR%20Analysis/models/SIR_LHS.gaml) | SIR with Latin Hypercube Sampling. |
| [SIR_Morris](https://github.com/gama-platform/gama/blob/main/gama.library/models/Tutorials/SIR%20Analysis/models/SIR_Morris.gaml) | SIR with Morris screening method. |
| [SIR_Stochanalysis](https://github.com/gama-platform/gama/blob/main/gama.library/models/Tutorials/SIR%20Analysis/models/SIR_Stochanalysis.gaml) | SIR with stochastic analysis. |
| [SIR_sobol](https://github.com/gama-platform/gama/blob/main/gama.library/models/Tutorials/SIR%20Analysis/models/SIR_sobol.gaml) | SIR with Sobol sensitivity indices. |

#### Recipes folder (new `recipes/` directory)

A new top-level `recipes/` folder holds the same examples as `models/Recipes/`, as loose files without project scaffolding, for quick reference:

| Model | Description |
|---|---|
| [Classes - 01 to 05 + Showcase](https://github.com/gama-platform/gama/tree/260f9b0584/gama.library/models/Recipes/Define%20Classes) | Class system examples (same series as in models/Recipes). |
| [Experiment and simulation](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Define%20Experiments/Experiment%20and%20simulation.gaml) | Relationship between experiments and simulations. |
| [Multi-simulation](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Define%20Simulations/Multi-simulation.gaml) | Run multiple independent simulations in one model. |
| [Attribute access](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Define%20Species/Attribute%20access.gaml) | Accessing attributes across species. |
| [Mirror species](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Define%20Species/Mirror%20species.gaml) | Basic mirror species usage. |
| [Mirror species - creation and death](https://github.com/gama-platform/gama/blob/260f9b0584/gama.library/models/Recipes/Define%20Species/Mirror%20species%20-%20creation%20and%20death%20of%20agents.gaml) | Mirror species tracking agent lifecycle. |
