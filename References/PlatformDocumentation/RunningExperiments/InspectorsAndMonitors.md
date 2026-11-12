# Inspectors and monitors

GAMA offers tools to obtain information about one or several agents. There are two kinds of such tools:

* the agent browser (the **Browser** view), which looks at a whole population,
* the agent inspector (the **Inspector** view), which looks at a single agent.

GAMA offers as well a tool to follow the value of a specific expression: monitors (the **Monitors** view).

## Agent Browser

The browser provides information about all the agents of a species, or about a selection of them. It is opened from the **Agents** menu, through the submenu of the simulation, one entry per species: "Population of prey" offers "Browse prey population...".

![The Agents menu, opened on the population of a species, with the entry that browses it.](resources/images/runningExperiments/inspectMonitor_browse_menu.png)

It displays in a table one line per agent, with a column per attribute: the tab itself is titled "Browse(0): population of prey". The attributes are listed on the left side of the view, under "Attributes": each carries a check box, and clicking one shows or hides its column (hold `Ctrl` to select several at once). Two commands complete the toolbar: **Browse a species** changes the population displayed in the table, and **Save as CSV** writes the agents and their attributes to a `.csv` file, so that the population can be examined later in another software.

![The Browser view on the prey species: the list of attributes on the left with their check boxes, the values on the right, one line per agent.](resources/images/runningExperiments/inspectMonitor_browse_result.png)

![The two commands of the Browser view: 1, Browse a species, 2, Save as CSV.](resources/images/runningExperiments/inspectMonitor_browse_additional_actions.png)

Right-clicking on a line performs on that agent the same actions as right-clicking on it in a display: inspect it, focus on it, highlight it, kill it.

## Agent Inspector

The agent inspector provides information about one specific agent, and lets the modeler change the value of its variables while the simulation runs: each attribute is a field, colours are picked as they are in the rest of the interface. It is available from the **Agents** menu, from the contextual menu of a display (open the layer of the species, then the agent, then "Inspect"), from a line of the browser, or from the inspector of another agent.

![The Inspector view on an agent, opened from the contextual menu of a display through the layer of its species.](resources/images/runningExperiments/inspectMonitor_Agent_inspector.png)

The header names the agent ("Agent: prey166"), and the popup that comes with it proposes **Inspect**, **Focus on all displays**, **Highlight**, **Focus on this display** and **Kill**.

Highlighting draws a colored frame around the agent on every display; the color is the one given by "Default highlight color", in the "Default Rendering Properties" group of the **Displays** tab of the [preferences](Preferences) (`pref_display_highlight_color`).

![The inspector of an agent, its Actions menu opened on Highlight, and the agent on the display before and after: a colored frame has been drawn around it.](resources/images/runningExperiments/inspectMonitor_Inspector_highlight.png)

![Where the highlight color is set: the Displays tab of the preferences, "Default highlight color" in the Default Rendering Properties group.](resources/images/runningExperiments/inspectMonitor_Inspector_change_highlight_color.png)

## Monitor
Monitors let the user follow the value of a GAML expression. The two first ones below come from the model of the **Predator Prey** tutorial, which declares `monitor "Number of preys" value: nb_preys;` and `monitor "Number of predators" value: nb_predators;`. Each monitor is refreshed at every step of the simulation, and carries its own pause and remove buttons.

![The Monitors view showing the two monitors declared by the Predator Prey tutorial.](resources/images/runningExperiments/inspectMonitor_monitor.png)

A monitor can be defined inside a model (see [this page](DefiningMonitorsAndInspectors)) or through the interface.

To define one in the interface, first make sure the Monitors view is open: the **Views** menu holds **Show View...**, which lists the views available at that moment. Then choose **Add Monitor** in the **Views** menu (the entry is offered only while a simulation is running) or click the corresponding icon in the toolbar of the Monitors view, and give the monitor a title and the expression to monitor. The expression is compiled as it is written: as long as the field is surrounded by a red rectangle, it is incorrect. When the surrounding becomes green, GAMA has accepted the expression and its value is displayed in the monitor.

![Addition of a monitor: the Views menu open on Add Monitor, and, at the far right of the frame, the Monitors view with its own toolbar. The menu bar of this picture still carries a Help menu.](resources/images/runningExperiments/inspectMonitor_add_monitor.png)

In the example above, the third monitor was created by hand: its title is "Total number of agents" and its expression adds the sizes of the two populations, `length(prey) + length(predator)`.

![A monitor being defined: the Title field, and the Expression field containing length(prey) + length(predator), surrounded by the green rectangle that says the expression compiles.](resources/images/runningExperiments/inspectMonitor_monitor_definition.png)

The expression is written in the GAML language. See [this page](GamlReference) for more details about it.
