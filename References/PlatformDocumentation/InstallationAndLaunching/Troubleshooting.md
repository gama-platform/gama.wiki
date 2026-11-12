# Troubleshooting

This page collects the problems users hit most often when running GAMA, with the workaround that solved them. The [issue tracker](https://github.com/gama-platform/gama/issues) holds the reports of everything else, and often the answer: if neither the workarounds below nor a search in the issues solves your problem, open a new issue (see [Submitting an Issue](#submitting-an-issue)).

## On Ubuntu (& Linux Systems)

### Workaround when an OpenGL display crashes GAMA

GAMA can crash as soon as it opens an OpenGL or Java2D display when the desktop session runs on **Wayland** instead of X11. Forcing the X11 backend is enough: run `export GDK_BACKEND=x11` in a terminal and launch GAMA from that same terminal. The `gama-platform.desktop` entry installed by the `.deb` already starts the program with `GDK_BACKEND=x11`. The diagnosis is described upstream in [Eclipse bug 577515](https://bugs.eclipse.org/bugs/show_bug.cgi?id=577515) and in [issue 3373](https://github.com/gama-platform/gama.old/issues/3373).

### Wrong dark theme

GAMA has trouble with custom GTK themes, especially dark ones (see [this issue](https://github.com/gama-platform/gama.old/issues/3137#issuecomment-881300323)). The simplest solution is to override the theme through the environment and force the default Adwaita one.

#### In the desktop entry

Edit the file at `/usr/share/applications/gama-platform.desktop` and add `GTK_THEME=Adwaita` to the `env` command on the line starting with `Exec=`, keeping the variables that are already there. As installed by the `.deb`, that line reads:

```
Exec=env GTK_OVERLAY_SCROLLING=0 GDK_BACKEND=x11 /opt/gama-platform/Gama
```

and becomes:

```
Exec=env GTK_OVERLAY_SCROLLING=0 GDK_BACKEND=x11 GTK_THEME=Adwaita /opt/gama-platform/Gama
```

Save the file, wait a few seconds and restart GAMA normally.

To force the dark mode instead, add `GTK_THEME=Adwaita:dark`.

#### From the command line

If you are starting GAMA from the command line, use this command:

```
GTK_THEME=Adwaita /path/to/Gama
```

or this one to use the dark theme variant:

```
GTK_THEME=Adwaita:dark /path/to/Gama
```

## On macOS

### First launch of GAMA should be in GUI mode

When GAMA has just been downloaded and installed, it needs to be first launched in its GUI version before using it in the headless mode.
If it is first launched in the headless mode, GAMA will be damaged and the installed version needs to be removed and re-installed.

### Detached displays "vanish" when moved to a secondary monitor (see #3670)

The bug comes from the workbench GAMA is built on and shows on macOS only. The only workaround consists in (1) detaching the display as usual on the same monitor as GAMA; (2) pressing `F3` (Mission Control) to display all active windows on screen; (3) grabbing and moving "by hand" the window corresponding to the detached display to the second monitor. It will then work as usual.

## On Windows

### Problem with some Radeon graphics cards and OpenGL display

Some Radeon graphics cards may cause GAMA to crash when using OpenGL displays. The best solutions in this case are either to switch to a 2D display or, if the computer is equipped with two graphics cards, to specify that the other graphics card should be used for GAMA (see [here](https://pureinfotech.com/set-gpu-app-windows-10/)).
Sometimes just setting the second GPU as recommended for GAMA won't be enough and Windows will still try to run it from the Radeon chipset: you can try setting the second GPU as the default GPU for everything. For example with NVIDIA cards, in the NVIDIA Control Panel you can set it as `prefered graphics processor` in the `Global settings` tab.
Alternatively, it has been reported that installing the latest version of `AMD Software: Adrenalin edition` (last tried successfully with 22.10.1) solved the problem, but at the cost of much slower rendering.

### Problem with 2D displays

For high-DPI screens, it is possible to observe an offset in 2D displays (not centered, not taking the whole panel, with an erroneous mouse location) with some scaling ratios. [Changing the scaling factor](https://support.microsoft.com/en-us/accessibility/windows/make-text-and-apps-bigger) to 100%, 125%, 150% or 200% should solve the problem.

### General display problems (blurry icons, strange experiment displays, dark icons, blurry text, different appearance on second screen etc.)

On some computers, a whole family of display problems has been observed: blurry icons, dark icons, unreadable text, an experiment display that does not look like anyone else's, a different appearance on the second screen. They are hard to reproduce because they depend on a specific mix of hardware and software. Two settings are worth acting on: the high DPI settings of the program, and the scaling ratio of Windows.

#### High DPI settings

Most of those problems can be solved by setting the right high DPI settings in Windows.
To do so, go to your `Gama.exe` file and right click on it. Then choose `Properties` and click on the `Compatibility` tab. Finally click on the `Change high DPI settings` button:

![The Compatibility tab of the properties of Gama.exe, with the Change high DPI settings button circled.](resources/images/installationAndLaunching/windows_high_dpi_properties.png)

A new window opens. If you installed GAMA through the installer, you should find, in the "High DPI scaling override" section, the box "Override high DPI scaling behavior. Scaling performed by:" checked and the value `System` selected.

![The High DPI settings dialog of Gama.exe: Override high DPI scaling behavior is checked and scaling is performed by System.](resources/images/installationAndLaunching/windows_high_dpi_override.png)

If it's not the case, you can try to set it and then, in the properties window, click on `Apply` and run GAMA again to see if there's some improvement. If not, you can try different values, or act on the "Program DPI" section as well (its box reads "Use this setting to fix scaling problems for this program instead of the one in Settings").

#### Scaling ratio

Many of those issues are related to the scaling ratio of your displays. If the previous tip did not help, try a different ratio to see if the display improves. From experience, the values that behave best are 100% and 200%. If you have several displays and see problems when moving GAMA from one to the other, use the same scaling ratio on both; when that is not possible, make the display where GAMA is going to run your main monitor.

## Memory problems
The most common causes of problems when running GAMA are memory problems. Depending on your activities, on the size of the models you are editing, on the size of the experiments you are running, etc., you may require more memory than what is currently allocated to GAMA.

Memory problems are easy to detect: in the bottom-right corner of its window, GAMA displays the status of the current memory (the bar itself can be hidden from the **Views** menu). The first number represents the memory currently used (in MB), the second (always larger) the memory currently allocated by the JVM. The little trash icon garbage-collects the memory still held by agents that are not used anymore (if any). If GAMA appears to hang or crash and the two numbers are very close, the memory required by GAMA exceeds the memory allocated to it.

![Memory bar status in GAMA.](resources/images/installationAndLaunching/trouble_memory_status.png)

There are two ways to circumvent this problem: the first one is to increase the memory allocated to GAMA by the Java Virtual Machine. The second, detailed [on this page](OptimizingModels), is to try to optimize your models to reduce their memory footprint at runtime.
To increase the memory allocated, first locate the file called `Gama.ini`. On Windows and Linux, it is located next to the executable. On macOS, you have to right-click on `Gama.app`, choose "Show Package Contents", and you will find `Gama.ini` in `Contents/Eclipse`.
This file typically looks like the following (some options/keywords may vary depending on the system), and we are interested in two JVM arguments:

![Gama.ini file: the place to allocate more memory to GAMA to deal with big projects.](resources/images/installationAndLaunching/trouble_gama_ini.png)

`-Xms` supplies the minimal amount of memory the JVM should allocate to GAMA, `-Xmx` the maximal amount. The values shipped with the release differ per platform: the macOS build starts at `-Xms4G` and may grow to `-Xmx16G`, the Linux build at `-Xms2G` with the same maximum. By changing these values (especially the second one, of course, for example to 4096M, or 4g, or more!), saving the file and relaunching GAMA, you can probably solve your problem. See [here](https://stackoverflow.com/questions/14763079/what-are-the-xms-and-xmx-parameters-when-starting-jvm) for additional information on these two options.

## Charting problems
By default the charts of a running experiment are only updated when you are in the experiment view. Therefore, if you want to run an experiment and plot its results while still working on the code of a model, make sure that the option `Continue to draw displays when in Modeling perspective`, in the `Presentation and Behavior of Graphical Display Views` section of the `Display` tab of the preferences, is set to true.

## Installation is broken

It may happen that after switching from one GAMA version to another, or after installing a plugin, something breaks your GAMA installation completely and uninstalling/reinstalling won't solve the problem. To fix this, you can go to your home directory and find the `.eclipse` (hidden) folder. For example on Windows it would be at:
```
C:\Users\username\.eclipse
```
There you will find a list of directories all starting with `org.` and one directory with the name starting with a number followed by the system you are using, for example for Windows it could be `306334380_win32_win32_x86_64`, for Linux `1164258503_linux_gtk_x86_64` and for macOS `1144564452_macosx_cocoa_x86_64`.
That directory contains the list of plugins and some config files that are persistent from one version to another. You can rename it (to `306334380_win32_win32_x86_64-backup` for example) to keep a track of what your configuration was before, and run GAMA again.
GAMA should then create a new clean directory with the basic configuration and no plugin installed, which should solve configuration related problems.

## Silent error when saving a file
In certain configurations, when using the [save statement](Statements#save) an error can happen while the simulation is running and trying to perform the save. To prevent those, make sure that you specified the format in which to save your data (`csv`, `text`, `json` etc.) with the `format` facet.

## Saving SHP file raises an error
If you encounter a runtime error while trying to save an SHP file multiple times, especially if the message is something like `Java error: I/O error ... FileNotFoundException...`, you can try to disable the in-memory caching of shapefiles. Open the preferences and look, in the **Experimental** section, for `pref_shapefiles_in_memory` ("Mapping and caching of shapefiles in memory (optimises access to shapefile data in exchange for increased memory usage). Disable this property if you are dealing with shapefiles that change frequently") and set it to false.

## Submitting an Issue
If you think you have found a new bug/issue in GAMA, it is time to create an issue report [here](https://github.com/gama-platform/gama/issues/new)! Alternatively, you can click the [Issues](https://github.com/gama-platform/gama/issues) tab on the project site, search if a similar problem has already been reported (and, maybe, solved) and, if not, enter a new issue with as much information as possible:

* A complete description of the problem and how it occurred.
* The GAMA model or code you are having trouble with. If possible, attach a complete model.
* Screenshots or other files that help describe the issue.

Two files may be particularly interesting to attach to your issue: the **configuration details** and the **error log**. Both can be obtained quite easily from within GAMA itself in a few steps. First, open the **Support** menu (on Linux and Windows) or the application menu that carries the name of the product, to the right of the apple (on macOS), and click the **About GAMA...** entry.

![The application menu of GAMA on macOS, opened on the About entry.](resources/images/installationAndLaunching/trouble_menu_about_gama.png)

In the dialog that appears, you will find a button called "Installation Details".

![The About dialog of GAMA, with the Installation Details button.](resources/images/installationAndLaunching/trouble_dialog_about_gama.png)

Click this button and a new dialog appears with several tabs.

![The Installation Details dialog, with its tabs.](resources/images/installationAndLaunching/trouble_dialog_configuration.png)

To provide complete information about the status of your system at the time of the error, you can

(1) select the **Configuration** tab and press **Copy to Clipboard**, then paste the text into your issue. It is preferable to save it as a text file (using TextEdit, Notepad or Emacs e.g.) and attach that file, as it may be too long for the comment section of the issue form.

(2) click the **View Error Log** button, which opens the log of the platform. The same content is the `.log` file kept in the `.metadata` folder of your workspace (the file is created as soon as the platform has something to record); attach it to your issue.

![The Error Log view, opened from the View error log button.](resources/images/installationAndLaunching/trouble_log_file.png)
