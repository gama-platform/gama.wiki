# 8. Complex Behavior
This eighth step illustrates how to define methods, use conditional statements and apply iterator operators to containers.

## Formulation

* Definition of more complex behaviors for prey and predator agents:
  * The preys agents are moving to the cell containing the highest quantity of food.
  * The predator agents are moving if possible to a cell that contains preys, otherwise to a random cell.

## Model Definition

### parent species
We modify the `basic_move` reflex of `generic_species` to give `prey` and `predator` more complex behaviors. Instead of choosing a random vegetation cell in the neighborhood, agents call the **`choose_cell`** method. The method returns `nil` in the parent species and is redefined in each child species.

```
species generic_species {
    ...
    reflex basic_move {
	my_cell <- choose_cell();
	location <- my_cell.location; 
    } 
	
    vegetation_cell choose_cell() {
	return nil;
    }
    ...
}
```

### prey species
We redefine the **`choose_cell`** method for the `prey` species: the agent chooses the neighboring vegetation cell (from `my_cell.neighbors2`) with the greatest quantity of food.

Note that GAMA offers numerous operators to manipulate lists and containers:

* Unary operators: `min`, `max`, `sum`...
* Binary operators:
  * `where`: returns a sub-list where all the elements verify the condition defined in the right operand.
  * `first_with`: returns the first element of the list that verifies the condition defined in the right operand.
  * ...

In the case of binary operators, each element (of the first operand list) can be accessed with the pseudo-variable **`each`**.

The `choose_cell` method of the `prey` species is defined as follows:
```
species prey parent: generic_species {
    ...  
    vegetation_cell choose_cell() {
        return (my_cell.neighbors2) with_max_of (each.food);
    }
    ...
}
```

### predator species
We redefine the **`choose_cell`** method for the `predator` species: the agent chooses a neighboring vegetation cell (from `my_cell.neighbors2`) containing at least one `prey` agent, if one is available; otherwise it chooses a random neighboring cell.

We use the **`first_with`** operator on the list of neighboring vegetation cells (`my_cell.neighbors2`) with the condition that the cell contains at least one `prey` agent. The **`shuffle`** operator randomizes the order in which neighboring cells are checked.

If all the neighbor cells are empty, then the agent chooses a random cell in the neighborhood (`one_of (my_cell.neighbors2)`).

GAMA contains statements that allow executing blocks depending on some conditions:
```
if condition1 {...} 
else if condition2{...} 
... 
else {...} 
```

This statement means that if condition1 = true then the first block is executed; otherwise, if condition2 = true, then it is the second block, etc. When no conditions are satisfied and an else block is defined (it is optional), this latter is executed.

The `choose_cell` method is defined as follows:
```
species predator parent: generic_species {
    ...
    vegetation_cell choose_cell() {
        vegetation_cell my_cell_tmp <- shuffle(my_cell.neighbors2) first_with (!(empty (prey inside (each))));
	if my_cell_tmp != nil {
	    return my_cell_tmp;
	} else {
	    return one_of (my_cell.neighbors2);
	} 
    }
    ...
}
```

Note there is ternary operator allowing to directly use a conditioned structure to evaluate a variable:
```
condition ? value1 : value2
```
if condition is true, then returns value1; otherwise, returns value2.

## Complete Model

```gaml reference
https://github.com/gama-platform/gama/blob/main/gama.library/models/Tutorials/Predator%20Prey%20Tutorial/models/Model%2008.gaml
```
