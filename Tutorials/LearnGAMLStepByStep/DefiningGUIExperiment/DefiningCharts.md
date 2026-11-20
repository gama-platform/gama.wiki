[//]: # (startConcept|defining_charts)
# Defining Charts

To visualize results and make analysis about your model, you will certainly have to use charts. You can define several types of charts in GAML among histograms, pie, series, radar, heatmap... For each type, you will have to determine the data you want to highlight.

## Define a chart

To define a chart, use the [`chart` statement](Statements#chart) inside a display. Give the chart a name and select its kind with the `kind` facet. Available kinds include `histogram`, `pie`, `series`, `scatter`, `xy`, `radar`, `heatmap` and `box_whisker`. The older `type` facet of the `chart` statement is deprecated.

```
experiment my_experiment mode: gui {
    output {
	display my_display title: "my_display" {
	    chart "my_chart" kind:pie {
            
            }
	}
    }
}
```

`chart` can be configured by setting by facets: in particular the labels in x and y-axis can be set (`x_serie_labels`, `y_serie_labels`), axes colors (`axes`), a third axis can be added...

After declaring your chart, you have to define the data you want to display in your chart.

## Data definition

Data can be specified with:

* several [`data` statements](Statements#data) to specify each series.
* one [`datalist` statement](Statements#datalist) to give a list of series. It can be useful if the number of series is unknown, variable or too high.

The `data` statement is used to specify which expression will be displayed. You have to give your data a name (that will be displayed in your chart), the value of the expression you want to follow (using the `value` facet). You can add some optional facets such as `color` to specify the color of your data.

``` 
global {
    int numberA <- 2 update: numberA + 3;
    int numberB <- 30 update: numberB + 1;
}

experiment my_experiment mode: gui {
   float minimum_cycle_duration <- 0.1;
   output {
	display my_display title: "my_display" {
	    chart "my_chart" kind: pie {
		data "numberA" value: numberA color: #red;
		data "numberB" value: numberB color: #blue;
	    }
	}
    }
}
```

The screenshot below is a separate two-slice pie chart; it illustrates the chart form, while the code above shows how to declare data and colors.

![A two-slice pie chart.](resources/images/definingGUIExperiment/charts_pie.png)

The `datalist` statement is used to write several `data` statements in one statement.  Instead of giving simple values, `datalist` is expecting value lists. The previous chart is thus equivalent to the following one using the `datalist` statement:

```
display my_display2 title: "my_display2" {
    chart "my_chart2" kind: pie {
    datalist legend: ["numberA", "numberB"] value: [numberA, numberB] color: [#red, #blue];
    }
}
```

`datalist` is particularly suitable in the case where the number of data series to plot can change during the simulation. As an example, when we want to plot the evolution of an attribute value for each agent (and new agents are created), we need to use this statement. As an example, in the following model, we want to plot the `energy` of each `people` agent. Each simulation step one agent is created.

```

global {
    
    init {
        create people number: 3;
    }
    
    reflex population_growth when: length(people) < 8 {
        create people number: 1;
    }

}

species people {
	
        int energy <- rnd(100) min: 0;
        rgb color <- rnd_color(255);
	
    reflex aging {
        energy <- energy - 3;
    }
}

experiment my_experiment mode: gui {
    float minimum_cycle_duration <- 0.1;
    output {
    	display my_display title: "my_display" {
		   chart "my_chart" kind: series {
				datalist people collect (each.name) value:  people collect (each.energy) color: people collect (each.color) ;
		    }
		}
    }
}

```

<!-- SCREENSHOT NEEDED: resources/images/definingGUIExperiment/charts_datalist_current.png — Capture the datalist example in the current GAMA light interface, with the full chart and its changing series visible. Keep enough workbench context to identify the chart without exposing a personal path. -->

`datalist` provides you some additional facets you can use. If you want to learn more about them, [please read the documentation](Statements#datalist).

## Various types of charts

As we already said, you can display several types of graphs: the histograms, the pies, the series, the radars, heatmap...

### `pie`

The `pie` chart shows on a single pie diagram the ratio of each data series over the sum of all the series.
It has already been illustrated above.

### `series`

The `series` chart is perhaps the most basic plot: it displays each data series over time (simulation step), with time on the x-axis and the value on the y-axis. The previously defined `pie` chart can be displayed as a series by changing its `kind` to `series`.

``` 
global {
    int numberA <- 2 update: numberA + 3;
    int numberB <- 30 update: numberB + 1;
}

experiment my_experiment mode: gui {
     float minimum_cycle_duration <- 0.1;
     output {
	display my_display title: "my_display" {
		chart "my_chart" kind: series {
			data "numberA" value: numberA color: #red;
			data "numberB" value: numberB color: #blue;
		}
	}
    }
}
```

### `histogram`

The `histogram` charts represent with bars the value of several data series. The previous example can be displayed with a `histogram` chart.

The screenshot below shows a histogram of X positions, as a separate example from the age-distribution model that follows.

![A histogram of X positions.](resources/images/definingGUIExperiment/charts_histogram.png)

Histograms are often used to display the distribution of a value inside a population. For example, consider a population of people agents with an `age` attribute. The following model uses `distribution_of` to divide their ages into 20 ranges between 0 and 100. `truncated_gauss(50.0, 50.0)` samples from a normal distribution with mean 50 and standard deviation 50, restricted to the interval between 0 and 100.

```
model NewModel

global {
    init {
	create people number: 1000;
    }
}

species people {
    float age <- truncated_gauss(50.0, 50.0);
}

experiment my_experiment mode: gui {
    float minimum_cycle_duration <- 0.1;
    output {
        display my_display title: "my_display" {
	    chart "my_chart" kind: histogram {
		datalist (distribution_of(people collect each.age,20,0,100) at "legend") 
		    value:(distribution_of(people collect each.age,20,0,100) at "values");		
	    }
	}
    }
}
```

<!-- SCREENSHOT NEEDED: resources/images/definingGUIExperiment/charts_histogram_distribution_current.png — Capture the age-distribution histogram from a short, representative run of this example. Keep the histogram, axis labels and chart title legible. -->

The `reverse_axis: true` facet reverses the X and Y axes, for example to display horizontal bars.

### `xy`

The `xy` displays are used when we want to display a value in function of another one (instead of plotting a value in function of the time): in this case, the x-axis does not represent the time in general. It can be used for example to plot a phase portrait, e.g. in the Lotka-Volterra model (prey-predator model) in which we want to plot the number of preys according to the number of predators. The code for the chart is then:

```
display PhasePortrait  {																		 
    chart "Lotka Volterra Phase Portrait" kind: xy {
        data 'Preys/Predators' value: {first(LotkaVolterra_agent).nb_prey, first(LotkaVolterra_agent).nb_predator} color: #black ;		
    }
}
```

![Use of the xy chart in order to display the phase portrait of the Lotka-Volterra model (number of prey according to the number of predators).](resources/images/definingGUIExperiment/charts_xy.png)

### `radar`

A `radar` chart displays the evolution of expression over time in a kind of circular representation: the radar representation. If reuse the example describes previously and used in the previous types of charts, we get the following adapted model:

```
global {
    int numberA <- 2 update: numberA + 3;
    int numberB <- 30 update: numberB + 1;
}

experiment my_experiment mode: gui {
    float minimum_cycle_duration <- 0.1;
    output {
	display my_display title: "my_display" {
	    chart "my_chart" kind: radar background: #white axes:#black {
		data "numberA" value: numberA color: #red accumulate_values: true;
		data "numberB" value: numberB color: #blue accumulate_values: true;
	    }
	}
    }
}
```

<!-- SCREENSHOT NEEDED: resources/images/definingGUIExperiment/charts_radar_current.png — Capture this two-series radar chart in the current GAMA light interface, with both series and labels readable. -->

### `heatmap`

The heatmap in GAMA is close to a stack of histograms charts (allowing to keep a view of the evolution of values over time), representing the height of the bars by color in a gradient.

Let consider the model of a human population characterized by their age. We had a population dynamic: at each step, their age is incremented by 1. They also have a probability to die at each step (that increases with their age). When an agent dies, it creates a new agent with an age equals to 0.

```
model NewModel

global {
    init {
	create people number: 10000;
    }
}

species people {
    float age <- truncated_gauss(50.0, 50.0);

    reflex older {
	age <- age + 1;
    }

    reflex die when: age >= 100 or flip(age / 1000) {
	create people {
	    age <- 0.0;
	}

	do die();
    }
}

experiment my_experiment mode: gui {
    output {
	display my_display title: "my_display" {
	    chart "my_chart" kind: histogram {
		datalist (distribution_of(people collect each.age, 20, 0, 100) at "legend") 
                    value: (distribution_of(people collect each.age, 20, 0, 100) at "values");
	    }
	}

	display DistributionPosition {
	    chart "Distribution of age" kind: heatmap
                  x_serie_labels: (distribution_of(people collect each.age, 20, 0, 100) at "legend") {
		data "Agedistrib" value: (distribution_of(people collect each.age, 20, 0, 100) at "values") color: #red; 
	    }
	}
    }
}
```

We thus displayed the evolution of the age distribution using both a histogram chart (for the instantaneous distribution) and a heatmap display to key a track of the evolution over time. In the heatmap, the left Y-axis represents the time (the simulation step number); as a consequence 1 line represents the state at 1 simulation step. The x-axis represents the various ranges of the distribution (same meaning as for histograms). The right Y-axis shows the meaning of the color gradient.

<!-- SCREENSHOT NEEDED: resources/images/definingGUIExperiment/charts_heatmap_current.png — Capture the histogram and heatmap after a short run of this model. Show the age ranges, time axis and colour scale clearly. -->

### `scatter`

The scatter chart plots x and y values for each sample. For example, it can show each person's age against their weight; unlike a `series` chart, its x-axis does not represent simulation time implicitly. This example assumes the `people` species has both `age` and `weight` attributes.

Here is an example of a chart of type `scatter` on the previous model example:

```
experiment my_experiment mode: gui {
    output {
	display my_display title: "my_display" {
	    chart "Age and weight" kind: scatter {
		data "People" value: people collect {each.age, each.weight}
		    accumulate_values: true line_visible: false;
	    }
	}		
    }
}
```  

<!-- SCREENSHOT NEEDED: resources/images/definingGUIExperiment/charts_scatter_current.png — Capture the scatter example with a meaningful second variable, readable axes and enough points to show the relationship. -->

### `box_whisker`

The `box_whisker` chart represents a distribution with its mean, median, first and third quartiles, and minimum and maximum. The box spans the first to third quartiles; the whiskers show the minimum and maximum.

For example, let consider again a population of agents representing human beings with an `age` attribute (with an aging mechanism). The following model illustrates the plot of the age distribution over the population.

```
model NewModel

global {
    init {
	create people number: 100;
    }
}

species people {
    float age <- truncated_gauss(50.0, 50.0);
    reflex older {
	age <- age + 1;
    }

    reflex die when: age >= 100 or flip(age / 1000) {
	create people {
	    age <- 0.0;
	}
	do die();
	}
}

experiment my_experiment mode: gui {
    float minimum_cycle_duration <- 0.1;
    output {
	display chart_age title: "chart age" {
	    chart "age" kind: box_whisker
	    series_label_position:yaxis
	    {
		data "age"
		   value: [mean(people collect each.age),median(people collect each.age),
		   	quantile((people sort_by each.age) collect each.age,0.25),quantile((people sort_by each.age)collect each.age,0.75),
		   	min(people collect each.age),max(people collect each.age)]
		   	color: #green
			accumulate_values: true;
	    } 
	  }
    }
}
```

<!-- SCREENSHOT NEEDED: resources/images/definingGUIExperiment/charts_box_whisker_current.png — Capture this box-and-whisker example with the complete chart title and y-axis visible. Verify that the whiskers stay within the documented age bounds. -->

Note that the facet `series_label_position` (with `yaxis` value) int the `chart` statement is used to display the serie label ("age") on the y axis. With more series, we can display the labels as a legend (with the 'legend' value).

## Other charts possibilities

The `chart`, `data` and `datalist` come with a huge number of additional facets, allowing you to design advanced result display. We can mention here some of them.

### Error values

Just as a box plot, drawing error values around a value, allows the user to visually identify a value (e.g. a mean value) and the distribution of this value around it. The `y_err_values` facet of `data` can be used to show in the data plot and a range around it (e.g. the min and max value of an expression in the agent population).

In this example, the chart plots the average age and uses the population minimum and maximum as the lower and upper error-bar endpoints. Each pair in `y_err_values` is one low/high endpoint pair for a data series.
```
experiment my_experiment mode: gui {
    float minimum_cycle_duration <- 0.1;
    output {
	display my_display title: "my_display" {
		chart "my_chart" kind: series {
		data "average age" value: people mean_of each.age color: #red
                           y_err_values: [[people min_of each.age, people max_of each.age]];
	    }
	}
    }
}
```

<!-- SCREENSHOT NEEDED: resources/images/definingGUIExperiment/charts_error_current.png — Capture the average-age series and its lower/upper error-bar endpoints from this example. Keep the complete axes and legend visible, and check that the endpoints match the population minimum and maximum. -->

[//]: # (endConcept|defining_charts)
