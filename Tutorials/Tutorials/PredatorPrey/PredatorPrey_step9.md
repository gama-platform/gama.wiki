# 9. Stopping condition

This step adds a reflex that pauses the current experiment when either population reaches zero.

## Formulation

* Addition of a stopping condition for the simulation: when there is no more prey or predator agents, the simulation stops

## Model Definition

We add a new reflex that stops the simulation if the number of preys or the number of predators is zero.

```
global {
    ...
    reflex stop_simulation when: (nb_preys = 0) or (nb_predators = 0) {
        experiment.pause();
    } 
}
```

## Complete Model

```gaml reference
https://github.com/gama-platform/gama/blob/main/gama.library/models/Tutorials/Predator%20Prey%20Tutorial/models/Model%2009.gaml
```
