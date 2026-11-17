# The GAML Editor - Generalities

The GAML Editor provides syntax highlighting, validation feedback and controls for experiments defined in the open model. Validation can report errors in the editor and in the **Validation** view.

## Creating a first model

Editing a model requires that at least one **project** exists in the **User** category. If there is none, right-click on **User** and choose **New... > Project...** (if you already have user projects and want to create a model in one of them, skip the next step).

<!-- SCREENSHOT NEEDED: Capture the Models view's User category context menu with New... > Project... visible. Save as resources/images/editingModels/general_new_project.png. -->

The "New GAMA Project" dialog is then displayed, offering you to enter the name of the project and, optionally, the **group** it should belong to in the User category. Two checkboxes let you ask for a first model file to be created right away (the default), and for the project to be **configured as a test project**, which places it in the `Tests` directory of the workspace and makes it appear in the Tests category rather than in User (see [test models](Writing_Tests)). An error is displayed if the project name already exists in the workspace, in which case you will have to change it. Two projects with similar names cannot coexist in the workspace (even if they belong to different categories).

<!-- SCREENSHOT NEEDED: Capture the New GAMA Project dialog with its project name, optional group, and project options visible. Save as resources/images/editingModels/general_new_project2.png. -->

If you want to create a new model file in your project, navigate to it, right-click on it and open the **New...** submenu. It offers, depending on the element you clicked on:

* **Model...**: **to create a normal `.gaml` model file used to define your model.**
* **Test...**: to create a [unit test experiment](Writing_Tests). It is typically used to define some unit test on a given model, to ensure its quality and prevent regression bugs.
* **File...** and **Folder...**: to add a plain resource (data file, image, include) or a folder to the project.
* **Project...** and **Group...**: to create a new project, respectively a new group of projects, under the category you clicked on.

The same dialog writes an experiment as a separate file: it holds two tabs, **Model** and **Standalone experiment**, the second one producing a file that contains only an experiment on an existing model.

<!-- SCREENSHOT NEEDED: Capture the Models view's New... submenu with the Model..., Test..., File..., and Folder... entries visible. Save as resources/images/editingModels/general_new_file.png. -->

### Create a new model or test file

A dialog titled **New GAML file** (page "New model") is displayed. On its **Model** tab it asks for: a **Name** (the name of the model, which may differ from the name of the file but cannot contain white spaces or punctuation), a **Container** (pre-filled with the project you clicked on, e.g. `/Wiki_Captures/models`, changeable through **Browse...**; an error is reported if it does not exist) and a **File name** (an error is reported if it already exists in that container). Two further fields let you give the main species of the model the **Skills** you select and a **Control** architecture (the default being `reflex`). Three collapsible sections complete the page: **Advanced**, **Attributes** and **Documentation**. The Attributes section lists the attributes of the species (the built-in ones of `agent` and `model` are offered for redefinition, with their type and origin) and lets you **Add** or **Remove** entries and describe the selected one (**Name**, **Type**, **Initial value**, **Update**, and a **Redefine** box). The file is written when you press **Finish**.

<!-- SCREENSHOT NEEDED: Capture the current New model wizard with the Model tab, fields, and collapsible sections visible. Save as resources/images/editingModels/general_new_model_file.png. -->

### Create a new experiment file

A new dialog is displayed, which asks for several required or optional information:

1. The _Container_ is normally the name of the project you have selected, but you can choose to place the file elsewhere. An error will be displayed if the container does not exist (yet) in the workspace.
2. You can then choose the model you want to experiment on. Just type the path toward this gaml model, or browse and select one among all the models existing in the workspace.
3. Finally, you are invited to give this file a name. An error is displayed if this name already exists in this project. The name of the model, which is by default computed with respect to the name of the file, can be actually completely different (but it may not contain white spaces or punctuation characters). The name of the author, as well as the textual description of the model and the creation of an HTML documentation, are optional.

<!-- SCREENSHOT NEEDED: Capture the current New GAML file wizard's Standalone experiment tab with its model and file fields visible. Save as resources/images/editingModels/general_new_experiment_file.png. -->

## Status of models in editors

Once this dialog is filled and accepted, GAMA will display the new "empty" model.

