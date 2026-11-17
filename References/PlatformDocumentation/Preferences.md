# Preferences

GAMA preferences control the application interface, editor, experiment execution, displays, network access and data handling. In GAMA 2026-11, the Preferences view has six tabs: **Interface**, **Editors**, **Execution**, **Displays**, **Network** and **Data and Operators**. Each tab groups related settings. A preference row shows its label and control; when a preference is exposed to GAML, its context menu gives the variable name.

By default, GAMA stores preferences for the current operating-system user. They are shared between that user's workspaces and GAMA installations. To use a store scoped to one GAMA installation instead, start GAMA with `-Duse_global_preference_store=false`. The two stores are separate; changing this option does not copy existing values between them.

## Open and manage preferences

On Linux and Windows, open **Support > Preferences**. On macOS, open the GAMA application menu and choose **Settings...** (`Cmd+,`). Both routes open the same GAMA Preferences view.

![The macOS application menu with Settings... and About Gama.](resources/images/platformDocumentation/gama_app_menu_macos.png)

![The Support menu on Linux and Windows with Preferences.](resources/images/preferences/pref_open_support_menu.png)

The buttons at the bottom of the view provide these actions:

- **Revert to defaults** restores default values for all preferences and asks before restarting the platform.
- **Advanced...** opens the Eclipse preferences described in [Advanced preferences](#advanced-preferences).
- **Import...** opens a file chooser for a preferences file.
- **Export to GAML** saves a GAML model containing preference assignments.
- **Export to preferences** writes stored preference values to a `.prefs` file.
- **Cancel** discards unsaved changes; **Save** applies them.

![The preference view's bottom row of commands.](resources/images/preferences/pref_dialog_buttons.png)

**Export to preferences** writes a Java Properties text file, despite using the `.prefs` extension. In the [current source implementation](https://github.com/gama-platform/gama/blob/c4502bcaba8201e84211514bfda248447cd9e76d/gama.ui.shared/src/gama/ui/shared/views/GamaPreferencesView.java), **Import...** passes the selected file to a preferences importer: [Java Preferences](https://github.com/gama-platform/gama/blob/c4502bcaba8201e84211514bfda248447cd9e76d/gama.api/src/gama/api/utils/prefs/JREPreferenceStore.java) when the default user-wide store is active, or [Eclipse's preferences service](https://github.com/gama-platform/gama/blob/c4502bcaba8201e84211514bfda248447cd9e76d/gama.api/src/gama/api/utils/prefs/ConfigurationPreferenceStore.java) when the installation-scoped store is active. Both importers expect their corresponding preferences export format ([Java API](https://docs.oracle.com/en/java/javase/26/docs/api/java.prefs/java/util/prefs/Preferences.html#importPreferences(java.io.InputStream)), [Eclipse API](https://help.eclipse.org/latest/topic/org.eclipse.platform.doc.isv/reference/api/org/eclipse/core/runtime/preferences/IPreferencesService.html#importPreferences(java.io.InputStream))), not the Properties text produced by **Export to preferences**. The two commands therefore do not form a matching export/import pair. Changing `use_global_preference_store` changes the backing store but not these file formats.

![The confirmation shown when restoring default preferences.](resources/images/preferences/pref_revert_confirm.png)

## Set preferences from GAML or at startup

Preferences exposed to GAML can be read or assigned through the `gama` species. The context menu of a preference row shows its variable name. For example, an experiment can control whether monitors appear in the Parameters view:

```gaml
experiment Demo target: sim {
  init {
    gama.pref_monitors_in_parameters <- false;
  }
}
```

An assignment made by an experiment is temporary: GAMA restores the previous value when the experiment closes. The `pref_monitors_in_parameters` preference is enabled by default, so monitors added from the interface appear in the Parameters view.

A JVM system property can set a preference for one launch. For example, `-Dpref_monitors_in_parameters=false` disables that behavior for the started platform. A system property takes precedence over values set in the Preferences view or by a model and does not change the stored preference.

## Interface

The **Interface** tab groups settings for startup, workspace handling, the console, simulations and theme. The controls include whether GAMA remembers its window size, which prompts appear when opening or updating workspaces, console limits, simulation colors and theme behavior.

![The Interface tab with startup, workspace and console preferences.](resources/images/preferences/pref_interface_pane.png)

The **Theme** group is part of the Interface tab. It can follow the operating-system theme or use a selected light or dark theme. Custom theme backgrounds and theme selection require a restart.

![Theme and background controls in the Interface tab.](resources/images/preferences/pref_theme_pane.png)

## Editors

The **Editors** tab contains options for saving editors, formatting on save, editor behavior when switching perspectives, validation timing and how experiment launch controls are displayed. Its syntax-highlighting groups let users choose a configuration and edit colors for light and dark themes.

![The Editors tab with editing options and syntax-highlighting configuration.](resources/images/preferences/pref_editors_pane.png)

## Execution

The **Execution** tab groups preferences for experiments, parameters, tests, memory, runtime errors and parallelism. The **Parameters** group includes **Display monitors in the parameters view**; when enabled, monitors appear in the Parameters view. See [Inspectors and monitors](InspectorsAndMonitors) for the dedicated Monitors view and monitor controls.

![The Execution tab with Experiments, Parameters and Tests groups.](resources/images/preferences/pref_execution_pane.png)

## Displays

The **Displays** tab contains default settings for display layouts and rendering, charts, agent appearance and OpenGL displays. A display can also override some defaults through its GAML declaration or its own controls.

![The Displays tab with presentation and chart settings.](resources/images/preferences/pref_displays_pane.png)

## Network

The **Network** tab covers GAMA server mode, the browser used for web links and HTTP connection behavior, including timeouts and retries. GAMA server mode is **disabled by default**. To enable the desktop server, select **Enable GAMA server mode** in the **Server mode** group; set the startup preference from [Gama.ini](UsingGamaFlags) with `-Dpref_enable_server=true` when it should be enabled for a particular launch. See [Headless Server](HeadlessServer) for the desktop and headless server interfaces.

![The Network tab with server, web access and HTTP connection settings.](resources/images/preferences/pref_network_pane.png)

## Data and Operators

The **Data and Operators** tab groups settings for random-number generation, GIS coordinate reference systems, CSV and JSON handling, spatial queries, GIS caching, file input/output and dates.

![The Data and Operators tab with settings for random generation, GIS, CSV, JSON, spatial queries, file input/output and dates.](resources/images/preferences/pref_data_and_operators_pane.png)

## Manage preferences in GAML

Use **Export to GAML** to save a model containing preference assignments. The export includes only preferences exposed to GAML; hidden or non-GAML preferences are excluded. Its generated model can display their current values or assign them while the corresponding experiment runs. GAMA restores the previous values when that experiment closes.

## Advanced preferences

**Advanced...** opens the Eclipse preferences contributed by the platform and installed plugins. Available pages depend on the installation. These settings are separate from the GAMA-specific tabs above.

![The Advanced... command in the GAMA Preferences view.](resources/images/preferences/pref_open_advanced.png)

![The Eclipse preferences opened from GAMA.](resources/images/preferences/pref_advanced.png)
