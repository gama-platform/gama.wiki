# Experiments User Interface

As soon as an experiment is [launched](LaunchingExperiments), the modeler faces a new environment, with different menus, toolbars and views: the _Simulation perspective_. The [Models view](NavigatingWorkspace) remains available in it, and it is still possible to [edit models](EditingModels) there, but each perspective is meant for what it was designed for: editing models in the **Modeling perspective**, running simulations in the **Simulation perspective**. Switching between the two is a single click on the small button in the top-left corner of the window, the one that opens the perspective menu.

![The button that switches between the Modeling and the Simulation perspectives, in the top-left corner of the window.](resources/images/runningExperiments/launch_button_switch.png)

Once an experiment is running, the window is the one below: the editor has given way to the views of the
simulation, the parameters of the experiment stand on the left, and each `display` of the model occupies its
own pane on the right.

![The simulation perspective with the two displays of the model, TimeSeries and PhasePortrait, the Parameters view on the left and the Console below it.](resources/images/runningExperiments/launch_experiment_running.png)

The bar at the top of the window is what drives the running experiment. Its left field names the simulation
and tells where it stands ("Simulation 0: 0 cycle elapsed [00:00:00]"), and opens a menu of the simulations
in progress; to its right are the controls, in order: run, step, the slider that sets the duration of a step,
reload, and the red cross that kills the experiment.

![Detail of the bar at the top of that window: the simulation selector, then run, step, the slider that sets the duration of a step, reload and kill.](resources/images/runningExperiments/launch_experiment_toolbar.png)

The Parameters view lists the `parameter` statements of the experiment, gathered under the categories they
declare: the model below groups its parameters under Prey, Predator and Integration method, and each group
opens on the chevrons at its left. The two round icons at the top of the view apply or discard the values
typed in the fields, and the three-dot menu holds the remaining commands.

![Detail of the Parameters view on the left of that window, with the three categories the model declares.](resources/images/runningExperiments/launch_experiment_param.png)

The actual contents of the simulation perspective depend on the experiment being run and on the [outputs it defines](DefiningDisplaysGeneralities): a display is a view, and so are the inspectors, the monitors and the charts. The next sections present the most common of them ([inspectors and monitors](InspectorsAndMonitors) and [displays](Displays)), together with the views that an output does not create, such as the [Parameters](ParametersView) or the [Errors view](ErrorsView). An overview of the [menus and commands](MenusAndCommands) specific to the simulation perspective is also available.
