# Calling R from a GAMA model

The experimental RJava extension connects GAML to R through the `rJava` package and JRI. The extension and its example models are available in the [`gama.experimental` repository](https://github.com/gama-platform/gama.experimental/tree/GAMA_2024-06/gama.experimental.rjava). Check the extension's compatibility with the GAMA version in use before installing it; its current source is maintained on the `GAMA_2024-06` branch.

## Requirements and configuration

You need an R installation, the `rJava` package installed in that R environment, and the RJava extension installed in GAMA. In R, install and check the package with:

```r
install.packages("rJava")
library(rJava)
```

Before starting GAMA, configure the environment variable `R_HOME` to point to the R installation. Add a Java VM argument `-Djava.library.path=<JRI-directory>` to the GAMA launch configuration, where `<JRI-directory>` is the directory containing the native JRI library installed with `rJava`. The extension checks that `R_HOME` is set and that Java's library path includes the JRI directory. Restart GAMA after changing the environment or VM arguments.

For installing extensions, see [Installing Plugins](InstallingPlugins). The RJava connector is part of the experimental extensions; the available build and its compatibility depend on the GAMA version and extension repository you use.

## Start R and evaluate expressions

Declare the `RSkill` on the agent that will use R, then call `startR` before evaluating commands. `R_eval` evaluates R code and converts supported results back to GAMA values. Calls share the same R session, so variables created by one call remain available to later calls.

```gaml
model r_example

global skills: [RSkill] {
    init {
        do startR;
        write R_eval("x <- 1");
        write R_eval("x + 1");
    }
}

experiment main type: gui {}
```

The extension also provides `R_eval_script` to source a script file, `to_R_data` to convert GAMA values for R, and `to_R_dataframe` to convert a species population to an R data frame. See the extension's [example models](https://github.com/gama-platform/gama.experimental/tree/GAMA_2024-06/gama.experimental.rjava/models) for complete examples.

The current `RSkill` implementation uses GAMA's graphical console for R output. Headless use is not documented by the extension source.
