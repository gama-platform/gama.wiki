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
| `navigator_uses_non_correct_paths.png` | a_reprendre | (après le texte) | même réclamation ; le chemin doit être cassé dans un modèle utilisateur |
| `navigator_imports.png` | a_reprendre | — | coquille dans le texte : « The node _Impots_ lists… » |
| `navigator_error.png` | a_reprendre | — | voir §3 E6 sur la signification réelle des pastilles |
| `navigator_user_expanded.png` | a_reprendre | — | — |
| `navigator_models_library_expanded.png` | a_recycler | légende « Main projects in the Library models. » alors que la catégorie `Library` n'apparaît que si elle est non vide | à renommer/légender sur ce qu'il faudra montrer (catégorie dépliée) |
| `navigator_update_library.png` | a_reprendre | — | **le menu contextuel de la catégorie `User` ne contient pas « Update library »** : `New…`, `Import…`, `Properties`, `Copy`, `Paste`, `Delete`, `Refresh`, `Clean and update workspace…`. À vérifier sur un nœud de catégorie de la bibliothèque |
| `navigator_menu_copy_paste.png`, `navigator_menu_close.png`, `navigator_close_result.png`, `navigator_menu_delete.png`, `navigator_delete_dialog.png` | a_reprendre | — | le vocabulaire du texte (« Models Library »/« Plugin Models »/« Users Models ») n'existe plus |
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
| E16 | pages `editingModels/*` | images `![images/11.editor_preferences.png](…)` etc. (alt = chemin) | alt text non descriptif (5 occurrences dans cette page, 3 dans NavigatingWorkspace) | rédiger des alt text | ☐ |
