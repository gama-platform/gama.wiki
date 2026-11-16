# Troubleshooting

This page covers a few common ways to diagnose problems with GAMA. For problems not covered here, search the [issue tracker](https://github.com/gama-platform/gama/issues). If you report a new issue, include the GAMA version, operating system, steps to reproduce the problem, and a minimal model when possible.

## GAMA does not start

Check that you are launching the application for your operating system and that the installation is complete. If you installed from an archive, keep the launcher and the rest of the extracted files together. See [Installation](Installation) and [Launching GAMA](Launching).

If you start GAMA from a terminal, save any error text printed there. You can also check the `.metadata/.log` file in the selected workspace if it exists. Include relevant error details when reporting the problem.

## A model does not validate or run

Open the model's entry in the [Validation view](ValidationOfModels) and read the reported errors and warnings. Check that the model's project is open and that imported models and required data files are available. See [Importing models and projects](ImportingModels) for projects that are stored outside the current workspace.

## Displays are blank or render incorrectly

Try the other display type available to the model, if it provides one. OpenGL displays use the computer's graphics stack; Java2D displays provide an alternative. Include the display type and relevant graphics hardware and driver versions when reporting a reproducible rendering problem.

## GAMA or a model runs out of memory

The **MEM** indicator in GAMA's status area shows the proportion of the Java heap currently used. Hover over it to see the amount used and the maximum heap size. Select the indicator to request garbage collection for memory that is no longer in use.

To change the maximum heap size, open GAMA preferences, choose **Execution > Memory**, and edit **Maximum memory allocated in Mb**. The change requires a restart. If this setting is unavailable, adjust the `-Xmx` option in `Gama.ini` and restart GAMA. The `-Xms` option sets the initial heap size; `-Xmx` sets the maximum. Choose values that leave enough memory for the operating system and other applications.

<!-- SCREENSHOT NEEDED: resources/images/installationAndLaunching/trouble_memory_preferences.png
     Shows: GAMA preferences on the Execution tab with the Memory group and Maximum memory allocated in Mb visible.
     Why: the screenshot should show where to adjust the maximum heap size.
     How: capture the preference window at native resolution with the tab, group, setting label, and control readable.
-->

![The GAMA memory indicator with the used and maximum heap values.](resources/images/installationAndLaunching/trouble_memory_status.png)

## Charts do not update while editing a model

Chart and display updates have separate settings. In GAMA preferences, under **Displays > Presentation and Behavior of Graphical Display Views**, enable **Continue to draw charts when in Modeling perspective** to keep charts updating while the Modeling perspective is active. The equivalent setting for displays is **Continue to draw displays when in Modeling perspective**. The chart setting is enabled by default; the display setting is disabled by default.

![The Displays preferences, including the separate chart and display update settings.](resources/images/preferences/pref_displays_pane.png)

## A shapefile changes during a simulation

If a shapefile is modified while a model is running, open GAMA preferences, choose **Data and Operators > GIS data and caching**, and disable **Mapping and caching of shapefiles in memory**. This setting controls whether shapefile data is cached in memory; disabling it can help when files change during the simulation.

<!-- SCREENSHOT NEEDED: resources/images/installationAndLaunching/trouble_gis_cache_preferences.png
     Shows: GAMA preferences on Data and Operators with the GIS data and caching group and its in-memory mapping setting visible.
     Why: the screenshot should show the setting referenced by this troubleshooting step.
     How: capture the preference window at native resolution with the tab, group, setting label, and control readable.
-->

## Report a problem

Create an issue in the [GAMA issue tracker](https://github.com/gama-platform/gama/issues/new). Describe the expected and actual behavior, list the steps to reproduce it, and attach a minimal model or other files that help reproduce the problem. Remove private or sensitive information from attachments before sharing them.
