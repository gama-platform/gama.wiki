# Verdicts on the wiki illustrations

Human/agent verdicts per image, merged by `scripts/imageinventory.py --verdicts`. One row per image
already looked at; anything absent from this table has **not** been examined and must be opened.

Verdicts: `ok` (current interface, correct framing, illustrates its text), `reshoot` (must be captured
again), `review` (needs a decision), `delete` (no page references it), `missing` (referenced, absent).

| image | verdict | note |
|---|---|---|
| resources/images/runningExperiments/menuCommand_menu_experiment.png | ok | 2026-11, eight entries with accelerators, matches the AX tree |
| resources/images/runningExperiments/menuCommand_menu_agents.png | ok | Actions, Inspect experiment, Browse simulations..., Simulation 0 |
| resources/images/runningExperiments/menuCommand_menu_agents_individual.png | ok | menu of the simulation agent; caption corrected in 053c367 |
| resources/images/runningExperiments/menuCommand_menu_agents_user_command.png | ok | individual agent menu with Apply change color / Apply change shape |
| resources/images/definingGUIExperiment/user_command_inside_species2.png | ok | two-level pop-up menu of a display, agents visible |
| resources/images/runningExperiments/display_java2D.png | ok | Java2D display, recent Windows capture |
| resources/images/runningExperiments/displays_opengl.png | ok | new OpenGL 4 display: tilted world, X/Z triad, twelve toolbar icons |
| resources/images/runningExperiments/displays_fullscreen_toolbar.png | reshoot | publiée puis retirée le 12 nov.: lambeau sans la fenetre/la vue hote et sujets rognes; ancien fichier retabli |
| resources/images/runningExperiments/menuCommand_toolbar.png | reshoot | macOS, /Applications/GAMA1.8.app: status bar, buttons and theme are from 1.8 |
| resources/images/runningExperiments/menuCommand_toolbar_running.png | reshoot | publiée puis retirée le 12 nov.: lambeau sans la fenetre/la vue hote et sujets rognes; ancien fichier retabli |
| resources/images/runningExperiments/menuCommand_toolbar_running_with_info.png | reshoot | macOS GAMA 1.8, tooltip of the internal clock |
| resources/images/runningExperiments/menuCommand_toolbar_running_with_delay.png | reshoot | macOS GAMA 1.8, cycle-delay slider and tooltip |
| resources/images/runningExperiments/menuCommand_toolbar_running_with_info_multi_simu.png | reshoot | macOS GAMA 1.8, Toy Models path |
| resources/images/runningExperiments/menuCommand_menu_agents_multi_level.png | reshoot | macOS, Modeling/Multi-Level Usage (now Demos), agent menu said "Highlight" only |
| resources/images/runningExperiments/inspectMonitor_Agent_inspector.png | reshoot | macOS GAMA 1.8, Tutorials/Prey-Predator |
| resources/images/runningExperiments/displays_java2D_more_commands.png | reshoot | publiée puis retirée le 12 nov.: lambeau sans la fenetre/la vue hote et sujets rognes; ancien fichier retabli |
| resources/images/runningExperiments/batch_Information_bar.png | ok | 2026-11 native-density crop, mid-run: teal bar "Simulation 77: 22 cycles elapsed [00:00:22] (3" with pause, step, delay slider, reload, restart, close. The bar truncates its own text at the right edge; that is the product's behaviour, not a crop defect |
| resources/images/runningExperiments/batch_Parameters_pane_exhaustive.png | ok | 2026-11, Tests/Batch Tests/Batch Regression.gaml > many_not_kept: Parameters to explore (P 1.0), Batch experiment (Stop condition world.stop_sim()), Exploration experiment (exploration / Exhaustive / 3 / 300) - the four numbers agree with repeat: 100 over three sampled points |
| resources/images/runningExperiments/batch_Status_field_expanded.png | ok | 2026-11, status field opened as a journal during Recipes/Define Batch Experiments/Calibration.gaml > Genetic: header "15 simulations finished, 3 running, 0 waiting (" with the green arrows, then timestamped rows "Initializing simulations", "Instantiating agents", "Disposing Simulation 14", "infection_rate -: 0.22 dying_proba -: 0.1", "Reveal End of Document (finished)". The separators of the counter line are vertical bars in the product. Rows and field clip their own text at the panel width |
| resources/images/runningExperiments/batch_Parameters_pane_genetic.png | ok | 2026-11, Recipes/Define Batch Experiments/Calibration.gaml > Genetic: Parameter space "infection_rate (41) * dying_proba (20) = 820", Calibration method "Method genetic, fitness = minimize nu…, min of 3 simulations for each solution", Best fitness 6.0, plus the five genetic facets. "Last fitness" of the previous capture does not exist in the build |
| resources/images/runningExperiments/launch_editor_launch.png | reshoot | macOS wsGamaRel_1.8; the visible code still uses `experiment "3D with mem" type: memorize`, contradicting the record facet documented since |
| resources/images/runningExperiments/interactive-console.png | reshoot | input-line hint covers the end of the answer; recapture without hovering, with -NoFocus |
| resources/images/workspaceProjectsAndModels/navigator_categories.png | reshoot | Models pane collapsed to a strip (categories not visible) and console shows a failed command |
| resources/images/editingModels/general_new_file.png | reshoot | macOS, wsGamaRel_1.8 workspace |
| resources/images/editingModels/general_new_project.png | reshoot | macOS, wsGamaRel_1.8 workspace |
| resources/images/editingModels/general_view_model_with_preferences.png | reshoot | macOS, wsGamaRel_1.8 workspace |
| resources/images/editingModels/global_view_model_with_local_history_menu.png | reshoot | macOS, wsGamaRel_1.8 workspace |
| resources/images/editingModels/global_view_model_with_local_history_compare_menu.png | reshoot | macOS, wsGamaRel_1.8 workspace |
| resources/images/editingModels/validation_model_with_info_and_hover.png | reshoot | macOS, wsGamaRel_1.8 workspace |
| resources/images/editingModels/editor_format_the_text_in_contextual_menu.png | reshoot | macOS /Users/ben, wsGamaRel_1.8 |
| resources/images/definingGUIExperiment/parameters_possible_values.png | reshoot | macOS /Users/ben, "New Model.gaml" |
| resources/images/tutorials/predator_prey_inspector.png | reshoot | macOS, msi.gama.models, Tutorials/Predator Prey |
| resources/images/comodel/comodel_urban_traffic.png | reshoot | D:\GamaGitMars msi.gama.models, Features/Co-model Usage path |
| resources/images/recipes/gitWithGama/CreateRepositoryButton.png | reshoot | macOS, Gama1.8ReleaseWorkspace |
| resources/images/workspaceProjectsAndModels/navigator_error.png | reshoot | macOS, wsGamaRel_1.8 |
| resources/images/project/GENSTAR_poc.png | review | macOS, genstar plugin of an external team: re-shoot or ask the authors |
| resources/images/graphicalEditor/installing_graphical_editor.JPG | delete | referenced by no page, duplicate of the graphical_editor copy |
| resources/images/graphical_editor/installing_graphical_editor.JPG | delete | referenced by no page; two spellings of the folder exist |
| resources/images/workspaceProjectsAndModels/navigator_library_2_folders_expanded.png | delete | orphan since the categories were rewritten to Data/Demos/Recipes/Tests/Tutorials/User |
| resources/images/workspaceProjectsAndModels/navigator_plugin_models.png | delete | orphan, same rewrite |
| resources/images/runningExperiments/launch_button_switch.png | reshoot | macOS GAMA 1.8; shows the green "Experiment ready" bar that the page still describes |
| resources/images/runningExperiments/launch_editor_different_types_of_experiment.png | review | gros plan du ruban 1.8 avec la legende « GUI exp » (orange), « Batch exp » (rouge), « Memorize exp » (bleu) et cinq pictogrammes encadres. `memorize` est bien une facette du produit (Statements.md:885, presente dans ChartLayerStatement.class) mais son statut d'*experiment type* en 2026-11 n'a pas pu etre etabli : le mode batch refuse toute experience qui porte un display, type valide ou non (voir tools.md). A trancher dans l'interface, ou en lisant la table des types enregistreurs |
| resources/images/runningExperiments/launch_navigator_launch.png | reshoot | macOS wsGamaRel_1.8, Toy Models path, and the code shows `type: memorize` |
| resources/images/runningExperiments/launch_prefs_auto_run.png | ok | panneau de preferences courant (onglets Interface/Editors/Execution/Displays/Data and Operators, barre basse Revert to defaults / Advanced... / Import... / Export... / Cancel / Save). Chaque libelle nomme par les pages a ete confronte au build installe : « Auto-run experiments when they are launched » existe (pref_experiment_auto_run, groupe Experiments de l'onglet Execution, defaut false au constant pool de GamaPreferences$Runtime) ; « Text color of errors » 210,155,156 et « Text color of warnings » 255,201,162 ; « Automatically open an editor and point at the faulty part of the model if an error or a warning is thrown ». Le verdict precedent (« re-check against 2026-11 ») est leve faute de desaccord |
| resources/images/runningExperiments/launch_run_several_simulations.png | reshoot | macOS 1.8; composition is good (four displays plus the comparison plot) so re-shoot it the same way |
| resources/images/runningExperiments/parameters_simple_parameter_view.png | ok | recent light-theme capture; simple and complex types with slider bounds, matrix and colour choosers |
| resources/images/runningExperiments/errors_view_div0.png | ok | Errors view with "Division by zero" and the stack of enclosing statements |
| resources/images/runningExperiments/errors_view_nilagent.png | ok | Errors view with "Cannot evaluate name as the target agent is nil" |
| resources/images/runningExperiments/inspectMonitor_browse_result.png | ok | Browse view of the prey population: attributes panel, filter field, table |
| resources/images/runningExperiments/inspectMonitor_browse_additional_actions.png | ok | arrows 1 and 2 match the numbered list (Browse a species, save as csv) |
| resources/images/runningExperiments/inspectMonitor_browse_menu.png | reshoot | macOS GAMA 1.8: "Browse prey population..." under Population of prey and the green "Experiment reloaded" bar; the wording of the population submenu must be read on 2026-11 before the sentence describing it is kept |
| resources/images/runningExperiments/inspectMonitor_add_monitor.png | reshoot | macOS (Gama Platform menu bar, "Layout Display (Experimental)", "Other..."); the claim it illustrates, Add Monitor in the Views menu, was nevertheless verified correct for 2026-11 |
| resources/images/optimizingModels/grid_execution_sequential.png | ok | regular checkerboard: the predictable order claimed by the text |
| resources/images/optimizingModels/grid_execution_parallel.png | ok | two cells break the checkerboard, which is exactly what the text says happens in parallel mode |
| resources/images/optimizingModels/aggregation_methods_duration.png | ok | bar chart of five ways of summing a grid; renamed from grid_field_output, which described the wrong thing |
| resources/images/optimizingModels/string_building_durations.png | ok | duration of simple concatenation for 100k, 200k, 300k characters, matching the table above it |
| resources/images/optimizingModels/concatenation_durations.png | ok | the two series and the six values quoted by the page are all readable |
| resources/images/callingR/rjava_plugin_selection.png | reshoot | Eclipse Install dialog of GAMA 1.8.2 (update site .../experimental/1.8.2, 2022 build numbers); the page text is version neutral, only the picture is old |
| resources/images/callingR/rjava_trust_plugin.png | reshoot | same period: the bundles listed are ummisco.gaml.extensions.rjava and ummisco.gaml.feature.rjava |
| resources/images/project/projects_slam_b.png | ok | logo of SLAM-B FairCarboN |
| resources/images/project/projects_simple.png | ok | logo of SIMPLE |
| resources/images/project/projects_moovhanoi.png | review | macOS screenshot of an old Gama showing /Users/tuannghiat in the title bar: ask the authors for a current, cropped image |
| resources/images/project/projects_comokit.png | ok | epidemic curves and district maps, no interface chrome |
| resources/images/installationAndLaunching/windows_high_dpi_properties.png | ok | matches the sentence: properties, Compatibility tab, Change high DPI settings circled |
| resources/images/installationAndLaunching/windows_high_dpi_override.png | ok | matches the sentence: Override high DPI scaling behavior checked, System selected |
| resources/images/exploringModel/happy_people_vs_groups.png | ok | renamed from batch_experiment_result; the curve matches the parameter swept by the batch |
| resources/images/exploringModel/three_simulations_permanent_plot.png | ok | three displays plus the permanent plot, exactly the experiment the page opens |
| resources/images/manipulateOSMDatas/01_get_openstreetmap.png | ok | screenshot of the OpenStreetMap web site, not of GAMA |
| resources/images/manipulateOSMDatas/02_quickosm_plugin.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/03_import_and_open_osm_file.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/05_open_attributes.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/06_check_existing_fields.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/07_select_buildings.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/08_save_selected_features.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/09_field_calculator.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/10_creating_attribute_1.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/11_creating_attribute_2.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/12_creating_attribute_3.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/13_check_and_save_modifications.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/14_select_parks.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/15_modify_lines.png | ok | QGIS 3 dialog, consistent with the step it illustrates |
| resources/images/manipulateOSMDatas/16_final_gama.png | reshoot | the GAMA window still shows the Help menu and the green Experiment ready bar of the previous interface |
| resources/images/multiParadigmModeling/euler_discrete_and_continuous.png | ok | two stacked S/I/R plots, the upper one stepped, the lower one continuous, as the page says |
| resources/images/workspaceProjectsAndModels/navigator_categories.png | ok | 2026-11 light theme, six categories with their explanation and counters, nothing selected (replaces the dark capture where the Models pane was a strip) |
| resources/images/workspaceProjectsAndModels/navigator_first.png | ok | full window, red box around the Models view; welcome page, console at gaml>, MEM indicator |
| resources/images/workspaceProjectsAndModels/navigator_menu_search.png | ok | filter field filled with 'bdi', tree restricted to the matching projects and models, cross to clear visible |
| resources/images/workspaceProjectsAndModels/navigator_inspect_model.png | ok | Ant Foraging.gaml expanded: Uses (4 resources), Tags (9), five 'Experiment <name> | Double-click to run' nodes |
| resources/images/workspaceProjectsAndModels/navigator_tags.png | ok | Tags node expanded, each tag followed by 'Double-click to search' |
| resources/images/workspaceProjectsAndModels/navigator_uses_correct_paths.png | ok | Uses node with ant.png/ant.svg/fire-ant.obj/soil.jpg and their relative paths |
| resources/images/workspaceProjectsAndModels/navigator_experiments.png | ok | the five experiment nodes with their run icon; not buttons, and the label says double-click |
| resources/images/runningExperiments/menuCommand_toolbar.png | ok | 2026-11 experiment toolbar: pencil, green status pill 'Simulation 2: 0 cycle elapsed [00:00:00] (3 threa...' with its dropdown, run, step, cycle-delay slider, reload, step back, close (replaces macOS GAMA 1.8) |
| resources/images/runningExperiments/menuCommand_toolbar_running.png | reshoot | publiée puis retirée le 12 nov.: lambeau sans la fenetre/la vue hote et sujets rognes; ancien fichier retabli |
| resources/images/runningExperiments/parameters_simple_parameter_view.png | ok | Parameters view of the '3 Simulations' experiment: header 'Parameters for simulation Simulation 2', groups Environment and Population, Signals, the two group arrows and the More... menu |
| resources/images/preferences/pref_interface_pane.png | ok | new: Interface tab, groups Startup, Menus, Console, Simulations, Navigator |
| resources/images/preferences/pref_theme_pane.png | ok | new: Theme tab (never documented until now) |
| resources/images/preferences/pref_editors_pane.png | ok | new: Editors tab |
| resources/images/preferences/pref_execution_pane.png | ok | new: Execution tab |
| resources/images/preferences/pref_displays_pane.png | ok | new: Displays tab, groups Presentation and Behavior..., Default Chart Properties, Default Rendering Properties, OpenGL Rendering Properties |
| resources/images/preferences/pref_network_pane.png | ok | new: Network tab (never documented until now) |
| resources/images/preferences/pref_data_and_operators_pane.png | ok | new: Data and Operators tab |
| resources/images/preferences/pref_advanced_pane.png | ok | new: Advanced tab, groups graphics optimisations, Tests, not fully tested, considered safe |
| resources/images/preferences/pref_open_mac.png | a_supprimer | macOS capture showing a 'Help' menu that 2026-11 no longer has; replaced in Preferences.md by a screenshot-needed marker for the Support menu |
| resources/images/workspaceProjectsAndModels/navigator_error.png | ok | 2026-11 clair : Broken Model.gaml pastille rouge encadree de rouge, Valid Model.gaml pastille verte encadree de vert ; les deux fichiers ont ete crees par l'assistant (User > New > Project, puis copier/coller) |
| resources/images/workspaceProjectsAndModels/navigator_user_expanded.png | ok | architecture creee par l'assistant projet : Wiki_Captures > includes + models | 2 models |
| resources/images/workspaceProjectsAndModels/navigator_update_library.png | ok | menu contextuel d'une categorie de la bibliotheque, encadre rouge sur Clean and update workspace... ; confirme que 'Update library' n'existe pas et que Copy/Paste/Delete/Refresh sont grisles |
| resources/images/workspaceProjectsAndModels/navigator_menu_copy_paste.png | ok | menu contextuel d'un fichier .gaml, encadre sur Copy/Paste (Imported by..., Reveal in OS, Local history..., Export as playable model... visibles |
| resources/images/workspaceProjectsAndModels/navigator_delete_dialog.png | ok | dialogue Delete Resources avec sa case 'Delete project contents on disk (cannot be undone)' decochee par defaut |
| resources/images/workspaceProjectsAndModels/navigator_demos_expanded.png | ok | nouvelle image (remplace navigator_models_library_expanded.png, categorie Library disparue) |
| resources/images/workspaceProjectsAndModels/navigator_models_library_expanded.png | a_supprimer | supprimee : la categorie Library n'existe plus telle quelle ; la page pointe desormais vers navigator_demos_expanded.png |
| resources/images/workspaceProjectsAndModels/navigator_uses_non_correct_paths.png | reshoot | attend un modele dont le chemin de ressource est faux ; le modele est cree par l'assistant, il reste a typer image_file('...inexistant...') puis a capturer le nœud Uses vide |
| resources/images/workspaceProjectsAndModels/navigator_imports.png | reshoot | le modele Ant Foraging Tests.gaml de la bibliotheque possede un nœud Imports (vers Ant Foraging.gaml) : a capturer avec encadre, comme navigator_inspect_model.png |
| resources/images/editingModels/general_new_model_file.png | ok | assistant New GAML file, onglet Model : Name, Container + Browse, File name, Skills, Control (reflex), sections Advanced / Attributes / Documentation, table des attributs avec Add/Remove/Redefine/Initial value/Update |
| resources/images/preferences/pref_theme_pane.png | ok | remplacee par une capture mesuree : groupes UI (Follow the theme of the OS, Theme to apply, Use custom theme backgrounds), Syntax highlighting configurations (Configuration=Custom, Load/Save as), Syntax coloring (light theme) avec les 17 types de token et leurs cases Bold/Italic |
| resources/images/Installation/gamaInstall-windows1.png | reshoot | Windows Defender SmartScreen de "App: GAMA Platform 1.8.2" (2022) ; le cadre contient deux exemplaires superposes de la boite, dont un rogne, avec de larges marges blanches. Le type de dialogue reste celui que Windows affiche : a reprendre sur l'installeur 2026-11, sous Windows (D12) |
| resources/images/Installation/macOS-dragndrop.jpg | reshoot | le raccourci Applications, qui est la destination nommee par la phrase, n'est pas dans le cadre : la fleche pointe hors de l'image, sur le fond d'ecran. La legende dit desormais ce que l'image montre (l'icone et le geste), pas ce qu'elle devrait montrer |
| resources/images/Installation/macOS-confirmOpen.png | ok | dialogue Gatekeeper nommant "Gama.app" ("is an app downloaded from the internet") avec Open / Show Web Page / Cancel ; la phrase du texte cite desormais ce libelle |
| resources/images/Installation/ubuntuinstall.png | reshoot | page GNOME Software du paquet gama-platform, Version 1.8.2, source GAMA_1.8.2_Linux_05.04.22_5b4ecd09.deb, "Updated: Never" ; le bon controle (Install) est montre mais toutes les etiquettes viennent de 1.8.2 ; a reprendre sous Ubuntu |
| resources/images/installationAndLaunching/1.workspace_choice.png | ok | dialogue GAMA Models Workspace (macOS) : champ GAMA Workspace avec son arrow-drop, case Remember, Browse..., Clone existing workspace, Cancel, OK ; le texte nomme desormais ces controles |
| resources/images/installationAndLaunching/2.workspace_choice2.png | ok | "New Directory" : "/Path/to/your/workspace does not exist. Would you like to create a new workspace here and proceed ?" avec No/Yes. La legende demandait de "cliquer sur OK" : ce bouton n'existe pas dans cette boite |
| resources/images/installationAndLaunching/2.workspace_choice3.png | ok | "Different version of the models library" : "The workspace contains a different version of the models library. Do you want to proceed anyway ?", No/Yes. Le texte affirmait que l'avertissement "offre la possibilite de creer un nouvel espace de travail" : il ne le fait pas |
| resources/images/installationAndLaunching/3.workbench_window.png | reshoot | GAMA 1.8 macOS (titre "wsGamaRel_1.8 - /Applications/GAMA_1.8.app/...ummisco.gama.ui.shared_1.7.0.201908010650/welcome/welcome.html - Gama"), menu Help, categories Library models / Plugin models / Test models / User models, filtre "Find model...", barre "No simulation running", badge 1.8. Les parties que la legende nomme (Models, Validation, Interactive console) sont correctes et existent toujours ; les categories et le menu Help non plus |
| resources/images/installationAndLaunching/5.welcome_page.png | delete | menu Help de GAMA 1.8 avec l'entree "Welcome page" surmontee d'une fleche : 2026-11 n'a pas de menu Help et le point d'entree qui rouvre la page n'est pas connu. Retire de la page au profit d'un marqueur SCREENSHOT NEEDED ; orpheline jusqu'a ce que le mainteneur la supprime ou qu'une reprise la remplace |
| resources/images/installationAndLaunching/trouble_menu_about_gama.png | reshoot | menu application de GAMA 1.8 macOS (« Gama Platform » avec About Gama Platform, Preferences ⌘,, Services, Hide, Quit) sur un workbench 1.8 (menu Help, « Find model... », Library/Plugin/Test/User models). Sur le build installe, CFBundleName = « Gama » et l'entree About est contribuee dans menu:support (plugin.xml de gama.ui.shared) uniquement hors macOS. A reprendre sur 2026-11, macOS et Linux/Windows |
| resources/images/installationAndLaunching/trouble_dialog_about_gama.png | reshoot | boete « About Gama » de « GAMA Platform - V1.8.0 » (copyrights jusqu'en 2019). Le bouton Installation Details y est bien montre mais le numero de version publie la capture |
| resources/images/installationAndLaunching/trouble_dialog_configuration.png | review | « Gama Installation Details » de 2015 (Windows, -product ms1.gama.application.product, runtime-time-gama1.7.Eclipse3_8_2.product, win32/x86_64, date du 6 novembre 2015). Les onglets et les deux boutons (Copy to Clipboard, View Error Log) correspondent encore a ce que decrit le texte, qui les nomme desormais ; la capture reste de 2015 |
| resources/images/installationAndLaunching/trouble_log_file.png | delete | Explorateur Windows de 2015 montrant un fichier `log` dans .metadata/.plugins/org.eclipse.ui.workbench/. Sur deux espaces de travail reels de cette release, ce dossier ne contient aucun `log` (dialog_settings.xml, workingsets.xml seulement) : le journal est .metadata/.log, qui existe la ou des erreurs ont ete enregistrees. L'image enseigne un chemin faux ; remplacee par la phrase correcte, a reprendre ou supprimer |
| resources/images/installationAndLaunching/trouble_memory_status.png | ok | « 212M of 2048M » avec l'icone corbeille : exactement les deux nombres et le bouton que decrit le paragraphe |
| resources/images/installationAndLaunching/trouble_gama_ini.png | reshoot | Gama.ini du build macOS x86_64 de 2019 : equinox.launcher_1.5.300.v20190213-1655, launcher cocoa.macosx.x86_64_1.1.1000, -nl ${target.nl}, -noverify, -Xms256m/-Xmx2048m. Le build documente a gama-launcher.jar, launcher 1.2.1400 aarch64, -Xms4G/-Xmx16G, -Dosgi.requiredJavaVersion=25 et pas de -noverify : la capture montre aux lecteurs des lignes que leur fichier ne contient plus |
| resources/images/installationAndLaunching/up1.menu_install.png | delete | menu Help de GAMA 1.8 macOS (Check for updates, Install new plugins..., Installation details, Welcome page, Preferences) sur le navigateur 1.8. La barre de menus 2026-11 n'a pas de menu Help et ces entrees vivent dans Support. Retire de la page au profit d'un marqueur SCREENSHOT NEEDED ; orpheline jusqu'a decision du mainteneur |
| resources/images/installationAndLaunching/up2.dialog_install.png | ok | premiere page du wizard Install (Available Software) : champ Work with, Add..., Manage..., Select All/Deselect All, les cinq cases d'options et « There is no site selected. » |
| resources/images/installationAndLaunching/up3.dialog_install_2.png | reshoot | liste des features du noyau en version 1.7.0.201908120656 avec « Work with: ummisco.gama.product - http://updates.gama-platform.org » (http, ancien id de produit). La case « Group items by category » decochee et encadree illustre bien le conseil, mais tout le reste vient de 1.7 (2019) |
| resources/images/installationAndLaunching/up3.dialog_install_3.png | reshoot | page Install Details (« Your original request has been modified ») avec les memes features 1.7.0.201908... et les id ummisco.gama.feature.* ; le mecanisme decrit par le texte est bon, les donnees non |
| resources/images/installationAndLaunching/up4.dialog_install_4_licence.png | reshoot | page Review Licenses, bouton radio « I accept the terms of the license agreements » encadre ; la liste des licences montre « [Enter License Description here.] », le libelle vide par defaut de p2 — a verifier sur la release documentee (anomalie produit, voir audit) |
| resources/images/installationAndLaunching/up5.warning_install.png | ok | boiete « Security Warning » : « Warning: You are installing software that contains unsigned content... », boutons **Install anyway / Details >> / Cancel**. Le texte disait « click OK » : ce bouton n'existe pas dans cette boite |
| resources/images/installationAndLaunching/up6.install_restart.png | ok | « Software Updates : Would you like to restart Gama to apply the changes? » avec No / **Restart Now** ; le nom du produit y est « Gama », coherent avec le build installe |
| resources/images/installationAndLaunching/up7.open_advanced.png | ok | barre basse du panneau de preferences 2026-11 : Revert to default, **Advanced...** encadre, Import..., Export..., Cancel, Save ; les onglets Interface/Editors/Execution/Displays/Data and Operators |
| resources/images/installationAndLaunching/up8.prefs_update.png | ok | page Automatic Updates des preferences Eclipse : « Automatically find new updates and notify me » encadree, Update schedule (last check: never), Look for updates each time Gama is started, Download options, When updates are found, Directly show update wizard, **Apply and Close** encadre — chaque libelle correspond exactement aux chaines du paquet p2 installe |
| resources/images/runningExperiments/inspectMonitor_Inspector_highlight.png | ok | inspecteur de prey166, menu Actions ouvert sur Highlight, et l'agent avant/apres encadre d'un rectangle cyan — verifie la phrase sur la couleur de surbrillance |
| resources/images/runningExperiments/inspectMonitor_Inspector_change_highlight_color.png | ok | onglet **Displays** des preferences, groupe Default Rendering Properties, « Default highlight color » = 0,200,200 encadre et fleche — la ou la page envoyait le lecteur vers « Preferences/Display » |
| resources/images/runningExperiments/inspectMonitor_monitor.png | ok | vue Monitors avec « Number of preys: 192 » et « Number of predators: 1 », chacun ses boutons pause et suppression, et la barre pause/recharger/ajouter |
| resources/images/runningExperiments/inspectMonitor_monitor_definition.png | ok | champ Title « Total number of agents » et champ Expression « length(prey) + length(predator) » entoure du rectangle **vert** d'expression acceptee — verifie la regle rouge/vert decrite par la page |
| resources/images/runningExperiments/launch_experiment_running.png | new | perspective Simulation de la release avec les deux displays TimeSeries et PhasePortrait, Parameters a gauche, Console en bas (zoom natif) |
| resources/images/runningExperiments/launch_experiment_toolbar.png | new | barre de controle d'une experience en cours: selecteur "Simulation 0: 0 cycle elapsed [00:00:00]", run, step, curseur de duree, reload, kill |
| resources/images/runningExperiments/launch_experiment_param.png | new | vue Parameters, trois categories declarees par le modele (Prey, Predator, Integration method), repliees; les deux icones ronds et le menu a trois points en haut |
| resources/images/runningExperiments/display_layer_actions.png | delete | retiree le 12 nov.: image sans contexte (menu seul 222x316 / 721x768), remplacee par un marqueur qui dit comment la refaire |
| resources/images/workspaceProjectsAndModels/navigator_model_context_menu.png | delete | retiree le 12 nov.: image sans contexte (menu seul 222x316 / 721x768), remplacee par un marqueur qui dit comment la refaire |
