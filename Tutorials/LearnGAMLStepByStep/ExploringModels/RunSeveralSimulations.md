[//]: # (startConcept|run_simulations_as_agents)
# Run Several Simulations

A GUI experiment starts a model simulation. An experiment can also create additional simulations, configure each one with different parameter values, and compare their outputs.

## Create additional simulations

The `simulation` experiment variable refers to the current simulation, or the latest one created when there are several. The `simulations` variable contains the list of currently running simulations.

Use `create simulation` in an experiment to add another simulation. The `with:` facet can set model variables when the simulation is created:

```gaml
model multiple_runs

global {
    int number_of_agents <- 100;
}

experiment compare type: gui {
    init {
        create simulation with: (number_of_agents: 50, seed: 10.0);
    }
}
```

The experiment starts one simulation automatically; this `init` block adds a second simulation with a different value for `number_of_agents` and a fixed seed.

## Compare simulation outputs

An experiment-level `permanent` block can display outputs from all currently running simulations. This example compares `food_gathered` values from the Ant Foraging model:

```gaml
permanent {
    display Comparison background: #white {
        chart "Food Gathered" kind: series {
            loop s over: simulations {
                data "Food " + int(s) value: s.food_gathered
                    color: s.color marker: false style: line thickness: 5;
            }
        }
    }
}
```

![The Ant Foraging experiment with three simulations and a permanent chart comparing food gathered over time.](resources/images/exploringModel/three_simulations_permanent_plot.png)

The experiment's `simulations` list makes it possible to build displays and summaries that compare the simulations managed by that experiment.

[//]: # (endConcept|run_simulations_as_agents)
[//]: # (startConcept|control_randomness)
[//]: # (keyword|concept_random)
## Seeds and random number generators

Each simulation has its own random number generator. Set the `seed` when creating a simulation to initialize its random stream:

```gaml
create simulation with: (seed: 10.0);
```

Using the same seed produces the same pseudo-random stream when the generator and the sequence of random calls are also the same. If simulations consume random values in a different order or quantity, their later results can diverge.

GAMA provides four random number generators through the `rng` variable:

- `mersenne` is the default Mersenne-Twister generator. It is deterministic for the same seed and sequence of calls, but is not safe for parallel agent execution.
- `parallel` is a thread-safe Mersenne-Twister variant. Its generated values are deterministic, but parallel execution can change the order in which threads access it.
- `java` uses the standard Java generator. It is deterministic and thread-safe.
- `threaded` uses a generator per thread for parallel execution. It does not provide deterministic results from a user-specified seed.

Set a generator for a simulation when creating it, for example:

```gaml
create simulation with: (rng: "parallel", seed: 10.0);
```

[//]: # (endConcept|control_randomness)
