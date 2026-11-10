# Audit of the Preferences page against the code

Method: `scripts/prefsfromcode.py` extracts every preference declared in
`gama.api/src/gama/api/utils/prefs/GamaPreferences.java` (pane, group, label, and the `hidden`,
`inPlayer(false)`, `inGaml` flags). That file is what builds the preferences dialog, so it is the
reference for `References/PlatformDocumentation/Preferences.md`. Regenerate both at every release.

    python skills/gama-documentation/scripts/prefsfromcode.py <checkout>/gama.api/src/gama/api/utils/prefs/GamaPreferences.java
    -> 149 preferences, panes: Interface 17, Editors 22, Execution 23, Displays 39,
       Data and Operators 14, Network 13, Advanced 21

## Confirmed wrong in the page

| page says | the code says |
|---|---|
| a pane `## Experimental` | the pane is `Advanced`; "These features have not been fully tested. Enable them at your own risks." is a *group* inside it (next to "These optimizations are considered safe" and the graphics optimizations group) |
| group `Charts Preferences` (Displays) | `Default Chart Properties` |
| group `Random Number Generation` (Data and Operators) | `Random number generation` |
| `Http connections` listed under Data and Operators | declared `in(Network.NAME, Network.HTTP)`: it belongs to the **Network** pane |
| no mention of a Network pane | Network exists with **Server mode** (8 options: enable server, port, ping interval, TCP_NODELAY, send console to clients, log exchanges, log directory, command queue size), **Http connections** (4) and **Web access** (browser used for web links: Internal / System) |
| `Break down agents in menu every` | `Break down agents in menus every` |
| `Ask to close the previous simulation before launching a new one` | `Ask to close the previous experiment when launching a new one` |
| `Monitor memory and emit a warning if it is low` | `Emit a warning when memory is low`; and the out-of-memory choice is a two-labels option `When running out of memory in an experiment, GAMA should` with **Close** / **Exit** |
| `Let GAMA decide which CRS to use to project GIS data` | `Let GAMA find which CRS to use to project GIS data` |

## Not declared anywhere in the catalogue (probably removed)

- `Verify that the required plugins are present before compiling a model`
- `Forces the spatial index to synchronize its operations. Useful for interactive models...`
- `Optimize the 'at_distance' operator`
- `Optimize the path computation operators and goto action (but with possible 'jump' issues)`
- `Display 'flat' histograms`
- `Display welcome page` and `Maximize GAMA window` are commented out in the source (lines around
  `pref_show_welcome_page`, `pref_show_maximized`), so they are deliberately no longer offered.

`Automatically add the plugins required to compile and run a model when editing it` and
`Optimize constant expressions (experimental, performs a rebuild of models)` exist but carry
`.hidden()`: they are not shown in the dialog.

## Present in the code, absent from the page

- **Interface**: the whole `Navigator` group; the theme options are declared in a `Theme` class
  (`NAME = "Theme"`, with `UI` and `Editor` sub-sections) whose registration the extractor does not
  resolve: check with the application whether a Theme pane/tab exists.
- **Editors**: `Surround selected text with the matching character when { [ ( " ' < is pressed`,
  the five `Automatically close ...` options, `Mark occurrences of symbols`,
  `Inline errors, warnings and information messages`, `Display experiments as` (Buttons / Menu),
  `Use a menu when the buttons exceed the width of the editor`, `Wait before rereading code and
  updating the model (ms)`, `Additional wait before checking for errors (ms)`,
  `Show warning markers in the editor`, `Show information markers in the editor`,
  `Drag files and resources as references in GAML files`, `Font of editors`,
  `Background color of editors`.
- **Execution**: `Parameters` group (`Automatically expand the parameters categories`,
  `Display monitors in the parameters view`, `Include random number generation parameters in the
  parameters view`), `Test experiment timeout (seconds)`, `Only display unsuccessful tests`,
  `Show errors in editors`, `Scale of the step duration slider`.
- **Displays**: `Continue to draw charts when in Modeling perspective`, `Show the display top
  toolbar`, `Show the display bottom overlay`, `Default layout of display views` among
  [None, Stacked, Split, Horizontal, Vertical], and the 13 options of `Default Chart Properties`
  (title/label fonts and sizes, background, text and grid colours, grid lines, series style among
  line/spline/step/dot/area/bar, line thickness, markers, colour palette with the eight named
  palettes and the pivot colour).
- **Advanced**: `Run tests in a separate headless process`, `Show test output in the UI console`,
  `Use object pooling to reduce memory usage (still experimental)`,
  `Cast the elements of a container to its declared type`,
  `Default buffering strategy for the save statement` and `... for the write statement`, plus the
  graphics optimisation group (`Disable acceleration for Java2D`, `Draw only the 'external' faces of
  objects in OpenGL`, `Graphical resolution of the charts in OpenGL`, z-fighting and its increment
  factor, `In OpenGL, orient the textures according to the geometry`, `Keep chart values in memory`).
- **Data and Operators**: `JSON Format` group (`Write and parse #infinity as`, `... #nan as`,
  `In case of an int overflow, parse the item as a`).

## Work left for the capture session

1. Confirm the visible **tab names** of the dialog (is there a Network tab? an Advanced tab? a Theme
   tab?) and the exact group headings as rendered: the code labels above are what the page should use.
2. Re-take the six pane screenshots (currently `SCREENSHOT NEEDED` markers, the originals were dead
   links): Interface, Editors, Execution, Displays, Data and Operators, Network, Advanced.
3. For every option kept, verify the default value and the list of possible values shown by the
   application (the source gives the defaults; the widgets give the presentation).
4. Then rewrite the page section by section from this audit, keeping one bullet per option with the
   label exactly as the application shows it.
