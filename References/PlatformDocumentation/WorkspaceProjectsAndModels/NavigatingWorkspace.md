# Navigating in the Workspace

The **Models** view lists projects and models in the current workspace, along with projects linked from the GAMA installation. You can open a model or manage its project from this view.

![Overview of GAMA user interface: highlight on the mode Navigator.](resources/images/workspaceProjectsAndModels/navigator_first.png)

## Status of projects and models

Projects and models are drawn with their category icon over which a small coloured circle reports the highest severity of the problems recorded on the resource: a **green** circle means it was validated without error nor warning (informational markers do not change the colour), an **orange** one means it carries at least one **warning**, and a **red** one means it contains **compilation errors**. A closed project carries a grey circle, and a model whose live validation has been switched off carries a "paused" one. Categories summarise the state of their content with the same circles, which is why the Tests category shows an orange circle and the mention "not yet run" until its tests have been run at least once (see [ValidationOfModels](ValidationOfModels)).

![Projects with and without errors.](resources/images/workspaceProjectsAndModels/navigator_error.png)

## The Different Categories of Models

The view groups projects into _Data_, _Demos_, _Recipes_, _Tests_, _Tutorials_, _User_, and, when applicable, _Library_. These categories organize the view; they do not indicate where a project is stored. A project can contain one or more model files and supporting resources, such as data files.

![The project categories in the Models view.](resources/images/workspaceProjectsAndModels/navigator_categories.png)

Projects supplied with GAMA or its extensions appear in the corresponding category. User projects appear under _User_. Projects supplied by the installation are linked into the workspace and remain in the installation files.

The content of each category is:

* **Data**: examples of data management, including importing and exporting data, databases, and data analysis.
* **Demos**: complete simulations, from classical replications found in the literature (Sugarscape, Schelling, ants, boids, game of life) to more elaborate models, which can be used as a starting point for your own work.
* **Library**: installation projects that do not belong to another built-in category. This category appears only when it contains projects.
* **Recipes**: "how to" models. Each one illustrates a single feature of GAML or of the platform in isolation: the various data structures (lists, maps, matrices), statements, loops, interactions and conditional structures, agent scheduling, charts, displays, user interaction. This is where to look when you need to write a specific construct.
* **Tutorials**: the models that accompany the step-by-step [tutorials](Tutorials) of this wiki.
* **Tests**: test projects shipped with GAMA and test projects in the workspace's `Tests` directory. See [Validation of models](ValidationOfModels) to learn how to run tests.
* **User**: projects [created](GamlEditorGeneralities) or [imported](ImportingModels) into the workspace. Depending on how a project was created or imported, its files can be stored in the workspace or linked from another location. If changes made outside GAMA do not appear, refresh the affected project or folder.

![The Demos category, expanded, listing the projects it contains.](resources/images/workspaceProjectsAndModels/navigator_demos_expanded.png)

Model files, although it is by no means mandatory, usually reside in a sub-folder of the project called `models`. Similarly, all the test models are located in the `tests` folder.

![Classical architecture of a project.](resources/images/workspaceProjectsAndModels/navigator_user_expanded.png)

It may happen, on some occasions, that the library of models is not synchronized with the version of GAMA that uses your workspace. This is the case if you use different versions of GAMA to work with the same workspace. In that case, it is required that the library be manually updated. This can be done using the **Clean and update workspace...** item of the contextual menu (on a category or on a project), which rebuilds the links to the models shipped by the current installation. GAMA also asks, on startup, before rebuilding a corrupted workspace or using a workspace created by another version; both questions can be turned off in the preferences (**Support > Preferences**, Interface pane, group Startup).

![Refresh the library models in case of synchronization issue.](resources/images/workspaceProjectsAndModels/navigator_update_library.png)

<!-- SCREENSHOT NEEDED: resources/images/workspaceProjectsAndModels/navigator_model_context_menu.png
     Shows: the Models view with a model selected and its complete context menu open. Keep enough of the view visible to identify the menu's location. Useful entries include Open, Rename, Copy, Paste, Delete, Refresh, and Properties.
     Why: the image should show both where to find the menu and which commands it contains.
     How: capture at native resolution and check that the view title and complete menu are readable at wiki display size.
-->

To look up a particular model in the library, users can type in the **Search...** field placed above the navigator. The tree is filtered as you type, keeping the projects and the models whose name (or tag) matches, and expands what it keeps. A cross in the field clears the filter. By default the search looks only at titles; uncheck **Only titles** in the **More...** menu of the view (`...`, at the right of the field) to search inside the source of the models as well.

![Search for models containing BDI in their name.](resources/images/workspaceProjectsAndModels/navigator_menu_search.png)

## Inspect Models

Each model is presented as a node in the navigation workspace, including _Experiment_ buttons and/or a _Contents_ node and/or a _Uses_ node and/or a _Tags_ node and/or an _Imports_ node.

