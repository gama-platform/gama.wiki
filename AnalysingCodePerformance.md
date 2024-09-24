[//]: # (keyword|concept_optimization)

# Analysing code performance

## The different ways to get elapsed time in gaml
Analysing a model or a piece of code's performance always comes down to 

* duration
* gama.machine_time
* benchmark

## How to proceed in practice

### Having an overview of the model's execution time step by step

When you want to optimise a model but don't know where to start, a good (and easy to implement) starting point is to check at the global shape of execution time during your simulation.
For that we are going to record each step's duration and plot it to get an idea of what's going on during the execution.

To do so, simply add this reflex into your global block:
```gama
reflex save_step_duration when: cycle>0 {
	save [cycle, duration] to:"durations.csv" format:"csv" rewrite:false;
}
```

This way you will have every step duration saved in a csv file that you can analyse later on.
Once you have the csv file you can open it in your favourite spreadsheet to visualise it. From there, there are a few possibilities:
1. The durations are always pretty much the same, no big variation
2. The durations globally increase during the whole simulation
3. The durations have a baseline but sometimes there are steps that are significantly longer than that baseline
4. The durations are chaotic, once low then high, there's no real baseline

Each of these cases call for a different approach

#### Stable duration throughout the simulation
Congratulation, your model is already stable which means it is probably already well thought! Now it may be harder for you as there are no real clue as to what to improve first, but the good news is that probably any improvement anywhere in the code will reflect in the global model's execution time. See the section about [the things to look for](WhatToPayTheMostAttentionTo) that often cost a lot of execution time.


## What To Pay The Most Attention To
1. all kind of container operation
2. ask statements
3. reading and writing files
4. network code
5. displays
6. optimisations



