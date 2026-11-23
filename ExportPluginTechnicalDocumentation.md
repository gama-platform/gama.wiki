# Export plugin: technical documentation

The current export UI supports playable model packages (`.gamx`) and editable project archives (`.gamp`). The UI handlers are in `gama.ui.export`; packaging and launch support are in `gama.export`. The links below point to the implementation in the GAMA source repository.

## Playable model package (`.gamx`)

- [`ExportModels`](https://github.com/gama-platform/gama/blob/main/gama.export/src/gama/export/ExportModels.java) discovers selected GAML files, experiments, projects, data dependencies and required plugins.
- [`SimulationPackageExporter`](https://github.com/gama-platform/gama/blob/main/gama.export/src/gama/export/SimulationPackageExporter.java) assembles the selected models, data and package metadata, and includes compatible non-standard plugin jars when requested.
- [`SimulationPackage`](https://github.com/gama-platform/gama/blob/main/gama.export/src/gama/export/SimulationPackage.java) writes and validates the portable archive.
- [`SimulationPackageLauncher`](https://github.com/gama-platform/gama/blob/main/gama.export/src/gama/export/SimulationPackageLauncher.java) prepares a package for the installed GAMA runtime. [`SimulationPackageOpening`](https://github.com/gama-platform/gama/blob/main/gama.export/src/gama/export/SimulationPackageOpening.java) opens it in the player.
- [`SimulationPackageSessions`](https://github.com/gama-platform/gama/blob/main/gama.export/src/gama/export/SimulationPackageSessions.java) manages extracted package sessions; [`SimulationArtifacts`](https://github.com/gama-platform/gama/blob/main/gama.export/src/gama/export/SimulationArtifacts.java) handles files produced by a run.

A playable model package contains model content and metadata, not a full GAMA distribution. The package manifest declares the GAMA version requirement and plugin dependencies.

## Editable project archive (`.gamp`)

- [`ProjectArchiveExporter`](https://github.com/gama-platform/gama/blob/main/gama.export/src/gama/export/ProjectArchiveExporter.java) plans and writes a project archive, optionally resolving linked resources and including required plugins.
- [`ProjectArchive`](https://github.com/gama-platform/gama/blob/main/gama.export/src/gama/export/ProjectArchive.java) reads, validates and extracts the archive.
- [`ProjectPlugins`](https://github.com/gama-platform/gama/blob/main/gama.export/src/gama/export/ProjectPlugins.java) prepares any bundled plugin dependencies for import.

The archive preserves the project for import into a workspace; it is not a playable application.

## Application bundling implementation

[`GamaZipBuilder`](https://github.com/gama-platform/gama/blob/main/gama.export/src/gama/export/GamaZipBuilder.java) and its helpers implement the application-bundling path. This path builds a configured GAMA distribution with an embedded workspace; it is separate from the `.gamx` and `.gamp` archive workflows described above.

The UI implementation is in [`gama.ui.export`](https://github.com/gama-platform/gama/tree/main/gama.ui.export/src/gama/ui/export), including the dialogs and commands for each export format. The headless packaging commands are in [`gama.headless`](https://github.com/gama-platform/gama/tree/main/gama.headless/src/gama/headless/packaging).
