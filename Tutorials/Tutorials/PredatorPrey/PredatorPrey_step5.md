# 5. Predator agents and inheritance

Prey and predators share movement, energy management, death behavior and a base aspect. This step defines those features once in a parent species and specializes feeding in each child species.

![Relationship between `generic_species`, `prey` and `predator` species.](resources/images/tutorials/parent_species.png)

## Shared behavior

The default `energy_from_eat()` action returns zero. Child species override it with their own feeding rules. The parent calls the action from its `eat` reflex.

```gaml
species generic_species {
	float size <- 1.0;
	rgb color;
	float max_energy;
	float max_transfer;
	float energy_consum;
	vegetation_cell my_cell <- one_of(vegetation_cell);
	float energy <- rnd(max_energy) update: energy - energy_consum max: max_energy;

	init {
		location <- my_cell.location;
	}

	reflex basic_move {
		my_cell <- one_of(my_cell.neighbors2);
		location <- my_cell.location;
	}

	reflex eat {
		energy <- energy + energy_from_eat();
	}

	reflex die when: energy <= 0 {
		do die();
	}

	float energy_from_eat() {
		return 0.0;
	}

	aspect base {
		draw circle(size) color: color;
	}
}
```

## Prey feeding

Prey inherit shared movement and energy behavior. Their `energy_from_eat()` action takes food from their current vegetation cell, up to `max_transfer`.

```gaml
species prey parent: generic_species {
	rgb color <- #blue;
	float max_energy <- prey_max_energy;
	float max_transfer <- prey_max_transfer;
	float energy_consum <- prey_energy_consum;

	float energy_from_eat() {
		float energy_transfer <- 0.0;
		if (my_cell.food > 0) {
			energy_transfer <- min([max_transfer, my_cell.food]);
			my_cell.food <- my_cell.food - energy_transfer;
		}
		return energy_transfer;
	}
}
```

## Predator feeding

Predators look for prey in their current grid cell. They kill one prey if present and gain `predator_energy_transfer` energy.

```gaml
species predator parent: generic_species {
	rgb color <- #red;
	float max_energy <- predator_max_energy;
	float energy_transfer <- predator_energy_transfer;
	float energy_consum <- predator_energy_consum;

	float energy_from_eat() {
		list<prey> reachable_preys <- prey inside my_cell;
		if (!empty(reachable_preys)) {
			ask one_of(reachable_preys) {
				do die();
			}
			return energy_transfer;
		}
		return 0.0;
	}
}
```

The complete [Predator–Prey model 5](https://github.com/gama-platform/gama/blob/main/gama.library/models/Tutorials/Predator%20Prey%20Tutorial/models/Model%2005.gaml) contains the initial population, experiment parameters, monitors and vegetation grid.
