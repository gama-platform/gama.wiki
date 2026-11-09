# Developing Extensions

GAML can be extended without modifying GAMA itself: new skills, statements, operators, types, species, control architectures, file types, displays... are written in Java, in an Eclipse/OSGi **plugin**, and loaded by GAMA at startup. Two mechanisms work together:

1. **The plugin** declares that it contributes to GAML through the `gaml.extension` extension point (in its
   `plugin.xml`) and depends on `gama.core` (which re-exports `gama.api`, `gama.annotations` and
   `gama.processor`). See [Developing Plugins](Developing-Plugins).
2. **Java annotations** (package `gama.annotations`) mark the classes and methods that implement GAML
   elements. At compile time, the annotation processor (`gama.processor`) reads them and generates, in the
   `gaml/` folder of the plugin, a class `gaml.additions.<shortcut>.GamlAdditions` that registers these
   elements, their documentation and their tests. At startup, GAMA loads the `GamlAdditions` of every plugin
   declaring `gaml.extension`. The generated code must never be edited: it is regenerated at each build.

```mermaid
flowchart LR
    A["Java classes annotated with<br/>@skill, @symbol, @operator..."] -->|"compiled with<br/>gama.processor (APT)"| B["gaml/gaml/additions/&lt;shortcut&gt;/<br/>GamlAdditions.java"]
    B -->|"plugin declares<br/>gaml.extension"| C["GAMA at startup<br/>(GamaBundleLoader)"]
    C --> D["New keywords available<br/>in the GAML editor and at runtime"]
```

## Prerequisites

You need the development environment described in [Installing the development version](InstallingDevVersion), including the [GAMA Developer Tools](https://github.com/gama-platform/gama.devtools/blob/main/gama.ui.devtools/README.md). Code written for GAMA 2025 or earlier must be migrated (new annotation packages, `gama.api` module...): see the
[GAMA 2026 migration guide](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md).

## Creating artefacts with the developer tools

The **GAMA > Create GAMA artefacts** menu (also in *File > New > Other... > GAMA Development*) provides wizards that generate correct, documented skeletons:

| Wizard | Creates |
|---|---|
| **New GAMA Plugin** | A plugin with the annotation processor configured, `gaml.extension` declared, Maven `pom.xml`, model folders, an optional example operator and its test model, and optionally its registration in the GAMA build. |
| **New GAMA Skill** | A `Skill` subclass with one attribute (getter/setter) and one action. |
| **New GAMA Operator** | A class with documented, tested `@operator` methods. |
| **New GAMA Action** | A skill defining a single action, to use as is or to merge into an existing skill. |
| **New GAMA Type** | A GAML type and the Java class of its values. |
| **New GAML Test Model** | A GAML model with a `test` experiment. |

<!-- SCREENSHOT NEEDED: resources/images/developingGAMA/developingextensions-create-artefacts-menu.png Shows: the Eclipse menu bar with GAMA > Create GAMA artefacts expanded, listing the six wizards (New GAMA Plugin, Skill, Operator, Action, Type, GAML Test Model)
When added, replace this comment with: <!-- SCREENSHOT NEEDED: resources/images/developingGAMA/developingextensions-create-artefacts-menu.png  Shows: TODO describe what this screenshot must show  When added, replace this comment with: ![The Create GAMA artefacts menu](resources/images/developingGAMA/developingextensions-create-artefacts-menu.png) --> -->

The class wizards ask for the target GAMA plugin, the package, the class name and the GAML name. Other useful commands while developing an extension:

- **GAMA > Search GAML keyword...** (`Ctrl/Cmd+Shift+Alt+K`) finds the Java code implementing a GAML keyword:
  the best way to find real examples in the GAMA sources.
- **GAMA > Clean GAMA plugins** (`Cmd+B` on macOS, `Ctrl+B` elsewhere) repairs the plugin configurations,
  deletes and regenerates the `gaml/` folders and rebuilds the workspace.
- **GAMA > Report > Missing annotations** lists undocumented elements and untested operators. The
  corresponding processor warnings have quick fixes (`Ctrl/Cmd+1`) adding `@doc` or `@test` skeletons.

## Extension mechanisms

| What | Java element | Main annotations | Page |
|---|---|---|---|
| Plugin | OSGi bundle declaring `gaml.extension` |  -  | [Developing Plugins](Developing-Plugins) |
| Skill (attributes and actions added to species with `skills: [...]`) | Subclass of `gama.api.kernel.skill.Skill` | `@skill`, `@vars`/`@variable`, `@getter`, `@setter`, `@action`/`@arg` | [Developing Skills](DevelopingSkills) |
| Statement | Subclass of `gama.api.gaml.statements.AbstractStatement` (or `AbstractStatementSequence`) | `@symbol`, `@inside`, `@facets`/`@facet`, `@validator` | [Developing Statements](DevelopingStatements) |
| Operator | `static` Java method | `@operator`, `@test`, `@no_test` | [Developing Operators](DevelopingOperators) |
| Type | GAML type class and value class | `@type` | [Developing Types](DevelopingTypes) |
| Built-in species | Agent class | `@species`, `@vars` | [Developing Species](DevelopingSpecies) |
| Control architecture | Subclass of `gama.api.kernel.skill.AbstractArchitecture` (itself a skill) | `@skill` | [Developing Control Architectures](DevelopingControlArchitectures) |
| Non-agent class | Class implementing `IObject` | `@gaml_class` | [Migration guide](https://github.com/gama-platform/gama/blob/main/MIGRATION_GUIDE_2026.md#java-backed-built-in-classes) |
| File type, display, experiment type, constants, listeners | Various | `@file`, `@display`, `@experiment`, `@constant`, `@listener` | [Index of annotations](DevelopingIndexAnnotations) |

Every GAML element should be documented with `@doc` (and operators tested with `@example`/`@test`): this documentation is shown in the GAML editor and used to generate the [reference documentation](Documentation). All annotations are described in the [Index of annotations](DevelopingIndexAnnotations).

Some extensions do not use annotations but Eclipse extension points declared by `gama.api`, for instance
`gama.display` (display surfaces), `gama.create`, `gama.save` and `gama.draw` (delegates of the `create`,
`save` and `draw` statements), `gama.event_layer`, `gama.experiment`, `gama.constants`, `gama.metadata` and
`gama.server_command` (gama-server commands). Look at their schemas in `gama.api/schema/` and at their uses in the GAMA plugins.

## Pages of this section

1. [Developing Plugins](Developing-Plugins)
2. [Developing Skills](DevelopingSkills)
3. [Developing Statements](DevelopingStatements)
4. [Developing Operators](DevelopingOperators)
5. [Developing Types](DevelopingTypes)
6. [Developing Species](DevelopingSpecies)
7. [Developing Control Architectures](DevelopingControlArchitectures)
8. [IScope](DevelopingIScope)
9. [Index of annotations](DevelopingIndexAnnotations)
