# 2. Move a 3D object

The [Moving 3D Object model](https://github.com/gama-platform/gama/blob/main/gama.library/models/Demos/Moving%203D%20Object/models/Moving%203D%20Object.gaml) loads a boat from an OBJ file and moves its agent with the [`moving` skill](https://gama-platform.org/wiki/BuiltInSkills#moving). Its `aspect obj` draws the imported model at the agent's location, applies a composed 3D rotation and sets its size and position above the water surface.

The model also includes the boat asset and a textured water display in the same project. Open the full model in the library to inspect the GAML together with its required files.

![The Moving 3D Object model running in GAMA, with the imported boat moving across the textured water surface.](resources/images/tutorials/ThreeD_MovingObject.png)

```gaml reference
https://github.com/gama-platform/gama/blob/main/gama.library/models/Demos/Moving%203D%20Object/models/Moving%203D%20Object.gaml
```
