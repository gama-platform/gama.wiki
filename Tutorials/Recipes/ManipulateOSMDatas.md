[//]: # (startConcept|use_osm_datas)
[//]: # (keyword|concept_osm)
# Manipulate OSM Datas

[//]: # (keyword|concept_load_file)
This tutorial shows how to prepare OpenStreetMap (OSM) data in [QGIS](https://qgis.org/) and load the resulting vector layers into GAMA. It prepares separate shapefiles for buildings, parks and roads, then adds attributes used by the model example.

GAMA can also read and import OpenStreetMap data natively and create agents from them, without any external tool: see [Data > OpenStreetMap Data > models > OSM File Import.gaml](https://github.com/gama-platform/gama/blob/main/gama.extension.osm/models/Data/OpenStreetMap%20Data/models/OSM%20File%20Import.gaml), available with the OpenStreetMap plugin. The tutorial below goes the other way round: it prepares the data outside GAMA and exports them to shapefiles, which GAMA reads directly.

Choose a small area on [openstreetmap.org](https://www.openstreetmap.org/) and use its Export panel to download the selected bounding box as an `.osm` file. The website export has size and complexity limits; for larger areas, use an extract or query service such as [Geofabrik Downloads](https://download.geofabrik.de/) or [Overpass](https://overpass-api.de/).

OpenStreetMap data are licensed under the [Open Database License (ODbL)](https://www.openstreetmap.org/copyright). If you share a map, dataset or derived work, follow the attribution and share-alike requirements that apply to that use.

![The Export panel of openstreetmap.org, showing the bounding box of the neighbourhood of New York that will be downloaded and the Export button.](resources/images/manipulateOSMDatas/01_get_openstreetmap.png)

The downloaded file can be filtered and its attributes prepared in QGIS before loading the resulting layers into GAMA.

Open QGIS Desktop and install the QuickOSM plugin from `Plugins > Manage and Install Plugins…`: search for `QuickOSM`, select it and choose **Install Plugin**. The [QuickOSM user guide](https://quickosm.github.io/QuickOSM/user-guide/end-user/) describes the plugin's current query interface.

![The Plugins dialog of QGIS with QuickOSM selected in the list and the Install Plugin button, the three elements marked following the steps of the text.](resources/images/manipulateOSMDatas/02_quickosm_plugin.png)

To open a downloaded `.osm` file, use QuickOSM's **Open OSM file** tool in QGIS Processing. It can produce point, line, multiline and polygon layers; the exact contents depend on the data in the file. See the [QuickOSM Processing guide](https://quickosm.github.io/QuickOSM/user-guide/processing/) for the current tool description.

Inspect the resulting layers and their attribute tables before preparing model inputs. This example uses building polygons, park polygons and roads. QGIS may expose the OSM data in separate point, line and polygon layers; use the layer whose geometry and tags match the features you need.

<!-- SCREENSHOT NEEDED: resources/images/manipulateOSMDatas/03_open_osm_file_current.png — Show the QuickOSM Open OSM file tool in the QGIS Processing interface, with the input file and output options visible; keep the Processing panel or menu route open and remove personal paths. -->

For this example, prepare separate building, park and road layers for the GAMA species. In the polygon layer's attribute table, select buildings with the expression `"building" IS NOT NULL`; it keeps any feature that has a `building` value. OSM uses different values for building types, so keep the original attribute values. See the [QGIS expression guide](https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/expression.html) for expression syntax.

![The attribute table of OsmFile, with the building column outlined on the right: it is the field used to isolate the buildings.](resources/images/manipulateOSMDatas/06_check_existing_fields.png)

<!-- SCREENSHOT NEEDED: resources/images/manipulateOSMDatas/07_select_buildings_current.png — Capture the QGIS expression selecting features where `building` is not null, with the expression, Select Features button and resulting selection visible. -->

The selected building features are highlighted on the map. Save them as a new vector layer in the project's `includes` folder; this example names it `OSM_For_GAMA_Buildings`. For a vector layer, use **Export > Save Selected Features As…** from the layer's context menu, choose **ESRI Shapefile** as the format, and set the output file. The [QGIS guide to creating layers](https://docs.qgis.org/3.44/en/docs/user_manual/managing_data_source/create_layers.html) describes these export options. Check the resulting layer before using it in GAMA.

<!-- SCREENSHOT NEEDED: resources/images/manipulateOSMDatas/08_save_selected_features_current.png — Show the layer context menu and complete Export submenu with Save Selected Features As highlighted, keeping the selected layer row and enough QGIS map context visible; do not crop either menu. -->

Add the `attrForGam` field to the buildings layer so the GAMA model can assign colours. Open its attribute table, enable editing, and open the Field Calculator. QGIS documents the [Field Calculator and edit workflow](https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/attribute_table.html#using-the-field-calculator).

![The attribute table of the buildings layer with the editing tool (1) and the field calculator (2) marked.](resources/images/manipulateOSMDatas/09_field_calculator.png)

Create a new text field named `attrForGam`. Select a string field type so it can store the colour labels used by the example model.

![The left part of the Field Calculator dialog: Create a new field, the name of the attribute, its type and its length.](resources/images/manipulateOSMDatas/10_creating_attribute_1.png)

For this example, the field values are randomly assigned `red` or `blue`. In the Field Calculator's Function Editor, add a custom function and enter:

```
from qgis.core import *
from qgis.gui import *
import random

@qgsfunction(args='auto', group='Custom')
def myFun(value1, feature, parent):
    return random.choice(["blue","red"])
```

Save the function, then use it in the expression editor.

![The Function Editor of the Field Calculator, with the five elements named in the text: the length of the field (1), the button that adds a function (2), the Function Editor tab (3), the body of the Python function (4) and Save and Load Functions (5).](resources/images/manipulateOSMDatas/11_creating_attribute_2.png)

Enter this expression to populate the field:
`myFun('attrForGam')`

Apply the expression, then check the attribute table to confirm the new field contains `red` or `blue` values.

![The Expression tab of the Field Calculator, where the new field is filled by an expression (2) and the preview shows the value blue.](resources/images/manipulateOSMDatas/12_creating_attribute_3.png)

An OSM file may not contain every attribute needed by a model. This example creates a `Height` field with values from 20 to 50 metres. Repeat the field-calculator steps with this custom function:

```
from qgis.core import *
from qgis.gui import *
import random

@qgsfunction(args='auto', group='Custom')
def myFunHeight(value1, feature, parent):
    return random.randint(20, 50)
```

Enter `myFunHeight('Height')` in the expression editor, apply it, and check that the field has been populated.

![The attribute table after the modification: the two new columns attrForGam and Height are filled, and the annotation points at the save button.](resources/images/manipulateOSMDatas/13_check_and_save_modifications.png)

Save the building layer edits before leaving edit mode. QGIS keeps edits in memory until they are saved; see the [attribute table guide](https://docs.qgis.org/3.44/en/docs/user_manual/working_with_vector/attribute_table.html) for the edit and save controls.
The building layer is ready. To prepare parks, select the relevant features from the original polygon layer. Use QGIS's spatial selection tool and hold Shift while selecting multiple park polygons. Check the selection on the map before exporting it.

![The selected park polygons are shown in yellow on the map.](resources/images/manipulateOSMDatas/14_select_parks.png)

Export the selected parks as a new shapefile named `OSM_For_GAMA_Parks` in the project's `includes` folder.

For roads, use the line layer from the OSM data. If some roads should be excluded, select them and remove them while editing the layer; save the edits before exporting the complete road layer as `OSM_For_GAMA_Roads`.

![The road layer in editing mode: the layer (1), Toggle Editing (2), the digitizing toolbar (3) and, on a selected road, the nodes that can be moved or deleted (4).](resources/images/manipulateOSMDatas/15_modify_lines.png)

Save the roads shapefile in the project's `includes` folder. Keep all files belonging to each shapefile together when moving or sharing the project.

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

Here is the result: buildings are coloured according to `attrForGam` and extruded according to `Height`, while parks and roads are drawn as separate species.

![The result in GAMA: the buildings of the neighbourhood displayed in three dimensions and coloured by the attrForGam attribute, with the park in green and the streets in grey.](resources/images/manipulateOSMDatas/16_final_gama.png)

[//]: # (endConcept|use_osm_datas)
