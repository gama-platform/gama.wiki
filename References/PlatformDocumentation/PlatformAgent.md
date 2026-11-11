# The `platform` agent (`gama`)

GAMA runs exactly one agent of the built-in species `platform`, whose instance is named `gama`. It
represents the running platform itself rather than a simulated world: the [interactive
console](InteractiveConsole) says so when no experiment is running, by announcing `Interacting with
platform gama`. Its role in models is to give GAML code access to the preferences of the platform and
to forward messages to the clients of the [headless server](HeadlessServer).

## Preferences as variables of the species

Every preference that is declared *accessible from GAML* becomes an attribute of the `platform`
species, under its own key (`pref_...`). Such an attribute can be read and written from GAML:

```gaml
write gama.pref_parallel_simulations;
gama.pref_parallel_simulations <- false;
```

Two consequences are worth knowing when a page of this documentation shows such an assignment:

* Only preferences declared with the `inGaml` flag are exposed; the key of a preference is given by
  the contextual menu of its line in the [preference view](Preferences), and a key that is not
  exposed there simply does not exist as a variable.
* Both forms (`gama.pref_...` and `platform.pref_...`) designate the same attribute of the same
  agent. Assigning it changes the value used by the running platform; a value can also be imposed
  from outside, at launch, since a JVM system property of the same name takes precedence over every
  other source (see [Using GAMA flags](UsingGamaFlags)).

## The only action of the species

`platform` declares a single action, `send`, which takes one mandatory argument (`message`) and
forwards its value to the clients connected to the headless server as a simulation output. It is meant
for the remote drivers of a simulation (the Python and TypeScript clients), not for communication
between agents. The signature shown by `?send` in the console is the reference for how to call it.

## What is not part of GAML

The names `get_preferences`, `set_preference`, `validate`, `load`, `reload`, `play`, `pause`, `step`,
`stepBack`, `describe`, `upload` and `download` are **commands of the headless server**, sent over a
socket by an external client, and are not callable from a model or from the console. They are listed
and described in [HeadlessServer](HeadlessServer); the vocabulary itself is declared in
`gama.api/src/gama/api/utils/server/ISocketCommand.java`.

Similarly, the console does not become a platform shell: without an active experiment it still answers
`?keyword` requests (the documentation comes from the compiler), but evaluating an expression replies
that no experiment is running.
