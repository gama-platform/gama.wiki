# 6. Sobol Sensitivity Analysis

Morris told us which parameters matter and which do not. Sobol goes further by
**quantifying** exactly how much of the output variance each parameter explains - both on its own and through interactions with other parameters. It is the reference method for variance-based global sensitivity analysis.

In particular, this step presents:
- The first-order and total-order indices shown in the report
- The Saltelli sampling scheme and how to calculate the total number of runs
- How to declare `method sobol` and configure its facets
- How to read and interpret the report file produced by GAMA

The model file for this step can be found in:
`Tutorials/SIR Analysis/models/SIR_sobol.gaml`

---

## How Sobol works

Sobol is a **variance-based** global sensitivity analysis method. It decomposes the total variance of the output into contributions from each parameter and their interactions:

| Index | Meaning |
|---|---|
| **S1** | First-order index: fraction of output variance explained by Xi **alone**, ignoring all interactions. The sum of all S1 ≤ 1. |
| **ST** | Total-order index: fraction explained by Xi **including all interactions** involving Xi. The total-order estimate is expected to be at least as large as the first-order estimate; finite-sample estimates may differ. |

Three diagnostic rules:

- **ST - S1 ≈ 0** → the parameter acts independently, no significant interactions
- **ST - S1 > 0** → the parameter interacts with others; the gap quantifies the
  interaction share
- **ST ≈ 0** → the parameter can be fixed at any value without materially affecting
  output variance

---

## The Saltelli sampling scheme

Sobol uses a specific sampling design due to Saltelli (2002). Two independent base matrices **A** and **B** of shape `(sample × k)` are drawn, and k+2 derived matrices are constructed from them. This gives a total run count of:

**total runs = sample × (2k + 2)**

The model sets `sample: 20` with k = 5 parameters. Using the run-count formula shown above gives 20 × (2 × 5 + 2) = **240 runs**.

The sample size controls the number of Saltelli base samples. The model uses 20 as its configured value; select a larger value when the analysis requires it, accounting for the corresponding increase in simulation runs.

---

## Morris vs Sobol

| | Morris | Sobol |
|---|---|---|
| **Cost** | r × (k+1) | N × (2k+2) |
| **Indices** | μ, μ\*, σ | S1, ST |
| **Interactions** | Detected via σ (qualitative) | Quantified via ST |
| **Best for** | Screening - many parameters | Quantification - fewer parameters |

A Morris screening can help select parameters for a later Sobol analysis. Review the model assumptions and parameter ranges before excluding parameters.

---

## The `method sobol` statement

The model sets `sample: 20` and writes the report as CSV to `../results/sobol_report.csv`; raw run data goes to `../results/sobol_raw.csv`. The facets used in the experiment are:

- `outputs:` - list of global variables to analyse. Mandatory.
- `sample:` - N in the Saltelli scheme. Total runs = N × (2k+2). Mandatory.
- `report:` - path to the output file. This model uses a `.csv` report.
- `results:` - path to the raw CSV with one row per run. Optional but recommended.

```gaml
method sobol
    outputs: ["nb_recovered"]
    sample:  20
    report:  "../results/sobol_report.csv"
    results: "../results/sobol_raw.csv";
```

---

## Reading the report

The report uses CSV columns for the output, parameter, first-order estimate and confidence, and total-order estimate and confidence:

![Sobol report](resources/images/sirAnalysis/sobol_report.png)

The configured CSV report contains first-order and total-order estimates and confidence values for `nb_recovered` and each parameter. Interpret the values and uncertainty from a report generated with the model configuration being analyzed. The image illustrates the report format; use the output from your run for analysis.

---

## Complete model

```gaml
model SIR_Sobol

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
experiment SIR_Sobol type: batch
    repeat: 1
    keep_seed: false
    until: (cycle >= 1000 or nb_infected = 0) {

    parameter "Number of agents"    var: nb_agents          min: 50  max: 500;
    parameter "Initially infected"  var: nb_infected_init   min: 1   max: 50;
    parameter "Infection rate"      var: infection_rate     min: 0.0 max: 1.0;
    parameter "Infection distance"  var: infection_distance min: 1   max: 20 unit: "m";
    parameter "Recovery time"       var: recovery_time      min: 10  max: 200 unit: "cycles";
    method sobol
        outputs: ["nb_recovered"]
        sample:  20
        report:  "../results/sobol_report.csv"
        results: "../results/sobol_raw.csv";
}
```

---

## What's next?

[Step 7](SIRAnalysis_step7) introduces **Beta^d**, the third and final sensitivity analysis method available in GAMA. Unlike Sobol, it does not rely on variance - it measures how much fixing a parameter shifts the entire output distribution, making it complementary to both Morris and Sobol.
