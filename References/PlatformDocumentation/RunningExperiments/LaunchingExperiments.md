# Launching Experiments from the User Interface

GAMA supports multiple ways of launching experiments from within the Modeling Perspective, in editors or in the [navigator](NavigatingWorkspace).

## From an Editor
As already mentioned in [this page](GamlEditorGeneralities), GAML editors will provide the easiest way to launch experiments. Whenever a model that contains the definition of experiments is validated, these experiments will appear as distinct buttons, in the order in which they are defined in the file, in the header ribbon above the text. Simply clicking one of these buttons launches the corresponding experiment.

![Launch an experiment by clicking on green top buttons.](resources/images/runningExperiments/launch_editor_launch.png)

For each of those launching buttons, you can see different pictograms, showing the type of experiment. [The various kinds of experiment are described in this page.](ModelOrganization#experiment-declarations)

![Each experiment type is illustrated by a dedicated pictogram.](resources/images/runningExperiments/launch_editor_different_types_of_experiment.png)

## From the Models view
You can also launch your experiments from the [Models view](NavigatingWorkspace): expanding a model lists one node per experiment it declares - `Experiment <name> | Double-click to run` - next to its `Imports`, `Uses` and `Tags` nodes, and the model itself shows how many experiments it contains. A `Contents` node appears as well when the view's own menu ticks **Model elements**. Double-clicking the node of an experiment launches it, although a batch only loads and then waits for the run button, as [the batch interface](BatchSpecific) explains. As in the editor, the type of the experiment is shown by the pictogram of its node.

![Experiments can also be launched directly from the Models view, where each model lists its own experiment nodes.](resources/images/runningExperiments/launch_navigator_launch.png)

## Running Experiments Automatically
Once an experiment has been launched (unless it is run in [headless](RunningHeadless) mode, of course), it displays its views and waits for an input from the user, usually a click on the "Run" or "Step" buttons (see [here](MenusAndCommands)).

It is, however, possible to make experiments run directly once launched, without requiring any intervention from the user.  To activate this feature, [open the preferences of GAMA](Preferences). In the "Execution" tab, in the "Experiments" group, check "Auto-run experiments when they are launched" (`pref_experiment_auto_run`, off by default) and hit "Save" to dismiss the dialog. Next time you will launch an experiment, it will run automatically (this option also applies to experiments launched from the command line).

![Preferences to activate the auto-run of experiments.](resources/images/runningExperiments/launch_prefs_auto_run.png)

The preference acts on every experiment of the workspace. To run only one of them that way, declare it: the `autorun:` facet of the `experiment` statement [is described on this page](DefiningGUIExperiment).

## Running Several Simulations

GAMA can run several simulations of the same model at once (the multi-simulation feature): each simulation gets its own displays and its own agents, while a single experiment drives them all, advancing them one cycle at a time. The simulations do not share a seed: the same experiment, launched twice with the same parameters, gives different trajectories. Pinning the seed is therefore something the modeler asks for, either when creating the simulation (`create simulation with: (seed: 10.0);`) or, for a batch experiment, with the `keep_seed:` facet. [This page](RunSeveralSimulations) explains how to write such an experiment.

To run several simulations, you have to [write it directly in your model](RunSeveralSimulations).

![Several simulations of the same model can be launched together (with a plot comparing the performance in each of them).](resources/images/runningExperiments/launch_run_several_simulations.png)
