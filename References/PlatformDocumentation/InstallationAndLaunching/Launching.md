# Launching GAMA

Start GAMA by opening `Gama.app` on macOS, `Gama.exe` on Windows, or `Gama` on Linux. If GAMA does not start, see [Installation](Installation) and [Troubleshooting](Troubleshooting).

## Launch from a terminal

The Windows and Linux archives contain the application files directly. Extract them into a dedicated folder and run the launcher from that folder. On macOS, open `Gama.app`; its executable is `Gama.app/Contents/MacOS/Gama`.

To run a model experiment directly, pass the model path followed by `#` and the experiment name or number:

```text
Gama.exe path/to/model.gaml#experiment_name
```

The launcher names differ by operating system. See [Running headless](RunningHeadless) for command-line execution without the graphical interface.

## Choose a workspace

GAMA stores projects and workspace settings in a workspace folder. On first launch, choose a folder in the workspace dialog. Enter its path in **GAMA Workspace** or select **Browse...** to find a folder. Select **Remember** to use that workspace automatically at the next launch. The dialog also lists previously used workspace locations.

GAMA can ask for confirmation before using a new or incompatible workspace. Read the dialog before continuing. To switch workspaces later or copy a workspace, see [Changing workspace](ChangingWorkspace).

<!-- SCREENSHOT NEEDED: resources/images/installationAndLaunching/workspace_choice_current.png
     Shows: the startup workspace dialog, including GAMA Workspace, Browse..., Remember, OK, and Cancel.
     Why: readers need to identify the workspace controls in the current interface.
     How: capture the complete dialog at native resolution with a neutral example folder and all labels readable.
-->

## GAMA window

GAMA provides a **Modeling** perspective for editing models and a **Simulation** perspective for running and exploring experiments. The Modeling perspective includes the Models view, a model editor, Outline, Validation, and the interactive console. The visible arrangement can vary as views are moved or resized.

<!-- SCREENSHOT NEEDED: resources/images/installationAndLaunching/modeling_perspective_current.png
     Shows: a GAMA window with the Models view, an open model editor, Outline, Validation, and the interactive console.
     Why: the screenshot should match the current interface and identify its main areas.
     How: capture the complete application window at native resolution with text readable at wiki display size.
-->

When no model is open, GAMA can display a Welcome page with links to the GAMA website, documentation, tutorials, and user group. The page is supplied with the application.

<!-- SCREENSHOT NEEDED: resources/images/installationAndLaunching/welcome_page_current.png
     Shows: the Welcome page in GAMA with its available navigation links.
     Why: readers can identify the page and the destinations it provides.
     How: capture the complete page at native resolution with each link label readable.
-->

From the Models view, you can [create or edit a model](EditingModels), [browse the model library](NavigatingWorkspace), or [import a project](ImportingModels).
