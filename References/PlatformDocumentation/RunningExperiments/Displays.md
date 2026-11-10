# Displays

GAMA allows modelers to [define two kinds of displays](DefiningDisplaysGeneralities) in a [GUI experiment](DefiningGUIExperiment):

* 2D displays (`type: 2d`), rendered with Java2D
* 3D displays (`type: 3d`), rendered with OpenGL

These 2 displays allow modeler to display the same objects (agents, charts, texts ...). However, the 3D display offers extended features in particular in terms of 3D visualization and provides better performance for large scale simulation.

Since GAMA 2026-11, 3D displays are rendered by a new engine built on the **OpenGL 4.1 Core Profile** (the `gama.ui.display.opengl4` plugin): rendering is entirely shader-based, which brings higher frame rates, better polygon throughput and lower GPU memory usage. This change is transparent for modelers - no model modification is required.

## Classical displays (2d)

The classical displays displaying any kind of content can be manipulated via the mouse (if no mouse event has been defined):

* the **mouse left** press and move allows to move the camera (in 2D),
* the **mouse right** click opens a context menu allowing the modeler to inspect displayed agents,
* the **wheel** allows the modeler to zoom in or out.

![Java2D display.](resources/images/runningExperiments/display_java2D.png)

Each display provides several buttons to manipulate the display (from left to right):

* **Pause or resume the current view**: when pressed, the display will not be displayed anymore while the simulation is still running,
* **Synchronize**, when pressed, the display and the execution of the model are synchronized. Most of the time, this will reduce the speed of the simulation.
* **Zoom in**,
* **Zoom to fit view**,
* **Zoom out**,
* **Take a snapshot**: take a snapshot saved as a png image in the `snapshots` folder of the model folder.
* **Toggle antialias**: Antialising produces smoother outputs, but comes with a cost in terms of speed and memory used.
* **Toggle fullscreen ESC**: when pressed, the current view will be displayed in fullscreen. To exit this mode, press `ESC` key.
* **Browse through all displayed agents**: when pressed [a browse view will be open](InspectorsAndMonitors#agent-browser). Only the species displayed can be browsed.

![The contextual menu of a display, with the entries of the Presentation submenu: Toggle overlay, Toggle toolbar, Background.](resources/images/runningExperiments/displays_java2D_more_commands.png)

In addition to these commands, the contextual menu on the display provides three more commands (in "Presentation"):

* **Toggle overlay**: display/hide a semi-transparent toolbar on the bottom of the display, showing the coordinates of the mouse, the zoom, the number of fps (frame per second) of the simulation, and a scale (taking into account the zoom level).
* **Toggle toolbar**: display/hide the toolbar on the top of the display.
* **Background**: Change the background color.

When the View is displayed in **fullscreen mode**, the toolbar is now located in the bottom of the View and contain in addition to the previously detailed toolbar, the toggle side-control, and overlay controls and [controls of the experiment (run, pause, step...)](MenusAndCommands).

![Toolbar in a fullscreen mode display.](resources/images/runningExperiments/displays_fullscreen_toolbar.png)

## 3D displays

The 3D displays offer all the features provided by 2D displays, but in a 3D environment:
  * same behaviors with left-click, right-click and wheel than in the 2D displays.
  * `command` pressed (on Mac OS) or `Ctrl` (on Windows and Linux) + `Left-Click` pressed + mouse move: it controls the camera and modify its location/target/orientation.

It opens many ways to visualize and understand your simulation(s) with most of the classical features provided by a 3D environment. More details and illustrations of those features can be found [here](Defining3DDisplays)

Any 3D display has the same menu and buttons as the classical 2D displays. Nevertheless, the sidebar provides more options to manage camera and other options related to 3D displays management.

![Opengl display.](resources/images/runningExperiments/displays_opengl.png)

### Camera commands

| **Key** | **Function** |
|:--------------------------|:-----------------------------------------------------------|
| **Double Click** | Zoom Fit     |
| **+**   | Zoom In      |
| **-**   | Zoom Out     |
| **Up**  | Vertical movement to the top|
| **Down**| Vertical movement to the bottom|
| **Left**| Horizontal movement to the left |
| **Right**| Horizontal movement to the right|
| **CTRL or CMD + Up**| Rotate the model up (decrease the phi angle of the spherical coordinates)|
| **CTRL or CMD + Down**| Rotate the model down (increase the phi angle of the spherical coordinates)|
| **CTRL or CMD + Left**| Rotate the model left (increase the theta angle of the spherical coordinates)|
| **CTRL or CMD + Right**| Rotate the model right (decrease the theta angle of the spherical coordinates)|
| **SPACE** | Reset the pivot to the center of the envelope |
| **KEYPAD 2,4,6,8**| Quick rotation (increase/decrease phi/theta by 30°)|
| **CTRL or CMD + LEFT_MOUSE** | Makes the camera rotate around the model |
| **ALT+LEFT_MOUSE**| Begins Agent Selection using an ROI (Region of Interest) |
| **SHIFT+LEFT_MOUSE**| Draws an ROI on the display, allowing to maintain it across frames |
| **SCROLL**| Zoom-in/out to the current target (center of the sphere)|
| **WHEEL CLICK** | Reset the pivot to the center of the envelope |

* **Keystone**: the keystone allows to modify the location of the 4 corner points of the environment bounding box. It can be use to project a simulation on a physical model as the projector can introduce some image distortions. Press ```k``` to enter in keystone mode, ones the keystone is done repress ```k``` to copy the facet in the clipboard. You can now paste your keystone value as a facet in the display.
