[//]: # (startConcept|defining_charts)
# Defining Charts

Charts help visualize model results and compare values. GAML provides several kinds of charts, including histograms, pie charts, series, radar charts, heatmaps and box-and-whisker plots. Choose the kind and data that match the question you want to answer.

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

Configure a chart with facets such as `x_serie_labels` and `y_serie_labels` for axis labels, `axes` for axis colour, and additional facets for ranges, layout and style.

After declaring your chart, you have to define the data you want to display in your chart.

## Data definition

Data can be specified with:

* several [`data` statements](Statements#data) to specify each series.
* one [`datalist` statement](Statements#datalist) to give a list of series. It can be useful if the number of series is unknown, variable or too high.

Use `data` to define one series: give it a legend, set its value with the `value` facet, and optionally set facets such as `color`.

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

The `datalist` statement defines several series at once. Its `legend`, `value` and optional facets take lists, with corresponding entries describing each series. The pie chart above can therefore be written with `datalist` as follows. This excerpt belongs inside an experiment output block:

```
display my_display2 title: "my_display2" {
    chart "my_chart2" kind: pie {
    datalist legend: ["numberA", "numberB"] value: [numberA, numberB] color: [#red, #blue];
    }
}
```

Use `datalist` when the number of series can change during a simulation. In this model, it plots each `people` agent's energy; the population starts with three agents and grows to five, so the chart adds series as agents are created.

```

global {
    
    init {
        create people number: 3;
    }
    
    reflex population_growth when: length(people) < 5 {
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
				datalist legend: people collect (person: person.name) value: people collect (person: person.energy) color: people collect (person: person.color);
		    }
		}
    }
}

```

![A series chart showing the energy values of five agents with separate colours and markers.](resources/images/definingGUIExperiment/charts_datalist_current.png)

`datalist` provides you some additional facets you can use. If you want to learn more about them, [please read the documentation](Statements#datalist).

## Various types of charts

As we already said, you can display several types of graphs: the histograms, the pies, the series, the radars, heatmap...

### `pie`

The `pie` chart shows on a single pie diagram the ratio of each data series over the sum of all the series.
It has already been illustrated above.

### `series`

The `series` chart plots values over simulation steps, with time on the x-axis. The earlier pie-chart example can be displayed as a series by changing its `kind` to `series`.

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

A `histogram` chart displays values as bars. The previous example can be displayed with a `histogram` chart.

The screenshot below shows a histogram of X positions, as a separate example from the age-distribution model that follows.

![A histogram of X positions.](resources/images/definingGUIExperiment/charts_histogram.png)

Histograms can summarize a list of numeric observations. This complete model groups a small, fixed sample of ages into 10 bins between 0 and 100. `distribution_of` returns the labels and counts for those bins; `series_label_position: xaxis` displays the bin labels under the bars.

```
model AgeDistribution

global {
    list<float> ages <- [5, 15, 25, 35, 45, 55, 65, 75, 85, 95,
                         15, 25, 35, 45, 55, 65, 75, 85,
                         25, 35, 45, 55, 65, 75,
                         35, 45, 55, 65,
                         45, 55];
}

experiment AgeDistribution mode: gui {
    output {
        display "Age distribution" {
            chart "Age distribution" kind: histogram
                title_font: font("SansSerif", 26, #bold)
                tick_font: font("SansSerif", 18)
                label_font: font("SansSerif", 20)
                x_label: "Age group" y_label: "Number of observations"
                x_tick_values_visible: false
                series_label_position: xaxis {
                datalist legend: (distribution_of(ages, 10, 0, 100) at "legend")
                    value: (distribution_of(ages, 10, 0, 100) at "values")
                    color: rgb(70, 120, 170);
            }
	    }
    }
}
```

![Histogram showing a sample of ages grouped into ten labelled ranges.](resources/images/definingGUIExperiment/charts_histogram_distribution_current.png)

The `reverse_axis: true` facet reverses the X and Y axes, for example to display horizontal bars.

### `xy`

An `xy` chart plots one value against another; its x-axis is not implicitly the simulation time. It can show a phase portrait, such as prey count against predator count in a Lotka–Volterra model. This excerpt belongs inside an experiment output block:

```
display PhasePortrait  {																		 
    chart "Lotka Volterra Phase Portrait" kind: xy {
        data 'Preys/Predators' value: {first(LotkaVolterra_agent).nb_prey, first(LotkaVolterra_agent).nb_predator} color: #black ;		
    }
}
```

![Use of the xy chart in order to display the phase portrait of the Lotka-Volterra model (number of prey according to the number of predators).](resources/images/definingGUIExperiment/charts_xy.png)

### `radar`

A `radar` chart displays values around a circular axis. This example accumulates two values at each simulation step. The numbered axes show the recorded steps, and the red and blue polygons compare the two series:

```
model RadarExample

global {
    int numberA <- 2 update: numberA + 1;
    int numberB <- 4 update: numberB + 2;
}

experiment RadarExample mode: gui {
    output {
        display "Radar example" {
            chart "Accumulated values" kind: radar
                style: line background: #white axes: #black
                title_font: font("SansSerif", 26, #bold)
                tick_font: font("SansSerif", 20)
                legend_font: font("SansSerif", 18)
                y_range: {0, 12} {
                    data "numberA" value: numberA color: #red accumulate_values: true;
                    data "numberB" value: numberB color: #blue accumulate_values: true;
                }
            }
        }
    }
}
```

![A radar chart comparing two accumulated value series across three simulation steps.](resources/images/definingGUIExperiment/charts_radar_current.png)

### `heatmap`

In a heatmap, the colour of each cell represents a value. With a distribution across the x-axis, successive simulation steps form rows that show how the distribution changes over time.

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

The first display shows the age distribution as a histogram. The heatmap records that distribution at each simulation step: its rows represent steps, its x-axis represents the age ranges, and its colour scale represents the count in each range.

<!-- SCREENSHOT NEEDED: resources/images/definingGUIExperiment/charts_heatmap_current.png — Capture the histogram and heatmap after a short run of this model. Show the age ranges, time axis and colour scale clearly. -->

### `scatter`

The scatter chart plots x and y values for each sample; unlike a `series` chart, its x-axis does not represent simulation time implicitly. This complete model plots age against weight for 100 agents.

```
model AgeAndWeight

global {
    init {
        create people number: 100;
    }
}

species people {
    float age <- truncated_gauss(50.0, 50.0);
    float weight <- age * 0.5 + rnd(0.0, 25.0);
}

experiment AgeAndWeight mode: gui {
    output {
        display "Age and weight" {
            chart "Age and weight" kind: scatter x_label: "Age" y_label: "Weight" {
                data "People" value: people collect (person: {person.age, person.weight})
                    accumulate_values: false line_visible: false;
            }
        }
    }
}
```  

<!-- SCREENSHOT NEEDED: resources/images/definingGUIExperiment/charts_scatter_current.png — Capture the scatter example with a meaningful second variable, readable axes and enough points to show the relationship. -->

### `box_whisker`

The `box_whisker` chart represents a distribution with its mean, median, first and third quartiles, and minimum and maximum. The box spans the first to third quartiles; the whiskers show the minimum and maximum.

For example, this model plots the age distribution of a population as a box-and-whisker chart.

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

The `series_label_position: yaxis` facet places the series label (`age`) on the y-axis. Use `series_label_position: legend` to display series labels in a legend.

## Other charts possibilities

The `chart`, `data` and `datalist` statements provide additional facets for configuring chart layout and appearance. The examples below show a few of them.

### Error values

Error bars show a value together with a range around it. The `y_err_values` facet of `data` supplies the lower and upper endpoints for each plotted value.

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
