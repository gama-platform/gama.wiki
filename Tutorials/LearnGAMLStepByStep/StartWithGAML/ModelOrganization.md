# Organization of a model

Most GAML model files contain a model declaration, a `global` section, one or more species declarations, and one or more experiments. The sections below explain these parts and the optional imports between them.

## Model Header (_model species_)

The header of a model file begins with the declaration of the name of the model. Contrarily to other statements, this declaration **does not** end with a semi-colon.
```
model name_of_the_model
```
The model name does not have to match the file name. It must be a valid GAML identifier: it starts with a letter, `_`, or `$`, and can then contain letters, digits, `_`, or `$`.

For example:
```
model dummy
```
## Importing another model file

Optional `import` statements follow the model declaration. Each import names a GAML file and **does not** end with a semicolon.

An import without an alias makes the imported declarations available to the current model:
```
import "relative_path_to_a_model_file"
import "relative_path_to_another_model_file"
```
An import with an alias makes the imported model available by that name, for example when using it as a [co-model](Comodel):
```
import "relative_path_to_a_model_file" as model_identifier
```
The model's [`global` section](GlobalSpecies) declares model-wide attributes and behaviors:
```
global {
    // Definition of [global attributes](GlobalSpecies#declaration), [actions and behaviors](DefiningActionsAndBehaviors)
}
```

The `model` declaration is required. Imports and a `global` section are optional when the model does not need them.

## Species declarations

The header is followed by the declaration of the different species of agents that populate the model.

The [special species `global`](GlobalSpecies) is the world species. You will declare here all the global attributes/actions/behaviors. The global species does not have a name, and is unique in your model.
```
global {
    // definition of global attributes, actions, behaviors
}
```
[Regular species](RegularSpecies) can be declared with the keyword `species`. You can declare several regular species, and they all have to be named. A species defines its [attributes](RegularSpecies#declaration), [actions and behaviors](DefiningActionsAndBehaviors) and [aspects](RegularSpecies#the-aspect-statement).
```
species nameOfSpecies {
	// definition of your species attributes, actions, behaviors and aspects
}
```
Species can be declared at the top level after `global`, or nested inside it. For example, these two arrangements declare the same species hierarchy:
```
global {
    // definition of global attributes, actions, behaviors
}

species A {...}

species B {...}
```
is completely equivalent to:
```
global {
    // definition of [global attributes](GlobalSpecies#declaration), actions, behaviors

    species A {...}

    species B {...}
}
```

## Experiment declarations

Experiments are usually declared at the end of the file. They start with `experiment` and can define [parameters](DefiningParameters) and outputs such as [displays](DefiningDisplaysGeneralities), [monitors, and inspectors](DefiningMonitorsAndInspectors). A model can declare multiple experiments.

```
experiment first_experiment {
    // definition of parameters (inputs)

    // definition of output
    output {...}
}

experiment second_experiment {
    // definition of parameters (inputs)

    // definition of output
}
```

Common experiment types include:

* A [GUI experiment](DefiningGUIExperiment) allows you to display a graphical interface with input parameters and outputs. It is declared with the following structure:
```
experiment gui_experiment type:gui {
   [parameters]
   [output]
   [...]
}
```

* A [Batch experiment](BatchExperiments) allows you to execute numerous successive simulation runs (often used for model exploration). It is declared with the following structure:
```
experiment batch_experiment type:batch {
   [parameters]
   [exploration method]
   [...]
}
``` 

* A [Test experiment](Writing_Tests) allows you to write unit tests on a model (used to ensure its quality). It is declared with the following structure:
```
experiment test_experiment type:test autorun: true {
   [setup]
   [tests]
   [...]
}
```

An experiment can use the facet `record:` to store simulation states so they can be restored with the experiment's backward controls (see [Save and restore simulations](Save-and-restore-simulations)). Batch experiments cannot be recorded:

```
experiment recorded_experiment type:gui record: true {
   [parameters]
   [output]
   [...]
}
```

The value is a boolean expression evaluated by the simulations at each cycle, so the recording can be limited to specific conditions: `record: every(10 #cycles)` records one step out of ten. Batch experiments cannot be recorded.

## Basic skeleton of a model

Here is the basic skeleton of a model :
```
model name_of_the_model

global {
	// definition of [global attributes](GlobalSpecies#declaration), actions, behaviours
}

species my_specie {
	// definition of attributes, actions, behaviors
}

experiment my_experiment /* + specify the type: "type: gui", "type: batch", or "type: test" */
{
	// here the definition of your experiment, with...
	// ... your inputs
	output {
		// ... and your outputs
	}
}
```
Don't forget this structure! This will be the basis for all the models you will create from now.
