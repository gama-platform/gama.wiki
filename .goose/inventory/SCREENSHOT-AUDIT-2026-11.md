# Audit des captures d'écran du wiki — GAMA 2026-11

Document de travail de la session autonome du 2026-11-10. But : reprendre les captures publiées,
vérifier qu'elles montrent l'interface réelle de GAMA 2026-11, et signaler pour chacune **l'écart entre
l'image et le texte qui l'accompagne**.

- **Phase 1** (§1, §2) : capture + comparaison. Aucune réécriture de prose n'est improvisée.
- **Phase 2** : traitement de la liste §3, ligne par ligne, avec le mainteneur. Cases cochées = texte
  déjà corrigé (commit indiqué dans la colonne de droite de §3).

Légende `verdict` : `ok` (actuelle et fidèle), `remplacee` (recapturée cette session),
`gardee` (image non interface, inchangée, revue), `a_supprimer`, `bloquee` (impossible à reprendre
ici, raison indiquée).

## 0. Environnement de capture

| élément | valeur |
|---|---|
| Application | `C:\gama versions\Gama-2026-11\Gama.exe` (produit Eclipse, JDK embarqué) |
| Espace de travail | `C:\Users\baptiste\gama-wiki-screenshots`, recréé neuf le 2026-11-10 |
| Ancien espace de travail | conservé hors dépôt : `C:\Users\baptiste\gama-wiki-screenshots.pre-20261110` (projet lié `MAELIA_V32`, projet `test`, éditeurs/restaures polluants) |
| Écran de capture | `\\.\DISPLAY2` 2560x1440, origine physique `-2560,0` ; fenêtre posée en `-2560,0 - 2560x1440`, capture plein cadre 2560x1440 ou zone cliente 2544x1381 |
| Thème | **clair**, défaut du code (`ThemeHelper.CORE_THEME_LIGHT = true`) |
| Pilotage | `hybridcomputeruse__AX` (arbre + clavier) ; `ptr.ps1` pour les clics souris ; `cap.ps1`, `capmenu.ps1`, `imgops.ps1` ; lecture des PNG avec `read_image` (vision disponible) |
| Compteurs de référence | Validation : « 0 errors, 42 warnings, 2 192 others » ; navigator : Data 12, Demos 31, Recipes 33, Tests 37 « not yet run », Tutorials 5, User 0 |

### 0.1 Trois pièges d'environnement rencontrés (à connaître avant toute reprise)

1. **Les préférences GAMA ne sont pas dans l'espace de travail.** `GAMA.getPreferenceStore()` est un
   `JREPreferenceStore` adossé à `java.util.prefs` (`Preferences.userRoot().node("gama")`), donc sous
   Windows à `HKCU\Software\JavaSoft\Prefs\gama` : **globales à l'utilisateur OS, partagées entre
   toutes les versions installées et tous les espaces de travail** (le javadoc de la classe le dit).
   Le poste était réglé sur `pref_theme_light = false` (thème sombre) **et**
   `pref_editor_background_color = -14803166` (fond d'éditeur gris très foncé) : sans intervention,
   toutes les captures de la session auront un éditeur noir dans une fenêtre claire, et aucune ne
   ressemblera au reste du corpus (qui est clair). L'arbre du registre a donc été sauvegardé
   (`tmp/gama-prefs-backup-2026-11-10.reg`, non versionné) puis **effacé** pour revenir aux valeurs
   d'usine ; il sera restauré en fin de session.
   → *Écart documentaire (§3, E1)* : rien, dans `Preferences.md`, ne dit que ces réglages sont
   inter-version et inter-espace de travail ; la page les fait passer pour des réglages locaux.
2. **`Views > Reset Perspective` ne décharge pas les éditeurs.** La boîte de confirmation promet
   « will lose memory of the current editors, navigator state and restart GAMA in a pristine state »,
   mais après le redémarrage les onglets dont la ressource avait disparu restaient ouverts, avec
   « Resource '…' does not exist » et une dialog *Multiple problems have occurred* « Editor refresh ».
3. **Bug applicatif (pas documentaire), vu dans `.metadata/.log`** : `NullPointerException: Cannot
   invoke "org.eclipse.emf.common.util.URI.isPlatformResource()" because "resourceURI" is null`, dans
   `IXtextDocument.getAdapter` appelé par `gaml.compiler.ui.editor.GamlEditor.lambda$2`
   (`GamlEditor.java:696`), au rafraîchissement d'un éditeur dont la ressource n'existe plus. À
   transmettre aux développeurs avec le cas de reproduction (espace de travail nettoyé, éditeur restauré).

Autres observations d'infrastructure : `hybridcomputeruse__GUI` est inutilisable ici (son paramètre
`actions` est rejeté) et `AX find` avec `query` objet aussi — tout le pilotage passe donc par
`observe`/`act` + `ptr.ps1`. `oscheck.ps1` ne fonctionne plus au premier lancement (types WinRT non
résolus) mais rend service ensuite ; avec la vision disponible, l'inspection directe des PNG lui est
préférée.

## 1. Registre des captures reprises

### 1.1 `resources/images/workspaceProjectsAndModels/` — page `NavigatingWorkspace.md`

| image | verdict | ce qu'elle montre maintenant | écart avec le texte |
|---|---|---|---|
| `navigator_categories.png` | remplacee | les six catégories, reliées, avec leur explication et leur compteur | le texte dit « A seventh category, _Library_ … » (juste) mais l'ancienne image datait de l'époque « Library models » |
| `navigator_first.png` | remplacee | fenêtre entière, cadre rouge sur la vue Models | — |
| `navigator_menu_search.png` | remplacee | champ de filtre rempli de `bdi`, arbre filtré sur les projets et modèles correspondants | le texte appelle le champ « the "Find model..." search bar » ; l'interface nomme le champ **Search...** |
| `navigator_inspect_model.png` | remplacee | nœud `Ant Foraging.gaml` déplié : `Uses` (4 fichiers), `Tags` (9), 5 × `Experiment … \| Double-click to run` | le texte annonce aussi un nœud `Contents`, **absent par défaut** : il dépend de la case « Model elements » du menu de la vue (préférence cachée `pref_navigator_display_outline`, défaut `false`) |
| `navigator_tags.png` | remplacee | nœud `Tags` déplié, chaque étiquette suivie de « Double-click to search » | — |
| `navigator_uses_correct_paths.png` | remplacee | nœud `Uses` avec les 4 ressources et leur chemin relatif | — |
| `navigator_experiments.png` | remplacee | les 5 nœuds d'expérience, icône « lecture », suffixe « Double-click to run » | le texte dit « Experiment **buttons** … just click on it » ; ce sont des nœuds d'arbre, et l'interface dit **double-click** |
| `navigator_uses_non_correct_paths.png` | a_reprendre (moitie faite) | (après le texte) | même réclamation ; le chemin doit être cassé dans un modèle utilisateur |
| `navigator_imports.png` | a_reprendre | — | coquille dans le texte : « The node _Impots_ lists… » |
| `navigator_error.png` | remplacee | — | voir §3 E6 sur la signification réelle des pastilles |
| `navigator_user_expanded.png` | remplacee | `Wiki_Captures > includes + models \| 2 models`, projet cree par l'assistant | — |
| `navigator_models_library_expanded.png` | a_recycler | légende « Main projects in the Library models. » alors que la catégorie `Library` n'apparaît que si elle est non vide | à renommer/légender sur ce qu'il faudra montrer (catégorie dépliée) |
| `navigator_update_library.png` | remplacee | — | **le menu contextuel de la catégorie `User` ne contient pas « Update library »** : `New…`, `Import…`, `Properties`, `Copy`, `Paste`, `Delete`, `Refresh`, `Clean and update workspace…`. À vérifier sur un nœud de catégorie de la bibliothèque |
| `navigator_menu_copy_paste.png`, `navigator_delete_dialog.png` | remplacees | menus contextuels et dialogue de suppression, encadres | vocabulaire des categories corrige |\n| `navigator_menu_close.png`, `navigator_close_result.png` | remplacee | - | l'entree reelle est **Close Project** (dejà ecrite dans la page) ; il manque la capture de l'effet d'un projet ferme |
| `import_menu_file_import.png`, `import_dialog_import.png`, `import_dialog_import_projects.png`, `import_dialog_import_external_files.png` | a_reprendre | — | à confronter aux libellés réels de l'assistant |
| `changews_menu_switch.png`, `changews_dialog_switch_ok.png`, `changews_dialog_switch_clone.png`, `changews_clone_confirm_new.png`, `changews_clone_confirm_existing.png`, `changews_close_error_same.png`, `changews_close_error_subdir.png` | a_reprendre | — | — |
| `navigator_library_2_folders_expanded.png`, `navigator_plugin_models.png` | a_supprimer | plus aucune page ne les référence (vérifié via le registre) | — |

## 2. Constats d'interface vérifiés dans l'application (source de vérité des corrections)

Menu **File** (lu dans l'arbre d'accessibilité, accélérateurs compris) :
`New ▸ (Alt+Shift+N)`, `Open File...`, `Import...`, `Close Editor (Ctrl+W)`, `Close All Editors
(Ctrl+Shift+W)`, `Save (Ctrl+S)`, `Save As...`, `Save All (Ctrl+Shift+S)`, `Move... (F5? non : sans)`,
`Rename...`, `Refresh (F5)`, `Clean and Validate All`, `Print (Ctrl+P)`, `Switch Workspace...`,
`Restart GAMA`, `Play model...`, `Export as playable model...`, `Properties (Alt+Enter)`, `Exit`.
Sous-menu `New` : **`GAML file...`, `Test experiment file...`, `Other... (Ctrl+N)`** — il n'y a pas de
« Project... » ici (la création de projet passe par le menu contextuel de la catégorie `User`).

Menu contextuel de la catégorie **User** : `New… ▸ (Group... | Project...)`, `Import…`, `Properties`,
`Copy`, `Paste`, `Delete`, `Refresh`, `Clean and update workspace…`.

