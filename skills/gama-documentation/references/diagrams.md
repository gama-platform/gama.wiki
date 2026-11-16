# Diagrams

## Choose a representation

Use inline Mermaid for simple diagrams whose meaning is mainly relationships, sequence, decisions or flow. Keeping the source in the page makes it easy to review and revise with the surrounding explanation. [GitHub renders Mermaid in wiki pages](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) from fenced code blocks.

Use screenshots for evidence of the running interface, and use an image or another format for maps, detailed scientific figures, or visuals that Mermaid cannot express clearly. Do not turn interface screenshots into diagrams or replace a complex figure with a dense Mermaid block.

Choose the Mermaid diagram type that matches the relationship being explained, such as `flowchart` for a process or `sequenceDiagram` for interactions over time. Keep each diagram focused on one concept, label nodes in user-facing language, and put technical detail in the surrounding prose rather than making the diagram crowded. Add a short sentence before or after it describing what the reader should notice.

## Shared Mermaid appearance

Keep the same visual language across pages. For custom-colored diagrams, copy the following Mermaid frontmatter unchanged. It sets the shared GAMA palette for flowcharts and sequence diagrams. Do not create page-specific palettes or decorative styles. Mermaid supports this frontmatter configuration with the `base` theme; see [Mermaid theme configuration](https://mermaid.js.org/config/theming.html).

```mermaid
---
config:
  theme: base
  themeVariables:
    primaryColor: "#eaf2f8"
    primaryTextColor: "#203040"
    primaryBorderColor: "#557b9d"
    lineColor: "#52616b"
    secondaryColor: "#edf3ea"
    tertiaryColor: "#fff4dc"
    actorBkg: "#eaf2f8"
    actorBorder: "#557b9d"
    actorTextColor: "#203040"
    actorLineColor: "#557b9d"
    signalColor: "#52616b"
    signalTextColor: "#203040"
    activationBkgColor: "#edf3ea"
    activationBorderColor: "#70805a"
---
flowchart LR
  model["Model"] --> experiment["Experiment"]
  experiment --> simulation["Simulation"]
```

Use the renderer's default appearance when the shared configuration is unsupported. Avoid local configuration that overrides the shared theme. Use Mermaid's frontmatter configuration rather than deprecated directives when custom settings are needed.

## Render and review

Check new or materially changed diagrams in the target GitHub wiki renderer. Confirm that the syntax renders, labels remain legible, connections communicate the intended direction, and the diagram fits the page at normal reading width. Check light and dark appearance if both are available. If parsing fails, verify the renderer's Mermaid version and supported syntax before changing the diagram or introducing a workaround. GitHub's diagram documentation describes an `info` diagram for checking the Mermaid version. Leave rendering unresolved when the target renderer cannot be checked.
