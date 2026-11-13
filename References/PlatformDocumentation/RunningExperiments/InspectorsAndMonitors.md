# Inspectors and monitors

GAMA offers tools to obtain information about one or several agents. There are two kinds of such tools:

* the agent browser (the **Browser** view), which looks at a whole population,
* the agent inspector (the **Inspector** view), which looks at a single agent.

Monitors display the value of a GAML expression during a simulation.

## Agent Browser

The browser provides information about all the agents of a species, or about a selection of them. It is opened from the **Agents** menu, through the submenu of the simulation, one entry per species: "Population of prey" offers "Browse prey population...". Under that entry, the same submenu also lists the individuals of the population in groups of fifty ("From prey0 to prey49", "From prey50 to prey99", ...), each group opening the menu of the agents it contains. A species whose agents have all died is no longer offered: the list holds the populations that have agents at the moment the menu is opened.

![The Agents menu, opened through Simulation 0 on the population of a species, with the entry that browses it and, below it, the groups of individuals.](resources/images/runningExperiments/inspectMonitor_browse_menu.png)

It displays in a table one line per agent, with a column per attribute: the tab itself is titled "Browse(0): population of prey". The attributes are listed on the left side of the view, under "Attributes": toggle each attribute to show or hide its column. Two commands complete the toolbar: **Browse a species** changes the population displayed in the table, and **Save as CSV** writes the agents and their attributes to a `.csv` file, so that the population can be examined later in another software.

![The Browser view on the prey species: the list of attributes on the left with their check boxes, the values on the right, one line per agent.](resources/images/runningExperiments/inspectMonitor_browse_result.png)

![The two commands of the Browser view: 1, Browse a species, 2, Save as CSV.](resources/images/runningExperiments/inspectMonitor_browse_additional_actions.png)

Right-clicking on a line performs on that agent the same actions as right-clicking on it in a display: inspect it, focus on it, highlight it, kill it.

## Agent Inspector

The agent inspector provides information about one specific agent, and lets the modeler change the value of its variables while the simulation runs: each attribute is a field, colours are picked as they are in the rest of the interface. It is available from the **Agents** menu, from the contextual menu of a display (open the layer of the species, then the agent, then "Inspect"), from a line of the browser, or from the inspector of another agent.

![The inspector opened on a single agent, reached by a right-click on it in a display: every attribute in its own field, with its type, and an Actions row at the bottom.](resources/images/runningExperiments/inspectMonitor_Agent_inspector.png)

The tab is named after the agent (`Inspect: {group19009}` in the frame, from `Demos/Multi-Level Usage/Balls, Groups and Clouds.gaml`) and the header repeats that name in a row of its own, `Agent: group19009`. Below it comes one row per attribute, the label at the left and the value in a field, and the field is shaped by the type of the value: a point opens as separate `x` and `y` boxes, a colour as a swatch carrying its components (`[1,75,123]`), a geometry as the list of its points, an agent reference as its name and number (`target ball(254666)`), a list of agents as their names, truncated with the width of the field. Rows can be reordered by their handle at the right, and the last row, **Actions**, holds a drop-down of its own (`Select...`) whose entries depend on the agent.

Two practical points. Values are read and written while the simulation runs, which is what makes the inspector useful and dangerous at once: an attribute written here overwrites what the model computes, and a step of the simulation may write it back. And an agent that dies is gone with its inspector: on a model where groups are born and dissolved every few cycles, choosing Inspect on a running experiment gave no visible window at all, while the same choice on the same agent with the experiment paused opened it and kept it open. Pause the experiment (the button in the toolbar, or **Step Experiment** to advance a single cycle) when an inspector has to stay on screen.

Highlighting draws a colored frame around the agent on every display; the color is the one given by "Default highlight color", in the "Default Rendering Properties" group of the **Displays** tab of the [preferences](Preferences) (`pref_display_highlight_color`).

![The inspector of an agent, its Actions menu opened on Highlight, and the agent on the display before and after: a colored frame has been drawn around it.](resources/images/runningExperiments/inspectMonitor_Inspector_highlight.png)

![Where the highlight color is set: the Displays tab of the preferences, "Default highlight color" in the Default Rendering Properties group.](resources/images/runningExperiments/inspectMonitor_Inspector_change_highlight_color.png)

## Monitor
Monitors let the user follow the value of a GAML expression. The two first ones below come from the model of the **Predator Prey** tutorial, which declares `monitor "Number of preys" value: nb_preys;` and `monitor "Number of predators" value: nb_predators;`. The dedicated **Monitors** view shown here provides pause and remove controls for each monitor.

![The Monitors view showing the two monitors declared by the Predator Prey tutorial.](resources/images/runningExperiments/inspectMonitor_monitor.png)

A monitor can be defined inside a model (see [this page](DefiningMonitorsAndInspectors)) or through the interface.

During an experiment, choose **Views > Add Monitor**. With the default settings, the [Parameters view](ParametersView) includes a **Monitors** section for monitors added through the interface. Enter the expression you want to follow in the monitor's editor.

![The Views menu of the simulation perspective, open on Add Monitor.](resources/images/runningExperiments/inspectMonitor_add_monitor.png)

![The Parameters view with its Monitors section, shown with the default setting.](resources/images/runningExperiments/inspectMonitor_parameters_monitors.png)

To use the dedicated **Monitors** view shown above, turn off **Display monitors in the parameters view** under **Execution** in [Preferences](Preferences). In the dedicated view, use **Title** and **Expression** to edit the monitor. A green outline around the expression indicates that it compiles.

In the example above, the third monitor was created by hand: its title is "Total number of agents" and its expression adds the sizes of the two populations, `length(prey) + length(predator)`.

![A monitor being defined: the Title field, and the Expression field containing length(prey) + length(predator), surrounded by the green rectangle that says the expression compiles.](resources/images/runningExperiments/inspectMonitor_monitor_definition.png)

The expression is written in the GAML language. See [this page](GamlReference) for more details about it.