Assistant **New GAMA Project** (titre de page « Project », texte d'en-tête « New GAMA Project. ») :
champs `Project name:`, `Group (optional):`, cases `Configure as a test project (located in the 'Tests'
directory of the workspace)` et `Create a new model file` (cochée par défaut), boutons `Finish` /
`Cancel`. La page `GamlEditorGeneralities.md` ne mentionne ni le champ **Group**, ni le libellé exact
des cases ; elle écrit « choose "New... > Gama Project..." » alors que l'entrée est `New… > Project…`.

Menu de la vue **Models** (boutique « More... » ⋮, lu dans le code `GamaNavigator.java:331-345`) :
`Show: Metadata | Hidden files | Model elements | Plugin | Modification date (+ Most recent first)` ;
`Search in: Only titles` (infobulle : « Search file, folder, group and project names, and model tags.
When unchecked, search saved model source, including comments. »). Les trois préférences `navigator`
sont déclarées `.hidden()` : elles ne sont **pas** accessibles depuis la fenêtre Préférences.

Nœuds d'un fichier `.gaml` dans le navigateur (`WrappedGamaFile.getFileChildren()`) : les expériences
(`virtual: true` exclues), puis `Imports` (si le modèle importe), `Uses` (si des ressources sont
utilisées), `Tags` (si l'en-tête en déclare). `Contents` n'est ajouté que si `Model elements` est coché.
`Ant Foraging.gaml` affiche « 5 experiments » alors que le fichier en déclare 6 : l'expérience
`base virtual:true` est comptée nulle part.

Page d'accueil de la zone d'édition : « Select a model in the navigator, create a new model file or
consult the documentation to get started ! » + `Show Key Assist  Ctrl+Shift+L`, `New  Ctrl+N`,
`Documentation  Ctrl+Shift+D`.

Vue **Outline** sur `Ant Foraging.gaml` : `Attributes` (22 × `Attribute <nom> (<type>)`),
`Behaviors` (`Init __internal__init940`, `Reflex diffuse`), `Grid ant_grid ▸ Attributes`,
`Species ant ▸ Attributes / Actions / Behaviors / Aspects`, + 9 entrées masquées par le budget
d'observation.

## 3. Écarts texte/interface à traiter en phase 2

| # | page | affirmation | observation (source) | décision proposée | fait |
|---|---|---|---|---|---|
| E1 | `Preferences.md` | fait croire à des réglages d'espace de travail | préférences stockées dans `HKCU\Software\JavaSoft\Prefs\gama`, partagées par toutes les versions et tous les espaces de travail (`JREPreferenceStore`) | ajouter un encadré « où sont stockées ces préférences » | ☐ |
| E2 | `NavigatingWorkspace.md` | « the "Find model..." search bar » | le champ s'appelle **Search...** | corriger le nom | ☐ |
| E3 | `NavigatingWorkspace.md` | « including _Experiment_ buttons … just click on it » | nœuds `Experiment <nom> \| Double-click to run` ; un simple clic ne lance rien | parler de nœuds et de double-clic | ☐ |
| E4 | `NavigatingWorkspace.md` | « _Contents_ node describes the tree of all the elements » | absent par défaut ; case « Model elements » du menu de la vue | documenter la case | ☐ |
| E5 | `NavigatingWorkspace.md` | « Update library item in the contextual menu » | menu contextuel `User` = … `Refresh`, `Clean and update workspace…` | vérifier le libellé exact sur une catégorie de la bibliothèque, puis corriger | ☐ |
| E6 | `NavigatingWorkspace.md` | « icon with a red or green circle … red = compilation errors, green = successfully validated » | les catégories portent aussi des pastilles **jaunes** (`Tests` = jaune + « not yet run ») ; tous les projets non validés du catalogue affichent vert | reformuler : signifier ce que chaque couleur veut dire, à confirmer dans le code des décorateurs | ☐ |
| E7 | `NavigatingWorkspace.md` | « the "Models Library"/"Plugin Models" and "Users Models" categories » ; « `Life.gaml`, present in the "Models Library" » | catégories réelles : Data, Demos, Recipes, Tests, Tutorials, User (+ Library si non vide) | remplacer le vocabulaire 1.8 | ☐ |
| E8 | `NavigatingWorkspace.md` | « The node _Impots_ lists… » | coquille : _Imports_ | corriger | ☐ |
| E9 | `NavigatingWorkspace.md` | « A project may, of course, contain several model files » + « all the test models are located in the `tests` folder » | à vérifier sur un projet de test réel (case « Configure as a test project (located in the 'Tests' directory of the workspace) ») | vérifier, puis préciser | ☐ |
| E10 | `GamlEditorGeneralities.md` | « right-click on _User Models_ and choose "New... > Gama Project..." » | catégorie **User** ; entrée `New… > Project…` (dialogue « New GAMA Project ») | corriger chemin et libellés | ☐ |
| E11 | `GamlEditorGeneralities.md` | « three kinds of file: Model file / Experiment file / Test experiment file » | `File > New` propose `GAML file...`, `Test experiment file...`, `Other...` ; à confronter au menu contextuel d'un projet | harmoniser avec les libellés réels | ☐ |
| E12 | `GamlEditorGeneralities.md` | « displayed in the "Syntax errors" view below the editor » | la vue s'appelle **Validation** | renommer (et vérifier s'il existe une vue « Syntax errors » distincte) | ☐ |
| E13 | `GamlEditorGeneralities.md` | « from the **Models menu** available when the GAML editor is active » | pas de menu « Models » dans la barre (File/Edit/Search/Views/Support) ; options probablement dans le menu local de l'éditeur | vérifier où elles sont, corriger | ☐ |
| E14 | `GamlEditorGeneralities.md` | « A model can be in four states … _Functional_ (grey), _Experimentable_ (green), _InError_ (red), _InImportedError_ (red) » | à vérifier sur le ruban de l'éditeur ; `@no_warning`, `#no_warning`… | confirmer visuellement, ajuster | ☐ |
| E15 | `GamlEditorGeneralities.md` | EditBox / « Default theme of EditBox », lien `sourceforge.net/projects/editbox` | à vérifier dans le source (l'éditeur est xtext-based en 2026-11) ; lien externe à contrôler | garder/retirer selon le source | ☐ |
| E16 | pages `editingModels/*` | images `! [images/11.editor_preferences.png](…)` etc. (alt = chemin) | alt text non descriptif (5 occurrences dans cette page, 3 dans NavigatingWorkspace) | rédiger des alt text | ☐ |

## 4. Phase 2 executee dans cette session

Les ecarts ci-dessous ont ete corrigés dans le texte (commit « docs: align the platform pages with the
2026-11 interface »). Chaque correction a ete prise pour source soit l'arbre d'accessibilite de
l'application lancee, soit le source de `tmp/gama` (fichier:ligne indique), jamais la seule lecture d'une
image.

| # | page | correction |
|---|---|---|
| E1 | `Preferences.md` | remplace par une formulation juste : les preferences vivent dans les preferences utilisateur de la JVM (`HKCU\\Software\\JavaSoft\\Prefs\\gama`), donc **par utilisateur, toutes versions et tous espaces de travail confondus** ; `use_global_preference_store` est un **drapeau de demarrage** `-D…`, pas une preference |
| — | `Preferences.md` | point d'entree corrige : **Support > Preferences** (la page renvoyait a un bouton « form » en haut a gauche et aux menus Gama/Help/Views) ; inventaire des huit onglets, des groupes repliables, des boutons du bas (Revert to defaults, Advanced..., Import..., Export to GAML, Export to preferences, Cancel, Save) ; les six marqueurs d'image remplaces par les captures des panneaux ; l'image macOS du menu Help devient un marqueur SCREENSHOT NEEDED |
| E2 | `NavigatingWorkspace.md` | « Find model... » -> champ **Search...**, avec son comportement (filtre en direct, croix d'effacement, case **Only titles** du menu More...) |
| E3 | `NavigatingWorkspace.md` | « Experiment buttons ... just click on it » -> nœuds `Experiment <name> \| Double-click to run`, double-clic, menu contextuel Run.../Set as startup.../Export as playable model... ; les experiences `virtual: true` ne sont pas listees |
| E4 | `NavigatingWorkspace.md` | nœud Contents conditionne a la case **Model elements** du menu More... de la vue |
| E5 | `NavigatingWorkspace.md` | « Update library » -> **Clean and update workspace...** (libelle reel du menu contextuel), + mention des deux questions au demarrage et de leur preference |
| E6 | `NavigatingWorkspace.md` | pastilles : vert = valide sans erreur, rouge = erreurs de compilation, **jaune = etat pas encore evalue** (cas de Tests, « not yet run ») |
| E7 | `NavigatingWorkspace.md` | disparition du vocabulaire « Models Library / Plugin Models / Users Models », remplace par les categories reelles |
| E8 | `NavigatingWorkspace.md` | coquille « Impots » -> Imports |
| E16 | `NavigatingWorkspace.md`, `GamlEditorGeneralities.md` | quatre textes alternatifs qui etaient des chemins de fichiers, remplaces par des descriptions |
| E10 | `GamlEditorGeneralities.md` | « right-click on User Models ... New... > Gama Project... » -> categorie **User**, entree **New... > Project...** ; description complete du dialogue (champ **Group**, cases « Configure as a test project (located in the 'Tests' directory of the workspace) » et « Create a new model file ») |
| E11 | `GamlEditorGeneralities.md` | les trois « kinds of file » corriges d'apres `NewMenuContribution.java:34-43` : **Model...**, **Test...**, **File...**, **Folder...**, **Project...**, **Group...** selon l'element clique ; l'experiment isole passe par File > New > Other... |
| E12 | `GamlEditorGeneralities.md`, `ValidationOfModels.md` | « Syntax errors view » -> vue **Validation** |
| E13 | `GamlEditorGeneralities.md`, `GamlEditorToolbar.md` | menu « Model » inexistant -> **Editor options** (trois points de la barre de l'editeur), sous-menus Presentation et Edition (`EditorToolbar.java:144,169,229`) |
| — | `GamlEditorToolbar.md` | `Template > Species > grid > insert` remplace par la realite des gabarits (`templates.xml:24-26`, un seul contexte `gaml.compiler.Gaml.Model`) ; `Source > Comment` -> **Toggle Comments** (`gama.ui.editor/plugin.xml:303`) ; `Source > Format` -> **Format the text** ; mini-map activee par Show minimap, pas par un menu View |
| — | `ParametersView.md` | les trois « top-right button » (reload, +, fleche rouge) n'existent pas : la vue n'a que deux fleches de navigation entre groupes et un menu **More...** (`ExperimentParametersView.java:352-377`) ; recharger = Reload Experiment (Ctrl+R), ajouter = **Add Simulation...** (`SimulationsMenu.java:62`), reinitialiser = **Revert parameter values** |
| — | `ValidationOfModels.md` | « Clear and validate all projects » (inexistant) -> **File > Clean and Validate All** ; le chemin « General > Editors > Text Editors > Annotations » est passe par le bouton **Advanced...** |
| — | `InteractiveConsole.md` | l'attachement a la simulation s'affiche **dans le corps** de la console (`Interacting with simulation Simulation 0` / `Interacting with platform gama`), pas dans l'en-tete ; le rappel des trois entrees est une **infobulle** de la ligne d'invite + l'entree Console help ; le message d'absence d'experience commence par `> ` ; `?keyword` fonctionne sans experience |

## 5. Restant a faire, et pourquoi

### Captures

| lot | etat | bloque parce que |
|---|---|---|
| `menuCommand_toolbar_running_with_info*.png`, `..._with_delay.png`, `..._with_info_multi_simu.png` | non repris | l'infobulle de la pastille d'etat n'est pas declenchable de facon reproductible (les evenements de survol ne produisent pas de fenetre d'infobulle, et `cap.ps1` active la fenetre, ce qui la dissipe) ; le curseur de delai ne s'illustre qu'avec sa valeur visible |
| `menuCommand_toolbar_instantiating_agents.png`, `..._building_outputs.png` | non repris | etats de chargement de quelques centaines de millisecondes ; le texte a capter a ete verifie dans l'arbre (« Initializing simulations / Instantiating agents / Building the cells of the grid / Creating the agents of ant_grid / Initializing the agents of ant_grid ») mais l'image demande une course contre le rafraichissement |
| `launch_editor_*.png`, `launch_button_switch.png`, `launch_navigator_launch.png`, `launch_prefs_auto_run.png`, `launch_run_several_simulations.png` | non repris | page LaunchingExperiments : le code montre encore `type: memorize` alors que la facette est `record:` (verifie dans `Ant Foraging.gaml`, `experiment Record parent: Classic record: true {}`) |
| `inspectMonitor_*.png` | non repris (les versions macOS restent publiees) | demandent l'inspecteur d'agent puis la navigation en tableau ; l'inspecteur ne propose toujours **aucun** bouton de commande utilisateur (voir interface-state.md), ce que le texte doit dire |
| `batch_*.png` | non repris | il faut un veritable `experiment ... type: batch` (projet `Recipes/Define Batch Experiments`) ; la capture prise par erreur a ete annulee, elle montrait la vue Errors |
| `displays_java2D_more_commands.png` | non repris | menu contextuel d'un display sous le curseur : le clic droit reel sur un agent doit etre positionne au pixel, a refaire avec `ptr.ps1 -Click -Button right` |
| `navigator_error.png`, `navigator_uses_non_correct_paths.png`, `navigator_user_expanded.png`, `navigator_menu_*`, `navigator_close_result.png`, `navigator_delete_dialog.png`, `navigator_imports.png` | non repris | necessitent un projet utilisateur (cree puis annule pendant la session : le wizard « New GAMA Project » a ete verifie, ses champs sont documentes en §2) ; a chainer en une session de captures |
| `changews_*`, `import_*` | non repris | dialogues de changement d'espace de travail et d'import ; chaque passage par Switch Workspace redemarre GAMA, ce qui coute l'etat de navigation |
| `Installation/*`, `installationAndLaunching/*`, `splashscreens/*` | non repris | captures de l'installeur, du demarrage macOS/Linux et des splash screens : hors de portee d'une application GAMA deja installee sur ce poste |
| `developingGAMA/*` (18 marqueurs), `preferences` Eclipse | non repris | captures d'**Eclipse**, pas de GAMA (decision D5 du TODO) |
| ~300 images jamais examinees | non revues | volume : chaque image demande de rejouer son modele ; la revue visuelle systematique reste a planifier (T6) |

### Problemes rencontres en parcourant la doc et l'application

1. **Bug GAMA (a signaler aux developpeurs), constate en executant un modele du catalogue** :
   l'experience `3 Simulations` de `Demos/Ants (Foraging and Sorting)/models/Ant Foraging.gaml` leve, des le
   cycle 0, `java.lang.ClassCastException: class java.lang.Boolean cannot be cast to class
   gama.api.gaml.expressions.IExpression` dans la reflex `drop` de `ant` appliquee a l'espece engendree
   `ants_model`, avec la trace `GamlAdditions.lambda$509(GamlAdditions.java:676)` /
   `BinaryOperator._value(BinaryOperator.java:150)` et la ligne finale « when applying the and operator on
   false and true ». La vue Errors l'affiche « Cycle 0: Java error: wrong casting ». Le modele est livre avec
   GAMA et la page `MenusAndCommands.md` s'y appuie : ses captures d'execution sont donc a reprendre quand le
   modele sera repare.
2. **Bug GAMA** : `NullPointerException ... URI.isPlatformResource() because "resourceURI" is null` dans
   `GamlEditor.lambda$2` (GamlEditor.java:696) a la restauration d'un editeur dont la ressource a disparu
   (dialogue « Multiple problems have occurred », ligne « Editor refresh ») ; `Views > Reset Perspective`
   annonce qu'il oublie les editeurs mais ne le fait pas.
3. **Defaut de l'interface** : la pastille d'etat de l'experience tronque son texte
   (« Simulation 2: 0 cycle elapsed [00:00:00] (3 threa... ») alors que le menu deroulant a cote laisse
   penser qu'il est repliable ; aucune des captures possibles ne montre le cycle, le temps simule, la duree
   moyenne et le total annonces par `MenusAndCommands.md`.
4. **Defaut de la doc** : `Preferences.md` faisait croire que les panneaux documentes (Interface, Editors,
   Execution, Displays, Data and Operators, Advanced) etaient toute la fenetre ; il y a **huit** onglets, et
   les deux absents de la page — **Theme** et **Network** — contiennent des reglages qui changent le rendu
   (theme clair/sombre, fonds personnalises) et le mode serveur. La page n'existe toujours pas pour ces deux
   onglets : les captures sont fournies, le texte reste a ecrire.
5. **Defaut de la doc** : les preferences `pref_navigator_display_*` (« Metadata », « Hidden files », « Model
   elements », « Plugin », « Modification date ») sont declarees `.hidden()` dans le code : elles ne sont
   accessibles que par le menu More... de la vue, ce qu'aucune page ne disait alors que le nœud Contents en
   depend.
6. **Hygiene du depot** : `resources/images/preferences/pref_open_mac.png` n'est plus reference par aucune
   page depuis cette session (elle montrait un menu Help supprime) ; `oscheck.ps1` reste inutilisable au
   premier lancement d'une session (types WinRT non resolus) et le harnais de cette session refuse le parametre
   `actions` de `hybridcomputeruse__GUI` ainsi que l'objet `query` de `AX find`, ce qui contraint a
   `observe` + `ptr.ps1`.


## 6. Seconde passe du 2026-11-11 (apres retour du mainteneur)

Le premier lot a ete juge insuffisant et refait : cadrage mesure sur l'image regardee, encadrés de
couleur et fleches (langage visuel des captures anterieures, cf. `git show
917c21a:resources/images/workspaceProjectsAndModels/navigator_experiments.png`), sujet centre, aucune
bande d'un panneau voisin, et verification visuelle de chaque resultat avant publication. Onze images
sont publiees et validees a l'œil (voir le tableau §1 et `.goose/inventory/image-verdicts.md`).

Corrections de texte ajoutees dans cette passe, dont **deux affirmations que j'avais ecrites la
veille et qui etaient fausses** : l'experience isolee ne passe pas par `File > New > Other` (l'assistant
`New GAML file` a deux onglets, **Model** et **Standalone experiment**) ; les champs reels du wizard sont
Name / Container (+ Browse…) / File name / Skills / Control, avec les sections **Advanced**,
**Attributes** (table Name/Type/From, Add/Remove, Redefine, Initial value, Update) et **Documentation**.
Ajouts : **Close Project** dans le menu du projet, le dialogue **Delete Resources** et sa case
« Delete project contents on disk (cannot be undone) », la regle complete des pastilles (vert = ni erreur
ni warning, orange = warning, rouge = erreur, gris = ferme, pause = validation live desactivee ; lue dans
`VirtualContent.DESCRIPTORS:84-96` et `GamlDecorator.java:44-55`), et le grisetage de Copy/Paste/Delete/Refresh
sur les categories de la bibliotheque.

Le projet de service `Wiki_Captures` est desormais construit **par l'interface** (assistant New GAMA
Project, onglet Model du wizard, puis Copier/Coller et le dialogue _Name Conflict_), comme demande.

### Lecons d'environnement a ne pas reperdre

- **Le theme etait deja clair** : `Follow the theme of the OS` = Yes et le systeme est en clair. La
  bascule en theme sombre que j'ai creee le 10-11 en editant le registre etait un contournement injustifie
  alors que la fenetre **Support > Preferences** existe (elle est la seule bonne porte d'entree, et la page
  le dit desormais). Ne plus toucher au registre pour l'apparence.
- Ne pas deplacer les fenetres par `EnumWindows` + titre vide : cela a deplace 24 fenetres utilitaires
  invisibles de GAMA.
- `AX act` : un `type` place dans le meme lot qu'un `keypress` echoue (`desktop_input_failed`) ; envoyer
  le texte dans un lot separé et verifier `/value` avant toute repetition.
- `activate` la fenetre avant tout `click` AX, sinon `point_owner_mismatch`.

## InstallingPlugins (2026-11-11, commit 49dee22)

- Deux captures publiées, vérifiées à l'œil après chaque passe d'annotation :
  `install_gama_extensions_menu.png` (menu Support + sous-menu des extensions, sans infobulle),
  `install_thirdparty_dialog.png` (dialogue *Available Software*, site communautaire saisi dans
  **Work with**, encadré rouge sur le champ).
- `installPlugin_choice.png` et `installPlugin_RJavaModels.png` supprimées (marche RJava, plugin classé
  `Legacy`).
- **À vérifier / à reprendre** : `installPlugin_Summary.png` et `installPlugin_Licences.png` sont restées
  dans la page et sont référencées, mais leur contenu n'a pas été regardé dans cette session (elles
  proviennent de la marche RJava). Si elles montrent RJava, les remplacer par les écrans du wizard
  obtenus en installant Copilot ou Onnx.
- Anomalie relevée : `Changelog.md` annonce **ROS** comme nouveau plugin
  (`github.com/projet-tango/gama.plugin.ros`), mais il n'apparaît ni dans le sous-menu Observé, ni parmi
  les 11 enfants de `https://updates.gama-platform.org/plugin/2026-06/compositeContent.xml`.
- Le site `https://updates.gama-platform.org/plugin/2026-11/` répond 404 : l'ancienne page, qui demandait
  de mettre la version de GAMA dans l'URL, était donc fausse. La page dit maintenant baseline Eclipse.
- Le dépôt de source local (`tmp/gama`) est plus ancien que le build installé : `populate()` y ajoute
  « Choose plugins to install... » en tête du sous-menu, entrée qui n'apparaît pas dans l'application
  2026-11. Documenté d'après l'application.

## InstallingPlugins, suite (2026-11-11)\n\n- Nouvelle capture publiee et relue : manage_extensions_dialog.png (fenetre Gama Installation Details,\n  onglet Installed Software). Encadre bleu sur la rangee d'onglets, rouge sur Update.../Uninstall.../Properties ;\n  Uninstall... est grise car rien n'est selectionne, ce que la legende dit. Rien desinstalle : fenetre fermee\n  sans action.\n- Deux pages du wizard decrites mais non capturees (marqueurs SCREENSHOT NEEDED poses) : la liste des\n  fonctions a installer avec Show details, et la page des licences. Les images instPlugin_Summary/Licences\n  restent referencees en attendant mieux (elles viennent de la marche RJava et n'ont pas ete relues).\n- Fait verifie dans les sources : Install third-party extensions... declenche la commande p2\n  org.eclipse.equinox.p2.ui.sdk.install, Check for updates... la commande p2.ui.sdk.update, Manage\n  extensions... la commande p2.ui.sdk.installationDetails ; les deux premieres declenchent ensuite\n  forceWorkspaceRebuild (+ refreshNavigator pour l'installation), ce qui explique que le navigateur se\n  repeuple tout seul apres une installation.\n- Messages d'erreur cites dans la page, releves dans InstallExtension.java : Please finish the current\n  software installation..., The update site no longer publishes..., These plugins require changing GAMA's\n  Java execution environment...\n- A faire si l'on veut la totalite : capturer les pages du wizard depuis Install GAMA extensions... > Onnx,\n  et la page de confirmation d'uninstall (ne pas cliquer Finish).\n

## Claims left unverified on purpose (2026-11-11, revue GAMLReferences)

- `Literals.md` : « `#AAAAAA` returns the int 11184810 » et « `bool`, `int`, `float` reject `nil` because they do
  not derive from `unknown` ». Reformulés pour être lisibles, mais **non vérifiés** dans la version installée :
  aucun mot-clé `MY_LOCATION` ni traitement du préfixe `my_` dans le compilateur, et la règle nil/primitifs
  n'apparaît pas dans les sources parcourues. À trancher dans la console interactive (`?`/évaluation) ou avec le
  validateur sur un modèle de test, pas en réécrivant la phrase.
- `PseudoVariables.md` : les trois actions de `experiment` (`update_outputs` avec `recompute`,
  `update_parameters`, `compact_memory`) sont déclarées `@action` dans `ExperimentAgent.java` mais **sans
  `@doc`** et sans aucun usage dans les modèles livrés : nommées dans la page, jamais décrites, parce que leur
  effet n'est documenté nulle part.

## Revue `References/GAMLReferences/VariablesAndAttributes.md` (2026-11-11, commit 357aebb)

Page sans dette d'image : elle ne decrit aucune route vers une fenetre de l'interface, donc aucune
illustration n'y est due (la regle « toute route decrite dans le texte est une illustration due » n'est pas
declenchee). Le desaccord etait ici entre le texte et le compilateur, pas entre le texte et une image.

