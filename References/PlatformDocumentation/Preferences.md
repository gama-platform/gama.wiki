# Preferences

Various preferences are accessible in GAMA to allow users and modelers to personalize their working environment, runtime options and simulation displays. The view is organised in eight tabs, from left to right: **Interface**, **Theme**, **Editors**, **Execution**, **Displays**, **Network**, **Data and Operators**, **Advanced**. Each tab gathers its preferences in named, collapsible groups; every line shows the label of the preference, its editor, and a small cross to remove it from the view, while its contextual menu gives the name to use to read or set it from GAML. The bottom of the window offers **Revert to defaults**, **Advanced...**, **Import...**, **Export to GAML** and **Export to preferences**, plus **Cancel** and **Save**. **Advanced...** opens the preferences of [Eclipse](https://www.eclipse.org), the development environment GAMA is built on: its general settings (appearance, keys, startup), and the **Install/Update** pages that manage the software installed in the platform. Modelers seldom need them; they matter when GAMA itself, or one of its plugins, is being developed. They are described at the end of this page.

By default, the preferences specific to GAMA are shared, on the same machine and for the same user, among all the workspaces **and all the installed versions** of GAMA: they are kept in the user preferences of the Java runtime (`HKCU\Software\JavaSoft\Prefs\gama` on Windows, `~/.java/.userPrefs` on Linux and macOS), not in the workspace. To get preferences that belong to a single installation, start GAMA with the Java flag `-Duse_global_preference_store=false` (see [tags](#tags)), which stores them in the configuration of that installation instead. This flag is a startup property read by `gama.dev.FLAGS`, not a preference: it cannot be changed from the preference view, nor from GAML.

## Manage preferences

Three sources can give a value to a preference, and this is the order in which they are read: a tag passed to the virtual machine when GAMA starts, an assignment made from the model, and the value stored for the user. Only the last one persists: the preference panel is what writes the store, while the two others change the value for a single launch or a single experiment. This section describes the three, from the most common to the most exceptional.

### Preferences panel
To open the preferences of GAMA, use the **Support** menu on Linux and Windows; on macOS the system takes that entry out of the Support menu and places it in the menu that carries the name of the product, next to the apple, under the name **Settings...** (`Cmd+,`). Whichever you use, you reach the same view: GAMA ships its own preference view, which is not the general settings dialog of Eclipse: the preferences that come from Eclipse itself stay behind the **Advanced...** button at the bottom of that view.

![The menu that carries the name of the product on macOS, open on Settings... and About Gama.](resources/images/platformDocumentation/gama_app_menu_macos.png)

<!-- SCREENSHOT NEEDED: resources/images/preferences/pref_open_support_menu.png
     Shows: the Support menu opened on Linux or Windows with the "Preferences" entry, the route the
       sentence above gives for those platforms. The macOS half is already illustrated by
       gama_app_menu_macos.png, taken on the release being documented.
     When the image is added, replace this comment with: ![The Support menu, which opens the preferences.](resources/images/preferences/pref_open_support_menu.png)
-->

The dialog closes on its own row of commands, at the bottom left, with **Cancel** and **Save** at the
bottom right:

![The row of commands at the bottom of the dialog: Revert to defaults, Advanced, Import, Export to GAML, Export to preferences.](resources/images/preferences/pref_dialog_buttons.png)

* **Revert to defaults**: returns the preferences to the values the release ships with. It is not limited
  to the tab on screen, and the confirmation that comes with it says so in as many words, warning that the
  platform restarts as soon as it is accepted:

![The confirmation shown by Revert to defaults.](resources/images/preferences/pref_revert_confirm.png)

* **Advanced...**, **Import...**, **Export to GAML** and **Export to preferences**: the labels announce a
  reach into the underlying store, a reading of values from a file, and two ways of writing them out, one
  in the form a model can assign (see [Within model](#within-model)), one back to the store. Their dialogs
  were not opened while this page was checked, so this page does not describe what they contain: the
  wording of the note printed above the row - "Some preferences can also be set in GAML, using
  'gama.pref_name <- new_value;', 'pref_name' is displayed in the contextual menu of each preference" - is
  the part that was read on screen.
* **Cancel** discards the changes made in the dialog, **Save** keeps them.


### Within model

Every preference published by the platform is a variable of the `gama` species, so a model can read it and assign it. Doing so in the `init` block of an experiment changes its value for that experiment only:

```gaml experiment Demo target: sim {
   init {
      gama.pref_parallel_simulations_all <- true;
   }
}
```

The value the preference had beforehand is saved when the assignment happens and restored when the experiment closes: the model leaves no trace in the preferences of the user, and nothing needs to be restarted. The assignment stays in memory; a value reaches the store only when it is set from the panel and saved. The name to use for a preference is given by the contextual menu of its line in the panel (and by its tooltip). A non exhaustive list of the preferences available, with examples of assignment, is provided by the model [Preferences.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/System/Preferences.gaml).

### Tags

A preference can also be set when GAMA starts, by passing a JVM system property whose key is the name of the preference: `-Dpref_parallel_simulations=false`. A system property has the highest priority when a preference is read: it overrides the value that had been set from the panel, from the workspace or from a model, and it does not write anything to the store, so it disappears with the launch.

Such tags are passed on the command line, or in the `Arguments` tab of a launch configuration when GAMA is run from its sources; the [headless script](https://github.com/gama-platform/gama/blob/main/gama.product/extraresources/headless/unix/gama-headless.sh) shows the syntax used for batch runs. The flags which are not preferences, read once at startup by `gama.dev.FLAGS`, are listed in [Using GAMA flags](UsingGamaFlags).

## Interface

![The Interface pane of the release: Startup, Menus, Console, Simulations and Navigator.](resources/images/preferences/pref_interface_pane.png)

The Interface pane gathers all the preferences related to the appearance and behavior of the elements of the Graphical User Interface of GAMA.

![The Interface pane of the release: Startup, Menus, Console, Simulations and Navigator, with the default values as the release ships them.](resources/images/preferences/pref_interface_pane.png)

* **Startup**
  * **Display welcome page**: if true, and if no editors are opened, the [welcome page](Launching#Welcome_Page) is displayed when opening GAMA.
  * **Remember GAMA windows size and position**: if true, the windows size and position will be saved.
  * **Maximize GAMA window**: if true, the GAMA window is open with the maximal dimensions at startup.
  * **Ask before rebuilding a corrupted workspace**: if true, GAMA will ask if the user want to rebuild a detected corrupted workspace.
  * **Ask before using a workspace created by another version**: if true, GAMA will ask if the user want to use the workspace detected as generated from another version of GAMA.
   * **Open a model or an experiment at startup**: if true, GAMA display a model or an experiment at startup.
        * **Choose the model to open at startup**: Model to open at startup.
        * **Choose the experiment to run at startup**: Experiment to run at startup.
* **Menus**
  * **Break down agents in menu every**: when [inspecting](InspectorsAndMonitors) a large number of agents, this preference sets how many should be displayed before the decision is made to separate the population in sub-menus.
  * **Sort operators menu by**: among [category, name], this preference sets how the operators should be displayed in the menu `"Model" > "Operators"` ([available only in Modeling perspective](GamlEditorToolbar#vocabulary-tools-in-the-menu), when a model editor is active).
  * **Sort colors menu by**: among [RGB value, Name, Brightness, Luminescence], this sets how are sorted the colors in the menu `"Model" > "Colors"` ([available only in Modeling perspective](GamlEditorToolbar#vocabulary-tools-in-the-menu), when a model editor is active).
  * **Reverse order**: if true, reverse the sort order of colors sets above.
  * **Group colors**: if true, the colors in the previous menu are displays in several sub-menus.
* **Console**
  * **Max. number of characters to display in the console (-1 means no limit)**
  * **Max. number of characters to keep when paused (-1 means no limit)**
  * **Wrap long lines (can slow down output)**
* **Simulations**
  * **Append the name of simulations to their outputs**: if true, the name of the simulation is added after the name of the display or monitor (interesting in case of multi-simulations).
  * **Color of Simulation X in the UI (console, view tabs)**: each simulation has a specific color. This is particularly interesting in case of a multi-simulations experiment to identify the displays of each simulation and its console messages.
* **Appearance**
  * **Follow OS theme** : if true, GAMA theme will match the OS theme.
  * **Light theme** : if true, GAMA theme will be Light.
  * **Highlight in yellow the title of value editors when they change**
  * **Shapefile viewer fill color**
  * **Shapefile viewer line color**
  * **Image viewer background color**: Background color for the image viewer (when you select an image from the model explorer for example)
  * **Display metadata in navigator**: if true, GAMA provides some metadata (orange, in parenthesis) after the name of files in the navigator: for a GAML model, it is the number of experiments; for data files, it depends on the kind of data: (for shapefiles) number of objects, CRS and dimensions of the bounding box, (for csv) the dimensions of the table, the delimiter, the data type ...

## Theme

The Theme tab decides how GAMA and its editor are coloured. Three preferences of the group **UI** set the principle: **Follow the theme of the OS (currently light)** and **Theme to apply (requires restart)**, which together decide whether GAMA draws itself in its light or dark appearance, and **Use custom theme backgrounds (requires restart)**, which, when left at System, greys out the two fields that let you type a background of your own for each appearance (**Light theme background** and **Dark theme background (requires restart)**, both given as three numbers).

The group **Syntax highlighting configurations** holds one field, **Configuration**, naming the colour set in use; the release ships one called `GAMA 2026`, and the buttons **Load...** and **Save as...** read and write those sets as files under `~/.gama/themes/`, which is where a set you save will appear in the menu after a restart.

Below, two tables list the colours of the editor, one for each appearance: **Syntax coloring (light theme)** and **Syntax coloring (dark theme)**. Each row is an element of the language, given a colour as three numbers and the usual **Bold** and **Italic** boxes: Background, Default, Statement keyword, Punctuation character, Operator action call, Reserved symbol, Comment, String, Literal constant, and on the other column Facet key, Variable, Variable definition, Type, Assignment sign, Unit constant, Task, Pragma, Field. Changing the Background of the light table to a dark value is the quickest way to end up with an editor whose text cannot be read against it, as the two are chosen independently.

![The Theme pane of the release: the UI group, the syntax highlighting configuration (GAMA 2026), and the two tables of editor colours, light and dark.](resources/images/preferences/pref_theme_pane.png)

## Editors

Most of the settings and preferences regarding editors can also be found in the [advanced preferences](#advanced-preferences).

![The Editors pane of the release: the Options group and the Edition group, with the font of editors and how experiments are displayed.](resources/images/preferences/pref_editors_pane.png)

* **Options**
  * **Show warning markers in the editor**: if false, the warning will only be available from the Validation View.
  * **Show information markers in the editor**: if false, the information will only be available from the Validation View.
  * **Save all editors when switching perspectives**
  * **Hide editors when switching to simulation perspectives (can be overridden in the 'layout' statement)**
  * **Applying formatting on save**: if true, every time a model file is saved, its code is formatted.
  * **Save all model files before launching an experiment**
  * **Drag files and resources as references in GAML files**: a GAML model file is dropped in another file as an import and other resources as the definition of a variable accessing to this resource.
  * **Ask before saving each file**
* **Edition**
  * **Automatically close single quotes '..'**
  * **Automatically close double quotes ".."**
  * **Automatically close curly brackets {..}**
  * **Automatically close square brackets [..]**
  * **Automatically close parentheses (..)**
  * **Turn on colorization of code sections**: if true, it activates the colorization of code blocks in order to improve the visual understanding of the code structure.
  * **Font of editors**: the font of the GAML editor, given as one string of the form `family-style-size`; on the release examined here it reads `AppleSystemUIFont-plain-11`. It is not the font used by `draw`, which has its own default (see the Displays tab)
  * **Background color of editors**
  * **Mark occurrences of symbols**: if true, when a symbol is selected, all its other occurrences are also highlighted.
  * **Always display experiments as a menu bar rather than button**: if true, all experiment will be displayed in a single menu bar rather than having a button for each experiment.
  * **Display experiments as a menu bar when the combined width of the buttons exceed the width of the toolbar**: if true, display a menu bar instead of having a button for each experiment when the total width of the buttons exceed the width of the toolbar.

## Execution

![The Execution pane of the release: Experiments, Parameters, Tests, Memory, Runtime errors, Parallelism.](resources/images/preferences/pref_execution_pane.png)

This pane gathers all the preferences related to the execution of experiments, memory management, the errors management, and the parallelism.

![The Execution pane in Preferences.](resources/images/preferences/pref_execution_pane.png)

* **Experiments**: various settings regarding the execution of experiments.
  * **Auto-run experiments when they are launched**: see [this page](LaunchingExperiments#Running_Experiments_Automatically).
  * **Ask to close the previous simulation before launching a new one**: if false, previous simulations (if any) will be closed without warning.
  * **Set the step duration slider incrementation to linear. If false set to logarithmic**: if true, the slider will follow a linear incrementation. If false, the slider will follow a logarithmic incrementation.
  * **Synchronize outputs with the simulation**: if true, simulation cycles will wait for the displays to have finished their rendering before passing to the next cycle (this setting can be changed on an individual basis dynamically [here](Displays)).
* **Parameters**
  * **Automatically expand the parameters categories** : if true, automatically expand the parameters categories.
  * **Display monitors in the parameters view** : if true, display monitors within the parameters view.
  * **Include random number generation parameters in the parameters view** : if true, display the random number generator in the parameter view.
* **Tests**
  * **Sorts the results of tests by severity**
  * **Run tests at each start of the platform**
  * **Include user-defined tests in the tests suite**
  * **Only display (in the UI and in headless runs) failed and aborted tests**
* **Memory**: a given amount of memory (RAM) is allocated to the execution of GAMA (it has to be set in the `Gama.ini` file). The allocated memory size should be chosen in accordance with the requirements of the model that is developed and the other applications running in your OS.
  * **Monitor memory and emit a warning if it is low**: a warning will appear during an experiment run when the memory is low.
  * **Trigger warnings when the percentage of available memory is below**
  * **Interval (in seconds) at which memory should be monitored**
  * **If true, when running out of memory, GAMA will try to close the experiment, otherwise it exits**
     * **The max memory allocated in Megabytes. It can be modified in Eclipse (developer version) or in Gama.ini file**
* **Runtime errors**: how to manage and consider simulation errors.
  * **Show execution errors**: whether errors should be displayed or not.
  * **Show errors thrown in displays and outputs**: the code defined inside the `aspect` block of a species will be executed each time the agents are repainted in a display. In particular, when the displays are not synchronized, some errors can occur due to some inconsistency between the model and the display (e.g. drawing a dead agent). As a consequence, the code executed inside an aspect should be limited as much as possible.
  * **Number of errors to display**: how many errors should be displayed at once
  * **Display most recent first**: errors will be sorted in the inverse chronological order if true.
  * **Stop simulation at first error**: if false, the simulations will display the errors and continue (or try to).
  * **Treat warnings as errors**: if true, no more distinction is made between warnings (which do not stop the simulation) and errors (which can potentially stop it).
  * **Automatically open an editor and point at the faulty part of the model if an error or a warning is thrown**
  * **Text color of errors**
  * **Text color of warnings**
* **Parallelism**: various settings regarding the parallel execution of experiments.
  * **Make experiments run simulations in parallel**: if true, in the case of a multi-simulations experiment, the simulation will be executed in parallel (note that the number of simulations that can be executed in parallel will depend on the number of threads to use).
  * **In batch, allows to run simulations with all available processors [WARNING: disables reflexes and permanent display of batch experiments]**
  * **Make grids schedule their agents in parallel**: the agents of grid species will be executed in parallel. Depending on the model, this could increase the simulation speed, but the modeler cannot have any control over the execution order of the agents.
  * **Make species schedule their agents in parallel**
  * **Number under which agents are executed sequentially**
  * **Max. number of threads to use (available processors: 8)**

## Displays

![The Displays pane, with its groups Presentation and Behavior of Graphical Display Views, Default Chart Properties, Default Rendering Properties and OpenGL Rendering Properties.](resources/images/preferences/pref_displays_pane.png)

* **Presentation and Behavior of Graphical Display Views**
  * **Default layout of display views**: among [None, stacked, Split, Horizontal, Vertical]. When an experiment defines several displays, they are by default (layout None) opened in the same View. This preference can set automatically this layout. A `layout` statement can also be used in `experiment` to redefine programmatically the layout of display views.
  * **Display a border around display views**
  * **Continue to draw displays when in Modeling perspective**: if true, when the simulation is running and the modeler chooses to switch to the Modeling perspective the displays are still updated. This is particularly relevant for displays showing plots of data over time.
  * **Enable fast snapshots (uncomplete when the display is obscured but much faster)**
  * **Show the display top toolbar**: this could also be configured manually for each display (cf [displays related page](Displays)).
  * **Show the display bottom overlay**: this could also be configured manually for each display (cf [displays related page](Displays)).
* **Default Chart Properties**
  * **Display 'flat' histograms**: if false, the histograms are displayed in a 3D style.
  * **Keep values in memory (to save them as csv)**
  * **Display grid lines**: in charts (and in particular [`series`](DefiningCharts)), if true, a grid is displayed in background.
  * **Resolution of the charts (from 0, small but fast, to 1, best but resource consuming)**
* **Default Rendering Properties**: various properties of displays
  * **Default rendering method (Java2D for 2D, OpenGL for 3D)**: use either 'Java2D' or 'OpenGL' if nothing is specified in the [declaration of a display](DefiningDisplaysGeneralities).
  * **Apply antialiasing**: if true, displays are drawn using antialiasing, which is slower but renders a better quality of image and text (this setting can be changed on an individual basis dynamically [here](Displays)).
  * **Default background color**: indicates which color to use when none is specified in the [declaration of a display](DefiningDisplaysGeneralities).
  * **Default highlight color**: indicates which color to use for highlighting agents in the displays.
  * **Default shape of agents**: a choice between `shape` (which represents the actual geometrical shape of the agent) and geometrical operators (`circle`, `square`, `triangle`, `point`, `cube`, `sphere` etc.) as default shape to display agents when no `aspect` is defined.
  * **Default size of agents**: what size to use. This expression must be constant.
  * **Default color of agents**: what color to use.
  * **Default font to use in 'draw'**
* **OpenGL Rendering Properties**: various properties specific to OpenGL-based displays
  * **Only display visible agents (faster, may create visual oddities)**
  * **Draw 3D axes**: if true, the shape of the world and the 3 axes are drawn
  * **Draw rotation axes**: if true, a sphere appears when rotating the scene to illustrate the rotations.
  * **Default line width (facet `width` of `draw`)**: the value is used in [`draw` statement](Statements#draw) that draws a line without specifying the `width` facet.
  * **Number of slices of circular geometries**: when a circular geometry (circle, sphere, cylinder) is displayed, it needs to be discretized in a given number of slices.
  * **Add a small increment to the z ordinate of objects to fight visual artefacts**: if true, add a small increment to objects to prevent visual artifacts to form when two or more objects have the same z ordinate.
  * **Orient the textures according to the geometry on which they are displayed (may create visual oddities)**: if true, the textures will be displayed following the orientation of the geometry they are displayed on.
  * **Set the zoom factor (0 for slow, 1 fast)**: this determines the speed of the zoom (in and out), and thus its precision.
  * **Set the sensitivity of the keyboard movements (0 for slow, 1 fast)**: this determines the speed of the keyboard movement, and thus its precision.
  * **Set the sensitivity of mouse/trackpad (0 for slow, 1 fast)**: this determines the speed of the mouse/trackpad movement, and thus their precision.
  * **Limit the number of frames per second**
      * **Max. number of frames per second**
  * **Use Numeric Keypad (2,4,6,8) for camera interaction**: use these numeric keys to [make quick rotations](Displays#arcball-camera-commands).
  * **Default camera when none is specified**: choose the camera to be used when none are specified.
  * **Use GAMA image cache when building textures in OpenGL (potentially faster when running several simulations, but uses more memory)**
  * **Set the default intensity of the ambient and default lights (from 0, completely dark, to 255, completely light)**

## Network

The Network tab covers two things GAMA does outside of itself: acting as a server that other programs
drive, and fetching files from the web.

* **Server mode**: the settings of the server described on [Headless Server](HeadlessServer).
  * **Enable GAMA server mode**: whether the platform listens for clients at startup.
  * **Port to which GAMA server is listening**: the port a client connects to.
  * **Interval between two pings (-1 to disable)**: how often the server checks that its clients are alive.
  * **Sets the TCP_NODELAY option to true for GAMA server**: send small messages at once instead of waiting for a full packet.
  * **Send console outputs to clients**: forward what a simulation writes with `write`.
  * **Log all GAMA server exchanges**: keep every command and answer on disk, for post-mortem.
  * **Server exchange log directory (restart required)**: the folder receiving those logs.
  * **Maximum number of simultaneous commands an experiment can accept through GAMA server**: how many commands may be queued for one experiment.
* **Web access**
  * **Browser to open to display web links (in documentation or text statements)**: Internal shows the page inside GAMA, System hands it to your own browser.
* **Http connections**: what GAMA does when a model asks for a file over the web.
  * **Connection timeout (in ms)**: how long it waits to reach the server.
  * **Read timeout (in ms)**: how long it waits for the answer once connected.
  * **Number of times to retry if connection cannot be established**
  * **Empty the local cache of files downloaded from the web**: delete the downloaded files after the model has used them.

![The Network pane of the release: the server mode settings, the browser used for web links, and the http timeouts.](resources/images/preferences/pref_network_pane.png)

## Data and Operators

These preferences pertain to the use of external libraries or data with GAMA.

![The Data and Operators pane of the release: random number generation, GIS coordinate reference systems, CSV files, JSON format, management of dates.](resources/images/preferences/pref_data_and_operators_pane.png)

* **Random number generation**: all the options pertaining to generating random numbers in simulations
  * **Default random number generator**: the name of the generator to use by default (if none is specified in the model).
  * **Define a default seed**: whether or not a default seed should be used if none is specified in the model  (otherwise it is chosen randomly by GAMA)
  * **Default seed value (0 is undefined)**: the value of this default seed. The field is greyed while "Define a default seed" is No, and the number in its label is the value that means "no seed"
* **Optimizations**
  * **Optimize the 'at_distance' operator**: an optimisation that considers the number of elements on each side and changes the loop to consider the fastest case.
  * **Optimize the path computation operators and goto action (but with possible 'jump' issues)**: when an agent is not already on a path, simplifies its choice of the closest segment to choose and makes it jump directly on it rather than letting it move towards the segment.
  * **Tolerance for the comparison of points**: depending on the way they are computed, 2 points who should be the same, could not be equal. This preference allows to be more tolerant in the way points are compared.
  * **In-memory shapefile mapping (optimizes access to shapefile data in exchange for increased memory usage)**
* **GIS Coordinate Reference Systems (http://spatialreference.org/ref/epsg/ for EPSG codes)**: settings about CRS to use when loading or saving GIS files
  * **Let GAMA decide which CRS to use to project GIS data**: if true, GAMA will decide which CRS, based on input, should be used to project GIS data. Default is `true` (i.e. GAMA will always try to find the relevant CRS, and, if none can be found, will fall back one the one provided below)
  * **...or use the following CRS (EPSG code)**: choose a CRS that will be applied to all GIS data when projected in the models. Please refer to http://spatialreference.org/ref/epsg/ for a list of EPSG codes. If the option above is `false`, then the use of this CRS will be enforced in all models.Otherwise, GAMA will first try to find the most relevant CRS and then fall back on this one.
  * **When no .prj file or CRS is supplied, consider GIS data to be already projected in the CRS**: if true, GIS data that is not accompanied by a CRS information will be considered as projected using the above code.
  * **...or use the following CRS (EPSG code)**: choose a CRS that will represent the default code for loading uninformed GIS data.
  * **When no CRS is provided, save the GIS data with the current CRS**: if true, saving GIS data will use the projected CRS unless a CRS is provided.
  * **...or use the following CRS (EPSG code)**: otherwise, you might enter a CRS to use to save files.
* **CSV Files**
  * **Default separator for strings** : set the separator used to separate strings in CSV Files.
  * **Default separator for fields** : set the separator used to separate fields in CSV Files.
* **Management of dates**: some preferences for default values related to [the dates in GAMA](ManipulateDates).
  * **Custom date pattern (https://docs.oracle.com/javase/8/docs/api/java/time/format/DateTimerFormatter.html#patterns)**
  * **Default date pattern for writing dates (i.e. string(date1))**
  * **Default starting date of models**: set the default value of the [global variable `starting_date`](ManipulateDates#the-date-variable-type-and-the-use-of-a-real-calendar).
  * **Default time step of models**: define the default duration of a simulation step, i.e. the value of the variable `step` ([by default, it is set to 1s](ManipulateDates#definition-of-the-step-and-use-of-temporal-unity-values)).

## Advanced

The Advanced tab of the view gathers the preferences that concern the reading and writing of data rather than the look of the application: **Random number generation**, **GIS Coordinate Reference Systems**, **CSV Files**, **JSON Format**, **Management of dates**. In the release examined here it shows the same five
groups as the Data and Operators tab; the groups the older pictures of this page showed under headings such as "These features have not been fully tested. Enable them at your own risks." are not displayed. The preferences behind those headings are still in the product, but they are hidden from the view, and the contextual menu of a line remains the way to learn the name to use from GAML.

![The Advanced pane of the release: random number generation, GIS coordinate reference systems, CSV files, JSON format, management of dates.](resources/images/preferences/pref_advanced_pane.png)

The options of this pane are gathered in three groups, whose titles are displayed in the dialog: "These features have not been fully tested. Enable them at your own risks.", "These optimizations are considered safe" and "Various graphics optimizations to speed up displays and/or reduce memory usage. Some can produce visual oddities".* **Optimize spatial queries: add agents only when necessary in the quadtree (still experimental)*** **Use object pooling to reduce memory usage (still experimental)*** **Run tests in a separate headless process*** **Show test output in the UI console*** **Cast the elements of a container to its declared type**
## Manage preferences in GAML

All these preferences can be accessed (set or read) directly in a GAML model. To share your preferences with others (e.g. when you [report an issue](Troubleshooting#submitting-an-issue)), you can simply export your preferences in a GAML model. Importing preferences will set your preferences from an external GAML file.

![Import or export the preferences from/in a GAML model.](resources/images/preferences/pref_other_options.png)

When you export your preferences, the GAML file will look like the following code. It contains 2 experiments: one to display all the preferences in the console and the other one to set your preferences will the values written in the model.

``` model preferences

experiment Display_Preferences title: "Display Preferences" type: gui { init { //Append the name of simulations to their outputs write sample(gama.pref_append_simulation_name);

//Display grid lines write sample(gama.pref_chart_display_gridlines);

//Monitor memory and emit a warning if it is low write sample(gama.pref_check_memory);

//Max. number of characters to keep when paused (-1 = unlimited) write sample(gama.pref_console_buffer);

//Max. number of characters to display (-1 = unlimited) write sample(gama.pref_console_size);

//Wrap long lines (can slow down output) write sample(gama.pref_console_wrap);

	//Custom date pattern (https://docs.oracle.com/javase/8/docs/api/java/time/format/DateTimeFormatter.html#patterns)
write sample(gama.pref_date_custom_formatter);

// ...
```

## Advanced Preferences

The preferences described above are specific to GAMA. Behind the **Advanced...** button are the preferences of Eclipse itself: its general settings (workspace, editors, keys), the appearance of its windows, and the Install/Update pages that handle the software installed in the platform and the sites it is updated from. Some belong to plugins shipped with GAMA. Readers who only write models rarely need them; they matter when the application itself has to be tuned or extended.

These "advanced" preferences are accessible by clicking on the "Advanced..." button in the Preferences view.

![Open the advanced preferences.](resources/images/preferences/pref_open_advanced.png)

Depending on what is installed, the second view that appears will contain a tree of options on the left and preference pages on the right. **Contrary to the first set of preferences, please note that these preferences will be saved in the current workspace**, which means that changing workspace will revert them to their default values. It is, however, possible to import them in the new workspace using of the wizards provided in the standard "Import..." command (see [here](ImportingModels)).

![The advanced preferences available from the Preferences window.](resources/images/preferences/pref_advanced.png)
