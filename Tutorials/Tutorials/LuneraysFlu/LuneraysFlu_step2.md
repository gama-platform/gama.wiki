# 2. Definition of monitors and chart outputs
This second step illustrates how to create monitors and charts to follows the evolution of variables and to add an ending condition to the simulation.

![Result of the Luneray Flu model 2.](resources/images/tutorials/luneray2.png)

## Formulation

* Add three new global dynamic variables to follow the evolution of the number of infected people agents, of not infected people agents and of the rate of infected people.
* Define an ending condition for the simulation
* Define a monitor to follow the rate of infected people agents
* Define a chart to follow the rate of infected people agents

## Model Definition

### global section

#### global variables

GAMA offers the possibility to define a dynamic variable that will be recomputed at each simulation step by using the _update_ facet when defining a variable. When an agent is activated, first, it recomputes each of its variables with an update facet (in their definition order), then it activates each of its reflexes (in their definition order).

To better follow the evolution of sick people, we add three new global variables to the model:

* `nb_people_infected` of type `int` with `nb_infected_init` as init value and updated at each simulation step by the number of infected people
* `nb_people_not_infected` of type `int` with `(nb_people - nb_infected_init)` as init value and updated at each simulation step by the number of not infected people
* `infected_rate` of type `float` updated at each simulation step by the number of infected people divided by the number of people.

```
global{
    //... other attributes
    int nb_people_infected <- nb_infected_init update: people count (each.is_infected);
    int nb_people_not_infected <- nb_people - nb_infected_init update: nb_people - nb_people_infected;
    float infected_rate update: nb_people_infected/nb_people;
    //... init
}
```

We used the [count](OperatorsBC#count) operator that allows to count the number of elements of a list for which the left condition is true. The keyword `each` represents each element of the list.

#### Ending condition

The global reflex in this model calls `experiment.pause()` when `infected_rate` reaches 1.0.
```
global {
    //.. variable and init definition
	
    reflex end_simulation when: infected_rate = 1.0 {
	experiment.pause();
    }
} 
```

### experiment

#### monitor
GAMA provides modelers with the possibility to define [monitors](DefiningMonitorsAndInspectors#monitors). A monitor displays the value of an expression in the experiment output.

The model defines a monitor with a label and a `value` expression:

For our model, we define a monitor to follow the value of the `infected_rate` variable:
```
experiment main_experiment type:gui{
    //...parameters
    output {
	monitor "Infected people rate" value: infected_rate;
		
        //...display
    }
}
```

#### Chart

In GAMA, [charts](DefiningCharts) are considered as a display layer.
The chart syntax uses the `kind` facet to select a chart kind:

* `histogram`
* `pie`
* `series`/`xy`/`scatter`: both display series with lines or dots, with 3 subtypes :
  * `series`: to display the evolution of one/several variables (vs time or not).
  * `xy`: to specify both x and y value. To allow stacked plots, only one y value for each x value.
  * `scatter`: free x and y values for each series.

In our model, we define a new display called `chart_display` that will be refreshed every 10 simulation steps. In this display, we add a series chart with 2 layers of data:

* susceptible: the number of people that are not infected (in green)
* infected: the number of people that are infected (in red)

```
experiment main_experiment type:gui{
    //...parameters
    output {
	//...display and monitors
		
	display chart_display refresh:every(10 #cycles) {
	    chart "Disease spreading" kind: series {
		data "susceptible" value: nb_people_not_infected color: #green;
		data "infected" value: nb_people_infected color: #red;
	    }
	}
    }
}
```

## Complete Model

```gaml reference
https://github.com/gama-platform/gama/blob/main/gama.library/models/Tutorials/Luneray%20flu/models/model2.gaml
```