![All the information available from the model node.](resources/images/workspaceProjectsAndModels/navigator_inspect_model.png)

* **Imports**: The node _Imports_ lists all the model files that are imported in the current model.

![_Imports_ node lists all the imported models.](resources/images/workspaceProjectsAndModels/navigator_imports.png)

* **Uses node**: The node _Uses_ is present if your model uses some external resources, **and if the path to the resource is correct** (if the path to the resource is not correct, the resource will not be displayed under _Uses_).

![When the model includes external files they are listed in the _Uses_ node.](resources/images/workspaceProjectsAndModels/navigator_uses_correct_paths.png)
![When the path is not correct, external files are not listed in the _Uses_ node.](resources/images/workspaceProjectsAndModels/navigator_uses_non_correct_paths.png)

* **Tags node**: The node _Tags_ lists all the tags that have been specified in the header of the model.

![List of the tags describing the model.](resources/images/workspaceProjectsAndModels/navigator_tags.png)

* **Contents**: The node _Contents_ describes the tree of all the elements in the model, as the _Outline_ view does. It is not displayed by default: check **Model elements** in the **More...** menu of the view (`...`, at the right of the search field) to have it appear, along with the experiments read from the model itself rather than from its header.

* **Experiment nodes**: one node named `Experiment <name> | Double-click to run` is present for each experiment of the model that can be run (experiments declared `virtual: true` are not listed; they only serve as parents). The label states how to launch it: **double-click** on the node (a single click only selects it) to start the experiment, which switches to the simulation perspective. The contextual menu of the node offers the same command (**Run...**), together with **Set as startup...** and **Export as playable model...**. To learn more about running experiments, jump into this [section](LaunchingExperiments).

![Experiment buttons that can launch experiments from the Navigator.](resources/images/workspaceProjectsAndModels/navigator_experiments.png)

## Moving Models Around
Model files, as well as resources, can be moved around within the categories of the _Navigator_ (Data, Demos, Recipes, Tests, Tutorials, User). Note that **Copy**, **Paste**, **Delete** and **Refresh** are greyed out on the categories of the library, whose files belong to the installation: move models between projects of the User category, or copy a model of the library into a user project. **Drag'n drop operations are supported**, as well as copy and paste. For example, the model `Life.gaml`, present in the Demos category, can perfectly be copied and then pasted in a project of the User category. This local copy in the workspace can then be further edited by the user without altering the original one.

<!-- SCREENSHOT NEEDED: resources/images/workspaceProjectsAndModels/navigator_menu_copy_paste.png
     Shows: the current Windows model context menu with Copy and Paste available.
     Why: the previous illustration displays macOS Command-key shortcuts.
     How: capture the selected model and menu together at native resolution.
-->

## Closing and Deleting Projects
Users can choose to get rid of old projects by either **closing** or **deleting** them; both commands are in the contextual menu of the project, under the labels **Close Project** and **Delete**. (That menu also offers **New...**, **Import...**, **Export...**, **Reveal in OS**, **Properties**, **Rename...**, **Copy**, **Paste**, **Refresh**, **Clean and update workspace...**, **Configure** and **Local history...**.) Closing a project means that it will still reside in the workspace (and be still visible, although a bit differently, in the _Navigator_) but its model(s) won't participate to the build process and won't be displayable until the project is opened again.

<!-- SCREENSHOT NEEDED: resources/images/workspaceProjectsAndModels/navigator_menu_close.png
     Shows: the current Windows Models view with a user project selected and its project context menu open, including Close Project.
     Why: the previous illustration shows obsolete categories and macOS shortcuts.
     How: capture the menu and project row together; avoid personal paths or workspace-specific names.
-->
![A closed project remains listed under User in the Models view.](resources/images/workspaceProjectsAndModels/navigator_close_result.png)

**Deleting** a project must be invoked when the user wants this project to not appear in the workspace anymore (unless that is, it is [imported](ImportingModels) again). The command opens a **Delete Resources** dialog asking "Remove project '<name>' from the workspace?", with a **Project location:** field, a **Preview >** button, and a box **Delete project contents on disk (cannot be undone)** which is left unchecked: without it the workspace simply forgets the project, with it the files are removed from the disk as well.

<!-- SCREENSHOT NEEDED: resources/images/workspaceProjectsAndModels/navigator_menu_delete.png
     Shows: the current Windows project context menu with Delete available.
     Why: the previous illustration shows obsolete categories and macOS styling.
     How: capture the selected project and menu together at native resolution.
-->
<!-- SCREENSHOT NEEDED: resources/images/workspaceProjectsAndModels/navigator_delete_dialog.png
     Shows: the Delete Resources dialog, including its confirmation text and the unchecked option to delete project contents from disk.
     Why: the previous illustration exposes a machine-specific absolute path.
     How: use a generic project and frame the dialog without including a personal path.
-->
