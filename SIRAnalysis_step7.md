# 7. Beta^d Sensitivity Analysis

This step introduces GAMA’s `betad` batch method, which estimates differences between conditional and overall output distributions.

In particular, this step presents:
- The principle of the Beta^d method and what distinguishes it from Morris and Sobol
- How to declare `method betad` and configure its facets
- How to choose a sampling strategy for Beta^d
- How to read the report and combine results across all three methods

The model file for this step can be found in:
`Tutorials/SIR Analysis/models/SIR_Betad.gaml`

---

## How Beta^d works

Beta^d is a **distribution-based** sensitivity analysis method. In this implementation, simulation outputs are grouped by parameter value. For each group, its empirical output distribution is compared with the empirical distribution across all runs using a discretized Kuiper distance; the reported value is the average across groups. A larger value indicates a greater difference under this calculation. See the implementation reference [10.1007/s10588-021-09358-5](https://doi.org/10.1007/s10588-021-09358-5).

Because it compares output distributions, Beta^d summarizes differences that are not represented by a comparison of means alone. Interpret it alongside the model, parameter ranges, sample design and other sensitivity measures.

---

## Comparing all three methods

| Method | Summary described by this tutorial |
|---|---|
| Morris | Elementary effects for each parameter |
| Sobol | First-order and total-order output-variance indices |
| `betad` | Empirical output-distribution differences by parameter value |

These methods summarize different aspects of model output. Compare their reports in the context of the parameter ranges, sampling settings and output used for each run.

---

## Sampling strategy

The experiment sets `sampling: orthogonal`. See [Batch Experiments](BatchExperiments) for the batch experiment context.

The checked-in model sets `sample: 6`. The implementation expands the sampled plan using the `bootstrap` facet, which defaults to four when omitted. This setting changes the number of simulations; it is not described as a confidence-interval setting by the implementation.

---

## The `method betad` statement

The model sets `sample: 6`, uses `sampling: orthogonal`, and writes the report and raw data to `../results/betad_report.txt` and `../results/betad_raw.csv`. The facets used in the experiment are:

- `outputs:` - list of global variables to analyse. Mandatory.
- `sample:` - number of parameter points to draw. Mandatory.
- `sampling:` - sampling algorithm. This experiment uses `orthogonal`.
- `report:` - path to the output file. This model uses a `.txt` report.
- `results:` - optional path to the raw CSV with one row per run.
- `bootstrap:` - number of additional parameter combinations generated for each sampled point and parameter. Optional; the implementation default is 4.

```gaml
method betad
    outputs:  ["nb_recovered"]
    sample:   6
    sampling: orthogonal
    report:   "../results/betad_report.txt"
    results:  "../results/betad_raw.csv";
```

---

## Reading the report

The report file contains the output name, input parameter and estimated value:

![Beta^d report](resources/images/sirAnalysis/betad_report.png)

The report shows the output name, input parameter and estimated value. The implementation uses an empirical CDF with a discretized output range; compare results only when the sampling and model settings are understood. The image illustrates report format; use results generated from your own run for analysis.

---

## Complete model

```gaml
model SIR_Betad

global {
    int    nb_agents          <- 200  min: 50   max: 500;
    int    nb_infected_init   <- 5    min: 1    max: 50;
    float  infection_rate     <- 0.5  min: 0.0  max: 1.0;
    int    infection_distance <- 5    min: 1    max: 20;
    int    recovery_time      <- 50   min: 10   max: 200;

    int nb_susceptible <- 0;
    int nb_infected    <- 0;
    int nb_recovered   <- 0;

    init {
        create person number: nb_agents;
        ask nb_infected_init among (person as list) {
            status          <- "infected";
            infection_timer <- recovery_time;
        }
    }

    reflex update_counts {
        nb_susceptible <- person count (each.status = "susceptible");
        nb_infected    <- person count (each.status = "infected");
        nb_recovered   <- person count (each.status = "recovered");
    }

    reflex stop when: cycle >= 1000 or nb_infected = 0 {
        do die();
    }
}

species person skills: [moving] {
    string status <- "susceptible";
    int infection_timer <- 0;
    float speed <- 1.0;

    reflex move {
        do wander();
    }

    reflex infect when: status = "infected" {
        ask (person at_distance infection_distance) where (each.status = "susceptible") {
            if flip(infection_rate) {
                status          <- "infected";
                infection_timer <- recovery_time;
            }
        }
        infection_timer <- infection_timer - 1;
        if infection_timer <= 0 {
            status <- "recovered";
        }
    }

    aspect base {
        draw circle(1) at: location color:
    		(status = "infected") ? #red : ((status = "recovered") ? #blue : #green);
    }
}
experiment SIR_gui type: gui {
    parameter "Number of agents"    var: nb_agents;
    parameter "Initially infected"  var: nb_infected_init;
    parameter "Infection rate"      var: infection_rate;
    parameter "Infection distance"  var: infection_distance unit: "m";
    parameter "Recovery time"       var: recovery_time unit: "cycles";

    output {
        display "Population" type: java2D {
            species person aspect: base;
        }
        display "SIR Chart" type: 3d {
            chart "SIR dynamics" kind: series {
                data "Susceptible" value: nb_susceptible color: #green;
                data "Infected"    value: nb_infected    color: #red;
                data "Recovered"   value: nb_recovered   color: #blue;
            }
        }
        monitor "Susceptible" value: nb_susceptible;
        monitor "Infected"    value: nb_infected;
        monitor "Recovered"   value: nb_recovered;
        monitor "Cycle"       value: cycle;
    }
}
experiment SIR_Betad type: batch
    repeat:    1
    keep_seed: false
    until: (cycle >= 1000 or nb_infected = 0) {

    parameter "Number of agents"    var: nb_agents          min: 50  max: 500;
    parameter "Initially infected"  var: nb_infected_init   min: 1   max: 50;
    parameter "Infection rate"      var: infection_rate     min: 0.0 max: 1.0;
    parameter "Infection distance"  var: infection_distance min: 1   max: 20 unit: "m";
    parameter "Recovery time"       var: recovery_time      min: 10  max: 200 unit: "cycles";

    method betad
        outputs:  ["nb_recovered"]
        sample:   6
        sampling: orthogonal
        report:   "../results/betad_report.txt"
        results:  "../results/betad_raw.csv";
}
```

---

## Conclusion

This tutorial has introduced a GUI model, batch exploration and several sensitivity-analysis methods:

1. **LHS exploration** - covers the parameter space efficiently and saves raw results
2. **Stochastic analysis** - determines how many replications are needed before
   interpreting any sensitivity index
3. **Morris** - screens parameters cheaply and ranks them by μ\*
4. **Sobol** - quantifies variance contributions via S1 and ST
5. **Beta^d** - compares conditional and overall empirical output distributions by parameter value

Use the analysis methods that answer the questions relevant to the model. Review the sampling design, parameter ranges and output definitions for each method.

For further reading, refer to the [Exploration Methods](ExplorationMethods) reference page and the [Batch Experiments](BatchExperiments) documentation.
