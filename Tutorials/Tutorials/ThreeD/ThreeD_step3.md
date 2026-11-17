# 3. Display a 3D graph

The [3D Graph model](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/Spatial%20Topology/Graphs/models/3D%20Graph.gaml) creates agents at random positions inside a cube and builds a distance graph with the [`as_distance_graph` operator](https://gama-platform.org/wiki/OperatorsAA#as_distance_graph). The agents use the [`moving3D` skill](https://gama-platform.org/wiki/BuiltInSkills#moving3d) and `wander`; the display draws the graph's edges and represents the agents as spheres whose size and color depend on their degree.

![The 3D Graph model running in GAMA, showing agents as spheres connected by distance-based edges in a three-dimensional layout.](resources/images/tutorials/ThreeD_Graph.png)

Adjust the agent count, environment dimensions and connection distance in the experiment parameters to explore different graph layouts.

```gaml reference
https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/Spatial%20Topology/Graphs/models/3D%20Graph.gaml
```
