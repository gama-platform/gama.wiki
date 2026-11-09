# 3. Connections


## Formulation

* Mapping the network of connection

[![3D tutorial: creation of a 3D distance graph amon cells.](resources/images/tutorials/3D_model_3.png)](http://www.youtube.com/watch?feature=player_embedded&v=6ZlBU6xTcfw)



## Model Definition
In this final step, we will display edges between cells that are within a given distance.

### Cells update

We add a new reflex to collect the neighbors of the cell that are within a certain distance:

```
species cells skills:[moving3D]{
...
    reflex compute_neighbors {
        neighbors <- cells select ((each distance_to self) < 10);
    }  	
}
```

Then we update the cell aspect as follows. For each element (cells) of the `neighbors` list, we draw a line between this neighbor's location and the current cell's location.
```
aspect default {
    draw sphere(environment_size*0.01) color: #orange;
    loop pp over: neighbors {
        draw line([self.location,pp.location]);
    }	
}
```


## Complete Model

The model files of this tutorial are no longer distributed with the GAMA library.

The complete source of each step is given inline above. For ready-to-run 3D examples, see the [Recipes > Visualization](https://github.com/gama-platform/gama/tree/main/gama.library/models/Recipes/Visualization) and [Demos > Moving 3D Object](https://github.com/gama-platform/gama/tree/main/gama.library/models/Demos/Moving%203D%20Object) projects of the model library.