<!-- SCREENSHOT NEEDED: Capture a new empty GAML model in a user project with the Models view and editor visible. Save as resources/images/editingModels/general_view_model.png. -->

The GAML editor validates the open model and updates its experiment controls from the validation result. The status area can report **No experiments defined**, **Error(s) detected** or **Error(s) in imported files**. When the model has experiments and no errors, the toolbar provides controls to launch them. See [Validation of models](ValidationOfModels).

An empty model has no experiment to launch. The example below shows the editor after it reports an error.

![The GAML editor reports "Error(s) detected" and marks the line with the message "Block definition does not begin or end correctly".](resources/images/editingModels/general_view_model_with_error.png)

Validation markers are also collected in the **Validation** view. Select a marker to navigate to its location; hover over an editor marker to read its message.

![The same error reported in the two places a modeler needs, each outlined in red: in the GAML editor (marker in the gutter, message above the offending line, red ribbon) and, in the Validation view at the lower left, as a row that adds the resource, its path and the line of the problem.](resources/images/editingModels/general_view_model_with_error_explanations.png)

When validation finds no errors and the model defines an experiment, the editor provides a control for launching it. See [Running experiments](RunningExperiments) for details.

![Model with an experiment.](resources/images/editingModels/general_view_model_with_experiment.png)

The experiment controls update when the model changes. Depending on the editor preference **Use a menu for experiments**, experiments appear as individual controls or in a menu.

![Model with 3 experiments.](resources/images/editingModels/general_view_model_with_3_experiments.png)

The toolbar on the top of the GAML editor displays, in addition to the green experiment buttons, a button to add an experiment in the current model.

![Button to create a new experiment.](resources/images/editingModels/general_button_create_experiment.png)

## Editor Preferences

Editor preferences include settings such as line numbers, fonts and syntax colors. Open **Preferences...** from the editor's context menu to change them.

<!-- SCREENSHOT NEEDED: Capture the GAML editor context menu with Preferences... visible. Save as resources/images/editingModels/general_view_model_with_preferences.png. -->

These preferences apply across GAMA workspaces for the current operating-system account. The **Editor options** menu also contains controls for the active editor; see [GAML Editor tools](GamlEditorToolbar).

<!-- SCREENSHOT NEEDED: Capture the current editor preferences page opened from the GAML editor context menu. Save as resources/images/editingModels/general_editor_preferences.png. -->

## Additional information in the Editor

You can choose to display or not some information in your Editor, from the **Editor options** menu (the three dots at the right of the toolbar of the GAML editor), available when the GAML editor is active.

The **Presentation** submenu contains controls for zoom, editor layout, line numbers, code folding, word wrap, the markers overview and inline markers. It also contains **Use a menu for experiments**. The menu's view commands open or close the Outline, Navigation, versions and dependencies views when available.

![The GAML editor's Presentation menu is open, with zoom, layout and display commands visible.](resources/images/editingModels/editor_options_presentation.png)

*The red outline marks the Presentation submenu in Editor options.*

## Multiple editors

The editor can be split or cloned from **Editor options > Presentation**. This lets you display more than one editor area at a time.

<!-- SCREENSHOT NEEDED: Capture two GAML editor areas side by side after using the editor layout command. Save as resources/images/editingModels/general_view_model_side_by_side.png. -->

## Local history
The editor provides access to saved versions of a model through **Show versions** in **Editor options**. This history is separate from a version-control system such as Git.

![The GAML editor's Editor options menu is open, with Show versions outlined in red.](resources/images/editingModels/global_view_model_with_local_history_menu.png)

*The red outline marks the command that opens the versions view for the active model.*

The versions view lists saved versions. Select a version to compare it with the current file.

<!-- SCREENSHOT NEEDED: Capture the versions view with a saved version selected and its comparison command visible. Save as resources/images/editingModels/global_view_model_with_local_history_compare_menu.png. -->

The comparison identifies changes between the selected version and the current file.

<!-- SCREENSHOT NEEDED: Capture the comparison of a saved version and the current GAML file. Save as resources/images/editingModels/global_view_model_with_local_history_side_by_side.png. -->

This short introduction to GAML editors is now over. You might want to take a look, now, at [how the models you edit are parsed, validated and compiled](ValidationOfModels), and how this information is accessible to the modeler.
