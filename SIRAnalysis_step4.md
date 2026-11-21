# 4. Stochastic Analysis

Before applying any sensitivity analysis method, there is a fundamental question to answer: **how much of the variability in `nb_recovered` is due to the random seed, and how many replications are needed to produce robust results?**

The `stochanalyse` method summarizes output variability across replications for sampled parameter points. Its report can inform decisions about replication counts before interpreting later sensitivity analyses.

In particular, this step presents:
- What the `stochanalyse` method measures and how to interpret its report
- How `repeat` and `sample` interact in this context
- How to use the `permanent` block to visualise stochastic spread directly in GAMA
- How the result informs the `repeat:` value to use in subsequent batch experiments

The model file for this step can be found in:
`Tutorials/SIR Analysis/models/SIR_Stochanalysis.gaml`

---

## How `stochanalyse` works

For each sampled parameter point, the method evaluates output variability across replications. The checked-in model sets `sample: 100`, `repeat: 25` and `keep_seed: false`. The current implementation reports two measures for each output:

| Report measure | Meaning |
|---|---|
| **Coefficient of variation** | The replication count where the marginal decrease in the coefficient of variation first falls within the configured threshold. |
| **Standard error** | The replication count where the marginal decrease in standard error first falls within the configured threshold. |

For each measure, the report gives the minimum, maximum and average replication count across sampled parameter points. The thresholds are `0.05`, `0.01` and `0.001`; they set how small the marginal decrease must be relative to the minimum observed statistic before that replication count is selected. If no count meets a threshold, the largest tested replication count is reported. The model's settings request 100 parameter samples × 25 replications, for 2,500 simulation runs. These diagnostics do not select a universally appropriate `repeat` value.

---

## The `method stochanalyse` statement

The method is declared exactly like the others. The `outputs:` facet lists the global variables to analyse. The `report:` facet writes the human-readable indices to a `.txt` file. The `sample:` facet controls how many distinct parameter points are probed.

```gaml
method stochanalyse
    outputs: ["nb_recovered"]
    report:  "../results/stoch_report.txt"
    results: "../results/stoch_raw.csv"
    sampling: uniform
    sample:  100;
```

> **Note:** This model sets `sampling: uniform` explicitly. Set the `sampling:` facet to use a different sampling strategy.

---

## Reading the report

The report is written to `../results/stoch_report.txt`.

Generate the report for the sampling and replication settings used in your run, then interpret its estimates alongside those settings.

The `stoch_report.txt` file bundled with the example contains legacy critical-effect and power-test result sections. The current implementation generates result sections only for coefficient of variation and standard error, although its report header still mentions the effect-size and test settings. Rerun the experiment to generate a report with current results.

For each output and measure, the report lists the minimum, maximum and average replication count across sampled parameter points at each threshold. Interpret these values alongside the output, parameter ranges and sampling settings.

Choose the replication count based on the output, parameter ranges and thresholds relevant to the analysis. The following Morris, Sobol and Beta^d experiments define their own `repeat` settings; this tutorial does not infer one shared setting from the stochastic-analysis report.

---

## Complete model

```gaml
model SIR_Stochanalyse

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
experiment SIR_gui mode: gui {
    parameter "Number of agents"    var: nb_agents;
    parameter "Initially infected"  var: nb_infected_init;
    parameter "Infection rate"      var: infection_rate;
    parameter "Infection distance"  var: infection_distance unit: "m";
    parameter "Recovery time"       var: recovery_time unit: "cycles";

    output {
        display "Population" renderer: 2d {
            species person aspect: base;
        }
        display "SIR Chart" renderer: 2d {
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
experiment SIR_Stochanalyse mode: batch
    repeat:     25
    keep_seed:  false
    until: (cycle >= 1000 or nb_infected = 0) {

    parameter "Number of agents"    var: nb_agents          min: 50  max: 500;
    parameter "Initially infected"  var: nb_infected_init   min: 1   max: 50;
    parameter "Infection rate"      var: infection_rate     min: 0.0 max: 1.0;
    parameter "Infection distance"  var: infection_distance min: 1   max: 20 unit: "m";
    parameter "Recovery time"       var: recovery_time      min: 10  max: 200 unit: "cycles";
    method stochanalyse
        outputs: ["nb_recovered"]
        report:  "../results/stoch_report.txt"
        results: "../results/stoch_raw.csv"
        sampling: uniform
        sample:  100;
    permanent {

        display "Stochastic spread" renderer: 2d {
            chart "nb_recovered distribution across all runs" kind: histogram
                  background: #white {
                data "nb_recovered"
                    value: simulations collect each.nb_recovered
                    color: #steelblue;
            }
        }

    }
}
```

---

## What's next?

Now that we know the stochastic contribution of the model, we can move on to sensitivity analysis. [Step 5](SIRAnalysis_step5) introduces the **Morris method**, which screens parameters by their influence on `nb_recovered` at a low computational cost.
