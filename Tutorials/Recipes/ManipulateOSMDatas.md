[//]: # (startConcept|use_osm_datas)
[//]: # (keyword|concept_osm)
# Manipulate OSM Datas

[//]: # (keyword|concept_load_file)
This section will be presented as a quick tutorial, showing how to proceed to manipulate OSM (Open street map) data, clean them and load them into GAMA. We will use the software [QGIS](http://www.qgis.org/en/site/) to change the attributes of the OSM file.

GAMA can also read and import OpenStreetMap data natively and create agents from them, without any external tool: see [Data > OpenStreetMap Data > models > OSM File Import.gaml](https://github.com/gama-platform/gama/blob/main/gama.extension.osm/models/Data/OpenStreetMap%20Data/models/OSM%20File%20Import.gaml), available with the OpenStreetMap plugin. The tutorial below goes the other way round: it prepares the data outside GAMA and exports them to shapefiles, which GAMA reads directly.

From the website [openstreetmap.org](https://www.openstreetmap.org/), we will choose a place (in this example, we will take a neighborhood in New York City). Directly from the website, you can export the chosen area in the osm format.

![The Export panel of openstreetmap.org, showing the bounding box of the neighbourhood of New York that will be downloaded and the Export button.](resources/images/manipulateOSMDatas/01_get_openstreetmap.png)

We have now to manipulate the attributes for the exported osm file.
Several softwares can be used, but we will focus on [QGIS](http://www.qgis.org/en/site/), which is totally free and provides a lot of possibilities in term of manipulation of data.

Once you have installed correctly QGIS, launch QGIS Desktop, and start to import the topology from the osm file.

QGis 3, the version we are using to build this tutorial, needs us to install a plugin to process files downloaded from OSM website. There are several versions of plugins allowing to do that. However, the most stable and simple one to use is QuickOSM. Go to your extension manager, select "All extensions" on the top left corner, look for "QuickOSM" extension and install it.

![The Plugins dialog of QGIS with QuickOSM selected in the list and the Install Plugin button, the three elements marked following the steps of the text.](resources/images/manipulateOSMDatas/02_quickosm_plugin.png)

You should now be able to use the extension QuickOSM. Open its menu by entering the vector menu on the top QGis panel, go to QuickOSM, then select :
1) OSM file
2) Browse your xml file.
3) Browse to select the folder that will welcome the processed file through QGis (select the "includes" folder of your current GAMA project for more efficiency).
4) Select the format you want for your processed file (in the example, ESRI shapefile will give a .shp, very well processed by GAMA afterwards).
5) Open your file.

![The QuickOSM panel: the OSM File tab (1), the directory where the shapefiles will be written (2), the ESRI Shapefile format (3), the file prefix (4) and the Open button (5).](resources/images/manipulateOSMDatas/03_import_and_open_osm_file.png)

You will go back naturally to the main QGis UI and you downloaded OSM layer will be visible.

Before beginning the layer treatment process with QGis, note that it is easier to use a separate shapefile for each entity when the objective is to use GAMA afterwards. Importing one shapefile per spatial entity makes it simpler to create one species per entity than to decline a single species through different attributes. If you want to represent buildings and houses, it's recommended to have two separated files : one for buildings and one for houses.

First, we want buildings to be isolated from the other polygons. We can use the field 'building' to make an attribute selection to do that. By opening the attribute table of the file, we can check that this field exists and that every building has been attributed a "yes". If other information are given, replace the information by "yes" to facilitate the process of selection. Once it's done, go to the attribute selection menu on the top panel and type this in the dialogue box : "building" = 'yes'. Click on "select features" once it's done and close the window.

![The OsmFile layer in editing mode, its buildings drawn in orange over the street network, with the Toggle Editing entry of the layer menu selected.](resources/images/manipulateOSMDatas/05_open_attributes.png)

![The attribute table of OsmFile, with the building column outlined on the right: it is the field used to isolate the buildings.](resources/images/manipulateOSMDatas/06_check_existing_fields.png)

![The Select by Expression dialog, with the expression for the buildings (1), the Select Features button (2) and Close (3); the status bar reports 1838 selected features.](resources/images/manipulateOSMDatas/07_select_buildings.png)

If typed correctly, QGis should understand that you want to select only polygons that are recognized as buildings. The buildings polygons should be highlighted in yellow now. Save the selected features as a new .shp file in your "includes" folder. We called ours "OSM_For_GAMA_Buildings". The new layer which just appeared should only comprise buildings of the area.

![The Export submenu of the layer, with Save Selected Features As highlighted, so that the selected buildings are written to their own shapefile.](resources/images/manipulateOSMDatas/08_save_selected_features.png)

Then, we can create a new field for the new buildings layer to allow a better handling in GAMA platform do differentiate colors : first, enter you attribute table of the layer.

Then, go to edit mode (the pen icon on the top left corner) and select field calculator.

![The attribute table of the buildings layer with the editing tool (1) and the field calculator (2) marked.](resources/images/manipulateOSMDatas/09_field_calculator.png)

Stay on the left hand side, we will now set up the field's characteristics, you can copy what you see in the screenshot below. Pay attention to selecting "string" to the field type, otherwise you won't be able to get the proper format of attributes in the following steps of this tutorial.

![The left part of the Field Calculator dialog: Create a new field, the name of the attribute, its type and its length.](resources/images/manipulateOSMDatas/10_creating_attribute_1.png)

We want to create this attribute and associate to it variables that will be colors. We want to ask QGis to do that randomly on its own. Therefore, we have to provide the software a function. Go to the "function editor" tab, click on the "+" to add a new function file and write these lines down after having deleted the default help :

```
from qgis.core import *
from qgis.gui import *
import random, string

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

When you download data from OSM website, some fields might be missing. For instance, the file we downloaded here doesn't include the buildings' height. To give realistic aspects to our model, we want here to call another function to make QGis create a "Height" field and associate automatically a height to buildings between 20 and 50 meters high. You can repeat the previous steps for the 'attrForGam' field to create a 'Height' field using the following code :

```
from qgis.core import *
from qgis.gui import *
import random, string

@qgsfunction(args='auto', group='Custom')
def myFunHeight(value1, feature, parent):
    return random.randrange(20, 50, 1)
 ```
 Don't forget to call this new function in the expression tab : `myFunHeight('Height')`. Then, check if the new field has been added and save the modifications of your attributes.

![The attribute table after the modification: the two new columns attrForGam and Height are filled, and the annotation points at the save button.](resources/images/manipulateOSMDatas/13_check_and_save_modifications.png)

Our work on the buildings layer is done. You don't have to save it since QGis is automatically saving the modifications you do on your files (the one we previously called "OSM_For_GAMA_Buildings").
The file for buildings is now ready to be used in GAMA for modelling. We now have to take care our other polygons and lines we downloaded.

We now want to add the main natural elements to our model : parks. For this, we only have to select the few parks we have in the area thanks to the spatial selection tool provided by QGis.
To do that, you have to use the original polygons layer you downloaded to make a spatial selection of the parks.
To select several polygons using this tool, just press shift + left click on each polygons you are interested with. Before beginning the selection, locate where the parks are so that you are sure the polygons you select are the parks you want to represent.
1) Select the polygon layer.
2) Select the tool "select features by area or single click" on the top panel.
3) Select the right polygons using left click and pressing maj to select several polygons.

![The park polygons selected in yellow inside the rectangle drawn on the canvas, with the layer (1), the selection tool (2) and the selected area (3) marked.](resources/images/manipulateOSMDatas/14_select_parks.png)

Then, save the selected polygons as a new shapefile which will only comprise parks areas. For this tutorial, we called the parks shapefile "OSM_For_GAMA_Parks".

Finally, we need roads for our possible agents to travel the city. The shapefile already exists from the OSM file we downloaded. It is possible to modify it using the edition mode after selecting the lines layer, and delete the roads we don't want.

![The road layer in editing mode: the layer (1), Toggle Editing (2), the digitizing toolbar (3) and, on a selected road, the nodes that can be moved or deleted (4).](resources/images/manipulateOSMDatas/15_modify_lines.png)

Don't forget to save your layer as a .shp file in your "includes" folder of your current GAMA project. For this tutorial, we call the roads shapefile "OSM_For_GAMA_Roads".

These steps can be repeated as many times as needed, according to the level of detail required by the model. OSM provides a large number of land use types, which cannot all be covered here; the procedure is always the one described above.

You can now import your three .shp files that should be in your "includes" folder of your current project.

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

experiment main type: gui {
    output {
    display HowToUseOpenStreetMap type:3d {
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
