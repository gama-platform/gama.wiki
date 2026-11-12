# Navigating in the Workspace

All the models that you edit or run using GAMA are accessible from a central location: the _Navigator_, which is always on the left-hand side of the main window and cannot be closed. This view presents the models currently present in (or linked from) your **workspace**.

![Overview of GAMA user interface: highlight on the mode Navigator.](resources/images/workspaceProjectsAndModels/navigator_first.png)

## Status of projects and models

Projects and models are drawn with their category icon over which a small coloured circle reports the highest severity of the problems recorded on the resource: a **green** circle means it was validated without error nor warning (informational markers do not change the colour), an **orange** one means it carries at least one **warning**, and a **red** one means it contains **compilation errors**. A closed project carries a grey circle, and a model whose live validation has been switched off carries a "paused" one. Categories summarise the state of their content with the same circles, which is why the Tests category shows an orange circle and the mention "not yet run" until its tests have been run at least once (see [ValidationOfModels](ValidationOfModels)).

![Projects with and without errors.](resources/images/workspaceProjectsAndModels/navigator_error.png)

## The Different Categories of Models

In the _Navigator_, projects are organised in top-level categories: _Data_, _Demos_, _Recipes_, _Tests_, _Tutorials_, and _User_. A seventh category, _Library_, receives the projects that fall into none of the others, and is only displayed when it is not empty. This organisation is purely logical and does not reflect where the models are actually stored in the workspace (or elsewhere). Whatever their actual location, **model files** need to be stored in **projects**, which may contain also other files (called _resources_) needed for the models to function (such as data files). A project may, of course, contain several model files, especially if they are importing each other, if they represent different models on the same topic, or if they share the same resources.

![The categories of model projects, with the Demos category expanded.](resources/images/workspaceProjectsAndModels/navigator_categories.png)

The category of a project is derived from the folder that contains it: a plugin that ships models in a `models/<Category>` folder contributes them to the matching category, and any other folder is collected under _Library_. These projects are not copied into the workspace but _linked_ from it: the link is established every time a new workspace is created, and the actual files reside in the plugins of the GAMA application (`gama.library`, `gama.core`, and each plugin that ships examples).

The content of each category is:

* **Data**: models about data management. This includes how to **import** data (in all the supported formats) into a model, **export** (i.e. save) agents or data from a simulation to files, **clean** data (e.g. clean a road network), read and write **databases**, and use **data analysis** operators.
* **Demos**: complete simulations, from classical replications found in the literature (Sugarscape, Schelling, ants, boids, game of life) to more elaborate models, which can be used as a starting point for your own work.
* **Library**: the projects that are not classified in any of the other categories.
* **Recipes**: "how to" models. Each one illustrates a single feature of GAML or of the platform in isolation: the various data structures (lists, maps, matrices), statements, loops, interactions and conditional structures, agent scheduling, charts, displays, user interaction. This is where to look when you need to write a specific construct.
* **Tutorials**: the models that accompany the step-by-step [tutorials](Tutorials) of this wiki.
* **Tests**: unit tests of the GAML language. They aim at testing each element of the language to check whether it produces the expected result, so as to avoid regressions when the software evolves. [They can be run](ValidationOfModels) from the validation view. Besides the tests shipped with each plugin, this category contains the test projects of the workspace, which are stored in its `Tests` directory. For this reason, no user project can be named `Tests`.
* **User**: all the projects that have been [created](GamlEditorGeneralities) or [imported](ImportingModels) in the workspace by the user. Each project is either a folder residing in the folder of the workspace (so that it can be located easily from the file system) or a link to a folder located anywhere in the file system (in the case of an import). Any modification (addition or removal of files) made to them in the file system, or using another application, is reflected immediately in the _Navigator_, and vice-versa.

![The Demos category, expanded, listing the projects it contains.](resources/images/workspaceProjectsAndModels/navigator_demos_expanded.png)

Model files, although it is by no means mandatory, usually reside in a sub-folder of the project called `models`. Similarly, all the test models are located in the `tests` folder.

![Classical architecture of a project.](resources/images/workspaceProjectsAndModels/navigator_user_expanded.png)

It may happen, on some occasions, that the library of models is not synchronized with the version of GAMA that uses your workspace. This is the case if you use different versions of GAMA to work with the same workspace. In that case, it is required that the library be manually updated. This can be done using the **Clean and update workspace...** item of the contextual menu (on a category or on a project), which rebuilds the links to the models shipped by the current installation. GAMA also asks, on startup, before rebuilding a corrupted workspace or using a workspace created by another version; both questions can be turned off in the preferences (**Support > Preferences**, Interface pane, group Startup).

![Refresh the library models in case of synchronization issue.](resources/images/workspaceProjectsAndModels/navigator_update_library.png)

<!-- SCREENSHOT NEEDED: resources/images/workspaceProjectsAndModels/navigator_model_context_menu.png
     Shows: the Models view with a model selected and its contextual menu open beside it - the whole view, so the reader sees where the menu comes from, and the whole menu, so no entry is cut. Among the entries: Reveal in OS, Properties, Imported by..., Open, Rename, Copy, Paste (greyed with an empty clipboard), Delete, Refresh, Clean and update workspace..., Local history..., Export as playable model.... Nothing here runs the model.
     Why: an earlier version of this image was a 222 x 316 strip of the menu alone, which showed nothing a reader could locate; a menu without the view that hosts it is not an illustration.
     How: zoom a region that contains the Models view and the open menu with a margin; check the frame contains the view title bar and that no menu entry is sliced; if the menu overflows the view, capture the window instead.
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

![Copy and paste a model anywhere in the Navigator.](resources/images/workspaceProjectsAndModels/navigator_menu_copy_paste.png)

## Closing and Deleting Projects
Users can choose to get rid of old projects by either **closing** or **deleting** them; both commands are in the contextual menu of the project, under the labels **Close Project** and **Delete**. (That menu also offers **New...**, **Import...**, **Export...**, **Reveal in OS**, **Properties**, **Rename...**, **Copy**, **Paste**, **Refresh**, **Clean and update workspace...**, **Configure** and **Local history...**.) Closing a project means that it will still reside in the workspace (and be still visible, although a bit differently, in the _Navigator_) but its model(s) won't participate to the build process and won't be displayable until the project is opened again.

![The contextual menu of a project in the navigator, from which the project can be closed.](resources/images/workspaceProjectsAndModels/navigator_menu_close.png)
![A closed project in the navigator: its icon is greyed out and its models are no longer built.](resources/images/workspaceProjectsAndModels/navigator_close_result.png)

**Deleting** a project must be invoked when the user wants this project to not appear in the workspace anymore (unless that is, it is [imported](ImportingModels) again). The command opens a **Delete Resources** dialog asking "Remove project '<name>' from the workspace?", with a **Project location:** field, a **Preview >** button, and a box **Delete project contents on disk (cannot be undone)** which is left unchecked: without it the workspace simply forgets the project, with it the files are removed from the disk as well.

![The contextual menu of a project in the navigator, from which the project can be deleted.](resources/images/workspaceProjectsAndModels/navigator_menu_delete.png)
![The dialog asking whether the project should also be removed from the file system.](resources/images/workspaceProjectsAndModels/navigator_delete_dialog.png)
