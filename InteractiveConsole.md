[//]: # (keyword|concept_console)
# The Interactive Console

GAMA ships a view called _Interactive console_, recognisable to its `gaml>` prompt. It evaluates GAML expressions and statements directly, which is useful to test an operator, check a value, or look up the documentation of a keyword without leaving the editor.

![The Interactive console in the Modeling perspective, highlighted below the Models view.](resources/images/runningExperiments/interactive-console-context.png)

![The Interactive console showing the signatures and documentation returned by ?distance_to.](resources/images/runningExperiments/interactive-console.png)

The view is available from **Views > Show View...**. When it is attached to a running experiment, the view header names the active simulation (`Interacting with simulation Simulation 0`); without an experiment the header identifies the platform (`Interacting with platform gama`). The view does not print the reminder of its three inputs (an expression to evaluate, `?keyword` to look up documentation, and the arrow keys to browse the history): it is given as a tooltip on the prompt line, and in the **Console help** entry of the menu of the view.

<!-- SCREENSHOT NEEDED: resources/images/platformDocumentation/views_show_view_submenu.png
     Shows: the Views menu open on "Show View..." with the submenu beside it: Console, Interactive Console, Server Console, Models, Navigation, Outline, Validation and Other... (Cmd+Shift+Q), the last entry fully visible, not clipped.
     Why: the page sends the reader along this route; the route needs a legible picture.
     How: largest scaled resolution first; open Views, then hover Show View... so the submenu is drawn, capture both columns in one crop with margins, and place the frame inside the crop.
-->

## Evaluating an expression

Type an expression after the prompt and press Enter. The expression is evaluated in the context of the experiment that is currently running, and the result is printed below the prompt:

```
gaml> 1 + 2 * 3
7
```

In a running experiment, the console has access to the agents, the species and the global variables of the model, as if the expression had been written in the model itself. When no experiment is running, the console says so and evaluates nothing:

```
gaml> 1 + 2 * 3
> No active experiment. Start an experiment before evaluating a command.
```

The `?keyword` form keeps working in that situation: the documentation is read from the compiler, not from a running agent.

## Looking up the documentation

Prefixing a keyword with `?` prints the documentation of the corresponding operator, statement, skill or facet, together with its signature and the type of the value it returns:

```
gaml> ?distance_to
|| Operators ||
== operator distance_to(point source, point target), returns float
An Euclidean distance between two points.
== operator distance_to(geometry source, geometry target), returns float
A distance between two geometries (geometries, agents or points) considering the topology of
the agent applying the operator. Returns 0.0 if the two geometries are equal or at the same location.
Returns 0.0 if one geometry contains the other (i.e. the topological distance
between overlapping geometries is 0).
```

This is the quickest way to check the exact signature of an operator. The same keywords are listed, with links to their documentation, in the [exhaustive list of GAMA keywords](Exhaustive-list-of-GAMA-Keywords).

## Browsing the history

The up and down arrow keys walk through the expressions already entered, so that a command can be recalled and modified rather than retyped.
