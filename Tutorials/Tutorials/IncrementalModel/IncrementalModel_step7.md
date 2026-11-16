# 7. Differential Equations
This step illustrates how to use differential equations.

## Formulation
We are interested in the spreading of the disease inside the buildings. In order to model it, we will use [differential equations](DifferentialEquations). So, we will need to:

* Add the global infection-rate parameter (`beta`) and equation integration step (`h`).
* Add new variables for the buildings (**`I`**, **`S`**, **`T`**, **`t`**, **`I_to1`**) to manage epidemic;
* Define differential equations for disease spreading inside buildings.
* Add one behavior for buildings for the spreading of the disease.

![Incremental model 7: final step introducing a mathematical model for disease spread in buildings.](resources/images/tutorials/incremental_model.jpg)

## Model Definition

### global variables

The model declares `beta` as the infection-rate parameter and uses `h` as the integration step in the `solve` statement.
```
global  {
    ...
    float beta <- 0.01;
    float h <- 0.1;
    ...
}
```

### building
In order to define the disease spread dynamics, we define several variables that will be used by the differential equations:

* **`I`**: float, number of people infected in the building.
* **`S`**: float, number of people not infected in the building.
* **`T`**: float, the total number of people in the building.
* **`t`**: float, the current time of the equation system integration.
* **`I_to1`**: float, the remaining number of people infected (float number lower between 0 and 1 according to the differential equations).
```
species building {
    ...
    float I;
    float S;
    float T;
    float t;   
    float I_to1; 
    ...
}
```

Then, we define the differential equations system that will be used for the disease spreading dynamic. Note that to define a differential equation system we use the block **`equation`** + name. The equations describe the change in susceptible and infected occupant counts over integration time.
```
species building {
    ....
    equation SI{ 
	diff(S,t) = (- beta * S * I / T) ;
	diff(I,t) = (  beta * S * I / T) ;
    }
    ...
}
```

At last, we define a new reflex for the building called **`epidemic`** that will be activated only when there is someone inside the building. This reflex first computes the number of people inside the building (`T`), then the number of not infected people (`S`) and finally the number of infected ones (`I`).

When both susceptible and infected occupants are present, the model solves the equations with the `#rk4` method and step size `h`. The model adds the increase in `I` to `I_to1`, converts the whole-number portion into new infections, and retains the remainder for a later step.
```
species building {
    ...
    reflex epidemic when: nb_total > 0 {
	T <- float(nb_total);
	S <- float(nb_total - nb_infected);
	I <- T - S;
	float I0 <- I;
	if (I > 0 and S > 0) {
	    solve SI method: #rk4 step_size: h;
	    I_to1 <- I_to1 + (I - I0);
	    int I_int <- min([int(S), int(I_to1)]);
	    I_to1 <- I_to1 - I_int;
	    ask (I_int among (people_in_building where (!each.is_infected))) {
		is_infected <- true;
	    }
	}
    }
    ...
}
```

## Complete Model

```gaml reference
https://github.com/gama-platform/gama/blob/main/gama.library/models/Tutorials/Incremental%20Model/models/Incremental%20Model%207.gaml
```
