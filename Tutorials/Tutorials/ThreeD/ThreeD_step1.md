# 1. Draw 3D shapes

The [Built-In Shapes model](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/Visualization/models/Built-In%20Shapes.gaml) displays built-in geometries in 2D and 3D, with and without textures. It provides a runnable reference for the shapes and draw facets supported by the current model library.

![The Built-In Shapes model running in GAMA, showing rows of built-in geometries in the 3D display.](resources/images/tutorials/ThreeD_BuiltInShapes.png)

In the model, the `Geometry3D` species stores a geometry, rotates it during the simulation and draws it in its aspect. The `emptiness` parameter controls the `wireframe` facet. See the [draw statement reference](https://gama-platform.org/wiki/Statements#draw) for the available drawing facets.

```gaml reference
https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/Visualization/models/Built-In%20Shapes.gaml
```
