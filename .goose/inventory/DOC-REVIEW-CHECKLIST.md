# Checklist de revue de la documentation GAMA

Cette checklist suit l’état des pages du wiki et les points restant à traiter. Elle ne consigne pas les actions réalisées ni les détails d’une session.

## Critères de revue

- Évaluer les explications, les exemples, les liens, les illustrations et la navigation du point de vue d’un utilisateur ordinaire.
- Vérifier les affirmations pour la version visée à partir du code ou de l’application GAMA. Signaler comme non résolu tout point qui ne peut pas être établi.
- Mettre à jour les illustrations et les liens de la page lorsqu’une explication change. Modifier les sources, pas les fichiers générés.
- Utiliser les outils de documentation portables décrits dans le skill du dépôt. Les contrôles automatiques signalent des problèmes structurels, ils ne valident pas l’exactitude du contenu.
- Garder dans les statuts uniquement l’état actuel et le travail restant. Regrouper les changements en lots cohérents pour les commits.

## Légende

- `page` : page modifiable ; `generee` : modifier la source ou le générateur ; `meta` : index ou page de navigation ; `interne` : fichier d’instructions du dépôt, hors documentation publique.
- `imgs` : nombre d’images référencées ; `manq` : marqueurs `SCREENSHOT NEEDED` ; `chemins` : mentions de chemins de modèles à vérifier.
- `statut` : `a faire`, `partiel`, `fait` ou `hors périmètre`.

