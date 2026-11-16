# 5. Morris Sensitivity Analysis

The SIR model includes a **Morris** experiment to summarize the effects of its five input parameters on `nb_recovered`. Its report contains the mean, mean absolute value and standard deviation of the elementary effects for each parameter.

In particular, this step presents:
- The principle of the Morris method and its three indices μ, μ\* and σ
- How to declare `method morris` and configure its key facets
- How to read and interpret the report file produced by GAMA
- The computational cost of the method and how to tune it

The model file for this step can be found in:
`Tutorials/SIR Analysis/models/SIR_Morris.gaml`

---

## How Morris works

Morris is a **One-At-a-Time (OAT)** screening method. It samples `r` random starting points (trajectories) in the parameter space and, from each, changes one parameter at a time while holding all others fixed. The change in output caused by each step is called an **elementary effect**. After `r` trajectories, three summary statistics are computed for each parameter:

| Index | Meaning |
|---|---|
| **μ (mu)** | Mean of elementary effects - signed average influence. Can cancel if effects are of opposite sign across the space. |
| **μ\* (mu\_star)** | Mean of **absolute** elementary effects; summarizes their magnitude without cancellation between positive and negative effects. |
| **σ (sigma)** | Standard deviation of elementary effects. A larger spread can indicate non-linearity or interactions in the sampled parameter space. |

The μ\* and σ values can be read together as a qualitative summary for the sampled parameter space:

| μ\* | σ | Interpretation |
|---|---|---|
| High | Low  | Larger average absolute effect with relatively little variation |
| High | High | Larger average absolute effect with substantial variation |
| Low  | Low  | Smaller effects in the sampled parameter space |
| Low  | High | Effects vary across the sampled parameter space |

These summaries apply to the selected parameter ranges and model output. They do not establish that a parameter can safely be removed or fixed outside those settings.

---

## Total run count

The model sets `sample: 50`, `levels: 10` and has five parameters. With five parameters, the trajectory formula gives 50 × (5 + 1) = 300 simulation runs.

Increasing `sample` improves the robustness of the indices but scales linearly with cost. The model uses 50 trajectories; choose the sample size according to the analysis and compute budget.

---

## The `method morris` statement

The model sets `levels: 10` and `sample: 50`. Its configured output files are `../results/morris_report.txt` and `../results/morris_raw.csv`. The facets used in this experiment are:

- `outputs:` - list of global variables to use as sensitivity targets. Mandatory.
- `report:` - path to the output file. Use `.txt` for a human-readable report. Mandatory.
- `results:` - path to the raw CSV with one row per run. Optional but recommended.
- `levels:` - number of grid levels for the OAT design. The default value is 4; it must be even.
- `sample:` - number of trajectories r. More trajectories give more stable estimates.

---

## Reading the report

The configured report path is `../results/morris_report.txt`; the raw run data is written to `../results/morris_raw.csv`. Interpret μ, μ* and σ from the report produced by the model run being analyzed. The image illustrates the report format.

![Morris Report](resources/images/sirAnalysis/morris_report.png)

For each parameter, compare the absolute-effect mean μ* and the spread σ. The source experiment writes raw sampled results to `../results/morris_raw.csv`.

---

## Complete model

```gaml
model SIR_Morris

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
            status        <- "infected";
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
experiment SIR_Morris type: batch
    repeat: 1
    keep_seed: false
    until: (cycle >= 1000 or nb_infected = 0) {

    parameter "Number of agents"    var: nb_agents          min: 50  max: 500;
    parameter "Initially infected"  var: nb_infected_init   min: 1   max: 50;
    parameter "Infection rate"      var: infection_rate     min: 0.0 max: 1.0;
    parameter "Infection distance"  var: infection_distance min: 1   max: 20 unit: "m";
    parameter "Recovery time"       var: recovery_time      min: 10  max: 200 unit: "cycles";
    method morris
        outputs:  ["nb_recovered"]
        report:   "../results/morris_report.txt"
        results:  "../results/morris_raw.csv"
        levels:   10
        sample:   50;
}
```

---

## What's next?

Morris summarizes elementary effects. [Step 6](SIRAnalysis_step6) introduces **Sobol**, which estimates first-order (S1) and total-order (ST) contributions to output variance.