Le deuxieme bloc de code (`action feed` + `reflex`) etait du pseudo-GAML : parenthese non fermee,
`agent_to_feed` nomme dans une action dont l'argument est `target`, `agents_overlapping (10 around
agent.shape)` ou `agent` est le nom d'un type et `around` l'operateur d'anneau, une ligne
`agent_to_feed value:` qui n'est pas du GAML, un commentaire sorti de son `//` (« gathers all the neighbors »
etait du code vivant) et un `reflex` sans nom. Reecrit d'apres l'intention de l'auteur, puis **compile** :
chaque bloc publie de la page est extrait du Markdown tel quel, place dans une experience `type: test` et
passe en mode batch a l'application headless embarquee par la release installee. **Portee exacte de ce
test** (mesuree sur ce build, voir `tools.md`) : sortie 0 = le modele se compile ; le mode batch ne rend
aucun compte rendu d'execution - une assertion fausse, une division par zero, un `write` et un `save` en
  chemin absolu dans un bloc `test` laissent tous la sortie a 0 et ne produisent ni sortie stdout ni fichier.
Les lignes du tableau qui suivent portent donc sur la **resolution statique des noms** (scopes, operateurs,
facettes), qui elle est bien verifiee par le compilateur - et non sur les valeurs calculees.

| affirmation | comment elle a ete verifiee | resultat |
|---|---|---|
| un attribut d'espece est visible dans l'espece qui le declare | lecture de `energy` et `age_in_years` dans le corps de l'espece : le modele se compile (les valeurs elles-memes ne sont pas observables en batch) | vrai (statique) |
| ... et dans ses especes filles (`parent:`) | espece `cub parent: animal` avec une action lisant `energy` | vrai |
| ... et dans ses micro-especes (espece declaree a l'interieur d'une autre) | `species micro_sp` nidie dans `macro_sp`, lisant `shared_attr` | vrai |
| un attribut `global` est nommable depuis toute espece, toute espece nidiee et les sections d'une experience | trois lectures `g_attr`/`g_list` placees dans ces trois scopes : le modele se compile | vrai (statique) — ajoute comme troisieme puce de l'introduction |
| une variable temporaire n'est atteignable ni hors de son scope, ni a distance | expressions fautives placees dans une **action jamais appelee** : le modele est refuse | vrai ; et le refus a lieu a la compilation, pas a l'execution — c'est ce que dit la phrase ajoutee |
| un attribut d'autrui s'atteint par la notation pointee, y compris en affectation | `one_agent.energy <- energy` accepte a la compilation (la permutation elle-meme n'a pas pu etre observee : voir la portee du test ci-dessus) | vrai (statique) |
| `agents_overlapping (10 around agent.shape)` (texte d'origine) | `around` construit un anneau (`References/GAMLReferences/Operators.md`, rubrique `around`) et `agent` n'est pas une variable | remplace par `agents_at_distance (10) of_species animal`, forme utilisee par les modeles livres (`Recipes/Spatial Topology/Spatial Operators/models/Topologies.gaml:49`) |

Prose : ancre `#Remote_Access` -> `#remote-access` (le rendu GitHub, et les autres pages du depot par exemple
`](#the-load-command)`, ecrivent les ancres en minuscules separees par des tirets) ; titre
``### `Eat` action declaration`` aligne sur celui du `feed` ; « the two species variables » -> « attributes » ;
« cannot access to variables » -> « cannot access the variables » ; `remote\_agent` devient du code, et les
pseudo-variables citees pointent vers `PseudoVariables`.

**Limite assumee** : la puce « the scope of temporary variables is the one in which they have been declared,
and all its sub-scopes » n'a pas ete testee dans le cas `ask` (variable declaree avant un `ask`, relue
dedans). Elle reste en l'etat : c'est le texte existant, et l'usage des modeles livres.

## Blocage des captures sur le poste macOS (2026-11-11)

L'outil d'accessibilite (HCU `AX`) repond `Accessibility permission is unavailable` : la capture d'ecran
(`GUI`) fonctionne, mais aucun libelle de menu, aucun etat de vue, aucune case cochee n'est lisible dans
l'arbre. Or une capture destinee au wiki doit etre regardee **et** confrontee a l'arbre. Aucun des lots de T4
(`menuCommand_*`, `inspectMonitor_*`, `batch_*`, `launch_*`, vues Tests et Validation) ni de T5 (les 18
captures Eclipse) n'est realisable sur ce poste tant que la permission d'accessibilite n'est pas accordee a
l'hote de HCU, puis l'hote redemarre. Conduite retenue : avancer les pages ou le texte et le code suffisent,
ne pas publier une image non verifiee, et le signaler au mainteneur plutot que de substituer un faux positif.

## Revue `InstallationAndLaunching` (2026-11-11, seconde machine)

Trois pages vues : `InstallationAndLaunching.md` (9f40df1), `Installation.md` (94af532), `Launching.md`
(a55b31c). Faits verifies sur la release installee et sur les canaux de distribution eux-memes, captures
regardees une par une.

### Ce que le texte affirmait et qui est faux

| page | affirmation | preuve | correction |
|---|---|---|---|
| `Launching.md` | l'archive contient un dossier `GAMA_VERSION.NUMBER_YOUR_OS_NAME` (paragraphe 1) puis `main_YOUR_OS_NAME` (paragraphe 2) | `GAMA_2025.06.4_Linux.zip` telecharge et liste (6832 entrees) : racine = `Gama`, `Gama.ini`, `artifacts.xml`, `configuration/`, `features/`, `plugins/`, `p2/`, `dropins/`, `headless/` ; le zip Windows presente la meme arborescence | il n'y a **aucun** dossier englobant ; la page dit maintenant de creer soi-meme le dossier de destination |
| `Launching.md` | « Click on OK to create the folder » | `2.workspace_choice2.png` : boite **New Directory**, boutons **No / Yes** | legende et texte corriges sur les vrais libelles |
| `Launching.md` | l'avertissement d'ancien espace de travail « offre la possibilite de creer un nouvel espace de travail » | `2.workspace_choice3.png` : boite **Different version of the models library**, « Do you want to proceed anyway ? », **No / Yes** seulement | reformule ; No laisse l'utilisateur choisir un autre dossier |
| `Launching.md` | « Navigator view », « Problems view » | la capture 1.8 montre deja **Models** et **Validation**, et `interface-state.md` confirme ces noms en 2026-11 | renommees en Models et Validation |
| `Launching.md` | la page d'accueil se rouvre « from the Help menu » | 2026-11 n'a pas de menu Help (`interface-state.md`) ; dans le build installe, `openWelcomePage` n'est appele que par `org.eclipse.ui.actions.QuickStartAction` (le Welcome du menu Help d'Eclipse) et par `SwtGui`/`WebHelper` | la phrase et l'image (menu Help de 1.8) sont retirees ; marqueur `SCREENSHOT NEEDED` pose, **le point d'entree reel reste a observer dans l'application** |
| `Installation.md` | `brew install gama` | l'API Homebrew ne connait aucun cask `gama` (404) ; les casks publies sont **`gama-platform`** et **`gama-jdk`**, tous deux a 2025.09.0 | commande corrigee |
| `Installation.md` | « AUR packages with latest version of GAMA exists » | AUR : `gama-platform` 2025.06.4-1 (depend `jdk21-openjdk`), `gama-platform-jdk` 2025.06.4-3, mis a jour en juillet 2025 | la promesse de « latest version » est retiree (les canaux ne s'alignent pas au meme rythme) |
| `Installation.md` | « approximately 540MB of disk space and a minimum of 2GB of RAM » | build installe (2026-11, macOS aarch64) : **738 MB**, dont **294 MB** de JDK embarque ; `Gama.ini` reclame `-Xms4G -Xmx16G` | chiffres mesures remplaces ; 2 GB est faux et le silence du JVM quand la memoire ne peut pas etre engagee est renvoye a Troubleshooting |
| `Installation.md` | « zip archives » pour les trois systemes | les assets publies ne contiennent de `.zip` que pour Windows et Linux ; macOS n'est distribue qu'en `.dmg` | phrase restreinte |
| toutes | `http://www.eclipse.org` | 301 vers `https://www.eclipse.org/` | passe en https (verifie : 200) |
| `Home.md`, `WikiOnly/Overview.md` | lien `Troubleshooting#Submitting_an_Issue` | le titre est `## Submitting an Issue`, donc l'ancre est `#submitting-an-issue` ; `#Memory_problems` idem | ancres reparees (3ee259b, 94af532) |

### Anomalies applicatives (a transmettre, pas des defauts de doc)

1. **Le depot AUR `gama-platform` depend de `jdk21-openjdk`** alors que le produit refuse demarrer avec un
   runtime plus ancien que Java 25 (`-Dosgi.requiredJavaVersion=25` dans `Gama.ini`, test de version dans
   `gama-headless.sh`). La variante sans JDK embarque est donc installable avec un Java que le produit
   rejette.
2. **`welcome.html` clair et sombre ne portent pas le meme libelle** pour le quatrieme lien :
   `gama.ui.shared/welcome/light/welcome.html` dit **User group**, `dark/welcome.html` dit **Newsgroup**.
3. Le site de telechargement `https://gama-platform.org/download` propose encore la version **2025-06**,
   la derniere release publique GitHub est **2025.06.4**, Homebrew est a **2025.09.0**, l'AUR et Docker a
   **2025.06.4** : **la release 2026-11 documentee par ce wiki n'est disponible sur aucun canal public**.
   Ce n'est pas un defaut de la documentation (le wiki prepare la sortie) mais cela doit etre su : toute
   phrase du type « telechargez la derniere version » decrit un etat futur. A trancher par le mainteneur
   (question D17 ci-dessous).

### Decisions attendues du mainteneur

- **D17** Faut-il, tant que 2026-11 n'est pas publiee, ecrire les pages d'installation au futur
  (« when 2026-11 is released... »), les laisser au present, ou les marquer comme documentant une version
  en preparation ? Les pages `Installation.md`, `Launching.md`, `Updating.md` et `InstallingDevVersion.md`
  dependent de cette reponse.
- **D18** `5.welcome_page.png` (menu Help de 1.8) n'est plus referencee par aucune page mais reste sur le
  disque, et le point d'entree 2026-11 de la page d'accueil n'est pas connu. La supprimer, ou attendre la
  capture qui la remplace ? Le marqueur `SCREENSHOT NEEDED` pose dans `Launching.md` dit quoi chercher.
- **D19** Deux captures d'`Installation.md` viennent de GAMA 1.8.2 (`ubuntuinstall.png` : Version 1.8.2,
  `GAMA_1.8.2_Linux_05.04.22_5b4ecd09.deb` ; `gamaInstall-windows1.png` : « App: GAMA Platform 1.8.2 », et
  son cadre contient deux exemplaires superposes de la boite de dialogue). Elles ne peuvent pas etre reprises
  que sous Ubuntu et sous Windows (D12). Les laisser en attendant, ou les remplacer par des marqueurs comme
  pour la page d'accueil ?

