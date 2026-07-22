# GAML Language Reference

This page provides cross-links to all GAML constructs organized by category. For complete operator and statement documentation, see the [Statements](Statements) and [Expressions](Expressions) reference pages.

## Core Types

| Type | Documentation |
|---|---|
| `action` | [Defining Actions and Behaviors](DefiningActionsAndBehaviors) |
| `behavior` | [Defining Actions and Behaviors](DefiningActionsAndBehaviors) |
| `float` | [Data Type#float](DataTypes#float) |
| `int` | [Data Type#int](DataTypes#int) |
| `bool` | [Data Type#bool](DataTypes#bool) |
| `string` | [Data Type#string](DataTypes#string) |
| `point` | [Data Type#point](DataTypes#point) |
| `color` | [Data Type#color](DataTypes#color) |
| `list` | [Data Type#list](DataTypes#list) |
| `matrix` | [Data Type#matrix](DataTypes#matrix) |
| `map` | [Data Type#map](DataTypes#map) |
| `geometry` | [Data Type#geometry](DataTypes#geometry) |
| `type` | [Data Type#type](DataTypes#type) |
| `image` | [Data Type#image](DataTypes#image) |

## Declarations

| Keyword | Documentation |
|---|---|
| `species` | [Manipulate basic Species](ManipulateBasicSpecies) + [Defining Advanced Species](DefiningAdvancedSpecies) |
| `experiment` | [Defining GUI Experiment](DefiningGUIExperiment) |
| `model` | [Organization of a Model](ModelOrganization) |
| `global` | [Organization of a Model](ModelOrganization) |
| `action` | [Defining Actions and Behaviors](DefiningActionsAndBehaviors) |
| `behavior` | [Defining Actions and Behaviors](DefiningActionsAndBehaviors) |
| `var` / variable declaration | [Variables And Attributes](VariablesAndAttributes) |
| `let` | [Basic programming concepts in GAML](BasicProgrammingConceptsInGAML) |
| `class` | [Statements#class](Statements#class) |
| `object` | [Statements#class](Statements#object) |
| `enum` | [Literals#enum](Literals#enum) |
| `default` | [Literals#default](Literals#default) |
| `explicit` | [Statements#explicit](Statements#explicit) |
| `virtual` | [Inheritance#virtual](Inheritance#virtual) |

## Control Flow

| Keyword | Documentation |
|---|---|
| `if` | [Basic programming concepts in GAML](BasicProgrammingConceptsInGAML) |
| `else` | [Basic programming concepts in GAML](BasicProgrammingConceptsInGAML) |
| `for` | [Basic programming concepts in GAML](BasicProgrammingConceptsInGAML) |
| `while` | [Basic programming concepts in GAML](BasicProgrammingConceptsInGAML) |
| `do` | [Statements#do](Statements#do) |
| `do_rule` | [Built-in Architectures#rules](BuiltInArchitectures#rules) |
| `request` | [Statements#request](Statements#request) |
| `injection` | [Gaml Editor#injection](GamlEditor#injection) |

## Actions & Invocation

| Keyword | Documentation |
|---|---|
| `action:` (deprecated) | [Defining Actions and Behaviors](DefiningActionsAndBehaviors) — use `action:` without colon or `do` |
| `do` | [Statements#do](Statements#do) |
| `invoke` | [Statements#invoke](Statements#invoke) |

## Operators

| Operator Category | Documentation |
|---|---|
| Arithmetic | [Operators [A-C]](OperatorsAC), [Operators [D-H]](OperatorsDH) |
| Boolean | [Operators [A-C]](OperatorsAC) |
| String | [Operators [D-H]](OperatorsDH) |
| List / Container | [Expressions](Expressions) |
| Map | [Expressions](Expressions) |
| Matrix | [Expressions](Expressions) |
| Geometry | [Operators [S-Z]](OperatorsSZ) |
| Point | [Operators [S-Z]](OperatorsSZ) |
| Color | [Operators [S-Z]](OperatorsSZ) |
| Misc | see [Expressions](Expressions) |

See also [Data Types](DataTypes) for type-specific operators.

## Pattern Matching

| Operator | Documentation |
|---|---|
| `match_regex` | [Statements#match_regex](Statements#match_regex) |
| `match_any_of`, `match_one`, `match_between` | [Statements#match_any_of](Statements#match_any_of), [Statements#match_one](Statements#match_one), [Statements#match_between](Statements#match_between) |

## Output & Data

| Keyword | Documentation |
|---|---|
| `data` | [Statements#data](Statements#data) |
| `data_list` / `datalist` | [Statements#data_list](Statements#data_list) |
| `output` | [Organizing a model](OrganizingaModel) |

## Debugging & System

| Keyword | Documentation |
|---|---|
| `benchmark` | [Statements#benchmark](Statements#benchmark) |
| `abort` | [Statements#abort](Statements#abort) |

## Environment & Layout

| Keyword | Documentation |
|---|---|
| `highlight` | [Statements#highlight](Statements#highlight) |
| `layout` | [Statements#layout](Statements#layout) |
| `migrate` (deprecated) | [Statements#migrate](Statements#migrate) — use `replay` instead |
| `mesh` | [Statements#mesh](Statements#mesh) |
| `reflex` | [Built-in Architectures#reflex](BuiltInArchitectures#reflex) |
| `init` | [Statements#init](Statements#init) |

## Advanced Species

| Feature | Documentation |
|---|---|
| `grid` | [Grid Species](GridSpecies) |
| `graph` | [Graph Species](GraphSpecies) |
| `mirror` | [Mirror Species](MirrorSpecies) |
| `parent:` | [Inheritance](Inheritance) |

## File Types

| Type | Documentation |
|---|---|
| `simulation` | [Save and restore Simulations](Save-and-restore-simulations) |
| `csv` | [Defining Export files](DefiningExportFiles) |
| `image` / `picture` | [Defining Displays Generalities](DefiningDisplaysGeneralities) |

## Pseudo Variables

See [Pseudo Variables](PseudoVariables) for the full list of built-in pseudo variables (`#my`, `#agent`, `#time`, `#iteration`, etc.).

## Operators Reference

See [Expressions](Expressions) → [Operators [A-A]](OperatorsAA) through [Operators [S-Z]](OperatorsSZ).