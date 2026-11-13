# Batch Specific UI

An [experiment of type `batch`](BatchExperiments) runs the same model several times, once per set of parameter values, and drives those runs with an algorithm: the exploration, analysis or calibration method given in its [`method` statement](ExplorationMethods). Its interface is therefore different from that of a GUI experiment: it reports the progress of the runs rather than that of a single simulation, and the parameters view shows which values the method is free to change.

## Starting a batch

A batch does not start on its own. Running the experiment - by double-clicking its `Experiment <name> | Double-click to run` node in the [Models view](NavigatingWorkspace) - opens the simulation perspective and loads the experiment, but leaves it waiting: the status field of the toolbar reads **Batch ready. Click run to begin.** and the information bar reads `Experiment: 0 cycle elapsed`. Press **Run** (the green triangle at the left of the toolbar) to launch the first run.

The toolbar then offers, from left to right: **Run**, **Step** (one step of the current simulation), a slider for the delay between two cycles, **Reload**, **Restart** and **Close**. While the batch is running, **Run** becomes **Pause** and **Step** is greyed out; when the last run is over, **Run**, **Step** and the slider grey out as well, leaving **Reload**, **Restart** and **Close** available.

## Information bar

The black bar at the left of the toolbar is the information bar. In a batch it names the simulation currently being stepped and reports how far it has gone and for how long, for instance `Simulation 218: 16 cycles elapsed [00:00:16]`. When no simulation is running it falls back to the experiment level, `Experiment: 3 cycles elapsed`. Alongside it, the status field of the toolbar reports the progress of the batch as a whole; the regression notes shipped with the batch extension give its wording as `N simulations finished | R running | W waiting (using T threads)`.

A run is one set of parameter values, explored once or several times: the facet `repeat:` of the [batch experiment](BatchExperiments) gives the number of simulations a run is made of, and the [method](ExplorationMethods) gives the number of runs, that is, how many sets of values are visited. Two runs of three simulations each therefore produce six simulations, numbered independently of the runs they belong to.

<!-- SCREENSHOT NEEDED: the batch information bar, mid-run. Open Recipes > Define Batch Experiments > Exploration.gaml, double-click "Experiment exhaustive_exploration | Double-click to run", press Run in the toolbar of the simulation perspective, and while the bar reads "Simulation <n>: <c> cycles elapsed [<mm:ss>]" capture the whole window, then a tight crop of the bar with the buttons that follow it. The same frame must show the status field of the toolbar, so that the batch progress wording quoted above ("N simulations finished | R running | W waiting (using T threads)", from the extension's own regression notes) is confirmed on screen rather than cited. The previous capture showed a release whose bar read "Run 3 | 2/2 simulations (using 2 threads)"; 2026-11 words it differently, so the image no longer supports the text. Path: resources/images/runningExperiments/batch_Information_bar.png -->

## Parameters view

The parameters view of a batch experiment is headed with the name of the experiment it belongs to (`Parameters for experiment many_not_kept0`) and gathers its lines in collapsible sections; the two buttons at the right of the header collapse or expand all of them at once.

* **Parameters to explore** lists the parameters the method varies, that is, those declared with a set of values - the `among:` facet, or the `min:`, `max:` and `step:` facets. Each line gives the label of the parameter and the value the current simulation was launched with. A parameter declared with `init:` alone keeps the same value in every run and is not listed there; the `category:` facet of a `parameter` statement groups such parameters under a heading of the model's choosing, which is how the shipped models separate the settings of the world and of the populations from the parameters under study.
* The remaining lines describe the plan rather than the model. The batch gives the expression that ends a simulation (**Stop condition**, the one passed to `until:`). An exploration adds how its points are drawn and how many there are (**Sampling method**, **Simulation runs**, **Sampled points**) and the variables it collects (**Outputs of interest**); a calibration adds the results obtained (**Best fitness**, **Best parameter set found**, **Last parameter set tested**) and the size of the space it searches (**Parameter space**: five values for one parameter and four for the other give twenty runs), along with the knobs of the algorithm itself where it has any (**Population dimension**, **Mutation probability**, **Crossover probability**, **Max. number of generations** for the genetic algorithm).

These are the labels the batch extension of the release publishes; which of them appear depends on the method driving the batch, and a batch that has been loaded but not started shows only the parameters.

<!-- SCREENSHOT NEEDED: the two shapes of the parameters view of a batch, from one model, at native density. Open Recipes > Define Batch Experiments > Exploration.gaml, run "Experiment exhaustive_exploration", press Run, expand every section with the button at the right of the parameters header, and capture the whole window; repeat on Calibration.gaml with "Experiment Genetic" for the section that reports the optimisation facets (population dimension, mutation and crossover probabilities). Both captures must show the labels the text above quotes. Paths: resources/images/runningExperiments/batch_Parameters_pane_exhaustive.png and resources/images/runningExperiments/batch_Parameters_pane_genetic.png -->

## The experiment behind the interface

The experiment below builds on the shipped `Demos/Ants (Foraging and Sorting)/models/Ant Foraging.gaml`, whose global section declares the four variables the parameters act on. The exploration version, which visits every combination of the values, reads:

```
experiment Batch type: batch repeat: 2 keep_seed: true
              until: (food_gathered = food_placed) or (time > 400) {
   parameter 'Size of the grid:' var: gridsize init: 75 unit: 'width and height';
   parameter 'Number:' var: ants_number init: 200 unit: 'ants';
   parameter 'Evaporation:' var: evaporation_per_cycle
            among: [0.1, 0.2, 0.5, 0.8, 1.0] unit: 'rate every cycle (1.0 means 100%)';
   parameter 'Diffusion:' var: diffusion_rate
            min: 0.1 max: 1.0 step: 0.3 unit: 'rate every cycle (1.0 means 100%)';
   method exploration;
}
```

`gridsize` and `ants_number`, declared with `init:` only, keep a fixed value; `evaporation_per_cycle` and `diffusion_rate`, given a set of values, are the parameters the method explores - five and four values, hence twenty runs of two simulations each.

Replacing the last line by `method genetic maximize: food_gathered;` turns the same experiment into a calibration: the method then seeks the parameter set that maximises the food gathered, and stops when a simulation reaches `food_gathered = food_placed` or runs for more than 400 cycles. Both listings compile in 2026-11. The fitness facets `maximize:` and `minimize:` belong to the calibration methods only: an exploration method such as `exploration` refuses them.

Several batch experiments ship with the release and can be opened and run directly: `Recipes/Define Batch Experiments/Exploration.gaml` (exploration plans, from a full factorial to explicit sets and sampling by Latin hypercube, factorial or uniform), `Recipes/Define Batch Experiments/Calibration.gaml` (one experiment per strategy: particle swarm, genetic, hill climbing, tabu, reactive tabu, simulated annealing) and `Tests/Batch Tests/Batch Regression.gaml` (short experiments that check the behaviour of runs, of `until:` and of threads). All three live in the batch extension: they appear in the Models view under **Recipes** and **Tests** only while it is installed.
