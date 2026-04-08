# Tutorials




We propose some tutorials that are designed to allow modelers to become progressively autonomous with the GAMA platform. These tutorials cover different aspects of GAMA (Grid environment, GIS integration, 3D, multi-level modeling, equation-based models, exploration, sensitivity analysis...). It is a good idea to keep a copy of the [reference of the GAML language](GamlReference) around when undertaking one of these tutorials.

* Predator Prey
* Road Traffic
* Luneray's flu
* Incremental Model
* BDI architecture
* SIR analysis

## [Predator Prey tutorial](PredatorPrey)

![resources/images/tutorials/predator_prey.png](resources/images/tutorials/predator_prey.png)

This tutorial introduces the basic concepts of GAMA and the use of grids. It is based on the classic predator prey model (see for instance a formal definition [here](http://www.scholarpedia.org/article/Agent_based_modeling)). It is particularly adapted to beginners that want to quickly learn how to build a simple model in GAMA.



## [Road Traffic](RoadTrafficModel)

![resources/images/tutorials/road_traffic.png](resources/images/tutorials/road_traffic.png)

This tutorial introduces the use of GIS data. It is based on a mobility and daily activity model. It is particularly adapted to modelers that want to quickly learn how to integrate GIS data in their model and to use a road shapefile for the movement of their agents.

## [Luneray's flu tutorial](LuneraysFlu)

![resources/images/tutorials/Luneray.jpg](resources/images/tutorials/Luneray.jpg)


This tutorial dedicated to beginners introduces the basic concepts of GAMA and proposes a brief overview of many features.  It concerns a model of disease spreading in the small city of Luneray. In particular, it presents how to integrate GIS data and use GIS, to use a road shapefile for the movement of agents, and to define a 3D display.

## [Incremental Model](IncrementalModel)

![resources/images/tutorials/incremental_model.jpg](resources/images/tutorials/incremental_model.jpg)


This tutorial proposes is an advance version of the Luneray's tutorial. It concerns a model of disease spreading in a small city. In particular, it presents how to integrate GIS data and use GIS, to use a road shapefile for the movement of agents, to define a 3D display, to define a multi-level model and use differential equations.

## [BDI Architecture](BDIAgents)

This tutorial introduces the use of the BDI architecture (named BEN provided with the GAMA platform. It is particularly adapted for advanced users who want to integrate reasoning capabilities in theirs agents, taking into account their emotions and social relationships.

## [SIR analysis](SIRAnalysis)

<img width="1470" height="956" alt="SIR_display" src="https://github.com/user-attachments/assets/f6b3d537-912d-455c-ba65-aba8fa6c4293" />
This tutorial introduces model exploration and sensitivity analysis using a simple SIR (Susceptible-Infected-Recovered) epidemic model as a support. It is intended for users who want to go beyond single-run simulation and systematically explore the parameter space of their models. It covers how to define a batch experiment, how to choose and apply the exploration and analysis methods built into GAMA, and how to interpret their results. In particular, it presents how to use Latin Hypercube Sampling to explore the parameter space, how to run a stochastic analysis to determine the number of replications needed for robust results, how to apply the Morris method to screen and rank parameters by their influence on model outputs, how to run a Sobol variance decomposition to quantify first-order and total-order sensitivity indices, and how to use the Betad distribution-based method to detect parameters that shift the output distribution beyond what variance alone can capture. The tutorial also discusses the practical differences between methods, their computational cost, and how to combine them to build a complete picture of model sensitivity.

