# Defining 3D Displays

## OpenGL display

The use an OpenGL display, we have to define the attribute `type` of the display with `type:3d` in the chosen `display` of your model (or use the preferences->display windows to use it by default):
```
output {
    display DisplayName type: 3d {
        species mySpecies;
    }
}
```

The 3D display shares most of the features that the 2D display offers and that are described [here](DefiningDisplaysGeneralities). Using 3D display offers much more options to draw and show a simulation. A layer can be positioned and scaled in a 3D world. It is possible to superpose layers on different z value and display different information on the model at different positions on the screen.

Most of the 3D features offered by GAMA are illustrated by example models in the model library, under [Recipes > Visualization](https://github.com/gama-platform/gama/tree/main/gama.library/models/Recipes/Visualization):

- 3D Model: Creating a simple model with building in 3D from a GIS file extruded in [Building Elevation.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/Visualization/models/Building%20Elevation.gaml) 

![Building_Elevation.](resources/images/runningExperiments/building_elevation.png)

- Built-in 3D shapes supported by GAMA are described in [Built-In Shapes.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/Visualization/models/Built-In%20Shapes.gaml)

![built-in_shape](resources/images/runningExperiments/built-in_shape.png)

- Features related to camera and the way to manipulate it are found in [Camera Definitions.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/Visualization/models/Camera%20Definitions.gaml)

![camera_definition](resources/images/runningExperiments/camera_definition.png)

- Different point of view can be described on the same simulation and shared by different displays in [Camera Shared Zoom.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/Visualization/models/Camera%20Shared%20Zoom.gaml) 

![shared_zoom](resources/images/runningExperiments/shared_zoom.png)

- How to display agents in 3D with textures, transparency and lighting is shown in [Aspects.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/Visualization/models/Aspects.gaml)

![gis_vizu](resources/images/runningExperiments/gis_vizu.png)

- GAMA is handling different kind of lighting such as spot lights and point lights as illustrated in [Lighting.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/Visualization/models/Lighting.gaml)

![light_vizu](resources/images/runningExperiments/light_vizu.png)

- [Moving 3D Object.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Demos/Moving%203D%20Object/models/Moving%203D%20Object.gaml) which shows how to draw a moving object from an OBJ file and how to apply a 3D rotation on it 

![moving_object_vizu](resources/images/runningExperiments/moving_object_vizu.png)

- Specular light can also be defined as illustrated in [Specular Effects.gaml](https://github.com/gama-platform/gama/blob/main/gama.library/models/Recipes/Visualization/models/Specular%20Effects.gaml)

![lighting_vizu_2](resources/images/runningExperiments/lighting_vizu_2.png)
