[//]: # (keyword|concept_gui)
# Defining user interaction

GAML lets the user act on a running simulation: catching clicks and key presses in a display, adding buttons that trigger an action, or asking for values through a dialog. This chapter describes the `event` and `user_command` statements and the `user_input_dialog` operator. Agents whose whole behaviour is organised around user interaction are described in the [user control architecture](ControlArchitecture#user-control-architecture).

## Catch Mouse Event

[//]: # (keyword|statement_event)
Mouse events can be caught during the simulation with the statement `event`. This statement has two required facets:

* **`name`** (identifier): the event to listen to, among `mouse_down`, `mouse_up`, `mouse_move`, `mouse_enter`, `mouse_exit`, or any alphanumeric key of the keyboard, such as `'a'`, `'b'`...
* **`action`** (identifier): the name of the global action to call.

```
event mouse_down action: my_action;
```

The `event` statement must be defined in the `experiment` / `output` / `display` scope. Once the event is triggered, the action it is linked to is called, and that action cannot take arguments. The location of the click is available through the `#user_location` symbol, and the agents under the cursor can be retrieved with a spatial query, for instance `my_species overlapping #user_location`.

```
global {
	action my_action() {
		write "do action";
	}
}

species my_species {
}

experiment my_experiment type: gui {
	output {
		display my_display {
			species my_species;
			event mouse_down action: my_action;
		}
	}
}
```

## Define User command

[//]: # (keyword|statement_user_command)
Anywhere in the `global` block, in a species or in a GUI `experiment`, a `user_command` statement declares a command the user can run from the interface. It either calls an existing action (with or without arguments) or is followed by a block describing what to do when the command is run. Its syntax can be:

```
user_command cmd_name action: action_without_arg_name;
//or
user_command cmd_name action: action_name with: (arg1: val1, arg2: val2);
//or
user_command cmd_name {
    // statements
}
```

For instance:

```
user_command kill_myself action: die;
//or
user_command kill_myself action: some_action with: (arg1: 5, arg2: 3);
//or
user_command kill_myself {
    do die();
}
```

The name of the command is what appears on the button or in the pop-up menu: it can be a simple identifier (the command is then labelled with that name) or a string, as in `user_command "Create agents"`. Other facets control how it is displayed: `category:` groups commands under a heading, `color:` sets the colour of the button, and `icon:` gives the path of an image. See [Recipes > User Interaction > models > Parameters and Commands.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/User%20Interaction/models/Parameters%20and%20Commands.gaml) for a model that uses them.

### Defining User command in GUI Experiment scope

A user command can be declared directly inside the `experiment` block. The action it runs then appears as a button at the top of the parameter view.

```
model quick_user_command_model

global {
	action createAgent() {
		create my_species;
	}
}

species my_species {
	aspect base {
		draw circle(1) color: #blue;
	}
}

experiment expe type: gui {
	user_command cmd_inside_experiment action: createAgent;
	output {
		display my_display {
			species my_species aspect: base;
		}
	}
}
```

<!-- SCREENSHOT NEEDED: resources/images/definingGUIExperiment/user_command_inside_expe.png
     Shows: a running GUI experiment with the button created by the user_command displayed at the top of the parameter view.
     When the image is added, replace this comment with: ![User command in the experiment scope](resources/images/definingGUIExperiment/user_command_inside_expe.png)
-->

### Defining User command in a global or regular species

The command can also be declared inside a species, either the `global` one or a regular one. Here is a quick example:

```
model quick_user_command_model

global {
	init {
		create my_species number: 10;
	}
}

species my_species {
	user_command cmd_inside_species action: die;
	aspect base {
		draw circle(1) color: #blue;
	}
}

experiment expe type: gui {
	output {
		display my_display {
			species my_species aspect: base;
		}
	}
}
```

During the execution, the command can be reached in two ways:

* When the agent is inspected, the commands of its species appear as buttons above the attributes of the agent.

<!-- SCREENSHOT NEEDED: resources/images/definingGUIExperiment/user_command_inside_species1.png
     Shows: the inspector of an agent, with the buttons declared by the user_command statements of its species displayed above the list of the agent attributes.
     When the image is added, replace this comment with: ![User commands in the agent inspector](resources/images/definingGUIExperiment/user_command_inside_species1.png)
-->

* When the agent is selected with a right-click in a display, the commands appear in the pop-up menu, under the usual "Inspect", "Focus" and "Highlight" entries.

<!-- SCREENSHOT NEEDED: resources/images/definingGUIExperiment/user_command_inside_species2.png
     Shows: the pop-up menu obtained by right-clicking an agent in a display, with the user commands of its species listed below Inspect, Focus and Highlight.
     When the image is added, replace this comment with: ![User commands in the agent pop-up menu](resources/images/definingGUIExperiment/user_command_inside_species2.png)
-->

The execution of a command obeys the following rules:

* when the command is called from the right-click pop-up menu, it is executed immediately;
* when the command is called from a panel, its execution is postponed to the end of the current step.

### user_location

When a `user_command` is called from the pop-up menu (a right-click on an agent in a display), the location chosen by the user, translated into model coordinates, is passed to the execution scope under the name `user_location`.

```
global {
   user_command "Create agents here" {
      create my_species number: 10 with: (location: user_location);
   }
}
```

Clicking on a display selects the world (which is always present in the list of agents) and makes the "Create agents here" entry available in the pop-up menu.

If the world is inspected instead, the command appears as a button, and the agents are created at a random location, since no location was given by the user.

### user_input

[//]: # (keyword|operator_user_input_dialog)
Values that are not defined as parameters can be asked to the user at runtime with the `user_input_dialog` operator. It takes a message, displayed as the title of the dialog, and a list of input elements built with the `enter` and `choose` operators: `enter("Label", default_value)` for a free entry, `choose("Label", type, default_value, possible_values)` for a selection among a list. The operator returns a map containing the values entered by the user, keyed by their labels. The dialog is modal: the execution of the simulation is interrupted until the user dismisses or accepts it. It can be used, for instance, in an `init` section to force the user to input new values instead of relying on the initial values of the parameters:

```
model quick_user_command_model

global {
   init {
      map values <- user_input_dialog("Choose a number of agents to create", [enter("Number", 100)]);
      create my_species number: int(values at "Number");
   }
}

species my_species {
	aspect base {
		draw circle(1) color: #blue;
	}
}

experiment expe type: gui {
	output {
		display my_display {
			species my_species aspect: base;
		}
	}
}
```

When running this model, the user first has to input a number:

![images/input_cmd.png](resources/images/definingGUIExperiment/input_cmd.png)

Working examples are given in the model library, under [Recipes > User Interaction > models > User input.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/User%20Interaction/models/User%20input.gaml) and [Recipes > User Interaction > models > User Command.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/User%20Interaction/models/User%20Command.gaml).

## User Control Architecture

The other way to define user interaction is to use the user control architecture, in which an agent is driven by a panel of commands offered to the user. See [user control architecture](ControlArchitecture#user-control-architecture) for a description of this architecture, and [Recipes > User Interaction > models > User Control Architecture.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/User%20Interaction/models/User%20Control%20Architecture.gaml) for an example.
