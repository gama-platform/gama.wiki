[//]: # (startConcept|use_osm_datas)
[//]: # (keyword|concept_osm)
# Manipulate OSM Datas

[//]: # (keyword|concept_load_file)
This tutorial shows how to prepare OpenStreetMap (OSM) data in [QGIS](https://qgis.org/) and load the resulting vector layers into GAMA. It uses one shapefile for buildings, parks and roads, then adds attributes used by the model example.

GAMA can also read and import OpenStreetMap data natively and create agents from them, without any external tool: see [Data > OpenStreetMap Data > models > OSM File Import.gaml](https://github.com/gama-platform/gama/blob/main/gama.extension.osm/models/Data/OpenStreetMap%20Data/models/OSM%20File%20Import.gaml), available with the OpenStreetMap plugin. The tutorial below goes the other way round: it prepares the data outside GAMA and exports them to shapefiles, which GAMA reads directly.

Choose a small area on [openstreetmap.org](https://www.openstreetmap.org/) and use its Export panel to download the selected bounding box as an `.osm` file. The website export has size and complexity limits; for larger areas, use an extract or query service such as [Geofabrik Downloads](https://download.geofabrik.de/) or [Overpass](https://overpass-api.de/).

OpenStreetMap data are licensed under the [Open Database License (ODbL)](https://www.openstreetmap.org/copyright). If you share a map, dataset or derived work, follow the attribution and share-alike requirements that apply to that use.

![The Export panel of openstreetmap.org, showing the bounding box of the neighbourhood of New York that will be downloaded and the Export button.](resources/images/manipulateOSMDatas/01_get_openstreetmap.png)

The downloaded file can be filtered and its attributes prepared in QGIS before loading the resulting layers into GAMA.

Once you have installed correctly QGIS, launch QGIS Desktop, and start to import the topology from the osm file.

Install the QuickOSM plugin from `Plugins > Manage and Install Plugins…`, search for `QuickOSM`, select it and choose **Install Plugin**. See the [QuickOSM user guide](https://quickosm.github.io/QuickOSM/user-guide/end-user/) for its current interface and query options.

![The Plugins dialog of QGIS with QuickOSM selected in the list and the Install Plugin button, the three elements marked following the steps of the text.](resources/images/manipulateOSMDatas/02_quickosm_plugin.png)

To convert a local OSM file into layers, open `Vector > QuickOSM > QuickOSM` and choose the **OSM File** workflow. Set the input file, an output folder inside the GAMA project (for example, `includes`), the output format and a file prefix, then open the resulting layers in QGIS.
1) Select the local OSM file.
2) Choose an output folder in the GAMA project.
3) Select an output format supported by the QGIS workflow and GAMA.
4) Set a file prefix, then open the resulting layers in QGIS.

![The QuickOSM panel: the OSM File tab (1), the directory where the shapefiles will be written (2), the ESRI Shapefile format (3), the file prefix (4) and the Open button (5).](resources/images/manipulateOSMDatas/03_import_and_open_osm_file.png)

The converted OSM layers are added to the QGIS project.

Before editing attributes, check which geometry layers and tags the conversion produced. For this example, separate the features that will become different GAMA species into individual files; the model below expects separate building, park and road layers.

To isolate buildings, inspect the polygon layer's attribute table and use the `building` tag to select features. OSM building values often distinguish building types, so keep the original values. In the expression-based selection dialog, use `"building" IS NOT NULL` and choose **Select Features**.

![The OsmFile layer in editing mode, its buildings drawn in orange over the street network, with the Toggle Editing entry of the layer menu selected.](resources/images/manipulateOSMDatas/05_open_attributes.png)

![The attribute table of OsmFile, with the building column outlined on the right: it is the field used to isolate the buildings.](resources/images/manipulateOSMDatas/06_check_existing_fields.png)

<!-- SCREENSHOT NEEDED: resources/images/manipulateOSMDatas/07_select_buildings_current.png — Capture the QGIS expression selecting features where `building` is not null, with the expression, Select Features button and resulting selection visible. -->

The selected building features are highlighted on the map. Save them as a new shapefile in the project's `includes` folder; this example names it `OSM_For_GAMA_Buildings`. Check the resulting layer before using it in GAMA.

![The Export submenu of the layer, with Save Selected Features As highlighted, so that the selected buildings are written to their own shapefile.](resources/images/manipulateOSMDatas/08_save_selected_features.png)

Then, we can create a new field for the new buildings layer to allow a better handling in GAMA platform do differentiate colors : first, enter you attribute table of the layer.

Then, go to edit mode (the pen icon on the top left corner) and select field calculator.

![The attribute table of the buildings layer with the editing tool (1) and the field calculator (2) marked.](resources/images/manipulateOSMDatas/09_field_calculator.png)

Stay on the left hand side, we will now set up the field's characteristics, you can copy what you see in the screenshot below. Pay attention to selecting "string" to the field type, otherwise you won't be able to get the proper format of attributes in the following steps of this tutorial.

![The left part of the Field Calculator dialog: Create a new field, the name of the attribute, its type and its length.](resources/images/manipulateOSMDatas/10_creating_attribute_1.png)

The example adds a `attrForGam` text field with sample color labels. These generated values are illustrative only; replace them with attributes appropriate to the model. To assign them randomly, define a QGIS Python function. Go to the "function editor" tab, click on the "+" to add a new function file and write these lines down after having deleted the default help :

```
from qgis.core import *
from qgis.gui import *
import random

@qgsfunction(args='auto', group='Custom')
def myFun(value1, feature, parent):
    return random.choice(["blue","red"])
```

Save and run the function using the proper button on the bottom right corner.

![The Function Editor of the Field Calculator, with the five elements named in the text: the length of the field (1), the button that adds a function (2), the Function Editor tab (3), the body of the Python function (4) and Save and Load Functions (5).](resources/images/manipulateOSMDatas/11_creating_attribute_2.png)

Then go to the expression type and call your function by typing :
`myFun('attrForGam')`
Click on "Ok" which will get you back to your attribute table : you can now check the layer's attributes to see if the new field 'attrForGam' has been filled with random values "red" or "blue".

![The Expression tab of the Field Calculator, where the new field is filled by an expression (2) and the preview shows the value blue.](resources/images/manipulateOSMDatas/12_creating_attribute_3.png)

When you download data from OSM website, some fields might be missing. For instance, the file we downloaded here doesn't include the buildings' height. To give realistic aspects to our model, we want here to call another function to make QGIS create a "Height" field and associate automatically a height to buildings between 20 and 50 meters high. You can repeat the previous steps for the 'attrForGam' field to create a 'Height' field using the following code :

```
from qgis.core import *
from qgis.gui import *
import random

@qgsfunction(args='auto', group='Custom')
def myFunHeight(value1, feature, parent):
    return random.randint(20, 50)
```

Call this function in the expression tab with `myFunHeight('Height')`. Then check that the new field has been added and save the attribute changes.

![The attribute table after the modification: the two new columns attrForGam and Height are filled, and the annotation points at the save button.](resources/images/manipulateOSMDatas/13_check_and_save_modifications.png)

Save the building layer edits with **Save Layer Edits** before leaving edit mode. QGIS keeps edits in memory until they are saved; when editing is turned off or QGIS closes, it asks whether to save or discard unsaved changes.
The file for buildings is now ready to be used in GAMA for modelling. We now have to take care our other polygons and lines we downloaded.

We now want to add the main natural elements to our model : parks. For this, we only have to select the few parks we have in the area thanks to the spatial selection tool provided by QGIS.
To do that, you have to use the original polygons layer you downloaded to make a spatial selection of the parks.
To select several polygons, hold Shift while clicking each one. Locate the parks before selecting them so the chosen features match the intended area.
1) Select the polygon layer.
2) Select the tool "select features by area or single click" on the top panel.
3) Hold Shift and click each polygon to add it to the selection.

![The selected park polygons are shown in yellow on the map.](resources/images/manipulateOSMDatas/14_select_parks.png)

Then, save the selected polygons as a new shapefile which will only comprise parks areas. For this tutorial, we called the parks shapefile "OSM_For_GAMA_Parks".

Finally, we need roads for our possible agents to travel the city. The shapefile already exists from the OSM file we downloaded. It is possible to modify it using the edition mode after selecting the lines layer, and delete the roads we don't want.

![The road layer in editing mode: the layer (1), Toggle Editing (2), the digitizing toolbar (3) and, on a selected road, the nodes that can be moved or deleted (4).](resources/images/manipulateOSMDatas/15_modify_lines.png)

Don't forget to save your layer as a .shp file in your "includes" folder of your current GAMA project. For this tutorial, we call the roads shapefile "OSM_For_GAMA_Roads".

These steps can be repeated as many times as needed, according to the level of detail required by the model. OSM provides a large number of land use types, which cannot all be covered here; the procedure is always the one described above.

You can now load the three shapefiles from the project's `includes` folder in GAMA. Keep all component files that belong to each shapefile together when moving or sharing the project.

```
model OSMtutorial

global {
    // Global variables related to the Management units

	file shapeFile1 <- file("../includes/OSM_For_GAMA_Buildings.shp");
    file shapeFile2 <- file("../includes/OSM_For_GAMA_Parks.shp");
	file shapeFile3 <- file("../includes/OSM_For_GAMA_Roads.shp");

    //definition of the environment size from the shapefile.
    //Note that is possible to define it from several files by using: geometry shape <- envelope(envelope(file1) + envelope(file2) + ...);
    geometry shape <- envelope(envelope(shapeFile1) + envelope(shapeFile2) + envelope(shapeFile3));

    init {
    //Creation of Buildings agents from the shapefile (and reading some of the shapefile attributes)
    create Buildings from: shapeFile1
        with: (elementId: int(read('full_id')), elementHeight: int(read('Height')), elementColor: string(read('attrForGam'))) ;

    create Parks from: shapeFile2;

    create Roads from: shapeFile3 where (each != nil);
    }
}

species Buildings{
    int elementId;
    int elementHeight;
    string elementColor;

    aspect basic{
    draw shape color: (elementColor = "blue") ? #blue : ( (elementColor = "red") ? #red : #yellow) depth: elementHeight;
    }
}

species Parks {

	aspect basic {
		draw shape color: #green;
	}
}

species Roads {

	aspect basic {
		draw shape color: #grey width: 3#meter;
	}
}

experiment main mode: gui {
    output {
    display HowToUseOpenStreetMap renderer:3d {
       species Buildings aspect: basic;
       species Parks aspect: basic;
       species Roads aspect: basic;
    }
    }
}
```

Here is the result, with a special colorization of the different elements regarding the value of the attribute "attrForGama", an elevation regarding the value of the attribute "height", and basic species creation for roads and parks.

![The result in GAMA: the buildings of the neighbourhood displayed in three dimensions and coloured by the attrForGam attribute, with the park in green and the streets in grey.](resources/images/manipulateOSMDatas/16_final_gama.png)

[//]: # (endConcept|use_osm_datas)
