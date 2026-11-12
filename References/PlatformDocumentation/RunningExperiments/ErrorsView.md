# Errors View

Whenever a runtime error, or a warning, is issued by the currently running experiment, a view called **Errors** is opened automatically. It provides, together with the error or warning itself, the contextual information needed to place it: who raised it (which agent, at which cycle) and where (which portion of the model code). As with other statuses in GAMA, errors are written in red and warnings in orange; the two colours are themselves preferences, `Text color of errors` and `Text color of warnings`, in the "Runtime errors" group of the "Execution" tab of the [preferences](Preferences).

Since an error lying in the code is likely to be raised by several agents at once, GAMA groups similar errors together, indicating which agent raised them. The header of an entry names that agent and the cycle at which the message appeared, followed by the message itself:

    1 occurence in ant_grid6356 at cycle 0:  Division by zero

Unfolding the entry lists the statements that led to it, from the failing expression down to the `init` or `step` block that reached it, each line prefixed by its depth in that path. Clicking one of these lines opens the model and highlights the corresponding statement, which is the behaviour the "Automatically open an editor and point at the faulty part of the model if an error or a warning is thrown" preference controls.

![The Errors view, unfolded, for an arithmetic error: the header names the agent and the cycle, "Division by zero" is written in red, and the list below gives the statements that led to it.](resources/images/runningExperiments/errors_view_div0.png)

One of the most common (and sometimes the most mysterious) problems is accessing an attribute of an agent that does not exist, that is, of an agent whose value is `nil`. GAMA reports it in orange, naming the attribute that could not be read:

    Cannot evaluate name as the target agent is nil

Modelers then have to check that every agent variable they read holds an agent: testing the value against `nil` before accessing its attributes is what usually makes the message disappear.

![The Errors view showing a nil access: the message is written in orange, as a warning, and names the attribute that could not be evaluated.](resources/images/runningExperiments/errors_view_nilagent.png)