| # | page | type | imgs | manq | chemins | traces perimees | statut |
|---|---|---|---|---|---|---|---|
| | **References** | | | | | | |
| 1 | `References/Extension.md` | generee | 0 | 0 | 0 | le générateur source écrit des liens plats; sortie à régénérer | partiel |
| 2 | `References/ExtensionBDI.md` | page | 0 | 0 | 0 | - | fait |
| 3 | `References/ExtensionSound.md` | page | 0 | 0 | 0 | - | fait |
| 4 | `References/ExtensionStats.md` | page | 0 | 0 | 0 | - | fait |
| 5 | `References/GAMLReferences/BuiltInArchitectures.md` | generee | 0 | 0 | 0 | - | fait |
| 6 | `References/GAMLReferences/BuiltInFIPA.md` | generee | 0 | 0 | 0 | - | a faire |
| 7 | `References/GAMLReferences/BuiltInSkills.md` | generee | 0 | 0 | 0 | - | fait |
| 8 | `References/GAMLReferences/BuiltInSpecies.md` | generee | 0 | 0 | 0 | - | fait |
| 9 | `References/GAMLReferences/DataTypes.md` | page | 0 | 0 | 0 | Verify Mermaid rendering on the published GitHub wiki | partiel |
| 10 | `References/GAMLReferences/Expressions.md` | page | 0 | 0 | 0 | - | fait |
| 11 | `References/GAMLReferences/FileTypes.md` | generee | 0 | 0 | 0 | - | a faire |
| 12 | `References/GAMLReferences/Literals.md` | page | 0 | 0 | 0 | - | fait |
| 13 | `References/GAMLReferences/Operators.md` | generee | 0 | 0 | 0 | Generator wording corrected on source branch; regenerated operator output remains pending because the extension `target/docGAMA.xml` inputs are unavailable. | partiel |
| 14 | `References/GAMLReferences/OperatorsSplitted.md` | generee | 0 | 0 | 0 | - | a faire |
| 15 | `References/GAMLReferences/PseudoVariables.md` | page | 0 | 0 | 0 | - | fait |
| 16 | `References/GAMLReferences/Statements.md` | generee | 0 | 0 | 0 | - | a faire |
| 17 | `References/GAMLReferences/UnitsAndConstants.md` | generee | 0 | 0 | 0 | - | a faire |
| 18 | `References/GAMLReferences/UnitsAndConstantsPDF.md` | generee | 0 | 0 | 0 | linked from the GAML references sidebar as the complete list | fait |
| 19 | `References/GAMLReferences/VariablesAndAttributes.md` | page | 0 | 0 | 0 | - | fait |
| 20 | `References/GamlReference.md` | page | 0 | 0 | 0 | - | fait |
| 21 | `References/PlatformDocumentation.md` | page | 0 | 0 | 0 | - | fait |
| 22 | `References/PlatformDocumentation/EditingModels.md` | page | 0 | 0 | 0 | Models Library; Plugin models | fait |
| 23 | `References/PlatformDocumentation/EditingModels/GamlEditorGeneralities.md` | page | 16 | 0 | 0 | current GAMA 2026-11 captures reviewed against the editor, model/file wizards, validation state and local history examples | fait |
| 24 | `References/PlatformDocumentation/EditingModels/GamlEditorToolbar.md` | page | 5 | 0 | 0 | current GAMA 2026-11 captures reviewed against search, presentation, outline/minimap, context-menu and edition examples | fait |
| 25 | `References/PlatformDocumentation/EditingModels/ValidationOfModels.md` | page | 5 | 0 | 0 | - | fait |
| 26 | `References/PlatformDocumentation/InstallationAndLaunching.md` | page | 0 | 0 | 0 | - | fait |
| 27 | `References/PlatformDocumentation/InstallationAndLaunching/Installation.md` | page | 4 | 0 | 0 | Windows installer flow is illustrated; SmartScreen, Linux installation and macOS security cases are covered in text | fait |
| 28 | `References/PlatformDocumentation/InstallationAndLaunching/InstallingPlugins.md` | page | 5 | 0 | 0 | - | partiel |
| 29 | `References/PlatformDocumentation/InstallationAndLaunching/Launching.md` | page | 3 | 0 | 0 | launcher archives | partiel |
| 30 | `References/PlatformDocumentation/InstallationAndLaunching/Troubleshooting.md` | page | 4 | 0 | 0 | - | partiel |
| 31 | `References/PlatformDocumentation/InstallationAndLaunching/Updating.md` | page | 2 | 0 | 0 | release-matching site selection remains unverified because the current update-site index has no 2026-11 folder | partiel |
| 32 | `References/PlatformDocumentation/PlatformAgent.md` | page | 0 | 0 | 0 | - | fait |
| 33 | `References/PlatformDocumentation/Preferences.md` | page | 9 | 0 | 0 | Current preference captures reviewed; platform-specific route documented in text | fait |
| 34 | `References/PlatformDocumentation/RunningExperiments.md` | page | 0 | 0 | 0 | - | fait |
| 35 | `References/PlatformDocumentation/RunningExperiments/BatchSpecific.md` | page | 4 | 0 | 0 | - | fait |
| 36 | `References/PlatformDocumentation/RunningExperiments/Displays.md` | page | 4 | 0 | 0 | - | fait |
| 37 | `References/PlatformDocumentation/RunningExperiments/ErrorsView.md` | page | 2 | 0 | 0 | Division-by-zero and nil-agent reports are shown beside their selected source statements in the current interface | fait |
| 38 | `References/PlatformDocumentation/RunningExperiments/ExperimentsUserInterface.md` | page | 2 | 0 | 0 | - | fait |
| 39 | `References/PlatformDocumentation/RunningExperiments/InspectorsAndMonitors.md` | page | 10 | 0 | 0 | Tutorials/Predator Prey Tutorial, Demos/Multi-Level Usage | fait |
| 40 | `References/PlatformDocumentation/RunningExperiments/LaunchingExperiments.md` | page | 3 | 0 | 0 | - | fait |
| 41 | `References/PlatformDocumentation/RunningExperiments/MenusAndCommands.md` | page | 9 | 0 | 0 | gama.ui.experiment | fait |
| 42 | `References/PlatformDocumentation/RunningExperiments/ParametersView.md` | page | 2 | 0 | 0 | - | fait |
| 43 | `References/PlatformDocumentation/WorkspaceProjectsAndModels.md` | page | 0 | 0 | 0 | - | fait |
| 44 | `References/PlatformDocumentation/WorkspaceProjectsAndModels/ChangingWorkspace.md` | page | 3 | 0 | 0 | - | partiel |
| 45 | `References/PlatformDocumentation/WorkspaceProjectsAndModels/ImportingModels.md` | page | 4 | 0 | 0 | - | partiel |
| 46 | `References/PlatformDocumentation/WorkspaceProjectsAndModels/NavigatingWorkspace.md` | page | 13 | 0 | 0 | external refresh and project categories; Uses behavior and mixed valid/invalid resource example illustrated from the current Navigator | partiel |
| 47 | `References/PluginDocumentation/Extension_gama.extension.dxf.md` | generee | 0 | 0 | 0 | - | a faire |
| | **Tutorials** | | | | | | |
| 48 | `Tutorials/LearnGAMLStepByStep.md` | page | 0 | 0 | 0 | - | fait |
| 49 | `Tutorials/LearnGAMLStepByStep/ClassDefinition.md` | page | 0 | 0 | 0 | - | fait |
| 50 | `Tutorials/LearnGAMLStepByStep/ClassDefinition_step1.md` | page | 0 | 0 | 0 | - | fait |
| 51 | `Tutorials/LearnGAMLStepByStep/ClassDefinition_step2.md` | page | 0 | 0 | 0 | - | fait |
| 52 | `Tutorials/LearnGAMLStepByStep/ClassDefinition_step3.md` | page | 0 | 0 | 0 | - | fait |
| 53 | `Tutorials/LearnGAMLStepByStep/ClassDefinition_step4.md` | page | 0 | 0 | 0 | - | fait |
| 54 | `Tutorials/LearnGAMLStepByStep/ClassDefinition_step5.md` | page | 0 | 0 | 0 | - | fait |
| 55 | `Tutorials/LearnGAMLStepByStep/DefiningAdvancedSpecies.md` | page | 0 | 0 | 0 | - | fait |
| 56 | `Tutorials/LearnGAMLStepByStep/DefiningAdvancedSpecies/GraphSpecies.md` | page | 4 | 0 | 0 | - | fait |
| 57 | `Tutorials/LearnGAMLStepByStep/DefiningAdvancedSpecies/GridSpecies.md` | page | 2 | 0 | 0 | - | partiel |
| 58 | `Tutorials/LearnGAMLStepByStep/DefiningAdvancedSpecies/MirrorSpecies.md` | page | 1 | 0 | 0 | - | fait |
| 59 | `Tutorials/LearnGAMLStepByStep/DefiningAdvancedSpecies/MultiLevelArchitecture.md` | page | 0 | 0 | 0 | - | partiel |
| 60 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment.md` | page | 0 | 0 | 0 | - | fait |
| 61 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/Defining3DDisplays.md` | page | 8 | 0 | 0 | - | partiel |
| 62 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/DefiningCharts.md` | page | 9 | 0 | 0 | - | fait |
| 63 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/DefiningDisplaysGeneralities.md` | page | 3 | 0 | 0 | - | partiel |
| 64 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/DefiningExportFiles.md` | page | 0 | 0 | 0 | - | partiel |
| 65 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/DefiningMonitorsAndInspectors.md` | page | 0 | 0 | 0 | - | partiel |
| 66 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/DefiningParameters.md` | page | 2 | 0 | 0 | - | partiel |
| 67 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/DefiningUserInteraction.md` | page | 2 | 0 | 0 | - | partiel |
| 68 | `Tutorials/LearnGAMLStepByStep/ExploringModels.md` | page | 0 | 0 | 0 | - | fait |
| 69 | `Tutorials/LearnGAMLStepByStep/ExploringModels/BatchExperiments.md` | page | 1 | 0 | 0 | - | partiel |
| 70 | `Tutorials/LearnGAMLStepByStep/ExploringModels/ExplorationMethods.md` | page | 0 | 0 | 0 | Analysis and optimization facets checked against Java; Hill Climbing's fitness updates and stopping behavior match its source implementation. Runtime results remain unverified. | partiel |
| 71 | `Tutorials/LearnGAMLStepByStep/ExploringModels/RunSeveralSimulations.md` | page | 1 | 0 | 0 | - | fait |
| 72 | `Tutorials/LearnGAMLStepByStep/Introduction.md` | page | 0 | 0 | 0 | - | partiel |
| 73 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies.md` | page | 0 | 0 | 0 | - | fait |
| 74 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies/AttachingSkills.md` | page | 1 | 0 | 0 | - | fait |
| 75 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies/DefiningActionsAndBehaviors.md` | page | 1 | 0 | 0 | - | partiel |
| 76 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies/GlobalSpecies.md` | page | 1 | 0 | 0 | - | fait |
| 77 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies/Inheritance.md` | page | 0 | 0 | 0 | - | fait |
| 78 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies/InteractionBetweenAgents.md` | page | 1 | 0 | 0 | - | partiel |
| 79 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies/RegularSpecies.md` | page | 0 | 0 | 0 | - | fait |
| 80 | `Tutorials/LearnGAMLStepByStep/MultiParadigmModeling.md` | page | 1 | 0 | 0 | Modeling/ | fait |
| 81 | `Tutorials/LearnGAMLStepByStep/MultiParadigmModeling/ControlArchitecture.md` | page | 0 | 0 | 0 | - | partiel |
| 82 | `Tutorials/LearnGAMLStepByStep/OptimizingModels/OptimizingModels.md` | page | 5 | 0 | 0 | Models library | partiel |
| 83 | `Tutorials/LearnGAMLStepByStep/OptimizingModels/RuntimeConcepts.md` | page | 0 | 0 | 0 | - | fait |
| 84 | `Tutorials/LearnGAMLStepByStep/OptimizingModelsSection.md` | page | 0 | 0 | 0 | - | fait |
| 85 | `Tutorials/LearnGAMLStepByStep/StartWithGAML.md` | page | 0 | 0 | 0 | - | fait |
| 86 | `Tutorials/LearnGAMLStepByStep/StartWithGAML/BasicProgrammingConceptsInGAML.md` | page | 0 | 0 | 0 | - | fait |
| 87 | `Tutorials/LearnGAMLStepByStep/StartWithGAML/ModelOrganization.md` | page | 0 | 0 | 0 | - | fait |
| 88 | `Tutorials/Recipes.md` | page | 0 | 0 | 0 | - | fait |
| 89 | `Tutorials/Recipes/Comodel.md` | page | 3 | 2 | 0 | flood-evacuation result current; the urban-traffic example compiles but fails at runtime because its child `Traffic.transform` action has no current simulation | partiel |
| 90 | `Tutorials/Recipes/Diffusion.md` | page | 16 | 0 | 0 | Diffusion text checked against source; the wind example has a current, readable 2D result capture | fait |
| 91 | `Tutorials/Recipes/GamAnalyzer.md` | page | 0 | 0 | 0 | - | fait |
| 92 | `Tutorials/Recipes/ManipulateDates.md` | page | 0 | 0 | 0 | - | fait |
| 93 | `Tutorials/Recipes/ManipulateLight.md` | page | 7 | 0 | 0 | - | fait |
| 94 | `Tutorials/Recipes/ManipulateOSMDatas.md` | page | 14 | 0 | 0 | OpenStreetMap, QGIS workflow and final GAMA result illustrations reviewed and current | fait |
| 95 | `Tutorials/Recipes/Using-BEN-simple-bdi.md` | page | 1 | 0 | 0 | - | partiel |
| 96 | `Tutorials/Recipes/UsingDatabase.md` | page | 0 | 0 | 0 | SQLSkill and AgentDB signatures, lifecycle, SQLite paths, and PostGIS/MySQL query-to-agent examples checked against Java and shipped models; PostgreSQL map example uses current GAML `::` pair syntax. SQLite runtime execution remains unverified. | partiel |
| 97 | `Tutorials/Recipes/UsingDataframes.md` | page | 0 | 0 | 0 | - | fait |
| 98 | `Tutorials/Recipes/UsingDrivingSkill.md` | page | 1 | 0 | 0 | - | fait |
| 99 | `Tutorials/Recipes/UsingFIPAACL.md` | page | 0 | 0 | 0 | Plugin models | fait |
| 100 | `Tutorials/Recipes/UsingNetwork.md` | page | 0 | 0 | 0 | Plugin models | fait |
| 101 | `Tutorials/Recipes/Using_Git.md` | page | 0 | 0 | 0 | - | fait |
| 102 | `Tutorials/Tutorials.md` | page | 0 | 0 | 0 | - | fait |
| 103 | `Tutorials/Tutorials/BDIAgents.md` | page | 0 | 0 | 0 | - | fait |
| 104 | `Tutorials/Tutorials/BDIAgents/BDIAgents_step1.md` | page | 0 | 0 | 0 | - | fait |
| 105 | `Tutorials/Tutorials/BDIAgents/BDIAgents_step2.md` | page | 0 | 0 | 0 | - | partiel |
| 106 | `Tutorials/Tutorials/BDIAgents/BDIAgents_step3.md` | page | 0 | 0 | 0 | - | fait |
| 107 | `Tutorials/Tutorials/BDIAgents/BDIAgents_step4.md` | page | 0 | 0 | 0 | - | fait |
| 108 | `Tutorials/Tutorials/BDIAgents/BDIAgents_step5.md` | page | 0 | 0 | 0 | - | fait |
| 109 | `Tutorials/Tutorials/ForagerRL.md` | page | 1 | 0 | 0 | - | fait |
| 110 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step1.md` | page | 0 | 0 | 0 | - | partiel |
| 111 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step10.md` | page | 0 | 0 | 0 | PPO loss marked as mathematical pseudocode; missing agent, buffer and constrained-action implementation remain explicit; training execution unverified. | partiel |
| 112 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step11.md` | page | 0 | 0 | 0 | Evaluation dependencies identified as external to the page; Forager PPO execution unverified. | partiel |
| 113 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step12.md` | page | 0 | 0 | 0 | Parallel API example checked against wrapper; README and implementation mismatch disclosed. Forager execution remains unverified. | partiel |
| 114 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step13.md` | page | 0 | 0 | 0 | PetzAgent fields and data keys checked against pinned wrapper and shipped controller; Forager bridge remains unverified. | partiel |
| 115 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step14.md` | page | 0 | 0 | 0 | Constructor arguments, default port and ParallelEnv class checked against pinned package source; server/model connection not run. | partiel |
| 116 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step15.md` | page | 0 | 0 | 0 | Evaluation example limited to wrapper return contract; model-specific lifecycle and Forager training remain unverified. | partiel |
| 117 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step16.md` | page | 0 | 0 | 0 | Identifier configuration corrected to wrapper's possible_agents/agents distinction; ten-agent model not run. | partiel |
| 118 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step2.md` | page | 0 | 0 | 0 | - | partiel |
| 119 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step3.md` | page | 0 | 0 | 0 | - | partiel |
| 120 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step4.md` | page | 0 | 0 | 0 | - | partiel |
| 121 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step5.md` | page | 0 | 0 | 0 | - | partiel |
| 122 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step6.md` | page | 1 | 0 | 0 | - | partiel |
| 123 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step7.md` | page | 0 | 0 | 0 | - | partiel |
| 124 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step8.md` | page | 0 | 0 | 0 | Bridge fields checked against package interface; model execution remains unverified. | partiel |
| 125 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step9.md` | page | 1 | 0 | 0 | Movement damping and speed cap, reward and episode-flag explanations checked against the listed model; ray headings corrected against GAMA trigonometric and direction operators; execution remains unverified. | partiel |
| 126 | `Tutorials/Tutorials/IncrementalModel.md` | page | 1 | 0 | 0 | Models Library | partiel |
| 127 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step1.md` | page | 1 | 0 | 0 | - | partiel |
| 128 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step2.md` | page | 1 | 0 | 0 | - | partiel |
| 129 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step3.md` | page | 1 | 0 | 0 | - | partiel |
| 130 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step4.md` | page | 1 | 0 | 0 | - | partiel |
| 131 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step5.md` | page | 1 | 0 | 0 | - | partiel |
| 132 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step6.md` | page | 1 | 0 | 0 | - | partiel |
| 133 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step7.md` | page | 1 | 0 | 0 | - | partiel |
| 134 | `Tutorials/Tutorials/LuneraysFlu.md` | page | 1 | 0 | 0 | - | partiel |
| 135 | `Tutorials/Tutorials/LuneraysFlu/LuneraysFlu_step1.md` | page | 1 | 0 | 0 | - | partiel |
| 136 | `Tutorials/Tutorials/LuneraysFlu/LuneraysFlu_step2.md` | page | 1 | 0 | 0 | - | partiel |
| 137 | `Tutorials/Tutorials/LuneraysFlu/LuneraysFlu_step3.md` | page | 1 | 0 | 0 | - | partiel |
| 138 | `Tutorials/Tutorials/LuneraysFlu/LuneraysFlu_step4.md` | page | 1 | 0 | 0 | - | partiel |
| 139 | `Tutorials/Tutorials/LuneraysFlu/LuneraysFlu_step5.md` | page | 1 | 0 | 0 | - | partiel |
| 140 | `Tutorials/Tutorials/LuneraysFlu/LuneraysFlu_step6.md` | page | 0 | 0 | 0 | - | partiel |
| 141 | `Tutorials/Tutorials/PredatorPrey.md` | page | 1 | 0 | 0 | Models Library | partiel |
| 142 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step1.md` | page | 0 | 0 | 0 | - | partiel |
| 143 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step10.md` | page | 0 | 0 | 0 | - | partiel |
| 144 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step11.md` | page | 0 | 0 | 0 | - | partiel |
| 145 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step12.md` | page | 0 | 0 | 0 | - | partiel |
| 146 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step13.md` | page | 0 | 0 | 0 | - | partiel |
| 147 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step2.md` | page | 0 | 0 | 0 | - | partiel |
| 148 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step3.md` | page | 0 | 0 | 0 | - | partiel |
| 149 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step4.md` | page | 2 | 0 | 0 | - | partiel |
| 150 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step5.md` | page | 0 | 0 | 0 | - | partiel |
| 151 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step6.md` | page | 0 | 0 | 0 | - | partiel |
| 152 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step7.md` | page | 0 | 0 | 0 | - | partiel |
| 153 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step8.md` | page | 0 | 0 | 0 | - | partiel |
| 154 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step9.md` | page | 0 | 0 | 0 | - | fait |
| 155 | `Tutorials/Tutorials/RoadTrafficModel.md` | page | 1 | 0 | 0 | - | fait |
| 156 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step1.md` | page | 0 | 0 | 0 | - | fait |
| 157 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step2.md` | page | 0 | 0 | 0 | - | fait |
| 158 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step3.md` | page | 0 | 0 | 0 | - | fait |
| 159 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step4.md` | page | 0 | 0 | 0 | - | fait |
| 160 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step5.md` | page | 0 | 0 | 0 | - | fait |
| 161 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step6.md` | page | 0 | 0 | 0 | - | fait |
| 162 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step7.md` | page | 0 | 0 | 0 | - | fait |
| | **WikiOnly** | | | | | | |
| 163 | `WikiOnly/DevelopingExtensions.md` | page | 1 | 0 | 0 | - | fait |
| 164 | `WikiOnly/DevelopingExtensions/DevelopingControlArchitectures.md` | page | 0 | 0 | 0 | - | fait |
| 165 | `WikiOnly/DevelopingExtensions/DevelopingIScope.md` | page | 0 | 0 | 0 | - | fait |
| 166 | `WikiOnly/DevelopingExtensions/DevelopingIndexAnnotations.md` | page | 0 | 0 | 1 | - | fait |
| 167 | `WikiOnly/DevelopingExtensions/DevelopingOperators.md` | page | 1 | 0 | 1 | - | partiel |
| 168 | `WikiOnly/DevelopingExtensions/DevelopingSkills.md` | page | 1 | 0 | 0 | - | partiel |
| 169 | `WikiOnly/DevelopingExtensions/DevelopingSpecies.md` | page | 0 | 0 | 0 | - | fait |
| 170 | `WikiOnly/DevelopingExtensions/DevelopingStatements.md` | page | 0 | 0 | 0 | - | fait |
| 171 | `WikiOnly/DevelopingExtensions/DevelopingTypes.md` | page | 1 | 0 | 0 | - | partiel |
| 172 | `WikiOnly/DevelopingExtensions/Documentation.md` | page | 0 | 0 | 0 | - | fait |
| 173 | `WikiOnly/DevelopingExtensions/GamaArchitecture.md` | page | 0 | 0 | 0 | Mermaid rendering on target GitHub renderer not verified | partiel |
| 174 | `WikiOnly/GamlLanguage.md` | page | 0 | 0 | 0 | - | fait |
| 175 | `WikiOnly/OlderVersions.md` | page | 14 | 0 | 0 | Historical splash images match their release entries; vintage marks are part of the original artwork. | fait |
| 176 | `WikiOnly/OperatorsDefinition.md` | page | 0 | 0 | 0 | - | fait |
| 177 | `WikiOnly/OperatorsAA.md` | generee | 0 | 0 | 0 | - | a faire |
| 178 | `WikiOnly/OperatorsBC.md` | generee | 0 | 0 | 0 | - | a faire |
| 179 | `WikiOnly/OperatorsDH.md` | generee | 0 | 0 | 0 | - | a faire |
| 180 | `WikiOnly/OperatorsIM.md` | generee | 0 | 0 | 0 | - | a faire |
| 181 | `WikiOnly/OperatorsNR.md` | generee | 0 | 0 | 0 | - | a faire |
| 182 | `WikiOnly/OperatorsSZ.md` | generee | 0 | 0 | 0 | - | a faire |
| 183 | `WikiOnly/Overview.md` | page | 0 | 0 | 0 | - | fait |
| 184 | `WikiOnly/References.md` | page | 0 | 0 | 0 | External-link inventory reports no known dead URL; 49 URLs remain unverified; 71 restricted and 2 rate-limited URLs remain unresolved | partiel |
| 185 | `WikiOnly/WritingModels.md` | page | 0 | 0 | 0 | - | fait |
| | **Community** | | | | | | |
| 186 | `Community/Contribute.md` | page | 0 | 0 | 0 | - | fait |
| 187 | `Community/Projects.md` | page | 9 | 0 | 0 | The available HoanKiemAir photo is retained because no replacement is available. CityScope remains a usable project illustration despite small secondary labels; publication links have no known dead targets, with some publisher/legacy sites restricted or unverified | fait |
| 188 | `Community/TrainingSession.md` | page | 3 | 0 | 0 | Historical photos have manual verdicts; Tam Dao source links return 403 to automated checks and remain unverified, not confirmed dead | partiel |
| | **racine** | | | | | | |
| 189 | `AGENTS.md` | interne | 0 | 0 | 0 | - | hors périmètre |
| 190 | `AnalysingCodePerformance.md` | page | 0 | 0 | 0 | - | fait |
| 191 | `CLAUDE.md` | interne | 0 | 0 | 0 | - | hors périmètre |
| 192 | `CallingR.md` | page | 0 | 0 | 0 | Compatibility of the archived RJava plugin with GAMA 2026-11 remains unverified | partiel |
| 193 | `Changelog.md` | meta | 0 | 0 | 0 | - | fait |
| 194 | `CleaningGISData.md` | page | 0 | 0 | 0 | - | fait |
| 195 | `Community.md` | page | 0 | 0 | 0 | - | fait |
| 196 | `CreatingAReleaseOfGama.md` | page | 1 | 0 | 0 | Mermaid target rendering | partiel |
| 197 | `Developing-Plugins.md` | page | 2 | 0 | 1 | Verify the remaining model path | partiel |
| 198 | `DifferentialEquations.md` | page | 7 | 0 | 0 | All seven illustrations are current, readable and match the adjacent explanations | fait |
| 199 | `Ensure-model-reproducibility.md` | page | 0 | 0 | 0 | - | fait |
| 200 | `Exhaustive-list-of-GAMA-Keywords.md` | generee | 0 | 0 | 0 | - | a faire |
| 201 | `ExperimentAgent.md` | page | 0 | 0 | 0 | - | fait |
| 202 | `ExportPluginTechnicalDocumentation.md` | page | 0 | 0 | 0 | - | fait |
| 203 | `ExportingProjectsAsSimulationLaunchers.md` | page | 0 | 0 | 0 | Current UI captures pending | partiel |
| 204 | `G__GraphicalEditor.md` | page | 0 | 2 | 0 | Two current extension screenshots pending | partiel |
| 205 | `GetGamaDevCodeUsingEclipsePlugin.md` | page | 0 | 0 | 0 | Redirect to the current developer setup | fait |
| 206 | `HeadlessBatch.md` | page | 0 | 0 | 0 | - | fait |
| 207 | `HeadlessLegacy.md` | page | 0 | 0 | 0 | - | fait |
| 208 | `HeadlessServer.md` | page | 0 | 0 | 0 | - | fait |
| 209 | `Home.md` | meta | 2 | 0 | 0 | - | fait |
| 210 | `InstallingDevVersion.md` | page | 11 | 0 | 0 | - | partiel |
| 211 | `InteractiveConsole.md` | page | 4 | 0 | 0 | - | fait |
| 212 | `Introduction-To-Gama-Java-API.md` | page | 1 | 0 | 0 | - | partiel |
| 213 | `Migrating-from-2025-06.md` | page | 0 | 0 | 0 | Experiment mode conversion, legacy `type:` warning and recording facet checked against `ExperimentSpecies` and `GamlSyntacticConverter`; the `gui` no-recording example now preserves behavior | fait |
| 214 | `Pedagogical-Materials.md` | meta | 0 | 0 | 0 | - | fait |
| 215 | `PreviousConferences.md` | meta | 0 | 0 | 0 | - | fait |
| 216 | `Resources_TrainingVideos.md` | meta | 0 | 0 | 0 | Older releases identified; current tutorials linked | fait |
| 217 | `RunningHeadless.md` | page | 0 | 0 | 0 | - | fait |
| 218 | `SIRAnalysis.md` | page | 1 | 0 | 0 | - | fait |
| 219 | `SIRAnalysis_step1.md` | page | 1 | 0 | 0 | - | fait |
| 220 | `SIRAnalysis_step2.md` | page | 0 | 0 | 0 | - | fait |
| 221 | `SIRAnalysis_step3.md` | page | 0 | 0 | 0 | LHS method and result-saving example checked against bundled model; execution remains unverified. | partiel |
| 222 | `SIRAnalysis_step4.md` | page | 0 | 0 | 0 | Report measures and thresholds checked against `Stochanalysis`; legacy bundled report identified; duplicate model listing replaced by packaged model link; execution remains unverified. | partiel |
| 223 | `SIRAnalysis_step5.md` | page | 0 | 0 | 0 | Morris facets and run count checked against source; duplicate model listing replaced by packaged model link; execution remains unverified. | partiel |
| 224 | `SIRAnalysis_step6.md` | page | 0 | 0 | 0 | Sobol run formula and report columns checked against source; duplicate model listing replaced by packaged model link; execution remains unverified. | partiel |
| 225 | `SIRAnalysis_step7.md` | page | 0 | 0 | 0 | Beta^d report, sampling expansion and `bootstrap` default checked against source; duplicate model listing replaced by packaged model link; execution remains unverified. | partiel |
| 226 | `Save-and-restore-simulations.md` | page | 0 | 0 | 0 | - | fait |
| 227 | `Team.md` | meta | 0 | 0 | 0 | - | fait |
| 228 | `Using-extensions.md` | page | 0 | 0 | 0 | - | fait |
| 229 | `UsingGamaFlags.md` | page | 0 | 0 | 0 | - | fait |
| 230 | `Writing_Tests.md` | page | 0 | 0 | 0 | - | fait |
| 231 | `_Sidebar.md` | meta | 0 | 0 | 0 | Three intentionally unlinked archive/generated pages | fait |
| 232 | `developingGAMA.md` | page | 0 | 0 | 0 | - | fait |
