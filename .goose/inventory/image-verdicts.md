# Image review status

One row per reviewed image. A verdict records whether the illustration matches its current use in the wiki.

Verdicts: `ok` (matches its use), `reshoot` (needs a current readable capture), `review` (needs a content decision), `delete` (unreferenced or superseded), `missing` (referenced file absent).

| image | verdict | note |
|---|---|---|
| resources/images/installationAndLaunching/installPlugin_details.png | ok | Windows capture from the GAMA 2026-11 extension catalogue. The selected Constraint and Linear Solvers feature and its description are readable. SHA-256: F18CCE88F7F71C49A5F92D776A271AB619A8F773564E1C8A301D66475F5C89DF. |
| resources/images/installationAndLaunching/installPlugin_licences_current.png | ok | Windows capture of the Review Licenses page for Constraint and Linear Solvers 1.0.0.202611101004; the GPLv3 text and both choices are readable. SHA-256: 46550A9F37D5C4D1CED8F01CDEFC53073DA4F6386B779B9E63C067148D1702BA. |
| resources/images/installationAndLaunching/welcome_page_current.png | ok | GAMA 2026-11 Welcome page with its four destination links and logo; cropped to the page content. SHA-256: C251B0298F4B1E79B4C4E5D528C306A7D564A2D3E13C235D1CE1EA1D56D456F3. |
| resources/images/editingModels/validation_preferences_annotations.png | ok | Windows capture of General > Editors > Text Editors > Annotations in GAMA's advanced preferences. The path and Errors row are outlined; the Show in controls remain unobscured. SHA-256: 037A03C1136C4B1B01ED0D57F3C1CB7BDADC43FE34E5D9F2AA633B795FD23AF4. |
| resources/images/tutorials/road_traffic.png | ok | Current Windows capture from the packaged GAMA 2026-11 app after 73 cycles (12 h 10), showing the road-status chart and people-objective pie chart. The crop removes the window title and yellow desktop border; GIS path controls are collapsed. |
| resources/images/editingModels/editor_outline_minimap_current.png | ok | Current GAMA modeling window with Navigator, a readable GAML editor, Outline and Navigation minimap visible together. Cropped to remove the window title and yellow desktop border. |
| resources/images/editingModels/editor_options_validation_current.png | ok | Current GAMA Editor options menu showing Automatic validation enabled and Validate now. SHA-256: C5D4321D70B0C96EB7B74F2D2A7BE734372C714C1CE793AD4826BA696EBB8920. |
| resources/images/editingModels/editor_options_edition_current.png | ok | Current GAMA Editor options and Edition submenu showing the automatic closing controls. SHA-256: 5BE5327C10B74BBDD064053B7FA8EF1CF9019ED0701E044C4622A97DD92D1976. |
| resources/images/editingModels/validation_clean_workspace_current.png | ok | Current GAMA File menu with Clean and Validate All; the full menu through Exit is visible. SHA-256: 181B6C9B9AFB3CD42F321B1A81B2CE938AD7DC6430F636EA053ADDC881396156. |
| resources/images/manipulateBasicSpecies/burst_the_baloon.png | reshoot | 742x552 raster; one balloon is clipped at the canvas edge. Replace with an uncropped native-resolution capture. |
| resources/images/manipulateBasicSpecies/connect_the_neighbors.png | reshoot | 574x567 raster; the model output is readable but small. Replace with a native-resolution capture of the display. |
| resources/images/manipulateBasicSpecies/torus.png | ok | Clearly contrasts an agent crossing an edge with its reappearance on the opposite side. |
| resources/images/multiParadigmModeling/equation.png | ok | Legible 1524x638 SIR trajectory plot; supports the link to the differential-equation example. |
| resources/images/optimizingModels/string_building_durations.png | review | Chart is legible, but the image omits duration units and benchmark configuration. |
| resources/images/optimizingModels/grid_execution_sequential.png | ok | Clear grid output showing the regular sequential pattern. |
| resources/images/optimizingModels/grid_execution_parallel.png | ok | Clear grid output showing the changed cell pattern. |
| resources/images/optimizingModels/concatenation_durations.png | review | Chart is legible, but the image omits duration units and benchmark configuration. |
| resources/images/optimizingModels/aggregation_methods_duration.png | review | Chart is legible, but the image omits units and benchmark configuration. |
| resources/images/runningExperiments/menuCommand_menu_experiment.png | reshoot | Menu is clipped at the left edge and the title exposes the private `capture-home` workspace; retake the complete Experiment menu with its parent menu bar and simulation context. SHA-256: C522597A0679E4ECB6E0276CBDF12A1396815BE7AB2E3FFBF9CC03FE03463ECF. |
| resources/images/runningExperiments/menuCommand_menu_agents.png | ok | Matches the documented content. |
| resources/images/runningExperiments/menuCommand_menu_agents_individual.png | ok | Matches the documented content. |
| resources/images/runningExperiments/menuCommand_menu_agents_user_command.png | ok | Matches the documented content. |
| resources/images/definingGUIExperiment/user_command_inside_species2.png | delete | No longer supports the current text. |
| resources/images/definingGUIExperiment/user_command_inside_expe.png | ok | Current Windows capture from the packaged GAMA 2026-11 application; experiment-level commands are visible as buttons in the Parameters view. |
| resources/images/installationAndLaunching/trouble_memory_preferences.png | ok | Windows capture from packaged GAMA 2026-11; the Execution tab shows the Memory group and disabled maximum-memory field, with the UI note directing changes to Gama.ini. SHA-256: 68E71B431387814A77F8668F06E2098DECC216748BA723F01D415052999DE9BD. |
| resources/images/installationAndLaunching/trouble_gis_cache_preferences.png | ok | Windows capture from packaged GAMA 2026-11; the Data and Operators tab shows the in-memory shapefile caching control. SHA-256: 3114B938D21E137FC3834DE27D233046DA6D81B2A1E3EF67E2C1C378481D98AD. |
| resources/images/definingGUIExperiment/input_cmd.png | reshoot | Replace with a current native-resolution capture without workspace-specific details. |
| resources/images/definingGUIExperiment/layers_size_position.png | ok | Clear diagram of layer position and extent. |
| resources/images/definingGUIExperiment/parameters_3_category.png | reshoot | Replace the demo model and workspace-specific capture with a current native-resolution image. |
| resources/images/definingGUIExperiment/parameters_possible_values.png | reshoot | Replace the demo model and workspace-specific capture with a current native-resolution image. |
| resources/images/runningExperiments/display_java2D.png | ok | Full Java2D simulation display with useful map detail and toolbar context; no visible capture outline. SHA-256: 6F74B90A7CE148D3B34946526800AB1AD0E97882A26A4C5C63F27369C5E5FB07. |
| resources/images/runningExperiments/displays_opengl.png | ok | Full 3D simulation display with readable terrain, agents, axes and controls; no unrelated desktop content. SHA-256: DE2C0AB000055ABD8D9C0763A9115F25004D074F13D5B7CF567C5EE28B363D30. |
| resources/images/runningExperiments/displays_fullscreen_toolbar.png | delete | Unreferenced or superseded. |
| resources/images/runningExperiments/displays_fullscreen_context.png | ok | Fullscreen Java2D display retains the simulation and both toolbar groups in context. SHA-256: D1F50F379F93B9BC4392AF0821C50CF5077AF6646075FC63C9568113C6017A8A. |
| resources/images/runningExperiments/displays_fullscreen_toolbar_experiment.png | reshoot | 284x28 strip has no surrounding interface to locate the experiment controls; replace with a readable contextual detail or remove if the full-screen capture is sufficient. SHA-256: 4B1866D2A8708EC4B1E129EC20DD9EBF18E6B9676A890D0840F72097B45C3343. |
| resources/images/runningExperiments/displays_fullscreen_toolbar_display.png | reshoot | 326x28 strip has no surrounding interface to locate the display controls; replace with a readable contextual detail or remove if the full-screen capture is sufficient. SHA-256: 8DA9D6BB9B30C2FA3C988F0676927E7DB68E5E1A3F87B54A4DB1CB443882D277. |
| resources/images/runningExperiments/menuCommand_toolbar.png | reshoot | The 650x38 strip shows the toolbar but gives no context for its location; retake a broader simulation-perspective image at readable native resolution. SHA-256: 7AB67CA071BBC4A3D0B21338777DCC6F0CE228FA3506F1C264F540D2A9BFA06C. |
| resources/images/runningExperiments/menuCommand_toolbar_running.png | reshoot | The 650x38 strip shows the running state but no context; retake a broader simulation-perspective image with the full toolbar visible. SHA-256: 5B6FCBD29EB852B4ADA45C117E0DE8F5050104AC4619497E6291E8135C3E1FEE. |
| resources/images/runningExperiments/menuCommand_toolbar_running_with_info.png | reshoot | The information popover is legible but cropped to 420x130, with too little surrounding toolbar context; retake it open in the current simulation perspective. SHA-256: 10273AC1D0C16D40570DDA33515BB5BF470FD26F359E832766BE45F7E336D709. |
| resources/images/runningExperiments/menuCommand_toolbar_running_with_delay.png | reshoot | The 340x22 slider crop has no surrounding toolbar, making its position and purpose unclear; recapture the control in context. SHA-256: 97EEDB0A558C978A73D564A3393338C7A6882A54831014F8F0F0E22C0E4B8B96. |
| resources/images/runningExperiments/menuCommand_toolbar_instantiating_agents.png | reshoot | The 200x200 journal crop does not show the status field that opens it or the simulation perspective; retake the opened journal with its trigger visible. SHA-256: EA2C01C120B11CE987B150FC6E017E6CAC854E9729520C197AF91EE10516945C. |
| resources/images/runningExperiments/menuCommand_toolbar_running_with_info_multi_simu.png | reshoot | The 330x160 information popover is too small to read reliably and lacks the toolbar context; retake with the status bar trigger and all simulation rows readable. SHA-256: 397ACF0038BB98C3D5D5053110FD82100A456D38DFF7C467A960B57C19BFE0D1. |
| resources/images/runningExperiments/menuCommand_menu_agents_multi_level.png | reshoot | Multi-level menu is cut away from its trigger and shown against a fragment of blue display; recapture the path from the clicked agent through the submenu, with the complete popup and a callout on the submenu entry if needed. SHA-256: 47EE042EDB7A45912480EB9462A76051116009691942BAE15512871B06E1E88E. |
| resources/images/runningExperiments/menuCommand_menu_agents.png | reshoot | 196x114 crop shows only the popup, without its Agents menu trigger or simulation perspective; recapture the route in context. SHA-256: C1F9A5E9D89DB2388D3D7B1E5F34F07563B31BA7F59CDDE13A4354CCEF2EDAB3. |
| resources/images/runningExperiments/menuCommand_menu_agents_individual.png | reshoot | 202x138 popup crop omits the Simulation 0 route and surrounding display; recapture with the parent menu visible and a tight callout on the action being described. SHA-256: D56C2D7A27B26474B16262977F0D36F135DE19DAA043F87DE5511A9E2F0A6F71. |
| resources/images/runningExperiments/menuCommand_menu_agents_user_command.png | reshoot | 212x184 menu crop has no model or simulation context; recapture the user-command route with the complete parent menu and a restrained callout on the relevant entry. SHA-256: 87C26C40F2A08681320D3333791F06406A5D9D1B873080D30D6CCA2E660285DD. |
| resources/images/runningExperiments/inspectMonitor_Agent_inspector.png | reshoot | The inspector is truncated at the right edge, tiny at 420x270 and from the older interface; retake a complete, readable inspector in the current Windows build. SHA-256: FE7B68767625045126DAEE5E3C09ED288DE141BD165C566AB9455B93DA7C5E2A. |
| resources/images/runningExperiments/displays_java2D_more_commands.png | reshoot | Context menu and Presentation submenu are legible and retain the map, but the capture needs a current Windows retake with a tight callout on the parent Presentation row to make the submenu route explicit. SHA-256: CAC883E829B2BEEF23966680A97C5254701A3EB72F7AEBE7B6CADA78411F048B. |
| resources/images/runningExperiments/batch_Information_bar.png | ok | Matches the documented content. |
| resources/images/runningExperiments/batch_Parameters_pane_exhaustive.png | ok | Matches the documented content. |
| resources/images/runningExperiments/batch_Status_field_expanded.png | review | Journal content supports the explanation, but the capture includes a large blank region below the entries and an unnecessary window frame. Trim to the complete journal content. SHA-256: 277BFB8431E656FCE497392736AE3F09BB79B00B7C477DB504D5A7CBD61DE281. |
| resources/images/runningExperiments/batch_Parameters_pane_genetic.png | ok | Current light interface shows the full genetic calibration panel and values described by the page; all relevant rows are visible. SHA-256: C387EB1ABCF40B4C47083F2D69F155B06DE3FC40B086AB23B2E96BDBDA4CE1A5. |
| resources/images/runningExperiments/launch_editor_launch.png | reshoot | Replace with a current, readable capture. |
| resources/images/runningExperiments/interactive-console.png | reshoot | The current console command is visible, but its output includes raw `<pre>` markup and the text is soft at 533x460; capture a clean, readable response in the current build. SHA-256: 08AC8D769773E73028A0862146DD09CE301F201FD73154BDED28E8A07EB249CC. |
| resources/images/runningExperiments/interactive-console-context.png | reshoot | The console sits below Models as described, but the 535x1310 layout leaves a large empty central region and makes both panes small; rebalance the perspective before capture. SHA-256: 71CB2EA6FEF4AED23C8C0E0E65AA13E696640902FDF4EB1891C86DA976337A61. |
| resources/images/workspaceProjectsAndModels/navigator_categories.png | ok | GAMA 2026-11 on Windows; native 535x250 crop shows the current category labels and icons. SHA-256: ac8f0338f0d4835bbaf1331bd33884d33c0e9c66579bb07c7e46855b2e7e0910. |
| resources/images/workspaceProjectsAndModels/navigator_close_result.png | ok | GAMA 2026-11 on Windows; native 330x55 detail crop shows the User category and closed project entry. SHA-256: 34867629d96e237d2491ee7cf8593c708d938693a23ac68bc69446dee18b62f2. |
| resources/images/workspaceProjectsAndModels/navigator_menu_close.png | ok | Current Windows project context menu with Close Project and the selected project visible; colored display strip is excluded. SHA-256: EFB91D9165A6A4693ABC07BA4B4988BB04D288BF587F9F17B28008325AB5D9F6. |
| resources/images/workspaceProjectsAndModels/navigator_menu_copy_paste.png | ok | Current Windows model context menu with Copy and Paste enabled and highlighted; colored display strip is excluded. SHA-256: 13E835E4E2680F859FA8E8590C180450DCF8C6A17F9C4A966590535251D766A5. |
| resources/images/workspaceProjectsAndModels/navigator_menu_delete.png | ok | Current Windows project context menu with Delete highlighted; project contents are not removed, and the colored display strip is excluded. SHA-256: D6C4F7889BA11676516F370719EB7905AEDB80447987C5E4AEAFE108A297BDB9. |
| resources/images/workspaceProjectsAndModels/navigator_delete_dialog.png | ok | Current Delete Resources prompt with the project-removal question and unchecked disk-deletion option; the location field is excluded. |
| resources/images/workspaceProjectsAndModels/navigator_model_context_menu.png | ok | Current Windows model context menu with Navigator entries visible; the colored edge strip is cropped out. SHA-256: 6BB0E0F7C4485EC1359D13EBDEB5B423987DE3A100A7FCFF61B1B2DB4061641F. |
| resources/images/editingModels/general_new_file.png | ok | Current User category context menu with the New submenu and model, test, file and folder entries visible. Cropped to remove the yellow window border. |
| resources/images/editingModels/general_new_project.png | ok | Current User category context menu with New > Project visible. Cropped to remove the yellow window border. |
| resources/images/editingModels/general_view_model_with_preferences.png | reshoot | Replace with a current, readable capture. |
| resources/images/editingModels/global_view_model_with_local_history_menu.png | ok | Current Windows capture shows the Editor options menu and the Show versions command in the editor context; the colored outer display outline is cropped. |
| resources/images/editingModels/global_view_model_with_local_history_compare_menu.png | ok | Current GAMA Windows capture shows a saved version selected in the Versions view and the Compare with current command. Cropped to the pane; the yellow display outline is excluded. |
| resources/images/editingModels/validation_model_with_info_and_hover.png | reshoot | Replace with a current, readable capture. |
| resources/images/editingModels/editor_format_the_text_in_contextual_menu.png | reshoot | Replace with a current, readable capture. |
| resources/images/editingModels/general_new_project2.png | ok | Current New GAMA Project dialog with project name, optional group and project options visible. Cropped to remove the yellow window border. |
| resources/images/editingModels/general_new_model_file.png | ok | Current New model wizard with the Model tab, fields and collapsible sections visible. Cropped to remove the yellow window border. |
| resources/images/editingModels/general_view_model_with_error.png | ok | Current editor screenshot of an unclosed GAML block with the parser message and matching Validation entry, resource and line. Cropped to remove the yellow window border. |
| resources/images/editingModels/general_view_model_with_error_explanations.png | delete | Superseded by the current unmarked capture at `general_view_model_with_error.png`, which shows the editor error and matching Validation entry. |
| resources/images/editingModels/general_view_model_with_experiment.png | delete | The current empty model screenshot at `general_view_model.png` shows the default GUI experiment and its launch control. |
| resources/images/editingModels/editor_context_menu.png | ok | Current GAML editor context menu shows Toggle Comments, Format, Rename Element and Preferences beside the editor. Cropped to remove the yellow window border. |
| resources/images/editingModels/general_view_model_with_preferences.png | delete | Superseded by `editor_context_menu.png`, which shows Preferences and the current editor context menu. |
| resources/images/editingModels/general_new_experiment_file.png | ok | Current Standalone experiment wizard with a workspace model selected, a generic author value and the GUI/Headless choice visible. Cropped to remove the yellow window border. |
| resources/images/editingModels/general_view_model.png | ok | Current empty GAML model with a GUI experiment in the editor beside the User project tree. Cropped to remove the yellow window border. |
| resources/images/editingModels/general_editor_preferences.png | ok | Windows capture from packaged GAMA 2026-11 opened through the GAML editor context menu; the Editors tab, font option and light-theme syntax colours are readable. SHA-256: 935CC42C1962688B5A2F4E2FE03C25AAA994742CCFA8F5E0383089A06A460BA6. |
| resources/images/editingModels/editor_navigation_in_editor.png | ok | Current GAMA editor search field in its toolbar, with a tight outline around the control. SHA-256: B064BAF62995E8CC9A9A5E66C1FCB5D985672DF607D9EEC9D901F2E6178C10FD. |
| resources/images/editingModels/editor_show_outline.png | reshoot | Replace with a current, readable capture. |
| resources/images/editingModels/editor_model_with_mini-map.png | reshoot | Replace with a current, readable capture. |
| resources/images/editingModels/editor_options_presentation.png | ok | Current GAMA Editor options and Presentation submenu with the command labels readable. SHA-256: 3D9F836F22365672D14187FFBCD595E2874A8612BACA043C230B23C2B81106E6. |
| resources/images/editingModels/editor_context_menu.png | missing | Referenced by a page; capture the image or remove the reference. |
| resources/images/editingModels/editor_options_edition.png | missing | Referenced by a page; capture the image or remove the reference. |
| resources/images/editingModels/validation_controls.png | missing | Referenced by a page; capture the image or remove the reference. |
| resources/images/editingModels/validation_error.png | ok | The Validation view groups a syntax error under Errors and shows its message; resource and workspace paths are excluded. SHA-256: 7BCE216D787339BD285C6141192CEBBBED591CAA1B96C613ED8C6E76038D468C. |
| resources/images/editingModels/validation_imported_error.png | missing | Referenced by a page; capture the image or remove the reference. |
| resources/images/editingModels/validation_action_clean.png | reshoot | Replace with a current, readable capture. |
| resources/images/runningExperiments/launch_navigator_current.png | ok | Navigator shows a shipped Road Traffic model expanded to its road_traffic experiment entry. Cropped to the view without the yellow display edge. |
| resources/images/installationAndLaunching/modeling_perspective_current.png | ok | Modeling perspective overview shows Navigator, a shipped Road Traffic model in the editor, Outline, Validation and Console; colored display strips are excluded. SHA-256: 6A0A5A9CB2299C34A863A4DCE1D1621EA1F2A2E6040CCE3937E20B6D89F22BC2. |
| resources/images/workspaceProjectsAndModels/import_menu_file_import.png | ok | Current GAMA Windows File menu shows the Import submenu with Project... and Individual file... entries; colored display strip is excluded. SHA-256: FC25441C339B0A6286547B3DECBDC126A9D361AA7F3F1B7C0DDA8BE841DFC588. |
| resources/images/workspaceProjectsAndModels/import_dialog_import_projects.png | ok | Current Import GAMA projects dialog shows root-directory and archive choices and available options before a source is selected; no local path is shown. |
| resources/images/workspaceProjectsAndModels/import_dialog_import_external_files.png | ok | Current GAMA Windows Individual File dialog shows Disk and Archive source choices. |
| resources/images/workspaceProjectsAndModels/import_dialog_import_destination.png | ok | Import Destination dialog shows the open Example project selected as the target for imported files. |
| resources/images/editingModels/general_view_model_side_by_side.png | ok | Current GAMA Windows capture shows the GAML editor split into two side-by-side areas. Cropped to the editor panes; the yellow display outline and unrelated views are excluded. |
| resources/images/editingModels/global_view_model_with_local_history_side_by_side.png | reshoot | The current change view must use a neutral, user-facing model and show a real saved revision comparison. |
| resources/images/definingGUIExperiment/parameters_possible_values.png | reshoot | Replace with a current, readable capture. |
| resources/images/tutorials/predator_prey_inspector.png | reshoot | Replace with a current, readable capture. |
| resources/images/comodel/comodel_urban_traffic.png | reshoot | Replace with a current, readable capture. |
| resources/images/recipes/gitWithGama/CreateRepositoryButton.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/workspaceProjectsAndModels/navigator_error.png | ok | Matches the documented content. |
| resources/images/project/GENSTAR_poc.png | review | Resolve the content decision before reuse. |
| resources/images/graphicalEditor/installing_graphical_editor.JPG | delete | Unreferenced or superseded. |
| resources/images/graphical_editor/installing_graphical_editor.JPG | delete | Unreferenced or superseded. |
| resources/images/workspaceProjectsAndModels/navigator_library_2_folders_expanded.png | delete | Unreferenced or superseded. |
| resources/images/workspaceProjectsAndModels/navigator_plugin_models.png | delete | Unreferenced or superseded. |
| resources/images/runningExperiments/launch_button_switch.png | reshoot | Replace with a current, readable capture. |
| resources/images/runningExperiments/launch_editor_different_types_of_experiment.png | review | Resolve the content decision before reuse. |
| resources/images/runningExperiments/launch_navigator_launch.png | reshoot | Replace with a current, readable capture. |
| resources/images/runningExperiments/launch_editor_current.png | reshoot | 500x185 crop makes the road_traffic launch button and editor context too small to read; capture a larger editor area around the control. SHA-256: E077AE0069701D442E4E32E50CA9552DB467FE6C5949D2143C41101C4BF92B63. |
| resources/images/runningExperiments/launch_prefs_auto_run.png | ok | Matches the documented content. |
| resources/images/runningExperiments/launch_run_several_simulations.png | reshoot | Replace with a current, readable capture. |
| resources/images/runningExperiments/parameters_simple_parameter_view.png | ok | Current GAMA 2026-11 Parameters view with grouped Ant Foraging numeric parameters and field/slider controls; colored display strip is excluded. SHA-256: 7B397BD66622190DBF67F9447B8A12EC51E5D29AD8B0F13AEB6BDAD2180131CE. |
| resources/images/runningExperiments/parameters_view_more_menu_current.png | reshoot | Current menu entry is highlighted, but the red frame is cut at the right image edge and a blue neighboring display strip remains; reframe the complete menu and relevant Parameters context. SHA-256: 2E59E09083A36F26CCA1E132A5006A18F3F98003F14DCFDE870A17AC3ED1F932. |
| resources/images/sirAnalysis/betad_report.png | review | Text report is represented as a black-background raster rather than selectable text; decide whether to replace it with a short report excerpt in a code block. SHA-256: D456CDC039DE93025BDD108B5228F44CD0117617F226F9CF6F7D30411AFB6397. |
| resources/images/sirAnalysis/morris_report.png | review | Report text is legible but shown as a black-background raster; prefer a selectable excerpt if the report output is the subject. SHA-256: 27B873654ED402CDD129469D7F20FC20582417284301B8632D10510D5E83DE0F. |
| resources/images/sirAnalysis/sobol_report.png | review | CSV report is crisp and complete, but a text/table excerpt would be selectable and avoid a black-background screenshot; decide based on the tutorial's output format. SHA-256: 36E9E620DCDB2A59D7643A6CEA8CD69DD58C5BE288707AF87A4677FFB7CC86AE. |
| resources/images/sirAnalysis/stochanalysis_report.png | review | The report image says 100 samples and 25 maximum replications, while the paragraph immediately below says the checked-in report used 10 and 20; resolve this mismatch against the source report and model. SHA-256: EA30044CC2D24E3B01E3B0A4ABA5C3816AA99C7D60C6655A027C7F23598421BA. |
| resources/images/sirAnalysis/sir_display_and_dynamics.png | reshoot | Self-produced SIR tutorial UI is in the dark theme and has a largely empty population panel; recapture in the default light theme with a meaningful simulation state. SHA-256: 3BB98EF2D5AE2D98298CF46C73AF22B5DCC39413683402081474671D3B3B2503. |
| resources/images/splashscreens/splash_1_1.png | ok | Historical splash screen is used as a period image on Older Versions; its vintage appearance is the subject, with no extraneous capture frame. SHA-256: F30BC51E9307C8F9059BCE19EA003E0A54B6BAF6A761ABB7D1C47E114A416F9D. |
| resources/images/splashscreens/splash_1_3.png | ok | Historical GAMA 1.3 splash screen is used in the version history; the old logo and URL are part of the artifact, not capture pollution. SHA-256: DD55FF8B204FB73F9C13B29CFF03452A830C352F8A63B0FC01390CC7FB8A774F. |
| resources/images/splashscreens/splash_1_4.png | ok | Historical GAMA 1.4 splash screen is appropriate to the version-history page; the product samples and former platform URL are part of the original artwork. SHA-256: AC72B8CC599D5E03547E762607552462B83D6E843BCACCCA725746DB54361416. |
| resources/images/splashscreens/splash_1_5.png | ok | Historical GAMA 1.5 splash screen is appropriate to the version-history page and has no capture artifacts. SHA-256: 2A9E5E4A9922BB830C233C2F424967C5EF08624F7E61E807EF217F686AE81A21. |
| resources/images/splashscreens/splash_1_6.png | ok | Historical GAMA 1.6 splash screen is appropriate to the version-history page and has no capture artifacts. SHA-256: 8D877CA939F2651F75695F2914EFCEA30F35E44E9EC3B6383280D5CBD3C05465. |
| resources/images/splashscreens/splash_1_61.png | ok | Historical GAMA 1.6.1 splash screen is appropriate to the version-history page and has no capture artifacts. SHA-256: 50A5329AFEA0F16E96F69B24A06D165687856750BCABB219B78A651D031BC51E. |
| resources/images/splashscreens/splash_1_7.png | ok | Historical GAMA 1.7 splash screen is appropriate to the version-history page and has no capture artifacts. SHA-256: DC5098E0329F2C4A0472D5061CE98D4C2BE54D967C963AEA5A4E2A95DF2BA929. |
| resources/images/splashscreens/splash_1_8.png | ok | Historical GAMA 1.8 splash screen is appropriate to the version-history page; its former project URL is part of the original artwork. SHA-256: 6D4408AE9241CDF46C4E7C7FA7015DE15758D4C4C35FB2356671A914499640D4. |
| resources/images/splashscreens/splash_1_8_1.png | ok | Historical GAMA 1.8.1 splash screen is appropriate to the version-history page; its former project URL is part of the original artwork. SHA-256: 01E6842B8279F77D1E19443326D5BF200CCF5B9E9A2557F2D39301255AC5CC37. |
| resources/images/splashscreens/splash_1_8_2.png | ok | Historical GAMA 1.8.2 splash screen is appropriate to the version-history page; its former project URL is part of the original artwork. SHA-256: 303A97E9BACBB20509172F3E17AC25678D0EEA949592F5406D7B63B80A53E51D. |
| resources/images/splashscreens/splash_1_9.png | ok | Historical GAMA 1.9 splash screen is used for the release it represents; its dark background and former URL are part of the original artwork. SHA-256: 9BC7DF3EE304E8FF734B6A53DA763FA82D6932FB424253651138F773F86622A6. |
| resources/images/splashscreens/splash_1_9_2.png | review | Historical 1.9.2 art includes an upside-down duplicate of the logo across the upper half; confirm this is the intended original artwork before keeping it as the release splash. SHA-256: 157E0587A19D22D862C89F5FA60F80F7D7E2416A40CF81F069E6487137269DAE. |
| resources/images/splashscreens/splash_1_9_3.png | review | Historical 1.9.3 art also shows mirrored, inverted logo elements; confirm the original artwork before deciding whether to retain this asset. SHA-256: F01CDF8FD5185BC0EBB66BAC830EE71BCADA9AA017CA452D5F7F905240CA0A0A. |
| resources/images/splashscreens/splash_2025-06.png | ok | GAMA 2025-06 splash artwork clearly labels the release and is appropriate to the version-history page. SHA-256: 1940113FCA137B3630ADA5CD48D241DF2CBB8E3DDC1B25EB3DC79597E7A75CB4. |
| resources/other/trainingSession/SiemReap2015/photos/group.JPG | ok | Historical group photograph clearly documents the Siem Reap training event described on the page. SHA-256: D0686E6494643A01AE20A9EF3D6B6DC8971C6C8217061389149EFC626AF12FF0. |
| resources/other/trainingSession/SiemReap2015/photos/group_Alexis.JPG | ok | Historical photograph shows participants working with a trainer at a computer during the event described on the page. SHA-256: F27391FDE5116BB2ED25034D9684306CA3144ADD46715781AF8A193CD4A5E63F. |
| resources/other/trainingSession/SiemReap2015/photos/theorie.JPG | ok | Historical photograph shows the training room and projected GAMA presentation, matching the theoretical part described on the page. SHA-256: F0C4D2BE1E33ED1F3C78D224DF813AA64FC8C30F6929A4933798D58FBDE516BD. |
| resources/images/tutorials/Incremental_model1.png | reshoot | The 2026-11 Windows interface is current and clean, but the model is at 12,998 cycles and all displayed agents are red; capture the initial SI state with both susceptible and infected agents visible. SHA-256: 09FB1A2FB4D0B0EE50C738F3CEF14E77FCE778DB842B05E136B5E81072F2CD05. |
| resources/images/tutorials/Incremental_model2.png | reshoot | 2026-11 interface is current, but all agents are infected after 9,484 cycles and a run tooltip overlays the toolbar; capture an intermediate spread state and park the pointer away. SHA-256: CB2B3C69F640CE3BE5E1CDE949CE7107311E796132FB6DB4633A2A372D9A617C. |
| resources/images/tutorials/Incremental_model3.png | reshoot | Current interface and map/chart are visible, but the 27,500-cycle model is at its terminal all-infected state; recapture while both susceptible and infected agents remain. SHA-256: 393D7FE9C528C73645CE962D152C98ECE1D0DEE8DACE3B6E325DECFFA9A76423. |
| resources/images/tutorials/Incremental_model4.png | reshoot | Current road map and chart are complete, but at 3,350 cycles the infection has already reached its terminal state; capture a representative intermediate state with both populations visible. SHA-256: 6A77F28C0739B560E9219ED994CADAF44FA646A661AADB9976719B0AA1F25183. |
| resources/images/tutorials/Incremental_model5.png | reshoot | Current 3D display and chart are present, but the infection has reached its terminal state after 3,350 cycles and the 3D map is relatively small; capture a representative intermediate state with the world framed more prominently. SHA-256: 530E50937F53AD5C33890F60FA76D2D6A6914D1FD6DEAB33EB76667445295F8C. |
| resources/images/tutorials/Incremental_model6.png | reshoot | The model is at 24,671 cycles and the 3D map occupies only a small part of the display; recapture at an informative intermediate state with the 3D world framed to fill the view. SHA-256: 9EF051D3001FF8CF0E52558DD47084B461BC67CE70CC5E3BFF31548C61B614F9. |
| resources/images/tutorials/Luneray.jpg | ok | Clear location collage supports the tutorial introduction by connecting France, Luneray and local views. SHA-256: 98A1521B75CF495D281CDD2909845F445E2FA6D5BEF424E706D91A4C6669A1A8. |
| resources/images/tutorials/buildings_display.png | review | 82x134 image of an individual building is very small; verify that the page uses it as a native model sprite and that a larger source is unavailable. SHA-256: CAC956154390404DBA0BB0A8B07E5EC67DBFB15DDEF8F92FEA102995E40E45B8. |
| resources/images/tutorials/forager_training.png | reshoot | Training charts are populated and legible, but the GAMA interface uses a dark theme; recapture the RL model and charts with default light settings. SHA-256: 91E5A3A626551AD28280A2477CC2ECCCA7ACF5314437DC6D9E0A3B70BE209062. |
| resources/images/tutorials/incremental_model.png | reshoot | Current interface is in the light theme, but the SIR chart is near its terminal state after 1,746 cycles with almost all agents infected; capture a useful intermediate spread state and frame the 3D model more prominently. SHA-256: AEC70D800A710D5F8959E37BFC73F59B1AF99C4CEB017365FC31781236BDDEB2. |
| resources/images/tutorials/luneray1.png | reshoot | This tutorial capture is from GAMA 1.8 on macOS and exposes `/Users/ben/Dev/wsGAMARel1.8`; replace it with a current packaged-build capture of the tutorial's model. The black outer area is transparent in the PNG. SHA-256: 13AE876FE5BBEACB4047E684B10ABBB32092FBBE0CEFD29AE52F86AA4C95EEDF. |
| resources/images/tutorials/luneray2.png | reshoot | GAMA 1.8 macOS capture exposes a private source path and outdated interface; replace it with a current capture of the step 2 model. The black outer area is transparent in the PNG. SHA-256: E645BB2BEDA61B5FB548ADDAF5563DF9D414E09B77A3EB9D8F14A2207F8CF1B8. |
| resources/images/tutorials/luneray3.png | reshoot | GAMA 1.8 macOS capture exposes a private repository path and outdated interface; replace it with a current capture of the step 3 model. The black outer area is transparent in the PNG. SHA-256: ED8F9DB4BA3DCDA1A0D4DC8B9DCE6563F4C77F0000CA15318333BD7640DC1ACD. |
| resources/images/tutorials/luneray4.png | reshoot | GAMA 1.8 macOS capture exposes a private path and outdated interface; replace it with a current capture of the step 4 model. The black outer area is transparent in the PNG. SHA-256: 39A6145BD84F90A6C3983F3DC3F26564F3C85820C93775E97B194062367D8B0C. |
| resources/images/tutorials/luneray5.png | reshoot | GAMA 1.8 macOS capture exposes a private source path and outdated interface; replace it with a current capture of the step 5 model. The black outer area is transparent in the PNG. SHA-256: 70A3B30E56FE0B9CCAC5FE4B4A379578C6FC917FF457625485029D24EB6EE456. |
| resources/images/tutorials/parent_species.png | review | Clear parent-child relationship, but a simple species hierarchy should be an editable inline Mermaid diagram; the current image also has broken alt text. SHA-256: 6E162345768BE44008E60791F30CB5E5234869AAFF40CDB63C13C4142C05D961. |
| resources/images/tutorials/people_display.png | review | The 158x228 raster is a low-resolution model object with a hard black area around the figure; check the model's original asset and whether the intended object is fully visible before use. SHA-256: D86BDAE608758C9E00FE8AFAC33DEC21E371FABE29F9202FCF1B7F9BBE9285C4. |
| resources/images/runningExperiments/launch_run_several_simulations_current.png | ok | Current GAMA experiment window with three active Ant Foraging simulations and a populated comparison chart; relevant controls and full chart remain visible. SHA-256: 13AAE6E7CBFC4DAA0502DCF002458DCE70A622291A77B9035C2FA83CC49D32C1. |
| resources/images/runningExperiments/errors_view_div0.png | reshoot | Error stack is readable but shown in the older interface; reproduce the division-by-zero example in the current build and retain its complete Errors view. SHA-256: 9382553EA794EF25200822F5382CB95C26E62DD60BB74599CBEF439AF23213C9. |
| resources/images/runningExperiments/errors_view_nilagent.png | reshoot | Warning stack is readable but shown in the older interface; reproduce the nil-agent example in the current build and retain its complete Errors view. SHA-256: ACEC0C6CA18E6F59DE54DD6CF64D92D397228AE436740FFCADDF4C2E8963B2E0. |
| resources/images/runningExperiments/inspectMonitor_browse_result.png | reshoot | Browser table is clipped at the right and bottom edges, so headers and rows are incomplete; resize the view or columns and recapture all relevant content. SHA-256: 5937853BF3FCEBEDE6207DCCF99E994FE0A25A9403E870EAC1BEF949B9E417D6. |
| resources/images/runningExperiments/inspectMonitor_browse_additional_actions.png | reshoot | Numbered arrows cover parts of the toolbar controls and the capture uses an older UI; retake the Browser commands in the current build with tight callouts that do not obscure the buttons. SHA-256: B453C2F6E92276AD3E92369A61C3589C89F5509F5D8F02F7BA3F2575D1F8BF37. |
| resources/images/runningExperiments/inspectMonitor_browse_menu.png | reshoot | macOS menu capture is from the older interface and includes an installation path in its title bar; retake the population submenu path in the current Windows build with its parent menu visible. SHA-256: 905D1EDF2F95B64B89E1D365414A0E3B406E120653BD5A557CC9940A66F35F00. |
| resources/images/runningExperiments/inspectMonitor_add_monitor.png | reshoot | Views menu route is legible but shown in the older interface; retake it in the current build while retaining the simulation perspective context and the complete menu. SHA-256: 5909B51D95E4B9B03B6D6A0BC3F5905D1B2CE7875BD23B27602BF0A333E5FA36. |
| resources/images/runningExperiments/inspectMonitor_parameters_monitors.png | ok | Current light GAMA interface shows the collapsed Monitors section in the Parameters view with enough surrounding model context. SHA-256: 154538AC3D020D0556517722179864561BA87B211E92CEB8B06B663658F7C91F. |
| resources/images/optimizingModels/grid_execution_sequential.png | ok | Matches the documented content. |
| resources/images/optimizingModels/grid_execution_parallel.png | ok | Matches the documented content. |
| resources/images/optimizingModels/aggregation_methods_duration.png | ok | Matches the documented content. |
| resources/images/optimizingModels/string_building_durations.png | ok | Matches the documented content. |
| resources/images/optimizingModels/concatenation_durations.png | ok | Matches the documented content. |
| resources/images/callingR/rjava_plugin_selection.png | reshoot | Replace with a current, readable capture. |
| resources/images/callingR/rjava_trust_plugin.png | reshoot | Replace with a current, readable capture. |
| resources/images/project/projects_slam_b.png | ok | Matches the documented content. |
| resources/images/project/projects_simple.png | ok | Matches the documented content. |
| resources/images/project/projects_moovhanoi.png | ok | The application title and global toolbar are cropped out; the project and display controls remain fully framed. |
| resources/images/project/projects_comokit.png | ok | Matches the documented content. |
| resources/images/project/HKA_visual.JPG | reshoot | The image is a soft-focus photograph of a display; use a direct, sharp project image. |
| resources/images/project/cityscope.png | review | Project context is clear, but the small interface labels are not readable at the published size. |
| resources/images/installationAndLaunching/windows_high_dpi_properties.png | ok | Matches the documented content. |
| resources/images/installationAndLaunching/windows_high_dpi_override.png | ok | Matches the documented content. |
| resources/images/exploringModel/happy_people_vs_groups.png | ok | Matches the documented content. |
| resources/images/exploringModel/three_simulations_permanent_plot.png | ok | Matches the documented content. |
| resources/images/manipulateOSMDatas/01_get_openstreetmap.png | review | The export interface is clearly captured but may have changed; verify current OpenStreetMap UI before keeping step-specific guidance. |
| resources/images/manipulateOSMDatas/02_quickosm_plugin.png | review | The QGIS plugin dialog is sharp, but the displayed QuickOSM release is from 2022; verify current plugin UI before retaining exact install steps. |
| resources/images/manipulateOSMDatas/03_import_and_open_osm_file.png | reshoot | Sharp capture, but it exposes a machine-specific workspace path; replace with a generic project path. |
| resources/images/manipulateOSMDatas/05_open_attributes.png | ok | Matches the documented content. |
| resources/images/manipulateOSMDatas/06_check_existing_fields.png | ok | Matches the documented content. |
| resources/images/manipulateOSMDatas/07_select_buildings.png | ok | Matches the documented content. |
| resources/images/manipulateOSMDatas/08_save_selected_features.png | ok | Matches the documented content. |
| resources/images/manipulateOSMDatas/09_field_calculator.png | reshoot | The interface and field labels are visibly blurred at native size; replace with a sharp capture. |
| resources/images/manipulateOSMDatas/10_creating_attribute_1.png | reshoot | The field setup text is visibly blurred at native size; replace with a sharp capture. |
| resources/images/manipulateOSMDatas/11_creating_attribute_2.png | reshoot | The function code and controls are too soft to read reliably; replace with a sharp capture. |
| resources/images/manipulateOSMDatas/12_creating_attribute_3.png | ok | Matches the documented content. |
| resources/images/manipulateOSMDatas/13_check_and_save_modifications.png | ok | Matches the documented content. |
| resources/images/manipulateOSMDatas/14_select_parks.png | ok | Tight map crop shows the selected park polygons in yellow; the oversized frame and unrelated interface areas are excluded. SHA-256: AB836C00B6E6CB0A5508C1EE828BE44BE84D8E305029ACD636573898FA4CD11C. |
| resources/images/manipulateOSMDatas/15_modify_lines.png | ok | Matches the documented content. |
| resources/images/manipulateOSMDatas/16_final_gama.png | reshoot | Replace with a current, readable capture. |
| resources/images/multiParadigmModeling/euler_discrete_and_continuous.png | ok | Matches the documented content. |
| resources/images/workspaceProjectsAndModels/navigator_first.png | ok | Current Windows Navigator categories and their descriptions, cropped without a surrounding callout. SHA-256: 89058A03CCE4BCF5963D5A9127E0E31469B1C93B31A81344F9AD8BB297B062D6. |
| resources/images/workspaceProjectsAndModels/navigator_menu_search.png | ok | GAMA 2026-11 on Windows; native 535x700 crop shows the BDI search result with current category counts and icons. SHA-256: 45980ed39d892c307e29cb68f8568b25f649e0f44926ef267560a9cda8f201f6. |
| resources/images/workspaceProjectsAndModels/navigator_inspect_model.png | ok | Matches the documented content. |
| resources/images/workspaceProjectsAndModels/navigator_tags.png | ok | Matches the documented content. |
| resources/images/workspaceProjectsAndModels/navigator_uses_correct_paths.png | ok | Matches the documented content. |
| resources/images/workspaceProjectsAndModels/navigator_experiments.png | ok | Navigator crop shows the model experiment entries and launch labels; unrelated source text and arrow annotation are excluded. SHA-256: 301A7C8118333F4C34B821181A69BF54F33961823C62554901B382D43457E624. |
| resources/images/workspaceProjectsAndModels/navigator_user_expanded.png | ok | Matches the documented content. |
| resources/images/workspaceProjectsAndModels/navigator_update_library.png | ok | Matches the documented content. |
| resources/images/workspaceProjectsAndModels/navigator_demos_expanded.png | ok | GAMA 2026-11 on Windows; native 535x800 crop shows the expanded Demos tree with current project icons and readable labels. SHA-256: 16bd7151a9550a4c1c04ae704eae7e2f5e5c49aea192fbf5e8015c1f7c2f5a18. |
| resources/images/workspaceProjectsAndModels/navigator_models_library_expanded.png | delete | Unreferenced or superseded. |
| resources/images/workspaceProjectsAndModels/navigator_uses_non_correct_paths.png | reshoot | Replace with a current, readable capture. |
| resources/images/workspaceProjectsAndModels/navigator_imports.png | reshoot | Replace with a current, readable capture. |
| resources/images/Installation/gamaInstall-windows1.png | reshoot | Replace with a current, readable capture. |
| resources/images/Installation/macOS-dragndrop.jpg | reshoot | Replace with a current, readable capture. |
| resources/images/Installation/macOS-confirmOpen.png | ok | Matches the documented content. |
| resources/images/Installation/ubuntuinstall.png | reshoot | Replace with a current, readable capture. |
| resources/images/installationAndLaunching/1.workspace_choice.png | ok | Matches the documented content. |
| resources/images/installationAndLaunching/2.workspace_choice2.png | ok | Matches the documented content. |
| resources/images/installationAndLaunching/2.workspace_choice3.png | ok | Matches the documented content. |
| resources/images/installationAndLaunching/3.workbench_window.png | reshoot | Replace with a current, readable capture. |
| resources/images/installationAndLaunching/trouble_menu_about_gama.png | reshoot | Replace with a current, readable capture. |
| resources/images/installationAndLaunching/trouble_dialog_about_gama.png | reshoot | Replace with a current, readable capture. |
| resources/images/installationAndLaunching/trouble_dialog_configuration.png | review | Resolve the content decision before reuse. |
| resources/images/installationAndLaunching/trouble_log_file.png | delete | Unreferenced or superseded. |
| resources/images/installationAndLaunching/trouble_memory_status.png | ok | Matches the documented content. |
| resources/images/installationAndLaunching/trouble_gama_ini.png | reshoot | Replace with a current, readable capture. |
| resources/images/installationAndLaunching/up2.dialog_install.png | ok | Matches the documented content. |
| resources/images/installationAndLaunching/up3.dialog_install_2.png | reshoot | Replace with a current, readable capture. |
| resources/images/installationAndLaunching/up3.dialog_install_3.png | reshoot | Replace with a current, readable capture. |
| resources/images/installationAndLaunching/up4.dialog_install_4_licence.png | reshoot | Replace with a current, readable capture. |
| resources/images/installationAndLaunching/up5.warning_install.png | ok | Matches the documented content. |
| resources/images/installationAndLaunching/up6.install_restart.png | ok | Matches the documented content. |
| resources/images/installationAndLaunching/up7.open_advanced.png | ok | Matches the documented content. |
| resources/images/installationAndLaunching/up8.prefs_update.png | ok | Matches the documented content. |
| resources/images/runningExperiments/inspectMonitor_Inspector_highlight.png | reshoot | The old GAMA 1.8 capture is blurry, includes a private installation path, and a large arrow obscures the inspector; rebuild the example in the current UI and use an unobstructed, contextual comparison. SHA-256: D2B6CAFCD7DD2F1E1DCA68E2427282FFE3C6A970DC5082829909C679D55A44A0. |
| resources/images/runningExperiments/inspectMonitor_Inspector_change_highlight_color.png | reshoot | macOS preferences capture has black margins, a large arrow and a frame covering text; retake the relevant color control in the current build with a restrained callout only if needed. SHA-256: 47CD0C3C573FF552A6A7388BEF6928AAAC82042D625083408C80177B3CA79096. |
| resources/images/runningExperiments/inspectMonitor_monitor.png | reshoot | Monitor values are readable, but the capture uses the older blue monitor interface; recreate the declared monitors in the current build. SHA-256: 7A3E4C4C2653436F223A99AF6C948E051CF66A2CF7E9B1CF730BAD636CE4542F. |
| resources/images/runningExperiments/inspectMonitor_monitor_definition.png | reshoot | The monitor expression and compile status are visible, but the old interface and yellow label blocks are inconsistent with current captures; recreate the editor state in the current build. SHA-256: 046636ACC804EC819D3BB99FDC8B0BB47DA7079E9B030B0B3FBE2E9F69EDC7A7. |
| resources/images/runningExperiments/launch_experiment_running.png | reshoot | Populated simulation and comparison chart are useful, but the macOS title exposes the private `capture-home` workspace; retake on the common Windows setup or crop only the title while retaining the complete panes. SHA-256: B899B66CD8130411586C2D807CB34F1EF8A6A17D66ADC58AFCB0F688B25C2358. |
| resources/images/runningExperiments/launch_experiment_toolbar.png | reshoot | 1366x103 toolbar strip has no surrounding experiment window to establish its location; replace with a contextual crop from the current simulation interface. SHA-256: EF4273025AB9DBC3487B8EC983B65CE029BEB02F7E5BF2348D908426A2B33AC2. |
| resources/images/runningExperiments/launch_experiment_param.png | reshoot | The parameter view is cropped to a narrow 679x768 panel, leaving text soft and little context; capture a larger, sharper view that still focuses on the parameters. SHA-256: A5F80F98F6EEA9D10ACD3CCC4D00E636DE4A06B8EE181E45D969A4C8B0415447. |
| resources/images/runningExperiments/display_layer_actions.png | delete | Unreferenced or superseded. |
| resources/images/installationAndLaunching/support_menu_updates.png | ok | Readable Windows Support menu crop showing Check for updates and Manage extensions. SHA-256: A022E31F8793D2A6AF4B4C40D9CA8EDFFB0F62F2767CA9E71475461C27D8F927. |
| resources/images/installationAndLaunching/pref_open_support_menu.png | ok | Matches the documented content. |
| resources/images/preferences/pref_open_support_menu.png | ok | Matches the documented content. |
| resources/images/platformDocumentation/views_show_view_submenu.png | ok | Matches the documented content. |
| resources/images/preferences/pref_interface_pane.png | ok | Matches the documented content. |
| resources/images/preferences/pref_theme_pane.png | ok | Preferences crop showing the Theme heading and its theme controls. SHA-256: F754BFB4170AA8D484D535C927A96C7AF79E8070DAF736806C7B014957ED20CD. |
| resources/images/preferences/pref_editors_pane.png | ok | Matches the documented content. |
| resources/images/preferences/pref_execution_pane.png | ok | Matches the documented content. |
| resources/images/preferences/pref_displays_pane.png | ok | Matches the documented content. |
| resources/images/preferences/pref_network_pane.png | ok | Matches the documented content. |
| resources/images/preferences/pref_data_and_operators_pane.png | ok | Matches the documented content. |
| resources/images/platformDocumentation/gama_app_menu_macos.png | reshoot | Replace with a current, readable capture. |
| resources/images/installationAndLaunching/install_gama_extensions_menu.png | ok | Matches the documented content. |
| resources/images/lightRecipes/ambient_light.png | ok | Clear example showing the effect of ambient intensity. |
| resources/images/lightRecipes/default_light.png | ok | Clear 3D scene under default display lighting. |
| resources/images/lightRecipes/direction_light.png | ok | Clear scene illustrating directional lighting. |
| resources/images/lightRecipes/draw_light.png | ok | Source markers and labels are legible and correspond to the three light kinds. |
| resources/images/lightRecipes/point_light.png | ok | Clear scene illustrating a point light. |
| resources/images/lightRecipes/point_light_with_attenuation.png | ok | Clear scene showing the spatial effect of point-light attenuation. |
| resources/images/lightRecipes/spot_light.png | ok | Clear scene illustrating a spot light. |
| resources/images/recipes/BEN2019Angl.png | ok | Clear conceptual diagram with legible labels at the provided resolution. |
| resources/images/recipes/BENactivity2019.png | ok | Activity flow diagram is legible and its sequence is easy to follow. |
| resources/images/recipes/BENcognitiveengine.png | ok | Decision flow diagram is legible and supports the decision-process section. |
| resources/images/recipes/roads.PNG | ok | Clear lane representation that supports the explanation of multi-lane roads. |
| resources/images/recipes/roads_structure.PNG | delete | Replaced by an editable Mermaid diagram showing the two directed road agents. |
| resources/images/recipes/gitWithGama/AddIgnoreCommit.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/AddNewFileGit.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/AddedFileCommitGit.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/BranchesView.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/ChangeIconsAfterAddGit.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/ChangedIcons.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/ChangedIconsAfterCommit.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/CheckOutBranch.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/CreateLocalGitRepository.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/CreateNewBranch.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/FirstCommitLocalRepo.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/GamaProjectNewBranch.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/GitMerge.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/GitPush.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/HisrtoryView.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/ImportFromGit.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/ImportGitProjetBranchSelection.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/ImportGitSelectProjects.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/ImportProjectLocationNext.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/ImportProjectSelectWizardToUse.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/ImportedProjectsGit.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/MergePopUp.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/ResetGit.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/RevertFilByCompareWith.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/SelectRepositoryFolder.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/ShowViewWindow.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/SourceGitRepositoryImport.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/tutorials/predator_prey.png | reshoot | The full-window capture exposes a machine-specific source path and an old interface. Replace it with a clean, current view of the model before reuse. |
| resources/images/tutorials/road_traffic.png | ok | Current Windows capture from the packaged GAMA 2026-11 app after 73 cycles (12 h 10), showing the road-status chart and people-objective pie chart. The crop removes the window title and yellow desktop border; GIS path controls are collapsed. |
| resources/images/tutorials/forager_step6.png | delete | Superseded by a relevant crop that removes the machine-specific title path and unrelated panels. |
| resources/images/tutorials/forager_training.png | ok | 1340x910 crop keeps the grid heatmap and training charts readable and removes the machine-specific title path. |
| resources/images/tutorials/Luneray.jpg | ok | The location collage is clear at its current display size and introduces the tutorial setting. |
| resources/images/tutorials/incremental_model.png | ok | Packaged GAMA capture of the final running 3D model with the disease-spreading chart populated. |
| resources/images/tutorials/Incremental_model5.png | ok | Current GAMA 3D display shown in perspective with the completed simulation chart. |
| resources/images/tutorials/Incremental_model6.png | ok | Packaged GAMA capture of the running 3D multi-level model with the disease-spreading chart populated. |
| resources/images/tutorials/Incremental_model1.png | ok | Packaged GAMA capture of the running model after infection has spread among the agents. |
| resources/images/tutorials/Incremental_model2.png | ok | Current GAMA display with infected and susceptible agents and a populated disease-spreading chart. |
| resources/images/tutorials/Incremental_model3.png | ok | Packaged GAMA capture of the running model with the disease-spreading chart populated. |
| resources/images/tutorials/Incremental_model4.png | ok | Packaged GAMA capture of the running Incremental Model 4 with the disease-spreading chart populated. |
| resources/images/recipes/gitWithGama/cloneURIGitProject.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/gitChangesToCommit.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |
| resources/images/recipes/gitWithGama/nextImportGitProject.png | delete | Legacy Git workbench capture no longer used by the revised guide; the image set contains low-resolution interface details and workspace-specific content. |


| resources/images/workspaceProjectsAndModels/changews_menu_switch.png | ok | Current GAMA File menu shows the exact Switch Workspace... label; the crop removes the yellow display edge. |
| resources/images/workspaceProjectsAndModels/changews_dialog_switch_ok.png | ok | Workspace dialog shows GAMA Workspace, Browse..., Remember, OK and Cancel with a neutral example folder. |
| resources/images/workspaceProjectsAndModels/changews_dialog_switch_clone.png | ok | GAMA confirmation asks to create the destination workspace and copy the current projects before proceeding. |
