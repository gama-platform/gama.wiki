# Launching experiments from the user interface

After a model has been validated, you can launch one of its experiments from the editor or the **Navigator** view.

## From the editor

Open the model in the GAML editor. Its available experiments appear in the editor toolbar as individual buttons or in a **Run Experiment...** menu. Select the experiment to launch it.

![The GAML editor with the road_traffic experiment button above the open model.](resources/images/runningExperiments/launch_editor_current.png)

## From the Navigator

In the **Navigator** view, expand a project and model to see its experiment entries. Double-click an entry labelled **Experiment <name> | Double-click to run** to launch that experiment.

![An experiment entry appears below its model in the Navigator and can be double-clicked to run.](resources/images/runningExperiments/launch_navigator_current.png)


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