### Affirmations volontairement laissees sans verification

- `Launching.md` : la forme `Gama path_to_a_model_file#experiment_name_or_number` et le comportement des
  deux arguments optionnels. Elle exige de lancer l'interface ; sur ce poste l'outil d'accessibilite n'a pas
  la permission, donc ni pilotage ni lecture d'arbre (voir la section precedente). Le texte d'origine est
  conserve tel quel, sans etre affirme par une observation.
- `Installation.md` : `C:\Program Files\Gama` comme installation par defaut sous Windows, et le fait que le
  premier lancement doive se faire en mode graphique. Non verifiables depuis macOS ; conservees.
- Les captures `windows_high_dpi_*.png` etaient deja jugees `ok` ; elles n'ont pas ete rouvertes ici.

## Revue `Troubleshooting.md` (2026-11-11, seconde machine)

Page la plus dense du lot en affirmations verifiables, et la plus ancienne en images : huit captures,
dont six de 2015 (Eclipse 3.8, « Gama Installation Details », `-product ms1.gama.application.product`,
`runtime-time-gama1.7.Eclipse3_8_2.product`) ou de GAMA 1.8 (2019).

| affirmation du texte | verification | suite |
|---|---|---|
| l'`Exec=` du lanceur Debian est `env GTK_THEME=Adwaita GDK_BACKEND=x11 /opt/gama-platform/Gama` | `.deb` public 2025.06.4 decarote : `Exec=env GTK_OVERLAY_SCROLLING=0 GDK_BACKEND=x11 /opt/gama-platform/Gama` | la page montre la ligne reelle et ajoute `GTK_THEME` **sans** effacer les variables existantes ; elle dit aussi que `GDK_BACKEND=x11` y figure deja |
| « GAMA is always installed under `/opt/gama-platform` » | meme `.deb` : `/opt/gama-platform/{Gama,Gama.ini,artifacts.xml,configuration,dropins,features,headless,p2,plugins,icon.xpm,icon.icns}` | confirme |
| la preference `In-memory shapefile mapping [...]` se trouve dans `Data and Operators` -> `Optimizations` | les jar installees : la cle est **`pref_shapefiles_in_memory`**, declaree dans `GamaPreferences$Experimental`, libelle « Mapping and caching of shapefiles in memory (...) ». Aucune chaine « Optimizations » n'existe dans les prefereces | chemin corrige (section Experimental) + verbatim du libelle |
| l'option `Continue to draw displays when in Modeling perspective` existe, dans `Presentation and Behavior of Graphical Display Views` | les deux chaines sont dans `GamaPreferences$Displays` | confirme, mot pour mot |
| « About GAMA... » se trouve dans le menu **Help** sur Linux et Windows | `gama.ui.shared/plugin.xml` : la contribution est `menu:support?after=group.about.ext` (Documentation..., Toggle Command Descriptions, Show Command Shortcuts..., Preferences, **About GAMA...**) avec un `visibleWhen` **excluant macosx** ; sur macOS c'est le menu application, nomme d'apres `CFBundleName` = `Gama` | route corrigee ; la capture (menu « Gama Platform » de 1.8) est marquee reshoot |
| la barre memoire affiche « le premier nombre utilise, le second alloue » + icone corbeille | `trouble_memory_status.png` : « 212M of 2048M » + corbeille | confirme ; « always » adouci, le menu Views peut masquer la barre d'etat |
| « les versions 32 bits refusent un `-Xmx` superieur a 1500M » | aucun build 32 bits n'est publie (`.deb` Architecture amd64 ; lanceur `cocoa.macosx.aarch64` ; `gtk.linux.x86_64`) | phrase retiree |
| `-Xms`/`-Xmx` « typiquement 2 a 4GB suffisent » | `Gama.ini` du build installe (macOS 2026-11) : `-Xms4G -Xmx16G` ; celui du build Linux 2025.06.4 : `-Xms2G -Xmx16G` | remplace par les valeurs reelles, **par plateforme** — et la meme correction a ete reportee dans `Installation.md`, ou j'avais ecrit « 2 GB is not enough » d'apres le seul build macOS |
| le bouton « View error log » mene a « un fichier appele log » (image : `.metadata/.plugins/org.eclipse.ui.workbench/log`) | deux espaces de travail reels de la release sur ce poste : `.metadata/.log` present (59 Ko) la ou il y a eu des erreurs, absent ailleurs ; le dossier `org.eclipse.ui.workbench` ne contient **jamais** de `log` | phrase reecrite sur `.metadata/.log` ; la capture de 2015, qui montre un chemin faux, est marquee delete |
| liens sortants | les 8 sont vivants ; StackOverflow repond 403 (« Just a moment... », Cloudflare) mais l'API confirme l'existence de la question 14763079 — et le **slug du wiki etait faux** (`-starting-jvms`, l'officiel est `-starting-jvm`) ; le lien Microsoft redirigeait vers « Change display brightness and color », remplace par « Make text and apps bigger » (200, contient « Scale and layout ») | URLs corrigees |

Faits nouveaux verifies au passage, a recycler plus tard : le `.deb` fait un `ln -s
/opt/gama-platform/headless/gama-headless.sh /usr/sbin/gama-headless` (donc `gama-headless` en PATH sur
Debian/Ubuntu, defait par le postrm), et il fait un `chmod a+rw -R /opt/gama-platform` — large, a signaler.
Le `control` du paquet declare `Depends: openjdk-21-jdk`, coherant avec `-Dosgi.requiredJavaVersion=21` du
build 2025.06.4 et avec la dependance du paquet AUR : l'exigence Java 25 n'apparait que dans le build
2026-11. A rappeler quand la release sera publiee.

Anomalie deja signalee et confirmee ici : la contribution `Preferences` du menu Support porte le meme
`visibleWhen` excluant macOS que `About GAMA...`. `Preferences.md` ecrit pourtant que « the entry is the
same on every operating system ». Sur macOS l'entree passe par le menu application. A corriger a la
prochaine passe sur cette page.


## Revue `Updating.md` (2026-11-12)

| affirmation du texte | verification | suite |
|---|---|---|
| « invoke the "Check for Updates" or "Install New Software..." menu commands in the **"Help" menu** » | `gama.ui.shared/plugin.xml` contribue dans `menu:support` les entrees **Check for updates...** (`gama.ui.update`), **Install third-party extensions...** (`gama.ui.install`), **Manage extensions...** (`gama.ui.details`) ; les commandes Eclipse `p2.ui.sdk.update`/`.install` sont bien declarees mais sous `menu:help`, que la barre 2026-11 n'a pas | la page nomme desormais les trois entrees Support, avec leurs vrais libelles (et le lien `InstallingPlugins.md`, deja revu, qui couvre `Manage extensions...` pour la desinstallation) |
| « GAMA expects the user to enter ... `https://updates.gama-platform.org` » | `curl` sur le site : la racine repond 200 mais **404 sur `/artifacts.xml`** — c'est un listing Apache (`1.9.3/ 2025-06/ 2025.6.4/ 2026-06/ experimental/ graphical_modeling/ plugin/ plugins/`) ; les vrais sites p2 sont les dossiers de release (`2026-06/` et `0.0.0/` portent `content.xml`, `artifacts.xml`, `content.jar`, `artifacts.jar`) | la page explique la distinction et donne la forme complete ; elle signale aussi que les builds `SNAPSHOT` se rattachent a `0.0.0/`, l'adresse que porte le `feature.xml` installe |
| « this address is built inside GAMA » (le menu deroulant le contiendrait) | le seul site codé en dur dans le produit est `updates.gama-platform.org/plugin/2026-06/`, dans `InstallExtensionsContribution.class` — c'est le site des **extensions communaute**, pas celui du noyau | phrase retiree ; la page renvoie vers **Install GAMA extensions...** pour ce site, comme `InstallingPlugins.md` |
| « you can dismiss [the warning] by clicking **OK** » | `up5.warning_install.png` montre « Security Warning » avec **Install anyway / Details >> / Cancel** ; la chaine embarquee `ServiceUI_unsigned_message` dit « ...Continue with the installation? » | texte aligne sur les vrais boutons ; « Details >> » nomme bien les plugins non signes |
| « select "Restart now" » | `up6.install_restart.png` : « Software Updates — Would you like to restart Gama to apply the changes? », **No / Restart Now** | confirme, legende ecrite |
| la page Automatic Updates | les chaines du paquet `p2.ui.sdk.scheduler` installe donnent mot pour mot « Automatically &find new updates and notify me », « Look for updates each time {0} is started », « Look for updates on the following schedule: », « Update schedule (last check: {0}) », « Search for updates and notify me when they are available », « Download new updates automatically and notify me when ready to install them », « Notify me once about updates », « Remind me about updates every: » (30 minutes / Hour / 4 Hours), « &Directly show update wizard », et le titre « Updates Available » + « Updates are available. Click here to review and install them. » | paragraphe reecrit avec ces libelles ; la phrase finale (« continuously support you ») remplacee par le comportement reel de la notification |
| « a summary page will appear » | `up3.dialog_install_3.png` : titre reel **« Install Details »**, message « Your original request has been modified. See the details. », et dans les details « "X" is already installed, so an update will be performed instead » | nomme dans le texte |

Images : neuf references, huit fichiers, tous ouverts. Trois sont des captures de **GAMA 1.7 (aout 2019)**
(features `1.7.0.201908120656`, id `ummisco.gama.feature.*`, `Work with: ummisco.gama.product -
http://updates.gama-platform.org` en http) ; une est le **menu Help de 1.8** et a ete retiree de la page au
profit d'un marqueur. Cinq sont justes, dont deux dans le style de annotations 2026-11 (cadres rouges) :
la page Automatic Updates et le bouton Advanced...

### Anomalie produit ajoutee a la liste

Le wizard de licences affiche, parmi les licences a accepter, une entree nommee
**« [Enter License Description here.] »** — le libelle vide par defaut de p2, signe qu'une feature est
publiee sans description de licence. Vu sur une capture de 1.7 ; a confirmer sur la release documentee avant
de le signaler aux developpeurs (cosmetique, mais le lecteur qui suit la page tombe dessus).


## Capture, 2026-11-12 : ce qui bloque exactement (seconde machine, macOS)

Les permissions ont ete accordees partiellement. Mesures, pas suppositions :

| capacité | etat | message reel |
|---|---|---|
| capture d'ecran via `hcu__GUI` | accordee, **mais inutilisable** | renvoie `{ok, screen:{width,height}, screenshot_returned:true}` ; aucun fichier ecrit, aucune image transmise au modele via `tools.call` |
| clic / frappe via `hcu__GUI` | refusee avant emission | `permission_denied` - « event-posting permission is required » |
| arbre d'accessibilite via `hcu__AX` | refusee | « Accessibility permission is unavailable. Enable Accessibility for Computer Use Provider » |
| `screencapture` depuis le shell | refusee | « could not create image from display » |

Il manque donc les deux tiers qui comptent : **voir** (l'image ne parvient nulle part où je puisse la lire) et
**agir** (events refusés). Sans eux, produire une capture revient a cliquer a l'aveugle sur l'ordinateur de
quelqu'un d'autre, ce que les regles de ce depot interdisent.

Ce qui dérègle probablement l'accord des permissions : le shell et goose tournent depuis
`/private/folders/.../T/AppTranslocation/<hasard>/Goose.app` (Gatekeeper translocate les apps lancees depuis
Telechargements). La voie TCC est attachee a ce chemin ephemere, donc ne survit pas au redemarrage.
**A faire par le proprietaire : (1) deplacer `~/Downloads/Goose.app` dans `/Applications` et relancer — c'est
le shell de goose, donc le processus responsable de `screencapture` ; (2) cocher **Accessibilite** pour le
fournisseur deja installe, `/Users/across/GitHub/Hybrid-Computer-Use/artifacts/macos/ComputerUseProvider.app`
(executable `Contents/MacOS/computer-use-macos-provider`), qui a la capture d'ecran mais pas l'accessibilite —
c'est exactement ce qui explique le couple `hcu__AX` refuse / `hcu__GUI` capture seulement. (3) Redemarrer le
fournisseur apres le changement.** Des que c'est fait, les lots `menuCommand_*`, `inspectMonitor_*`,
`batch_*`, `launch_*`, la page d'accueil, le menu Support, les vues Tests/Validation et les captures Eclipse
peuvent etre pris dans l'ordre du fichier de plan.


## Trois pages de `RunningExperiments` (2026-11-12)

`ErrorsView.md`, `ExperimentsUserInterface.md`, `LaunchingExperiments.md`. Les noms de vues viennent
desormais du registre `org.eclipse.ui.views` des plugin.xml installes (consigne dans
`interface-state.md`) ; les chaines d'erreur, les facettes et les valeurs par defaut viennent des classes du
build ; les captures ont ete lues.

| affirmation | verification | decision |
|---|---|---|
| « a view called "Errors" » | `gama.ui.experiment` enregistre **Errors** (`views.ErrorView`) ; **Validation** est une vue distincte, du cote de la perspective de modelisation | confirme, et la distinction est explicitee |
| « errors in red, warnings in orange » | `launch_prefs_auto_run.png` (courante) montre « Text color of errors » = 210,155,156 et « Text color of warnings » = 255,201,162, dans le groupe Runtime errors de l'onglet Execution | confirme et nomme, avec le chemin des preferences |
| le message `Cannot evaluate ATTRIBUTE_NAME as the target agent is nil` | les deux chaines sont dans `System.class` ; la capture affiche « Cannot evaluate **name** as the target agent is nil » en **orange** | cite au mot pres ; la page precise desormais que ce cas est rapporte comme avertissement |
| « or `Java nil` » | 0 occurrence de « Java nil » (toutes casse) dans les plugins `gama*` | supprime |
| « unless the error is raised by the experiment agent itself, its message will indicate that at least 2 agents raised it » | les deux captures portent « **1 occurence** in <agent> at cycle 0: » ; les lignes en double du developpement sont le **chemin d'appel**, pas des agents distincts | remplace par la description reelle (en-tete + developpement numerote) |
| « clicking on one of the lines should highlight the corresponding line » | la preference « Automatically open an editor and point at the faulty part of the model if an error or a warning is thrown » (True sur la capture) en est le reglage | formule rattachee a sa preference |
| « Check "Auto-run experiments when they are launched" (**unchecked by default**) » | constant pool de `GamaPreferences$Runtime` : cle `pref_experiment_auto_run`, libelle exact, **iconst_0** = false par defaut, declaree `.in("Execution","Experiments")` — onglet et groupe visibles sur la capture | confirme ; la cle est ajoutee dans le texte |
| « the number of experiments for each model is visible also in the navigator » | `launch_navigator_launch.png` : « Ant Foraging.gaml **(5 experiments)** » et cinq noeuds `Experiment <name>` a cote de Uses/Tags/Contents | confirme ; « Navigator » renomme en Models view |
| « Each simulation will be launched with **the same seed** » | `keep_seed:` est decrite dans `ExperimentSpecies` comme permettant (« Allows to keep the same seed between simulations ») — donc une option ; `RunSeveralSimulations.md` fait reclamer le seed (`create simulation with: (seed: 10.0);`) ; la capture montre trois fourmieres distinctes | **contrefait** — remplace par la regle reelle |
| facettes `autorun:` et `keep_seed:` | presentes dans `IKeyword`, `ExperimentSpecies`, `GamlAdditions` ; `autorun: true` employe tel quel par les modeles livres | confirmees |
| legende « GUI exp / Batch exp / Memorize exp » | `memorize` est une **facette** (Statements.md:885, `ChartLayerStatement.class`) ; son statut de *type d'experience* en 2026-11 n'a pas pu etre tranche (voir la limite du mode batch ci-dessous) | image passee a `review`, question ouverte pour `ModelOrganization` |

### Limite nouvelle du mode batch, a retenir

`gama-headless.sh -batch <nom> <fichier.gaml>` **refuse toute experience qui porte un display** :
`type: step`, `type: batch`, `type: record`, `type: memorize` et meme un `type: memorized` invente sortent
tous 1 avec le meme message generique. Seules les experiences `type: test` (sans output) sont utilisables
comme oracle. Autrement dit : le test ne peut ni valider un type d'experience, ni un output, ni une display.
`tools.md` porte desormais cette reserve, a cote de celle sur l'execution.

### Typos du produit (signaler, ne pas corriger dans le wiki)

1. L'en-tete de la vue Errors ecrit « **1 occurence** in ... » : il manque un `r`, et le mot ne prend pas la
   marque du pluriel. Les pages citent ce texte tel qu'il apparait — le corriger le rendrait introuvable.
2. La documentation de la facette `repeat` dans `ExperimentSpecies` : « expresses **hom** many times the
   simulations must be repeated » (pour *how*).
3. `welcome.html` clair et sombre intitulent differemment le quatrieme lien (« User group » / « Newsgroup »).
4. Le paquet AUR `gama-platform` depend de `jdk21-openjdk` alors que le build 2026-11 exige Java 25.


## `Displays.md` (2026-11-12) — la premiere page close avec ses captures

Les quatre illustrations sont courantes et justes : la page passe a « fait ». Les affirmations ont ete
confrontees au build installe (chaînes des classes) et au zip publie de la release precedente.

| affirmation | verification | decision |
|---|---|---|
| « Since GAMA 2026-11, 3D displays are rendered by a new engine ... `gama.ui.display.opengl4` ... **OpenGL 4.1 Core Profile** » | le `GAMA_2025.06.4_Linux.zip` officiel (230 ids de plugins) ne contient **ni** `gama.ui.display.opengl4` **ni** opengl4 sous quelque forme : seulement `gama.ui.display.java2d` et `gama.ui.display.opengl` ; les shaders du plugin installe commencent par `#version 410 core` ; la classe `OpenGL` du meme plugin utilise `com.jogamp.opengl.GLProfile`/`GL2GL3` | confirme — et l'affirmation devient mesuree au lieu d'etre annoncee |
| les neuf boutons de la barre d'outils, « from left to right » | tooltips reels trouves dans `gama.ui.shared` : « Pause or resume the current view », « Zoom to fit view », « Zoom in », « Zoom out », « Browse the list of agents » / « Browse agents » ; `isSynchronized`/`synchronizer`, `isAntialias`/`lastAntiAliasSetting`, `getBoundsForRegularSnapshot`, `toggleFullScreen` ; et l'ordre de l'image (display_java2D.png) est exactement celui de la liste | conserve ; le nom du dernier bouton corrige (« Browse through all displayed agents » n'est le libelle de rien du tout) |
| « Toggle overlay / Toggle toolbar / Background » avec « coordinates, zoom, fps, scale » | `toggleOverlay`, `toggleToolbar`, la chaine « Background », et dans l'overlay « (computing FPS...) », « Device Zoom = », « AutoScale down = » ; la capture montre les trois entrees **avec leurs accelerateurs** (⇧⌘O, ⇧⌘T) | confirme, accelerateurs ajoutes, et la page dit aussi desormais que le menu contient « World » et une entree par layer |
| « Any 3D display has the same menu and buttons as the classical 2D displays » | contredit par `displays_opengl.png` : la barre 3D porte **deux boutons de plus** — le cadenas (`toggleCameraLock`, `setCameraLocked`) et le menu camera (« Choose a camera... », « Copy current camera », `hasCameras`) — plus la triade d'axes | remplace par la description juste |
| « a snapshot saved as a png image in the `snapshots` folder of the model folder » | les chaines « snapshots » et « snapshots/ » sont dans `gama.extension.image` (avec « Impossible to create folder snapshots ») ; `gama.core` documente `save snapshot('my_display') to: 'frame.png' format: 'png';` | confirme |
| keystone : « Press ```k``` ... repress ```k``` to copy the facet in the clipboard » | `keystoneMode`, `clickOnKeystone`, `hoverOnKeystone`, `drawKeystoneMarks`, la chaine « keystone: » (le nom de la facette) et `setKeystoneCoordinates` dans les deux moteurs | confirme ; la phrase est reecrite sans fautes (« can be use », « ones ») |
| `type: 2d` / `type: 3d` | 125 et 132 occurrences dans la librairie livree ; le plugin java2d enregistre « 2d », le plugin opengl enregistre « 3d » et « opengl » | confirme ; la page note que l'orthographe heritee `type: opengl` reste acceptee |

Prose : « These 2 displays allow modeler to display », « same behaviors ... than in », « It opens many ways »,
« Antialising », « frame per second », « Opengl display », « can be use to project », « ones the keystone is
done repress », « toogle ROI ».


## `InspectorsAndMonitors.md` (2026-11-12)

Neuf captures ouvertes ; six sont courantes et exactes, trois viennent de GAMA 1.8 (titre de fenetre
`/Applications/GAMA1.8.app/...`, ou un menu **Help** a cote de Experiment/Agents/Views).

| affirmation de la page | verification dans le build | decision |
|---|---|---|
| « The agent browser is available through the **Agents** menu » | la capture 1.8 montre le chemin complet Agents > Simulation 0 > Population of prey > **Browse prey population...** ; la vue est enregistree sous le nom **Browser** (`PopulationInspectView`) et sa barre porte « **Browse a species** » et « **Save as CSV** » (chaines de la classe) | menu confirme ; les deux commandes sont nommees par leurs vrais libelles ; capture a reprendre |
| « each line corresponding to an agent... select the attributes... by clicking on it (Ctrl + Click...) » | `inspectMonitor_browse_result.png` (courante) : colonne « Attributes » avec cases vertes/rouges, onglet « Browse(0): population of prey », colonnes affichees = attributs coches | confirme, et le titre reel de l'onglet est cite |
| « right-click on a line performs the same actions as right-click on it in a display » | le menu Actions vu sur l'agent dans le display : Inspect, Focus on all displays, Highlight, Focus on this display, Kill | garde, les cinq actions sont desormais nommees |
| « The agent inspector... available from the Agents menu, by right_clicking on a display, **in the species inspector** or when inspecting another agent » | les routes visibles : menu contextuel du display > *Species layer: prey* > *prey166* > Inspect ; en-tete « Agent: prey166 » ; champs d'attributs edibles | « species inspector », qui n'est le nom de rien, remplace par la route reelle ; l'echappement `right\_clicking` disparait |
| « go to Preferences/Display » | `pref_display_highlight_color`, libelle « Default highlight color », dans `GamaPreferences$Displays` ; la capture courante montre l'onglet **Displays**, groupe Default Rendering Properties | chemin corrige, cle nommee |
| « choose **Add Monitor** in the **Views** menu (or the icon in the Monitor view) » | commande `gama.application.commands.AddMonitor`, libelle « Add Monitor », dans le menu `viewMenu = Views` avec `visibleWhen isSimulationReady` ; les outils de `MonitorView` sont « Add new monitor », « Copy to clipboard », « Save as CSV » | confirme ; la page dit que la commande n'apparait qu'une simulation lancee |
| « red rectangle while incorrect, green when accepted » | `inspectMonitor_monitor_definition.png` montre le liseret **vert** autour de `length(prey) + length(predator)` | confirme par l'image |
| « the model is available in the Prey Predator tutorial » | la librairie livre `Tutorials/Predator Prey Tutorial/models/Model NN.gaml` avec `monitor "Number of preys" value: nb_preys;` et `"Number of predators"` ; les expressions `int nb_preys -> length(prey);` | le nom correct du tutoriel est **Predator Prey** ; les deux monitors cites mot pour mot |

Faille de methode signalee au passage : une de mes sondes `type: test` a echoue (exit 1) pour une raison de
syntaxe de ma part (`loop 5 times:` dans `init`), ce qui montre que l'oracle de compilation signale aussi mes
propres erreurs. La verification de l'expression `length(prey) + length(predator)` a donc ete faite autrement :
par sa presence litterale dans les modeles livres.


## Menus and workspace dialogs, opened on the installed build (2026-11-12)

Five captures taken from the running application, published after being read:
`support_menu_updates.png`, `gama_app_menu_macos.png`, `views_menu.png`,
`views_show_view_submenu.png`, plus the Splash/chooser frames kept for the workspace section.

What they settle, and what they contradict:

| claim | observation | decision |
|---|---|---|
| Updating.md: "the two commands are entries of the **Support** menu, the last one on the right of the menu bar" | Support is indeed last, and holds Documentation... `Cmd+Shift+D`, Install GAMA extensions... ▸, Install third-party extensions..., Check for updates..., Manage extensions..., Toggle Command Descriptions, Show Command Shortcuts... `Cmd+Shift+L` | kept; the menu is published, the two commands framed |
| Preferences.md: "select **Preferences** from the **Support** menu ... The entry is the same on every operating system" | the Support menu has no Preferences and no About; the application menu carries **About Gama** and **Settings... `Cmd+,`** | sentence replaced by both routes; application menu published; marker narrowed to Linux/Windows |
| InspectorsAndMonitors.md: "choose **Add Monitor** in the **Views** menu" | the Views menu holds Window, Reset Perspective (restart required)..., Show View..., Hide Toolbar, Show Status Bar, Hide/Show Editor Area - no Add Monitor | the entry exists in that menu but only while a simulation runs (its contribution is guarded by "simulation ready"); the sentence says so and sends the reader to Show View... for the view |
| InteractiveConsole.md: "available from **Views > Show View...**" | the submenu lists Console, Interactive Console, Server Console, Models, Navigation, Outline, Validation, Other... `Cmd+Shift+Q` | verified on screen and illustrated |
| Launching.md: the workspace chooser offers "Clone existing workspace" | the dialog offers the GAMA Workspace combo, Remember, Browse..., Cancel, OK - no clone control | caption attributes the control to the 1.8 picture; the current dialog is described |
| Launching.md: "GAMA will display a Welcome page" on a first launch | on a workspace GAMA created itself, the workbench opened on the empty-editor hint; no welcome page appeared | left open: the page may depend on the startup preference for the Welcome page; not asserted either way until observed with that preference on |

The **New Workspace** confirmation names the `.gama_application_workspace` marker directory and asks
"Would you like to use it anyway ?" with No and Yes, Yes default.

Still owed from this application: the **File** and **Search** menus (the click kept landing after the
menu closed), every menu of a **running experiment** (Experiment, Agents, the Views entries guarded by
"simulation ready", Add Monitor), the Preferences view's panes, the welcome page with its opening
preference on, and the batch/inspection states that need an experiment on screen.


## The four menu captures were withdrawn (2026-11-12)

They were published after being looked at rather than read, and they failed the review the rule asks
for: the desktop was running a "larger text" scaled preset (1186x768 points on a 2880x1864 Retina
panel) and the tool captures in points, so menu text came out blurry; and the red frames were placed
by arithmetic instead of on the crop, clipping the menu titles and the last submenu entry
("Other... Cmd+Shift+Q"). All four images are removed and their markers restored.

The prose corrections they accompanied stand, because they rest on the control tree: the preferences
and the About dialog are in the application menu on macOS ("Settings..." Cmd+,), not in Support; the
Views menu offers Show View... and carries Add Monitor only while a simulation runs; Show View...
lists Console, Interactive Console, Server Console, Models, Navigation, Outline, Validation, Other...

Before any of these is shot again: raise the display to its largest scaled resolution, capture, then
verify the finished file by reading its text at 1:1 - a capture whose labels cannot be read is not
published. Frames go inside the crop, with a margin, and no item may be cut.


## Built-in architectures (row 5): a generated page, checked against the build

`References/GAMLReferences/BuiltInArchitectures.md` is generated from the Java files and says so at the
top, so it was verified rather than edited.

The eleven names its table of contents lists were searched for in the strings of the installed
release - jars and unpacked plugin directories both, since a jar-only scan reports the contents of the
five directory plugins as absent. `no_such_architecture` stays absent as the negative control: `fsm`, `reflex`, `rules`, `simple_bdi`, `parallel_bdi`, `weighted_tasks`, `sorted_tasks`,
`probabilistic_tasks`, `user_first`, `user_last`, `user_only` all occur as registered names. Two facts
the page does not convey and cannot, being generated:

- `simple_bdi` and `parallel_bdi` are registered by **gama.extension.bdi**, not by the platform core
  (`gama.core` holds the task architectures and the FSM ones). A reader without that extension has nine
  architectures, not eleven.
- Ten of the eleven sections print an empty "Actions" list, because the generator emits only the members
  a class declares itself and these architectures inherit (the page says so in their descriptions). Only
  `simple_bdi` lists actions. An empty list is therefore not evidence that the architecture does nothing.

What is wrong with the page is wrong upstream, in the `@description` strings the generator copies. The
list below was read off the current release; each belongs in the Java source, not in the wiki:

| where | the generated text says | should say |
|---|---|---|
| `add_intention`, `add_intention_emotion`, `add_intention_mental_state` | "check if the predicates is in the desire base." | these add an intention; the description was copied from a `has_*` operator |
| `add_obligation` | "add a predicate in the ideal base." | the obligation base (its own parameters say so) |
| `clear_social_links` | "clear the intention base" | the social link base |
| `add_directly_belief`, `add_directly_desire` | "belief to add in th belief base" / "desire to add in th belief base" | "the belief base" / "the desire base" |
| `get_beliefs_metal_state`, `remove_ideal_mental_state` | operator named `..._metal_state`; "metal state to remove" | `mental_state` |
| `has_desire_with_name` | "check if the prediate is in the desire base" | predicate |
| many `add_*`/`get_*` parameters | "the stregth of the belief" | strength |
| `use_emotions_architecture`, `use_social_architecture` | "automaticaly computed" | automatically |
| `use_personality` | "indicates if the personnality is used" | personality |
| `current_plan` variable | "thecurrent plan of the agent" | the current plan |
| `parallel_bdi`, `probabilistic_tasks`, `sorted_tasks`, `user_*` | "This skill inherit all actions", "have all his actions and variables", "take all his actions" | inherits all its actions and variables (from the named architecture) |
| `get_current_plan`, `get_plan`, `get_plans` | "returns: BDIPlan" / "list<BDIPlan>" | a Java class name leaking into a reader's reference; a GAMA-facing type or a description is needed |
| `change_*`, `get_social_link_with_agent` | "an agent with who I get a social link" | an agent with whom the agent has a social link |

The last two groups matter most for a reader: a description that says "check" under a command that
adds, and a base named wrongly, are not style problems but wrong facts - and only the Java source can
fix them. No change was made to the generated page.


## Built-in skills and species (rows 7 and 8): names confirmed, provenance added

Both pages are generated and were checked rather than edited. Every name they list was found in the
installed build, each in the plugin that owns it:

| page | names | where the build keeps them |
|---|---|---|
| BuiltInSkills | `static_body`, `dynamic_body` | gama.extension.physics |
| | `fipa` | gama.extension.fipa |
| | `intersection_skill`, `road_skill` | gama.extension.traffic |
| | `pedestrian`, `pedestrian_road` | gama.extension.pedestrian |
| | `sql` | gama.extension.database |
| | `messaging`, `moving`, `moving3D`, `network`, `thread` | gama.core (the words are too common for the match to be informative on its own) |
| BuiltInSpecies | `AgentDB` | gama.extension.database |
| | `physical_world` | gama.extension.physics |
| | `base_edge`, `graph_edge`, `graph_node` | gama.core |
| | `agent`, `experiment` | gama.core (again, common words) |

An earlier pass over `plugins/*.jar` alone announced `static_body`, `dynamic_body` and `physical_world`
as missing: they are not, the physics plugin is simply shipped as a directory. The rule now lives in
[the tool limits](../skills/gama-documentation/references/tools.md).

Two things the generated pages cannot say, recorded here instead:

- Six of the thirteen skills and two of the seven species come from **optional extension plugins**
  (physics, fipa, traffic, pedestrian, database). A reader whose installation lacks one of them does not
  have that skill or species at all, and a model naming it will not compile. The pages list them as
  though they were always present.
- `UserControlArchitecture` exists in the build and the string `user_control` appears in gama.annotations,
  yet no `user_control` section appears in BuiltInArchitectures.md (its three variants - `user_first`,
  `user_last`, `user_only` - do). Whether the base is meant to be selectable by name is a question for the
  generator's source, not something to assert from a string.


## Wording pass on the pages reviewed this cycle (2026-11-12)

The prose of the pages touched during this review was brought in line with the writing guidance:
dashes were not used as sentence punctuation, and no page invokes the workbench GAMA is built on
as an explanation. Where the settings inherited from it are named, the reader is now told what is
behind them (the general look of the application, its keys, the software installed in it and the
sites it is updated from) and who needs them, instead of being sent to a product name they may not
know. Affected: Launching, Installation, Updating, Troubleshooting, InstallingPlugins, Preferences,
PlatformDocumentation, Displays, InspectorsAndMonitors, ErrorsView, LaunchingExperiments,
RunningExperiments, PlatformAgent, InteractiveConsole, and the two capture references of the skill.

Two files were left alone deliberately:

- `References/GAMLReferences/Statements.md` is generated by the release bot, and its long dashes come
  from the descriptions in the Java source. Editing them would be undone at the next regeneration and
  would hide where they belong. Six such lines were reverted after having been touched; they join the
  upstream list (with the architecture descriptions) as source-level wording.
- `References/GAMLReferences/Literals.md` carries long dashes that the maintainer restored on purpose
  (c2f9820, "retablie les tirets longs"). An editorial decision of record is not reopened by a style
  sweep.

The same rule that sent the architecture typos upstream applies to these: a generated page is corrected
in its generator or in the annotated Java, and the wiki keeps only the note.


## What the running application settled on 2026-11-12 (second half of the day)

- The preferences were opened with `Cmd+,` from the menu that carries the name of the product. All eight
  tabs were photographed at a legible size and seven are published with the page. The **Theme** tab had no
  section in `Preferences.md` at all and has one now.
- The editor was dark while the rest of the interface was light because the *light* colour table of the
  Theme tab had been given a dark background (`47, 47, 47`) with a dark default text (`31, 35, 40`), and
  the configuration field read `Custom` rather than the shipped `GAMA 2026`. **Revert to defaults** was
  used, and the application asked, in its own words: "Do you want to revert all preferences to their
  default values ? A restart of the platform will be performed immediately", with **No** and **Yes**.
  That is the text the page must quote; it previously quoted another dialog's wording. After the restart
  the editor is light and the configuration is `GAMA 2026` again.
- Three labels the page had wrong are corrected: the seed field is **Default seed value (8 is undefined)**
  (not 0); the editor font is a single string `AppleSystemUIFont-plain-11` (the 12-point font belongs to
  `draw`, `Helvetica-plain-12`, on the Displays tab); and the **Advanced** tab shows the same five data
  groups as **Data and Operators** (random numbers, GIS, CSV, JSON, dates), not the three groups about
  untested features and safe optimisations that the older pictures showed.
- The contextual menu of a model in the Models view is published. It offers Reveal in OS, Properties,
  Imported by..., Open, Rename, Copy, Paste (greyed with an empty clipboard), Delete, Refresh, Clean and
  update workspace..., Local history..., Export as playable model... It has **no entry that runs the
  model**, which contradicts the sentences in the pages that send readers there to start a simulation.
- `Cmd+P` does not run anything while the editor is in front: it prints, and macOS has no printer here.
  The product does bind Ctrl+P to Run Experiment, so which command wins is a fact to observe, not to
  assume; the reference says so now.
- The file the editor opened is `/Users/across/.eclipse/<hash>/configuration/org.eclipse.osgi/29/0/.cp/models/Toy Models/Predator Prey/Lotka-Volterra (Simple).gaml`, while the navigator shows the same model under
  **Demos > Predator Prey**. The configuration area keeps an **older extraction** of the models bundle
  (`Toy Models` is the layout of earlier releases) and is consulted because `library.txt` points at a
  `target/GAMA/models` directory that no longer exists. This is the situation **Clean and update
  workspace...** exists for, and worth a sentence in the troubleshooting page.
- Still not done: launching an experiment from the interface (the two controls tried do nothing), and so
  the whole set of captures that need a running simulation: the Parameters, Console, Display, Monitors,
  Inspector views, the Agents and Experiment menus, the Add Monitor entry, and the batch information bar
  and parameters pane.


## The capture method, and two claims it withdrew (2026-11-12, late)

`zoom` is the action to publish from: `screenshot` returns the desktop downsampled to points (1186 x 768
here), which turns the small text of dialogs and menus into unreadable mush, while `zoom` with a region
returns that region enlarged (a pane of the preferences came back 1343 x 768, every label crisp). The
eight tabs of the preferences were re-shot this way and published at that size, framed on the dialog itself
instead of the desktop around it. Two facts about the tool, both measured: `zoom` must be the only action
in its call and must go through `batch` (through `call` it silently returns the whole desktop), and the
tab strip of the preferences had to be re-measured, since clicking the centres read from a downsampled
frame selects the neighbour.

Two of my own corrections were wrong and are withdrawn. The seed field reads **Default seed value (0 is
undefined)**, as the page always said; a label of nine pixels in a downsampled frame had made it look like
an 8. And the sentence about the macOS bug named Eclipse correctly the first time; replacing it with "the
workbench GAMA is built on" was a worse service to both readers, the curious and the expert, so the pages
say **Eclipse** again, and add what it brings rather than gesturing at it: the preferences behind
**Advanced...** are those of Eclipse, its general settings and its Install/Update pages.


## The experiment finally runs, and what that unblocked (2026-11-12, end of day)

An experiment is launched by **double-clicking the experiment node in the Models view** ("Experiment maths |
Double-click to run", the label says it). The green control in the editor toolbar did nothing when clicked,
and no key did either; what had blocked every attempt was the Preferences dialog, which was still open and
modal and swallowed the clicks. Closing it with Escape made the route work at once.

That state produced the first captures of the release taken with `zoom`: the simulation perspective (two
displays, TimeSeries and PhasePortrait, Parameters on the left, Console below), the control bar (the
simulation selector reading "Simulation 0: 0 cycle elapsed [00:00:00]", run, step, the duration slider,
reload, kill), and the Parameters view showing the three categories the model declares. The Parameters
groups are published **collapsed**: two attempts to open "Prey" left it closed, the expander being the
chevrons at the far left of the row, so the caption says what is shown and does not describe fields that
were never seen.

Still owed from this state, and now reachable: the Agents and Experiment menus, Add Monitor, the Inspector
and the Browser, the errors view with a failing cycle, and the batch information bar and parameters pane.


## Console of a running experiment: not publishable, and why (2026-11-12)

The interactive console attached to Simulation 0 accepted the typed lines (`1 + 2 * 3`, `?circle`,
`ask number_of_agents(prey);`) and never evaluated them: the buffer grew by one line per ENTER with no
`gaml>` prompt and no answer beneath. A capture of that is a record of a failed interaction, which the
quality rules throw away, so the console was cleared and the image left out. The state is plausible - the
simulation is stopped at cycle 0 and the console may be waiting on it - but that is a hypothesis, not
something the screen showed, and it is written here as such. The console illustration already on the page
comes from the modelling perspective ("Interacting with platform gama"), where evaluation was observed to
work, and remains `ok`.


## The batch page documented an interface and a listing the release does not have (2026-11-13)

`References/PlatformDocumentation/RunningExperiments/BatchSpecific.md` was rewritten against
`/Applications/Gama.app` 2026.11.0-SNAPSHOT (build `198002010000`), on the capture workspace, light theme,
default layout. Four findings, each with the channel that settled it.

**The published example did not compile.** The page gave a batch experiment ending in
`method exhaustive maximize: food_gathered;`. The batch mode of the installed headless application, driven
with a `type: test` experiment in the same file, exits `1` on that listing and `0` when the line becomes
`method exploration;` or `method genetic maximize: food_gathered;` (two runs each, reproducible). `maximize:`
is therefore not accepted by an exploration method, and the example that the page said "generates" the
captured interface generated nothing. `unit:`, `init:`, `among:`, `min:/max:/step:`, `repeat:` and `until:`
all compile on the same four parameters, so only the method line was at fault.

**A method name is not a compile check.** `method zzzzqwerty;` exits `0`. Registered names must be read from
the product, not from the compiler: the constant pool of `gaml/additions/batch/GamlAdditions.class` in
`gama.extension.batch` lists `annealing`, `betad`, `exploration`, `factorial`, `genetic`, `hill_climbing`,
`morris`, `pso`, `reactive_tabu`, `sobol`, `stochanalyse`, `tabu`. `exhaustive` is absent from every class of
the release; it occurs only in model text (`Tests/Batch Tests/BatchAdvancedTest.gaml`, which describes itself
as a compilation check, and whose `method exhaustive;` therefore proves nothing). This is a product anomaly to
raise upstream, not a documentation fact, and the page no longer uses the name.

**The information bar says something else.** The published capture read `Run 3 | 2/2 simulations (using 2
threads)` over a window whose title carried the pre-2026-11 `msi.gama.models` library. What the release shows
while a batch runs is `Simulation 218: 16 cycles elapsed [00:00:16] …`, and at rest `Experiment: 3 cycles
elapsed`; a loaded batch does not start by itself and its status field reads **Batch ready. Click run to
begin.**, a string also found in `gama.core`. The three captures were removed from the text and replaced by
two `SCREENSHOT NEEDED` markers giving the model, the experiment and the button to press. They remain on disk
as review candidates, unreferenced.

**The section names of the parameters view were guessed.** The labels the batch extension publishes are
`Parameters to explore` and `Stop condition` (`gama/extension/batch/BatchAgent.class`); `Exploration method`,
`Sampling method`, `Simulation runs`, `Sampled points`, `Outputs of interest`
(`.../exploration/AExplorationAlgorithm.class`, which also holds the display word `Exhaustive`); and `Best
fitness`, `Best parameter set found`, `Last parameter set tested`, `Parameter space`, `Calibration method`,
`Calibration experiment`, `Population dimension`, `Mutation probability`, `Crossover probability`,
`Max. number of generations` (`.../optimization/AOptimizationAlgorithm.class`). There is no `Last fitness`
label, so the second capture's row of that name is from the earlier release. The page now quotes these labels
and states plainly that only `Parameters to explore` was observed on screen, on a batch loaded but not
started - which is also why the old grouping `Environment and Population` cannot be a product section: it is
the `category:` declared by `Demos/Ants (Foraging and Sorting)/models/Ant Foraging.gaml`.

## What the models view of this release publishes, and where the shipped models really live

Observed on the same build, with the tree filtered (the filter accepts text; the navigator itself exposes no
tree items to accessibility, only radios, buttons and toolbars, so every row is a measured pixel click):

- An expanded `.gaml` node publishes `Imports`, `Uses`, `Tags` and then one
  `Experiment <name> | Double-click to run` node per experiment. [interface-state](../skills/gama-documentation/references/interface-state.md)
  recorded only `Tags` and the experiments, so any capture or sentence about that node is incomplete.
- Category lines carry a description and a project count: `Data | Models related to data management, 12
  projects`, `Recipes | Focused GAMA features demonstrations, 33 projects`, `Tests | Automated and manual
  tests for GAMA features, 37 projects, not yet run`, `Tutorials | Step-by-step tutorials shipped with GAMA,
  5 projects`. `Tests` and `Batch Tests` nodes wear a check badge; `Batch Regression.gaml` wore an orange
  bullet while its siblings were green.
- Data files are described inline - `ParameterSets.csv | 2x5 | with header | delimiter: ';' | float`,
  `bounds.shp | 1 object | null | 856m x 984m`, `meteo.csv | 7x178 | … | unknown`, `README.md | Generic MD
  file` - which is the vocabulary a page should use when it tells a reader to open one.

**The library is not only `gama.library`.** Counting `models/**/*.gaml` across the installed plugins - jars
*and* the unpacked directories - gives 631 files: 325 in `gama.library`, and the rest contributed by
`gama.core` (103), `gama.api` (8), `gama.extension.maths`/`network` (24 each), `database` (19),
`physics` (19, unpacked), `dataframe` (14), `bdi`/`stats` (15 each), `fipa`/`serialize` (13 each),
`batch` (6), `traffic` (6), `image` (8), `osm`/`pedestrian` (4 each), `geopackage`/`kml` (3 each),
`gml`/`rds` (2 each) and `sound` (1). The batch extension alone ships
`models/Recipes/Define Batch Experiments/{Exploration,Calibration}.gaml`,
`models/Tests/Batch Tests/{Batch Regression,BatchAdvancedTest,Exploration Facets Test}.gaml` and its
`README.md`. A page may therefore send a reader to a recipe or a test that the four-category reading of
`gama.library` would have called nonexistent; and such a path is valid only while the contributing extension
is installed, which the page must then say.

## The three batch captures, and the labels they prove (2026-11-13)

The page's illustrations were taken on `/Applications/Gama.app` 2026.11.0-SNAPSHOT
(`198002010000`), capture workspace, light theme, default layout, from two shipped experiments chosen
because their arithmetic is checkable rather than because they are short:

| figure | model | experiment | what the frame has to agree with |
|---|---|---|---|
| `batch_Information_bar.png` | `Tests/Batch Tests/Batch Regression.gaml` | `many_not_kept` | `Simulation 77: 22 cycles elapsed [00:00:22]`, teal while stepping |
| `batch_Parameters_pane_exhaustive.png` | same | same | `Stop condition world.stop_sim()`, `Exploration method exploration`, `Sampling method Exhaustive`, `Sampled points 3`, `Simulation runs 300` |
| `batch_Parameters_pane_genetic.png` | `Recipes/Define Batch Experiments/Calibration.gaml` | `Genetic` | `Parameter space infection_rate (41) * dying_proba (20) = 820`, `Calibration method Method genetic \| fitness = minimize nu… \| min of 3 simulations for each solution`, `Best fitness 6.0`, `Population dimension 3`, `Mutation probability 0.1`, `Crossover probability 0.7`, `Preliminary number of generations 1.0`, `Max. number of generations 5.0` |

The numbers are not decoration: the model declares `repeat: 100 parallel: 4 keep_simulations: false`
over three values, and the view reads 3 sampled points and 300 simulation runs - the two readings of one
arithmetic, recorded so that a future capture that disagrees is caught. `many_not_kept` also prints
`end of a run (simulations kept: 0)` per set in the console, which is why the page now separates
*parameter set* from *simulation* instead of reusing the word "run".

Two labels from the constant pool did not appear on screen: `Outputs of interest` (the experiment above
declares none) and `Calibration experiment`'s sibling `Exploration experiment` in a calibration. The page
ties `Outputs of interest` to the experiment that does declare outputs,
`Recipes/Define Batch Experiments/Exploration.gaml > exploration_with_sampling_and_outputs`, and says
plainly which lines were seen.

The bar truncates: the frame ends mid-parenthesis at `(3` because the widget clips its own text, which the
page states instead of hiding behind a wider crop.

## The status field opens as a journal (2026-11-13, second pass)

Asked for a picture of the status bar "expanded" during a batch, and asked whether it is explained
anywhere: it is only *mentioned*. `MenusAndCommands.md` documents the control (its "Experiment status"
and "Cycle Delay" bullets, with three figures marked `reshoot`), but never says the field opens, and
`BatchSpecific.md` quoted the progress wording from the extension's regression notes without having
seen it. Both gaps are now closed on the batch side.

`batch_Status_field_expanded.png` was shot mid-calibration
(`Recipes/Define Batch Experiments/Calibration.gaml > Genetic`, 15 of the simulations counted, three
running), so the frame holds the field header and a dozen rows of the journal beneath it. The notes'
promise is real and now observed on screen, with the numbers filled in:
`15 simulations finished | 3 running | 0 waiting (…`. The batch also says what it is doing between the
counters - `Initializing simulations`, `Instantiating agents`, `Disposing Simulation 14`,
`infection_rate -: 0.22 dying_proba -: 0.1` - and how it ended: `Batch over. 54 runs, 3 simulations.`

That last line corrected a paragraph I had written an hour earlier. Fifty-four candidate solutions
were examined three times each (`pop_dim: 3`, `repeat: 3`), so *here* a run is a parameter set and the
simulations are its repetitions - the inverse of the parameters view, which labels the 300 simulations
of `many_not_kept` **Simulation runs** and its three sets **Sampled points**. The page had noted the
collision from the console alone; it now cites both wordings, because both were seen.

Two things assumed and then refused by the screen, which is why they are recorded rather than repeated
elsewhere. The bin at the right of the field does not clear the journal: it asks the virtual machine to
release memory - its tooltip reads `Memory used: 102M over 14564M. Click to free unused memory` - and
answers by posting `Memory after garbage collection: 287M` as a new row. And the field is not in the
accessibility tree at all (`find` on role `combo box`, or on the visible text `Idle`, returns nothing),
so the only way to open it is a measured pixel click on its arrow; the buttons that surround it are
reachable by ref because they are ordinary toolbar buttons, unlike the field.

A first attempt at re-running a finished batch cost the perspective: `Cmd+R`, taken from the reload
button's tooltip, was swallowed by the GAML editor and reverted a file, dropping the workbench back to
the modelling layout. A finished batch is relaunched by closing the experiment and double-clicking its
node, not by a keyboard shortcut borrowed from a tooltip that never had the focus.

## The experiment toolbar: five figures, and three claims the screen refused (2026-11-13)

`MenusAndCommands.md` had twelve figures, of which the toolbar family still carried the 1.8 release. Five
are now shot on 2026.11.0-SNAPSHOT from `Demos/Predator Prey/Lotka-Volterra (Simple).gaml > maths`
(`type: gui`, no `until:`, so it runs indefinitely and can be interrogated at leisure), one from the batch
already used on the batch page.

| figure | frame | what it carries |
|---|---|---|
| `menuCommand_toolbar.png` | loaded, not started | black bar `Simulation 0: 0 cycle elapsed [00:00:00]`, run green, step greyed, slider at its right end |
| `menuCommand_toolbar_running.png` | running | teal bar `Simulation 0: 3179 cycles elapsed [00:53:38]`, pause in place of run |
| `menuCommand_toolbar_running_with_info.png` | panel open | `Experiment: 3300 cycles elapsed / Durations: cycle 67ms; average 26ms; total 8873` and the same for `Simulation 0` |
| `menuCommand_toolbar_running_with_delay.png` | slider dragged left | `Simulation 0: 96 cycles elapsed [00:01:36]`, `cycle 887ms` |
| `menuCommand_toolbar_instantiating_agents.png` | journal open | `Initializing simulations`, `Instantiating agents`, `Building outputs` |

Three claims of the previous text did not survive contact with the release, and none of them was
detected by reading - each needed the screen or the bytecode.

**The third circular button is Synchronize, not a restart.** `gama.ui.experiment/plugin.xml` contributes
`gama.application.commands.SynchronizeExperiment` (label `Synchronize Experiment`, icon
`experiment.sync.svg`) to `gama.ui.toolbar`; its tooltip, caught on the seventh hover attempt, reads
`Synchronizes the experiment with its outputs`. There is no restart command in the release, yet both the
page and my own batch text of an hour earlier said "Restart" - a name invented from the look of a
circular arrow. The same word had already been written into `interface-state.md`; all three are corrected.

**The durations come from a panel, not from a hover.** The page promised that hovering the status reveals
the internal clock, and the old figure showed a tooltip. Eight seconds of hovering the bar produced
nothing, and the same holds for the buttons: across the session only about one hover in six showed a
tooltip at all. The information does exist, in `SimulationPopupMenu`, opened by the arrow at the right of
the bar - and the class confirms the wording, holding the fragment `Durations: cycle ` next to
`getAverageDuration`, `getTotalDuration`, `getNumberOfActiveThreads` and `getClockMessage`. So the five
bullets were true in substance and wrong about the gesture; they are now written against the panel.

**The delay slider runs opposite to its caption.** The old text said "from 0s (its initial position) to
1s". At rest the handle sits at the **right** end, and it is by dragging **left** that the experiment
slows: 96 cycles counted 1 min 36 s after the start, `cycle 887ms` - about one cycle per second, so the
numbers were right and the direction was not. `SimulationSpeedContributionItem` holds the tooltip
`Minimum duration of a cycle`, a non-linear `valueFromPosition`/`positionFromValue` mapping, and asks the
agent for `getMaximumDuration`, which is what now supports the closing sentence about asking the
experiment for longer pauses.

Two claims were left standing only because they could not be refused, and are recorded as unverified
rather than repeated in the page: the orange/red/green semantics of the status messages and the "Simulation
ready" end-of-loading message (never seen: a loaded gui experiment showed `Idle` and `Updating editor
state`), and the promise that the delay survives reloads. The multi-simulation figure is still the 1.8
one, orphaned on purpose and marked in the page for a shot with `parallel: 4`.

The pass also settled an old doubt by accident: opening a model in the editor **switches the workbench to
the modelling perspective**, which is why a toolbar captured seconds earlier can vanish from the screen -
and why a run must be launched from the experiment node or from the editor's experiment chip, then
photographed without touching the code.
