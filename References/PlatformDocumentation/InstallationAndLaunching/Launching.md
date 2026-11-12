# Launching GAMA

Running GAMA for the first time requires that you launch the application: `Gama.app` on macOS, `Gama.exe` on Windows, `Gama` on Linux. In case you are unable to launch the application, or if error messages appear, refer to the [installation](Installation) or [troubleshooting](Troubleshooting) instructions.

## Launching the Application

The archives published for Windows and Linux do not contain an enclosing folder named after the release: extracting one of them puts the launcher (`Gama.exe`, or `Gama` on Linux) next to `Gama.ini`, `artifacts.xml` and the `configuration/`, `features/`, `plugins/`, `p2/`, `dropins/` and `headless/` folders, all in the directory you extract to. Create that directory yourself before unzipping, so that those files do not land among your own; the macOS `.dmg` is self-contained and gives a single `Gama.app`.

Running GAMA then means launching that application file (`Gama.app` on macOS, `Gama.exe` on Windows, `Gama` on Linux) by double-clicking on it or from a terminal. On macOS the executable inside the bundle is `Gama.app/Contents/MacOS/Gama`.

## Launching the Application from the command line

GAMA can also be started in two other ways:

1. In a so-called _headless mode_ (i.e. without a user interface, from the command line, in order to conduct experiments or to be run remotely). The `headless/` folder of the installation holds the launcher (`gama-headless.sh` or `gama-headless.bat`), its README and two sample plans. Please refer to [the corresponding instructions](RunningHeadless).
2. From the terminal, using a path to a model file and the name or number of an experiment, in order to allow running this experiment directly (note that the two arguments are optional: if the second is omitted, the file is imported in the workspace if not already present and opened in an editor; if both are omitted, GAMA is launched as usual):

* `Gama.app/Contents/MacOS/Gama path_to_a_model_file#experiment_name_or_number` on macOS
* `Gama path_to_a_model_file#experiment_name_or_number` on Linux
* `Gama.exe path_to_a_model_file#experiment_name_or_number` on Windows

## Choosing a Workspace
Past the splash screen, GAMA will ask you to choose a workspace in which to store your models and their associated data and settings. The workspace can be any folder in your filesystem on which you have read/write privileges. The dialog offers a `GAMA Workspace` field, which you can type into or fill with `Browse...`, a `Remember` checkbox, and a `Clone existing workspace` button that copies the content of another workspace into the one you are choosing. If you want GAMA to remember your choice next time you run it (it can be handy if you run Gama from the command line), check that box. If this dialog does not show up when launching GAMA, it probably means that you inherit from an older workspace used with a previous GAMA version (and still "remembered").

![The GAMA Models Workspace dialog, as captured on GAMA 1.8: the GAMA Workspace field, the Remember checkbox, Browse..., Cancel and OK.](resources/images/installationAndLaunching/1.workspace_choice.png)

The dialog the current release opens is titled **GAMA Models Workspace**. It says "Choose a Workspace to store your models, settings, etc.", offers one field labelled "GAMA Workspace" with a menu of the recently used locations, a **Remember** check box, a **Browse...** button, and **Cancel** and **OK**. It offers no option to clone another workspace.

You can enter its address or browse your filesystem using the appropriate button. A workspace is a folder GAMA marks with a `.gama_application_workspace` directory; pointing GAMA at a folder that exists but carries no such marker brings up a dialog titled **New Workspace**, which names the directory it looked for and asks "Would you like to use it anyway ?" with **No** and **Yes**; answering No leaves the choice open. It is always a good idea, when you launch a new version of GAMA for the first time, to create a new workspace. You will then, later, be able to [import your existing models](ImportingModels) into it. Failing to do so might lead to odd errors in the various validation processes.

When you try to choose a workspace used with a previous version of GAMA, the dialog titled "Different version of the models library" asks whether to proceed anyway; answering No leaves the workspace alone and lets you pick another one.

![The "Different version of the models library" message, with its No and Yes buttons.](resources/images/installationAndLaunching/2.workspace_choice3.png)

Answering OK with a folder that does not exist yet raises the same kind of confirmation, which names the folder and asks whether to create the workspace there; answering Yes creates it and GAMA opens on it.

![A workspace confirmation raised from the chooser, with its No and Yes buttons.](resources/images/installationAndLaunching/2.workspace_choice2.png)

## Welcome Page
As soon as the workspace is created, GAMA will open and you will be presented with its **first window**. GAMA is built on [Eclipse](https://www.eclipse.org), a well-known development environment, and keeps the way it organizes work: views, editors and perspectives behave as they do in any Eclipse application. The main window is then composed of several **parts**, which can be **views** or **editors**, and are organized in a **perspective**. GAMA proposes 2 main perspectives: _Modeling_, dedicated to the creation of models, and _Simulation_, dedicated to their execution and exploration.

The default perspective in which GAMA opens is _Modeling_. It is composed of a central area where [GAML editors](GamlEditorGeneralities) are displayed, which is surrounded by the [Models view](NavigatingWorkspace) on the left-hand side of the window, an Outline view (linked with the open editor), the Validation view, which indicates errors and warnings present in the models stored in the workspace, and an interactive console, which allows the modeler to try some expressions and get an immediate result.

![The Modeling perspective at first launch: the Models view on the left, the Validation view and the Interactive console at the bottom, the welcome page in the editor area.](resources/images/installationAndLaunching/3.workbench_window.png)

In the absence of previously open models, GAMA will display a _Welcome page_ (actually a web page), from which you can reach the website, the documentation, the tutorials and the user group. This page can be kept open (for instance if you want to display the documentation when editing models) but it can also be safely closed; it comes back when a workspace is opened for the first time.

<!-- SCREENSHOT NEEDED: resources/images/installationAndLaunching/welcome_page_2026_11.png
     Shows: the welcome page of the release being documented, in the editor area, with its four links
       visible: Website, Documentation, Tutorials and the user group. Those are the links named by the
       sentence above, taken from the page shipped with the product
       (gama.ui.shared/welcome/light/welcome.html); the light and dark variants do not use the same label
       for the last one ("User group" against "Newsgroup"), which the capture should settle.
     Why: the picture that stood here (5.welcome_page.png) shows the Help menu of GAMA 1.8 with a
       "Welcome page" entry. The 2026-11 menu bar has no Help menu, and the entry point that now reopens
       the page is not documented: find it in the running application before writing a path, and keep the
       capture of the page itself.
     How: launch GAMA on a fresh workspace so that the page opens by itself; if a menu or command
       reopens it, capture that route open as well, and delete 5.welcome_page.png once both exist.
     When the image is added, replace this comment with: ![The welcome page, with its links to the website, the documentation, the tutorials and the user group.](resources/images/installationAndLaunching/welcome_page_2026_11.png)
-->

From this point, you are now able to [edit a new model](EditingModels), [navigate in the model library](NavigatingWorkspace), or [import an existing model](ImportingModels).
