# Save and Restore simulations

GAMA provides built-in support for saving and restoring simulation state. It covers three needs:

- saving the state of a simulation at a given cycle, to a file;
- restoring a simulation from such a file;
- going back to a previous state of a simulation that is still running.

## Saving a simulation state during a simulation

You can save the simulation state at any point in your model using the `save` statement:

```
experiment saveSimu type: gui {

	reflex store when: cycle = 5 {		
		write "================ START SAVE + self " + " - " + cycle ;		
		save simulation to: 'saveSimu.gsim' format: 'xml';
		write "================ END SAVE + self " + " - " + cycle ;			
	}	
}
```

The saved simulation file (`.gsim`) can be restored later using the `restore` statement or the "Restore Simulation" command of the interface.

## Restoring a simulation

There are several ways to restore a saved simulation:

### 1. From within a model using the `restore` statement

```
experiment reloadSavedSimuOnly type: gui {
	
	action _init_() {
		// Load the simulation state from a file
		simulation s <- restore simulation from: file('saveSimu.gsim');	
	}

	output {
		display main_display {
		}
	}	
}
```

### 2. Using the GAMA UI

The "Restore Simulation" command of the Experiment menu loads a previously saved `.gsim` file and continues the simulation from the state it was saved in.

### 3. Saving model snapshots

In batch experiments, the `simulation` output statement saves the state of each simulation automatically:

```
output {
	simulation type: 'gsim' to: 'results/saved_step';
}
```

## Going back to a previous step

An experiment records the state of its simulations step by step with the facet `record:`. The interface then offers a "Step back" control that restores any earlier state of the running simulation, and the model can request the same with `do step_back();` (see [the experiment agent](ExperimentAgent)).

```
experiment recorded_exp type: gui record: true {
	output {
		display map {
			species people aspect: base;
		}
	}
}
```

The value of `record:` is a boolean expression evaluated by the simulations at each cycle, so the recording can be limited to specific conditions: `record: every(10 #cycles)` records one step out of ten. Recording keeps the complete state of the agents in memory, the cost being proportional to the length of the simulation, which makes recording every step of a long simulation inadvisable.

Rewinding restores the state of the simulation only: the experiment clock, the files written, the messages sent and the database operations are not reverted. Batch experiments cannot be recorded.