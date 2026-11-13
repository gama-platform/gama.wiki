# Check-list de revue complete de la documentation GAMA

Revue **page par page** de tout le wiki, dans l'ordre des sections ci-dessous. Une ligne = une page.
Un commit = une page examinee (le message cite la page et ce qui a change).

## Protocole applique a chaque page

1. **Lire la page en entier**, dans son contexte (lien entrant depuis `_Sidebar.md` / page-mere).
2. **Prose** : qualite et uniformite (temps des verbes, terme francais/anglais coherent, listes,
   exemples, titres, orthographe, liens et amorce de titre, texte alternatif des images). Jugement
   editorial dans le contexte, pas de liste de mots interdits.
3. **Completude** : la page couvre-t-elle ce qu'un utilisateur cherche ? (options inexistantes,
   menus non documentes, cas limites, contre-exemples).
4. **Actualite** : chaque fait verifie contre **l'application lancee** (HCU) et, si besoin, contre le
   code de `tmp/gama` (fichier:ligne) ; le `Changelog.md` et `Migrating-from-2025-06.md` signalent les
   pieges recents (bibliotheque reorganisee, `record:` au lieu de `type: memorize`, facettes d'axes
   `x_min`/`y_min`, types `dataframe`, classes, etc.). Les chemins de modeles sont verifies contre le
   catalogue reel de l'installation (`...configuration/org.eclipse.osgi/<n>/0/.cp/models/...`).
5. **Captures** : pour chaque image, la reproduire dans l'application (theme clair, layout par
   defaut, sujet centre, encadre/flche), la regarder, et **verifier qu'elle dit ce que dit la phrase
   qui l'accompagne**. Desaccord = le texte est revise (et le desaccord note dans
   `SCREENSHOT-AUDIT-2026-11.md`).
6. **Validation** : `docs.py check --tracked` sans nouvelle erreur ; puis commit
   (chemins explicites) et push.

## Legendes

- `type` : `page` = editable ; `generee` = ne pas editer a la main, passer par le generateur et
  corriger la source/annotation dans `tmp/gama` ; `meta` = page d'index, garde, changelog.
- `imgs` : nombre d'images referencees. `manq` : marqueurs `SCREENSHOT NEEDED`. `chemins` : mentions
  de chemins de modeles a verifier.
- `statut` : `a faire` | `partiel (...)` | `fait (commit)`.

> Ne pas miroiter les liens externes sans decision ; ne pas reformater mecaniquement l'encodage ou les
> fins de ligne ; preserver les modifications concurrentes.


**Avancement (comptes recalcules le 2026-11-13 sur les 236 lignes de ce tableau). Pages editeables (207 au total) : 21 faites, 14 partielles, 172 restantes a examiner. Lignes generees (20, dont 3 verifiees contre le build installe) et lignes meta (9) : ne pas editer a la main. Marqueurs `SCREENSHOT NEEDED` dans les pages : 24. Le detail des captures a reprendre, groupe par groupe et par faisabilite, est dans `HANDOFF-2026-11-12.md` ; le registre `.goose/inventory/image-register.md` se regenere avec `python3 skills/gama-documentation/scripts/imageinventory.py --out .goose/inventory/image-register.md`.**

