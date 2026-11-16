# Launching experiments from the user interface

After a model has been validated, you can launch one of its experiments from the editor or the **Models** view.

## From the editor

Open the model in the GAML editor. Its available experiments appear in the editor toolbar as individual buttons or in a **Run Experiment...** menu. Select the experiment to launch it.

<!-- SCREENSHOT NEEDED: resources/images/runningExperiments/launch_editor_current.png
     Shows: the current GAML editor toolbar with its experiment launch buttons or Run Experiment... menu open.
     Why: readers need to identify the editor control and its available experiments.
     How: capture a validated example model at native resolution; include enough of the editor to locate the toolbar and keep all entries readable.
-->

## From the Models view

In the **Models** view, expand the model to see its experiment entries. Double-click an entry labelled **Experiment <name> | Double-click to run** to launch that experiment.

<!-- SCREENSHOT NEEDED: resources/images/runningExperiments/launch_navigator_current.png
     Shows: a model expanded in the Models view with its experiment entries visible.
     Why: the screenshot should show the entry and its label in the view where readers can launch it.
     How: capture at native resolution with the Models view title, model name, and experiment entries readable.
-->

## Run an experiment automatically

To make one experiment start automatically when it is launched, add the `autorun` facet to its declaration:

```gaml
experiment example type: gui autorun: true {
    output {}
}
```

See [Defining GUI experiments](DefiningGUIExperiment) for experiment declarations.

## Run several simulations

To run several simulations of the same model under one experiment, define the additional simulations in GAML. See [Run several simulations](RunSeveralSimulations) for an example.

<!-- SCREENSHOT NEEDED: resources/images/runningExperiments/launch_run_several_simulations_current.png
     Shows: a current GUI experiment with multiple simulations and the comparison output described in the linked guide.
     Why: the illustration should match the current interface and model behavior.
     How: capture the complete experiment window at native resolution with simulation labels and comparison output readable.
-->