| # | page | type | imgs | manq | chemins | traces perimees | statut |
|---|---|---|---|---|---|---|---|
| | **References** | | | | | | |
| 1 | `References/Extension.md` | generee | 0 | 0 | 0 | - | generee (XmlToWiki.java:246 ; lien non plat a corriger dans le generateur, pas a la main) |
| 2 | `References/ExtensionBDI.md` | page | 0 | 0 | 0 | - | fait (c09167b : eval_achieve/eval_reduce supprimes, modificateurs social_link + mental_state, intro, modeles fournis) |
| 3 | `References/ExtensionSound.md` | page | 0 | 0 | 0 | - | fait (REWRITE : quatre enonces reels, pas de _sound_music ni de species sound_player/music_player, facet source, pool de 2 lecteurs, skill music sans action) |
| 4 | `References/ExtensionStats.md` | page | 0 | 0 | 0 | - | fait (stddev supprime : seul standard_deviation existe ; distribution_of/2d, clustering spatial, statistics spatiales (moran, stochanalysis, IDW...), comparaison de cartes (kappa...), modeles fournis) |
| 5 | `References/GAMLReferences/BuiltInArchitectures.md` | generee | 0 | 0 | 0 | - | fait (generee, non editee ici : les 11 noms d'architecture verifies contre le build installe ; les defauts de prose viennent des annotations Java, liste transmise a l'amont) ||
| 6 | `References/GAMLReferences/BuiltInFIPA.md` | generee | 0 | 0 | 0 | - | a faire |
| 7 | `References/GAMLReferences/BuiltInSkills.md` | generee | 0 | 0 | 0 | - |  fait (generee, non editee : les 13 noms de skills verifies contre le build installe ; six proviennent de plugins optionnels, ce que la page ne peut pas dire) ||
| 8 | `References/GAMLReferences/BuiltInSpecies.md` | generee | 0 | 0 | 0 | - |  fait (generee, non editee : les 7 noms d'especes verifies ; AgentDB vient de gama.extension.database et physical_world de gama.extension.physics, tous deux optionnels) ||
| 9 | `References/GAMLReferences/DataTypes.md` | generee | 1 | 0 | 0 | - | a faire |
| 10 | `References/GAMLReferences/Expressions.md` | page | 0 | 0 | 0 | - | fait (19787d9 + 1bacc20 : definition, lien variables corrige, types/casts, pseudo-variables de l'exemple) |
| 11 | `References/GAMLReferences/FileTypes.md` | generee | 0 | 0 | 0 | - | a faire |
| 12 | `References/GAMLReferences/Literals.md` | page | 0 | 0 | 0 | - | fait (8e36fd9 + dashes : prose ; 2 affirmations signalees non verifiees dans l'audit) |
| 13 | `References/GAMLReferences/Operators.md` | generee | 0 | 0 | 0 | - | a faire |
| 14 | `References/GAMLReferences/OperatorsSplitted.md` | generee | 0 | 0 | 0 | - | a faire |
| 15 | `References/GAMLReferences/PseudoVariables.md` | page | 0 | 0 | 0 | - | fait (a77237f : experiment ajoute, ensemble ferme a cinq + @, precision sur my_...) |
| 16 | `References/GAMLReferences/Statements.md` | generee | 0 | 0 | 0 | - | a faire |
| 17 | `References/GAMLReferences/UnitsAndConstants.md` | generee | 0 | 0 | 0 | - | a faire |
| 18 | `References/GAMLReferences/UnitsAndConstantsPDF.md` | generee | 0 | 0 | 0 | - | a faire |
| 19 | `References/GAMLReferences/VariablesAndAttributes.md` | page | 0 | 0 | 0 | - | fait (357aebb : le deuxieme exemple ne se compilait pas, reecrit et execute ; les trois affirmations de portee sont desormais verifyes ; ancre et prose) |
| 20 | `References/GamlReference.md` | page | 0 | 0 | 0 | - | fait (076c1d2) |
| 21 | `References/PlatformDocumentation.md` | page | 0 | 0 | 0 | - | fait (457c4af : la page d'entree ne nommait que 5 des 22 pages de sa section ; reindexee ; URL Eclipse passe en https, verifiee) |
| 22 | `References/PlatformDocumentation/EditingModels.md` | page | 0 | 0 | 0 | Models Library; Plugin models | fait (ed09d4e) |
| 23 | `References/PlatformDocumentation/EditingModels/GamlEditorGeneralities.md` | page | 21 | 0 | 0 | Syntax errors view | partiel (assistant projet/fichier, vue Validation, menu Editor options) |
| 24 | `References/PlatformDocumentation/EditingModels/GamlEditorToolbar.md` | page | 15 | 0 | 0 | - | partiel (menu de l'editeur, gabarits, Toggle Comments, mini-map) |
| 25 | `References/PlatformDocumentation/EditingModels/ValidationOfModels.md` | page | 16 | 0 | 0 | - | partiel (Clean and Validate All, nom des vues) |
| 26 | `References/PlatformDocumentation/InstallationAndLaunching.md` | page | 0 | 0 | 0 | - | fait (5 pages listees dans le texte, 6 liens : Troubleshooting manquait de la liste ; plateformes et variantes verifiees sur le build installe et les artefacts publishes) |
| 27 | `References/PlatformDocumentation/InstallationAndLaunching/Installation.md` | page | 6 | 0 | 0 | Gama 1.8.2 (deux captures) | partiel (captures dues: 2 des 4 illustrations viennent de GAMA 1.8.2 (installeur .deb GNOME, SmartScreen Windows) et ne peuvent etre reprises que sur ces systemes) ; texte revu et corrige : nommage des casks Homebrew corrige (`gama-platform`, pas `gama`) ; Java 25 et taille verifiees sur le build installe (heap corrigee depuis : -Xms differe par plateforme) ; zip publie seulement pour Windows/Linux ; amorce Troubleshooting#memory-problems reparee ; 4 captures regardees, 2 a reprendre (1.8.2, cadre rogne) ||
| 28 | `References/PlatformDocumentation/InstallationAndLaunching/InstallingPlugins.md` | page | 4 | 0 | 0 | Legacy/Plugin models | fait (49dee22 : sous-menu Installation GAMA extensions, site communautaire = baseline Eclipse et non version GAMA, Copilot, catalogue reel, deux captures) |
| 29 | `References/PlatformDocumentation/InstallationAndLaunching/Launching.md` | page | 5 | 1 | 0 | GAMA 1.8 (2 captures), menu Help | partiel (captures dues: la page d'accueil 2026-11 n'est plus illustree (l'ancienne capture montrait le menu Help de 1.8, retiree et remplacee par un marqueur); le workbench montre encore du 1.8) ; texte revu et corrige : archives sans dossier englobant, verifie sur le zip Linux 2025.06.4 ; liens reels de la page d'accueil lus dans gama.ui.shared/welcome/light/welcome.html ; vue Problems -> Validation, Navigator -> Models ; Yes/No et non OK dans les deux boites du choix d'espace de travail ; "previous of GAMA" et URL Eclipse corriges ; 5 images regardees, 1 retiree (menu Help 1.8), 1 a reprendre ||
| 30 | `References/PlatformDocumentation/InstallationAndLaunching/Troubleshooting.md` | page | 8 | 0 | 0 | Gama 1.8 / Eclipse 3.8 (2015) | partiel (captures dues: menu About (1.8), boete About (1.8.0), Gama.ini (2019) a reprendre; la capture du journal pointe un chemin qui n'existe pas sur cette release) ; texte revu et corrige : Exec= reel du .deb, cle de preference reelle `pref_shapefiles_in_memory` dans Experimental et non « Data and Operators > Optimizations », vue nommee Validation, About GAMA dans le menu Support (plugin.xml, visibleWhen non-macosx), -Xms/-Xmx par plateforme, chemin du journal .metadata/.log verifie sur deux workspaces, URL StackOverflow corrigees (slug `-jvm` et non `-jvms`) et Microsoft remplacee par make-text-and-apps-bigger ; 8 images regardees, 1 a supprimer, 3 a reprendre ||
| 31 | `References/PlatformDocumentation/InstallationAndLaunching/Updating.md` | page | 8 | 1 | 0 | Gama 1.7 (2019), menu Help 1.8 | partiel (la capture du menu Support sur Linux et Windows reste a faire) ; menu Support du build publie (support_menu_updates.png) ; site de mise a jour et boites de dialogue verifies sur le build |
| 32 | `References/PlatformDocumentation/PlatformAgent.md` | page | 0 | 0 | 0 | - | fait (883a8e7, page reecrite : API inventee) |
| 33 | `References/PlatformDocumentation/Preferences.md` | page | 12 | 2 | 0 | - | fait (huit volets verifies a l'ecran et publies en pixels natifs ; section Theme ajoutee ; volet Network ajoute, avec les preferences Http connections qui etaient rangees a tort sous Data and Operators ; ma pretendue correction du libelle de graine (8 au lieu de 0) retractee, obtenue sur un cadre reduit ; restent les deux routes vers les preferences sur Linux/Windows) |
| 34 | `References/PlatformDocumentation/RunningExperiments.md` | page | 0 | 0 | 0 | - | fait (5dbcf6a) |
| 35 | `References/PlatformDocumentation/RunningExperiments/BatchSpecific.md` | page | 4 | 0 | 0 | msi.gama.models | fait (texte refait et verifie sur le build 2026.11.0-SNAPSHOT: le batch ne demarre pas seul ("Batch ready. Click run to begin."), barre d'information teal "Simulation <n>: <c> cycles elapsed [<mm:ss>]", trois sections observees "Parameters to explore" / "Batch experiment" (Stop condition) / "Exploration experiment" (Exploration method, Sampling method, Sampled points, Simulation runs) ou "Calibration experiment" (Parameter space, Calibration method, Best parameter set found, Best fitness, Last parameter set tested, Population dimension, Mutation probability, Crossover probability, Preliminary number of generations, Max. number of generations); l'exemple publie `method exhaustive maximize: food_gathered;` NE COMPILAIT PAS, remplace par `method exploration;` et `method genetic maximize:` (verifies compilables ET observes en execution); quatre captures neuves, dont le champ d'etat ouvert en journal pendant la calibration (batch_Status_field_expanded.png): 15 simulations finished | 3 running | 0 waiting, Initializing simulations, Instantiating agents, Disposing Simulation n, Batch over. 54 runs, 3 simulations; la corbeille de ce champ fait un garbage collection (tooltip 'Memory used: 102M over 14564M') et ne vide pas le journal; le champ n'est pas expose a l'accessibilite, seul un clic pixel l'ouvre; les trois captures sont neuves, issues de Tests/Batch Tests/Batch Regression.gaml (many_not_kept) et Recipes/Define Batch Experiments/Calibration.gaml (Genetic) |
| 36 | `References/PlatformDocumentation/RunningExperiments/Displays.md` | page | 4 | 0 | 0 | - | fait (les quatre captures sont courantes et exactes ; texte verifie sur le build : les neuf libelles de la barre d'outils sont les tooltips reels de gama.ui.shared (« Pause or resume the current view », « Zoom to fit view », « Browse the list of agents »...), l'engine opengl4 est bien nouveau (absent du zip publie 2025.06.4, qui ne porte que java2d et opengl) et ses shaders declarent « #version 410 core », overlays Toggle overlay/Toggle toolbar/Background avec leurs accelerateurs lus sur la capture, dossier « snapshots » present dans gama.extension.image ; corrections : « Browse through all displayed agents » -> Browse agents, le 3D ajoute deux boutons (cadenas + menu camera) et non « les memes », « Antialising », « frame per second », « Opengl », « can be use », « ones the keystone is done », « same behaviors ... than ») ||
| 37 | `References/PlatformDocumentation/RunningExperiments/ErrorsView.md` | page | 2 | 0 | 0 | - | fait (les deux captures sont courantes et exactes. Texte corrige : vue nommee Errors (registre org.eclipse.ui.views du build), message nil cite au mot pres et signale en orange (= avertissement), couleurs reelles 210,155,156 / 255,201,162 prises des preferences « Runtime errors », format reel de l'en-tete « 1 occurence in <agent> at cycle <n>: », lignes de developpement = chemin d'appel (et non « au moins 2 agents », contredit par les deux captures), la phrase cassee « When we unfold the error, to have an idea... » reecrite, « or Java nil » retire (0 occurrence dans les plugins gama*)) ||
| 38 | `References/PlatformDocumentation/RunningExperiments/ExperimentsUserInterface.md` | page | 1 | 0 | 0 | - | partiel (texte corrige (parenthese non fermee ; « Navigator » -> Models view ; suppression de « below the parameter view », non verifiable) mais l'unique illustration est un workbench GAMA 1.8 — capture due) ||
| 39 | `References/PlatformDocumentation/RunningExperiments/InspectorsAndMonitors.md` | page | 9 | 0 | 3 | Tutorials/Predator Prey Tutorial | a faire (fixture identifiee: Demos/Predator Prey Tutorial > models > Model 13.gaml, 2 experiences dont prey_predator type: gui, monitors declares, 3 displays (main_display, info_display, Population_Information); l'experience tourne et le bandeau compte les cycles - bon etat pour les captures) ; 3 figures a refaire: inspectMonitor_add_monitor.png (menu Views ouvert sur Add Monitor, encore en 1.8, exige une experience en cours), inspectMonitor_browse_menu.png (menu Agents > Simulation 0 > Population of prey > Browse prey population...), inspectMonitor_Agent_inspector.png (inspecteur ouvert depuis le menu contextuel d'un display) ; obstacle constate: la barre de menus macOS n'apparait pas dans la capture du bureau et un clic AX sur une entree de menu (role generic) ne l'ouvre pas - voir capture-notes ; le texte n'a pas encore ete confronte au build (les 5 figures "ok" le sont)
| 40 | `References/PlatformDocumentation/RunningExperiments/LaunchingExperiments.md` | page | 5 | 0 | 0 | - | partiel (revue : `pref_experiment_auto_run` confirme (onglet Execution, groupe Experiments, defaut false, constant pool de GamaPreferences$Runtime) ; facettes `autorun:` et `keep_seed:` confirmees (IKeyword / ExperimentSpecies) ; compteur « (5 experiments) » et noeuds `Experiment <name>` confirmes par la capture ; la phrase « each simulation will be launched with the same seed » etait FAUSSE, remplacee ; « waits from an input » corrige ; 4 des 5 captures sont de GAMA 1.8 — lot de captures dû) ||
| 41 | `References/PlatformDocumentation/RunningExperiments/MenusAndCommands.md` | page | 10 | 1 | 0 | gama.ui.experiment | partiel (section barre d'outils refaite sur le build 2026.11.0-SNAPSHOT et recapturee: 5 figures neuves (barre chargee, bandeau teal en execution, panneau des durees ouvre par la fleche du bandeau, curseur de delay tire a gauche, journal de chargement); infobulles relevees dans l'arbre d'accessibilite; le 3e bouton circulaire est Synchronize ('Synchronizes the experiment with its outputs'), PAS un restart - corrige aussi dans BatchSpecific et interface-state; les 5 puces de l'infobulle horloge sont vraies mais proviennent du panneau, pas du survol (8 s de survol: aucune infobulle); supprime: menuCommand_toolbar_building_outputs.png (sujet repris dans la figure du journal); reste: figure multi-simulations (encore en 1.8, marquee dans la page), menuCommand_menu_agents_multi_level.png a refaire, 'Step Back Experiment' defini par le produit mais jamais observe, regle de couleur du bandeau non etablie, affirmation 'Simulation ready' sur fond vert et persistance du delay non verifiees)
| 42 | `References/PlatformDocumentation/RunningExperiments/ParametersView.md` | page | 3 | 0 | 0 | - | partiel (boutons en haut a droite -> menu More...) |
| 43 | `References/PlatformDocumentation/WorkspaceProjectsAndModels.md` | page | 0 | 0 | 0 | - | fait (28beb2a) |
| 44 | `References/PlatformDocumentation/WorkspaceProjectsAndModels/ChangingWorkspace.md` | page | 7 | 0 | 0 | - | a faire |
| 45 | `References/PlatformDocumentation/WorkspaceProjectsAndModels/ImportingModels.md` | page | 4 | 0 | 0 | - | a faire |
| 46 | `References/PlatformDocumentation/WorkspaceProjectsAndModels/NavigatingWorkspace.md` | page | 18 | 0 | 0 | library models | partiel (12 captures, menus contextuels, pastilles, vocabulaire des categories) |
| 47 | `References/PluginDocumentation/Extension_gama.extension.dxf.md` | generee | 0 | 0 | 0 | - | a faire |
| | **Tutorials** | | | | | | |
| 48 | `Tutorials/LearnGAMLStepByStep.md` | page | 0 | 0 | 0 | - | a faire |
| 49 | `Tutorials/LearnGAMLStepByStep/ClassDefinition.md` | page | 0 | 0 | 0 | - | a faire |
| 50 | `Tutorials/LearnGAMLStepByStep/ClassDefinition_step1.md` | page | 0 | 0 | 0 | - | a faire |
| 51 | `Tutorials/LearnGAMLStepByStep/ClassDefinition_step2.md` | page | 0 | 0 | 0 | - | a faire |
| 52 | `Tutorials/LearnGAMLStepByStep/ClassDefinition_step3.md` | page | 0 | 0 | 0 | - | a faire |
| 53 | `Tutorials/LearnGAMLStepByStep/ClassDefinition_step4.md` | page | 0 | 0 | 0 | - | a faire |
| 54 | `Tutorials/LearnGAMLStepByStep/ClassDefinition_step5.md` | page | 0 | 0 | 0 | - | a faire |
| 55 | `Tutorials/LearnGAMLStepByStep/DefiningAdvancedSpecies.md` | page | 0 | 0 | 0 | - | a faire |
| 56 | `Tutorials/LearnGAMLStepByStep/DefiningAdvancedSpecies/GraphSpecies.md` | page | 5 | 0 | 0 | - | a faire |
| 57 | `Tutorials/LearnGAMLStepByStep/DefiningAdvancedSpecies/GridSpecies.md` | page | 2 | 0 | 0 | - | a faire |
| 58 | `Tutorials/LearnGAMLStepByStep/DefiningAdvancedSpecies/MirrorSpecies.md` | page | 1 | 0 | 0 | - | a faire |
| 59 | `Tutorials/LearnGAMLStepByStep/DefiningAdvancedSpecies/MultiLevelArchitecture.md` | page | 1 | 0 | 0 | - | a faire |
| 60 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment.md` | page | 0 | 0 | 0 | - | a faire |
| 61 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/Defining3DDisplays.md` | page | 8 | 0 | 0 | - | a faire |
| 62 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/DefiningCharts.md` | page | 11 | 0 | 0 | - | a faire |
| 63 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/DefiningDisplaysGeneralities.md` | page | 3 | 0 | 0 | - | a faire |
| 64 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/DefiningExportFiles.md` | page | 0 | 0 | 0 | - | a faire |
| 65 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/DefiningMonitorsAndInspectors.md` | page | 0 | 0 | 0 | - | a faire |
| 66 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/DefiningParameters.md` | page | 2 | 0 | 0 | - | a faire |
| 67 | `Tutorials/LearnGAMLStepByStep/DefiningGUIExperiment/DefiningUserInteraction.md` | page | 3 | 1 | 0 | - | a faire |
| 68 | `Tutorials/LearnGAMLStepByStep/ExploringModels.md` | page | 0 | 0 | 0 | - | a faire |
| 69 | `Tutorials/LearnGAMLStepByStep/ExploringModels/BatchExperiments.md` | page | 1 | 0 | 0 | library models | a faire |
| 70 | `Tutorials/LearnGAMLStepByStep/ExploringModels/ExplorationMethods.md` | page | 0 | 0 | 0 | - | a faire |
| 71 | `Tutorials/LearnGAMLStepByStep/ExploringModels/RunSeveralSimulations.md` | page | 5 | 0 | 0 | - | a faire |
| 72 | `Tutorials/LearnGAMLStepByStep/Introduction.md` | page | 2 | 0 | 0 | - | a faire |
| 73 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies.md` | page | 0 | 0 | 0 | - | a faire |
| 74 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies/AttachingSkills.md` | page | 1 | 0 | 0 | - | a faire |
| 75 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies/DefiningActionsAndBehaviors.md` | page | 1 | 0 | 0 | - | a faire |
| 76 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies/GlobalSpecies.md` | page | 1 | 0 | 0 | - | a faire |
| 77 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies/Inheritance.md` | page | 0 | 0 | 0 | - | a faire |
| 78 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies/InteractionBetweenAgents.md` | page | 1 | 0 | 0 | - | a faire |
| 79 | `Tutorials/LearnGAMLStepByStep/ManipulateBasicSpecies/RegularSpecies.md` | page | 0 | 0 | 0 | - | a faire |
| 80 | `Tutorials/LearnGAMLStepByStep/MultiParadigmModeling.md` | page | 2 | 0 | 0 | Modeling/ | a faire |
| 81 | `Tutorials/LearnGAMLStepByStep/MultiParadigmModeling/ControlArchitecture.md` | page | 0 | 0 | 0 | - | a faire |
| 82 | `Tutorials/LearnGAMLStepByStep/OptimizingModels/OptimizingModels.md` | page | 5 | 0 | 0 | Models library | a faire |
| 83 | `Tutorials/LearnGAMLStepByStep/OptimizingModels/RuntimeConcepts.md` | page | 0 | 0 | 0 | - | a faire |
| 84 | `Tutorials/LearnGAMLStepByStep/OptimizingModelsSection.md` | page | 0 | 0 | 0 | - | a faire |
| 85 | `Tutorials/LearnGAMLStepByStep/StartWithGAML.md` | page | 0 | 0 | 0 | - | a faire |
| 86 | `Tutorials/LearnGAMLStepByStep/StartWithGAML/BasicProgrammingConceptsInGAML.md` | page | 0 | 0 | 0 | - | a faire |
| 87 | `Tutorials/LearnGAMLStepByStep/StartWithGAML/ModelOrganization.md` | page | 0 | 0 | 0 | - | a faire |
| 88 | `Tutorials/Recipes.md` | page | 0 | 0 | 0 | - | a faire |
| 89 | `Tutorials/Recipes/Comodel.md` | page | 6 | 0 | 0 | - | a faire |
| 90 | `Tutorials/Recipes/Diffusion.md` | page | 17 | 0 | 0 | - | a faire |
| 91 | `Tutorials/Recipes/GamAnalyzer.md` | page | 0 | 0 | 0 | - | a faire |
| 92 | `Tutorials/Recipes/ManipulateDates.md` | page | 0 | 0 | 0 | - | a faire |
| 93 | `Tutorials/Recipes/ManipulateLight.md` | page | 7 | 0 | 0 | - | a faire |
| 94 | `Tutorials/Recipes/ManipulateOSMDatas.md` | page | 15 | 0 | 0 | - | a faire |
| 95 | `Tutorials/Recipes/Using-BEN-simple-bdi.md` | page | 3 | 0 | 0 | - | a faire |
| 96 | `Tutorials/Recipes/UsingDatabase.md` | page | 0 | 0 | 0 | - | a faire |
| 97 | `Tutorials/Recipes/UsingDataframes.md` | page | 0 | 0 | 0 | - | a faire |
| 98 | `Tutorials/Recipes/UsingDrivingSkill.md` | page | 2 | 0 | 0 | - | a faire |
| 99 | `Tutorials/Recipes/UsingFIPAACL.md` | page | 0 | 0 | 0 | Plugin models | a faire |
| 100 | `Tutorials/Recipes/UsingNetwork.md` | page | 0 | 0 | 0 | Plugin models | a faire |
| 101 | `Tutorials/Recipes/Using_Git.md` | page | 31 | 0 | 0 | - | a faire |
| 102 | `Tutorials/Tutorials.md` | page | 4 | 0 | 0 | - | a faire |
| 103 | `Tutorials/Tutorials/BDIAgents.md` | page | 0 | 0 | 0 | - | a faire |
| 104 | `Tutorials/Tutorials/BDIAgents/BDIAgents_step1.md` | page | 0 | 0 | 0 | - | a faire |
| 105 | `Tutorials/Tutorials/BDIAgents/BDIAgents_step2.md` | page | 0 | 0 | 0 | - | a faire |
| 106 | `Tutorials/Tutorials/BDIAgents/BDIAgents_step3.md` | page | 0 | 0 | 0 | - | a faire |
| 107 | `Tutorials/Tutorials/BDIAgents/BDIAgents_step4.md` | page | 0 | 0 | 0 | - | a faire |
| 108 | `Tutorials/Tutorials/BDIAgents/BDIAgents_step5.md` | page | 0 | 0 | 0 | - | a faire |
| 109 | `Tutorials/Tutorials/ForagerRL.md` | page | 1 | 0 | 0 | - | a faire |
| 110 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step1.md` | page | 0 | 0 | 0 | - | a faire |
| 111 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step10.md` | page | 0 | 0 | 0 | - | a faire |
| 112 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step11.md` | page | 0 | 0 | 0 | - | a faire |
| 113 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step12.md` | page | 0 | 0 | 0 | - | a faire |
| 114 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step13.md` | page | 0 | 0 | 0 | - | a faire |
| 115 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step14.md` | page | 0 | 0 | 0 | - | a faire |
| 116 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step15.md` | page | 0 | 0 | 0 | - | a faire |
| 117 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step16.md` | page | 0 | 0 | 0 | - | a faire |
| 118 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step2.md` | page | 0 | 0 | 0 | - | a faire |
| 119 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step3.md` | page | 0 | 0 | 0 | - | a faire |
| 120 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step4.md` | page | 0 | 0 | 0 | - | a faire |
| 121 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step5.md` | page | 0 | 0 | 0 | - | a faire |
| 122 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step6.md` | page | 0 | 0 | 0 | - | a faire |
| 123 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step7.md` | page | 0 | 0 | 0 | - | a faire |
| 124 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step8.md` | page | 0 | 0 | 0 | - | a faire |
| 125 | `Tutorials/Tutorials/ForagerRL/ForagerRL_step9.md` | page | 0 | 0 | 0 | - | a faire |
| 126 | `Tutorials/Tutorials/IncrementalModel.md` | page | 1 | 0 | 0 | Models Library | a faire |
| 127 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step1.md` | page | 1 | 0 | 0 | - | a faire |
| 128 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step2.md` | page | 1 | 0 | 0 | - | a faire |
| 129 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step3.md` | page | 1 | 0 | 0 | - | a faire |
| 130 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step4.md` | page | 1 | 0 | 0 | - | a faire |
| 131 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step5.md` | page | 1 | 0 | 0 | - | a faire |
| 132 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step6.md` | page | 1 | 0 | 0 | - | a faire |
| 133 | `Tutorials/Tutorials/IncrementalModel/IncrementalModel_step7.md` | page | 1 | 0 | 0 | - | a faire |
| 134 | `Tutorials/Tutorials/LuneraysFlu.md` | page | 1 | 0 | 0 | - | a faire |
| 135 | `Tutorials/Tutorials/LuneraysFlu/LuneraysFlu_step1.md` | page | 1 | 0 | 0 | - | a faire |
| 136 | `Tutorials/Tutorials/LuneraysFlu/LuneraysFlu_step2.md` | page | 1 | 0 | 0 | - | a faire |
| 137 | `Tutorials/Tutorials/LuneraysFlu/LuneraysFlu_step3.md` | page | 1 | 0 | 0 | - | a faire |
| 138 | `Tutorials/Tutorials/LuneraysFlu/LuneraysFlu_step4.md` | page | 1 | 0 | 0 | - | a faire |
| 139 | `Tutorials/Tutorials/LuneraysFlu/LuneraysFlu_step5.md` | page | 4 | 0 | 0 | - | a faire |
| 140 | `Tutorials/Tutorials/LuneraysFlu/LuneraysFlu_step6.md` | page | 0 | 0 | 0 | - | a faire |
| 141 | `Tutorials/Tutorials/PredatorPrey.md` | page | 1 | 0 | 0 | Models Library | a faire |
| 142 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step1.md` | page | 0 | 0 | 0 | - | a faire |
| 143 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step10.md` | page | 0 | 0 | 0 | - | a faire |
| 144 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step11.md` | page | 0 | 0 | 0 | - | a faire |
| 145 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step12.md` | page | 1 | 0 | 0 | - | a faire |
| 146 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step13.md` | page | 0 | 0 | 0 | - | a faire |
| 147 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step2.md` | page | 0 | 0 | 0 | - | a faire |
| 148 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step3.md` | page | 0 | 0 | 0 | - | a faire |
| 149 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step4.md` | page | 2 | 0 | 0 | - | a faire |
| 150 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step5.md` | page | 1 | 0 | 0 | - | a faire |
| 151 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step6.md` | page | 0 | 0 | 0 | - | a faire |
| 152 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step7.md` | page | 2 | 0 | 0 | - | a faire |
| 153 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step8.md` | page | 0 | 0 | 0 | - | a faire |
| 154 | `Tutorials/Tutorials/PredatorPrey/PredatorPrey_step9.md` | page | 0 | 0 | 0 | - | a faire |
| 155 | `Tutorials/Tutorials/RoadTrafficModel.md` | page | 1 | 0 | 0 | - | a faire |
| 156 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step1.md` | page | 0 | 0 | 0 | - | a faire |
| 157 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step2.md` | page | 0 | 0 | 0 | - | a faire |
| 158 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step3.md` | page | 0 | 0 | 0 | - | a faire |
| 159 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step4.md` | page | 0 | 0 | 0 | - | a faire |
| 160 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step5.md` | page | 0 | 0 | 0 | - | a faire |
| 161 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step6.md` | page | 0 | 0 | 0 | - | a faire |
| 162 | `Tutorials/Tutorials/RoadTrafficModel/RoadTrafficModel_step7.md` | page | 0 | 0 | 0 | - | a faire |
| 163 | `Tutorials/Tutorials/ThreeD.md` | page | 1 | 0 | 0 | - | a faire |
| 164 | `Tutorials/Tutorials/ThreeD/ThreeD_step1.md` | page | 1 | 0 | 0 | - | a faire |
| 165 | `Tutorials/Tutorials/ThreeD/ThreeD_step2.md` | page | 1 | 0 | 0 | - | a faire |
| 166 | `Tutorials/Tutorials/ThreeD/ThreeD_step3.md` | page | 1 | 0 | 0 | - | a faire |
| | **WikiOnly** | | | | | | |
| 167 | `WikiOnly/DevelopingExtensions.md` | page | 1 | 1 | 0 | - | a faire |
| 168 | `WikiOnly/DevelopingExtensions/DevelopingControlArchitectures.md` | page | 0 | 0 | 0 | - | a faire |
| 169 | `WikiOnly/DevelopingExtensions/DevelopingIScope.md` | page | 0 | 0 | 0 | - | a faire |
| 170 | `WikiOnly/DevelopingExtensions/DevelopingIndexAnnotations.md` | page | 0 | 0 | 1 | - | a faire |
| 171 | `WikiOnly/DevelopingExtensions/DevelopingOperators.md` | page | 1 | 1 | 1 | - | a faire |
| 172 | `WikiOnly/DevelopingExtensions/DevelopingSkills.md` | page | 1 | 1 | 0 | - | a faire |
| 173 | `WikiOnly/DevelopingExtensions/DevelopingSpecies.md` | page | 0 | 0 | 0 | - | a faire |
| 174 | `WikiOnly/DevelopingExtensions/DevelopingStatements.md` | page | 0 | 0 | 0 | - | a faire |
| 175 | `WikiOnly/DevelopingExtensions/DevelopingTypes.md` | page | 1 | 1 | 0 | - | a faire |
| 176 | `WikiOnly/DevelopingExtensions/Documentation.md` | page | 0 | 0 | 1 | - | a faire |
| 177 | `WikiOnly/DevelopingExtensions/GamaArchitecture.md` | page | 0 | 0 | 0 | models library | a faire |
| 178 | `WikiOnly/GamlLanguage.md` | page | 0 | 0 | 0 | - | a faire |
| 179 | `WikiOnly/OlderVersions.md` | page | 15 | 0 | 0 | 1.8.0; 1.8.1; 1.8.2; GAMA 1.8 | a faire |
| 180 | `WikiOnly/Operators.md` | generee | 0 | 0 | 0 | - | a faire |
| 181 | `WikiOnly/OperatorsAA.md` | generee | 0 | 0 | 0 | - | a faire |
| 182 | `WikiOnly/OperatorsBC.md` | generee | 0 | 0 | 0 | - | a faire |
| 183 | `WikiOnly/OperatorsDH.md` | generee | 0 | 0 | 0 | - | a faire |
| 184 | `WikiOnly/OperatorsIM.md` | generee | 0 | 0 | 0 | - | a faire |
| 185 | `WikiOnly/OperatorsNR.md` | generee | 0 | 0 | 0 | - | a faire |
| 186 | `WikiOnly/OperatorsSZ.md` | generee | 0 | 0 | 0 | - | a faire |
| 187 | `WikiOnly/Overview.md` | page | 2 | 0 | 0 | - | a faire |
| 188 | `WikiOnly/References.md` | page | 0 | 0 | 0 | - | a faire |
| 189 | `WikiOnly/WritingModels.md` | page | 0 | 0 | 0 | - | a faire |
| | **Community** | | | | | | |
| 190 | `Community/Contribute.md` | page | 0 | 0 | 0 | - | a faire |
| 191 | `Community/Projects.md` | page | 9 | 0 | 0 | - | a faire |
| 192 | `Community/TrainingSession.md` | page | 3 | 0 | 0 | - | a faire |
| | **racine** | | | | | | |
| 193 | `AGENTS.md` | meta | 0 | 0 | 0 | - | a faire |
| 194 | `AnalysingCodePerformance.md` | page | 0 | 0 | 0 | - | a faire |
| 195 | `CLAUDE.md` | meta | 0 | 0 | 0 | - | a faire |
| 196 | `CallingR.md` | page | 2 | 0 | 0 | - | a faire |
| 197 | `Changelog.md` | meta | 0 | 0 | 0 | Toy Models; Visualization and User Interaction; models library | a faire |
| 198 | `CleaningGISData.md` | page | 0 | 0 | 0 | - | a faire |
| 199 | `Community.md` | page | 0 | 0 | 0 | - | a faire |
| 200 | `CreatingAReleaseOfGama.md` | page | 1 | 1 | 0 | - | a faire |
| 201 | `Developing-Plugins.md` | page | 2 | 2 | 1 | Library models | a faire |
| 202 | `DifferentialEquations.md` | page | 6 | 0 | 0 | Modeling/ | a faire |
| 203 | `Ensure-model-reproducibility.md` | page | 0 | 0 | 0 | - | fait |
| 204 | `Exhaustive-list-of-GAMA-Keywords.md` | page | 0 | 0 | 0 | - | a faire |
| 205 | `ExperimentAgent.md` | page | 0 | 0 | 0 | - | a faire |
| 206 | `ExportPluginTechnicalDocumentation.md` | page | 0 | 0 | 0 | - | a faire |
| 207 | `ExportingProjectsAsSimulationLaunchers.md` | page | 12 | 0 | 0 | - | a faire |
| 208 | `G__GraphicalEditor.md` | page | 30 | 0 | 0 | - | a faire |
| 209 | `GetGamaDevCodeUsingEclipsePlugin.md` | page | 0 | 0 | 0 | - | a faire |
| 210 | `HeadlessBatch.md` | page | 0 | 0 | 0 | - | a faire |
| 211 | `HeadlessLegacy.md` | page | 0 | 0 | 0 | - | a faire |
| 212 | `HeadlessServer.md` | page | 0 | 0 | 0 | - | a faire |
| 213 | `Home.md` | meta | 2 | 0 | 0 | - | fait (076c1d2) |
| 214 | `InstallingDevVersion.md` | page | 10 | 10 | 0 | - | a faire |
| 215 | `InteractiveConsole.md` | page | 1 | 0 | 0 | - | partiel (en-tete vs corps, infobulle, message sans experience) ; route Views > Show View... verifiee a l ecran et illustree (views_show_view_submenu.png) ||
| 216 | `Introduction-To-Gama-Java-API.md` | page | 1 | 1 | 0 | - | a faire |
| 217 | `Migrating-from-2025-06.md` | page | 0 | 0 | 0 | type: memorize | a faire |
| 218 | `Pedagogical-Materials.md` | meta | 0 | 0 | 0 | - | a faire |
| 219 | `PreviousConferences.md` | meta | 0 | 0 | 0 | - | a faire |
| 220 | `Resources_TrainingVideos.md` | meta | 0 | 0 | 0 | Gama 1.8 | a faire |
| 221 | `RunningHeadless.md` | page | 0 | 0 | 0 | - | a faire |
| 222 | `SIRAnalysis.md` | page | 1 | 0 | 0 | Models Library | a faire |
| 223 | `SIRAnalysis_step1.md` | page | 0 | 0 | 0 | - | a faire |
| 224 | `SIRAnalysis_step2.md` | page | 0 | 0 | 0 | - | a faire |
| 225 | `SIRAnalysis_step3.md` | page | 1 | 0 | 0 | - | a faire |
| 226 | `SIRAnalysis_step4.md` | page | 1 | 0 | 0 | - | a faire |
| 227 | `SIRAnalysis_step5.md` | page | 1 | 0 | 0 | - | a faire |
| 228 | `SIRAnalysis_step6.md` | page | 1 | 0 | 0 | - | a faire |
| 229 | `SIRAnalysis_step7.md` | page | 1 | 0 | 0 | - | a faire |
| 230 | `Save-and-restore-simulations.md` | page | 0 | 0 | 0 | - | a faire |
| 231 | `Team.md` | meta | 0 | 0 | 0 | library models | a faire |
| 232 | `Using-extensions.md` | page | 0 | 0 | 0 | - | a faire |
| 233 | `UsingGamaFlags.md` | page | 0 | 0 | 0 | - | fait (7abee93, f090e83 + doublon sur la priorite des proprietes JVM supprime : renvoie a Preferences#manage-preferences) |
| 234 | `Writing_Tests.md` | page | 1 | 0 | 0 | - | a faire |
| 235 | `_Sidebar.md` | meta | 0 | 0 | 0 | - | a faire |
| 236 | `developingGAMA.md` | page | 0 | 0 | 0 | - | a faire |


- 2026-11-12 (regles de statut) : **une page n'est pas « faite » tant qu'une illustration qu'elle doit est
  absente ou tirée d'une autre génération de l'interface.** Les lignes 27, 29, 30, 31 passent donc de « fait »
  a « partiel » : le texte a ete revu et corrige (et le reste acquis), mais les captures manquent. Le mot
  « fait » est reserve aux pages dont chaque affirmation d'interface est a la fois verifiee et illustree.
- 2026-11-12 (environnement de capture, seconde machine) : l'ordinateur est un MacBook Air M2 (16 Go) sous
  macOS. Etat reel des permissions, mesure et non suppose :
  * `hcu__GUI` **capture** (screen recording accordee au fournisseur) mais renvoie uniquement des metadonnees
    JSON a travers `execute_javascript` — l'image n'arrive pas jusqu'au modele, et aucun fichier n'est ecrit
    sur le disque (`find` sur /tmp, /var/folders, caches : rien). Sans fichier, `read_image` ne peut rien lire.
  * `hcu__GUI` **input** est refuse avant emission : `permission_denied`, « event-posting permission is
    required ». `hcu__AX` est refuse : « Accessibility permission is unavailable ». Donc ni lecture de l'arbre,
    ni clic : **impossible de piloter l'interface, et impossible de voir ce qu'on capture.**
  * `screencapture -x` depuis le shell echoue : « could not create image from display ».
  * Le shell tourne sous `Goose.app` **transloque** (`/private/var/folders/.../T/AppTranslocation/<hash>/d/Goose.app`) :
    le chemin change a chaque lancement, donc les permissions TCC accordees a l'app ne le suivent pas.
    **Correctif attendu du proprietaire de la machine : deplacer Goose.app dans /Applications (le sortir de
    ~/Downloads), le relancer, puis accorder a la fois Accessibilite et Capture d'ecran a cette app.** Sans
    cela, aucun lot de captures n'est realisable sur ce poste, et les lignes « partiel » ci-dessus restent
    ouvertes.
  * En attendant : `Gama.app` est installe (2026.11.0), il demarre (le processus monte, les FLAG s'affichent)
    et se laisse fermer ; lancer sans `-data` (l'ini produit contient deja `-data @noDefault`).

## Journal

- 2026-11-11 : revue de `EditingModels.md`, `WorkspaceProjectsAndModels.md`, `RunningExperiments.md`,
  `GamlReference.md`, `Home.md`, `UsingGamaFlags.md`, `Ensure-model-reproducibility.md`. Validateurs : 0 lien
  casse, 0 image manquante, `docs.py check` a 1 erreur (preexistante, page generee `Operators.md` ambigu).
  Fait marquant : la section headless de `RunningExperiments.md` documentait des options `-c/-t/-hpc/-v`
  qui n'existent pas dans `gama-headless.bat` (seuls `-m` et `-ws` sont parses) ; `UsingGamaFlags.md`
  omettait trois drapeaux sur sept ; `Ensure-model-reproducibility.md` donnait un exemple qui
  contredisait son propre conseil (`pref_parallel_simulations <- true` au lieu de `false`).
- 2026-11-11 (suite) : `PlatformAgent.md` **reecrite** : la page inventait huit actions GAML (`gama.preferences()`, `set_preference`, `open`, `play_package`, `run_tests`, `validate_workspace`, `validate_code`) qui n'existent pas ; ce sont les commandes socket du serveur headless (`ISocketCommand.java:54-114`). Provenance : ajoutee d'un bloc par `fa374e8`, et referencee dans `_Sidebar.md:35`.
- `InstallingPlugins.md` : le chemin d'entree etait "Help > Install new plugins ..." alors qu'il n'y a pas de menu Help ; remplace par **Support > Install third-party extensions...** (avec Install GAMA extensions... et Manage extensions..., lu dans gama.ui.navigator/plugin.xml:32-98 et InstallExtensionsContribution.java:84) ; categorie `Plugin models` obsolete remplacee par les categories reelles + `Clean and update workspace...` ; titre "HeadlessiInstallation" repare ; diagramme `dropins/` dont les caracteres de dessin etaient degrades en mojibake, reecrit en ASCII (verifie : UTF-8 sans BOM, 0 caractere de remplacement).
- `GamlEditorGeneralities.md` (partiel ->) : deux captures d'erreur publiees depuis l'application en reglages d'usine (ruban rouge "Error(s) detected", marque de gouttiere + message en ligne) ; legende de `general_view_model_with_error_explanations.png` corrigee (elle promettait la vue Validation, qui n'y apparait pas) ; la phrase sur les erreurs enregistrees precise desormais les colonnes de la vue Validation et le ruban. **Reste a verifier** : l'affirmation "le gutter rapporte deux ou plus erreurs (une sur l'instruction definissant le modele)" n'a pas pu etre confirmeee (un seul marque observe sur l'erreur `;` parasite) ; a retester sur un modele a accolade non fermee.
- 2026-11-11 (seconde machine, macOS) : le poste de ce lot n'est pas celui du prompt de passation. Release installee
  dans le dossier d'applications, code source de reference dans un checkout a cote du wiki, espace de captures dedie
  hors depot. Deux consequences materialisees dans le skill (commit `00e7711`) : `references/windows-capture-notes.md`
  devient `references/capture-notes.md` avec des noms de placeholders (`<GAMA_INSTALL>`, `<GAMA_LAUNCHER>`,
  `<CAPTURE_WORKSPACE>`, `<CAPTURE_DISPLAY>`, `<RAW_CAPTURES>`) que chaque agent remplit pour sa machine, et
  `screenshots.md` ne dit plus d'editer le magasin de preferences du systeme. Les deux commits de ce lot (skill et outil) ont ete consolides par le
  mainteneur en `00e7711` a 17:34, qui ajoute aussi `/tmp` et `*.pyc` a `.gitignore` ; `3e69ea6` et
  `506cc87` ne sont donc plus dans l'histoire de la branche. Le depot n'est **pas** en CRLF ici :
  252 des 256 fichiers `*.md` suivis sont en LF pur, 4 sont mixtes, 0 en CRLF ; la regle vraie est « preserve the
  file's current line endings » (`references/repository.md`), pas « ramener en CRLF ».
- 2026-11-11 : **un oracle de compilation pour les exemples GAML des pages**, sans fenetre ni souris. La release
  embarque une application headless ; en l'appelant en mode batch sur une experience `type: test`, `gama-headless.sh`
  sort 0 quand le modele se compile, et non-zero sinon. **Rien de plus** : le 11 au soir, des sondes ont montre qu'une
  `assert` fausse, une division par zero, un `write` et un `save` en chemin absolu dans un bloc `test` laissent tous
  la sortie a 0, sans stdout ni fichier. La page `tools.md` porte desormais la portee exacte de l'outil ; les
  affirmations comportementales d'une page ne peuvent pas s'appuyer sur ce test, seulement sur le code livre, les
  references generees ou l'observation de l'application. `docs(VariablesAndAttributes)` (357aebb) a
  ainsi ete verifie : les trois blocs de code de la page, extraits tels quels du Markdown, sont compiles (leur
  comportement n'est pas observable par cette voie) ;
  les affirmations negatives (variable temporaire inatteignable, attribut de macro-espece visible dans la
  micro-espece, attribut `global` nommable depuis n'importe quelle espece) sont confirmees en placant l'expression
  fautive dans une action **jamais appelee** — le modele est refuse a la compilation, donc pas a l'execution. Limite a
  connaitre : le message d'echec est generique ("GAMA encountered an error and crashed"), la trace ne precise ni
  fichier ni ligne ; l'oracle repond vrai/faux, pas pourquoi. Le detail de la methode est dans
  `skills/gama-documentation/references/tools.md` ("Checking a fact against the installed release").
- 2026-11-11 : **blocage des captures sur ce poste**. L'outil d'accessibilite (HCU `AX`) n'a pas la permission
  d'accessibilite macOS : `apps`/`observe`/`act` echouent avec `Accessibility permission is unavailable`, donc aucun
  libelle de menu ne peut etre lu, aucun element adressable, aucune capture verifiee par l'arbre. La capture d'ecran
  seule (`GUI`) fonctionne. Conformement au skill, les pages qui exigent une route illustree restent en attente et
  ne seront pas publiees avec une image non regardee. A signaler au mainteneur : accorder l'accessibilite au
  fournisseur Computer Use puis le redemarrer debloque le lot de captures (`menuCommand_*`, `inspectMonitor_*`,
  `batch_*`, `launch_*`, les vues Tests et Validation, et les 18 captures Eclipse de T5).
- 2026-11-11 : `PlatformDocumentation.md` (457c4af). Decouverte d'environnement importante pour les lots de
  liens : sur ce poste, le `python3` du PATH (build python.org 3.13) n'a pas de magasin de certificats, et
  `externallinks.py --check` repond alors `unverified` / `CERTIFICATE_VERIFY_FAILED` pour **toutes** les URLs
  HTTPS — ce qui ne veut pas dire qu'un lien est mort. Relance avec `/usr/bin/python3` ou
  `/opt/homebrew/bin/python3` : les deux formes de `www.eclipse.org` repondent 200. La regle est ecrite dans
  `skills/gama-documentation/references/external-links.md`.
