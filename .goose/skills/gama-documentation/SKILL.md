---
name: gama-documentation
description: Écrire et mettre à jour la documentation du wiki GAMA (gama-platform/gama.wiki) pour une release, et produire les captures d'écran qui l'illustrent. À utiliser pour toute retouche de prose, de liens, de chemins de modèles ou toute ajout d'image dans le wiki.
---

# Documentation GAMA (wiki)

Deux volets : **rédaction** (A) et **captures d'écran** (B). Ils sont indissociables : une page
publiable décrit l'interface *telle qu'elle est*, et chaque image illustre ce que dit le texte
autour d'elle.

Contexte de travail : dépôt `C:\Users\baptiste\Documents\GitHub\gama.wiki`, branche de travail
(ex. `new-version-cleanup`), release courante nommée d'après son label (ex. **2026-11**).
Un clone local de `gama-platform/gama` sert de source de vérité (ici `tmp/gama`, jamais versionné).

---

## A. Rédaction

### Voix et style (publiable)

- Phrases neutres, présent de description. Pas d'effets d'annonce : « In this part, we will see… »,
  « Let's simulate… », « This section is dedicated to explain… », « You will learn… ».
- Pas de labels en gras introductifs (`**What it does**`, `**Key features**`, `**Why it matters**`),
  pas de gras dans les libellés de liens (`**[text](Page)**` → `[text](Page)`).
- Pas d'emojis, pas de tirets cadratins/quadrats comme puces, pas d'`—`/`–` à la place de `-`.
- Pas de retours à la ligne arbitraires à l'intérieur d'un paragraphe : une phrase = une ligne.
- Pas de marketing : « powerful », « seamless », « cutting-edge », « robust » (sauf sens technique),
  « state-of-the-art ».
- Pas de marqueur de nouveauté périmé : « [Upcoming feature - available in Git version] »,
  « not yet released », « next release will… ». Une fonctionnalité livrée se documente au présent.
- Guillemets français `« »` à remplacer par `" "` dans le texte anglais (les conserver dans les
  titres d'articles français d'une bibliographie).
- Une seule version de référence : la release courante. Ne pas laisser coexister « 2026-06 » et
  « 2026-11 » pour désigner la version stable ; `2025-06` ne subsiste que comme version *d'origine*
  (guide de migration, historique des versions).

### Vérifier avant d'affirmer

Toute affirmation sur l'interface, un chemin ou un nom d'élément doit être vérifiée :

| Ce qui est affirmé | Où vérifier |
|---|---|
| Nom des menus, ordre des entrées, noms des vues | l'application lancée (volet B), via l'arbre d'accessibilité |
| Catégories du navigateur et leur contenu | `gama.workspace/.../ProjectCategory.java` + `gama.ui.navigator/plugin.xml` **et** l'application (une catégorie vide peut être masquée) |
| Chemin d'un modèle | `tmp/gama/gama.library/models/<Catégorie>/<Projet>/models/<Fichier>.gaml`, casse exacte |
| Un mot-clé, facet, opérateur, type de statement | le source (`@operator`/`@statement`/`@facet`, `IKeyword`) ou les pages générées |
| Une syntaxe GAML dans un exemple | un modèle réel de la library qui l'utilise |
| Facet d'expérience disparu/existant (ex. `record:`, plus `type: memorize`) | `GamlAdditions.java`, `ExperimentSpecies.java`, les validateurs |

Ne jamais documenter une fonctionnalité non localisée dans le code ou l'application : la signaler
comme point à trancher plutôt que de supposer.

### Liens et chemin d'images

- Le wiki GitHub est **plat** : on lie `[Page](NomDePage)`, pas `[Page](Dossier/Sous/NomDePage)`.
- Modèle de la library → lien blob :
  `https://github.com/gama-platform/gama/blob/main/gama.library/models/...` (espaces en `%20`).
  Vérifier l'existence réelle contre le clone (`tmp/validatelinks.ps1`).
- Images uniquement locales : `resources/images/<dossier>/<fichier>.png`. Bannir les liens chauds
  vers `user-images.githubusercontent.com` (fragiles) : télécharger l'image dans `resources/`.
- Image absente → commentaire normalisé, jamais un `![](...)` cassé :

  ```
  <!-- SCREENSHOT NEEDED: resources/images/<dir>/<fichier>.png
       Shows: <ce que la capture doit contenir, en une phrase concrète>
       When the image is added, replace this comment with: ![<alt>](resources/images/<dir>/<fichier>.png)
  -->
  ```

### Fichiers générés

Ne pas corriger à la main (les modifications sont écrasées à la régénération) :
`References/GAMLReferences/{Operators,Statements,BuiltIn*,DataTypes,FileTypes,UnitsAndConstants*,Exhaustive-list-of-GAMA-Keywords}*.md`
et `WikiOnly/Operators*.md`, `References/PluginDocumentation/Extension_*.md`.
Reporter la correction dans le générateur et la lister dans l'inventaire.

### Hygiène de dépôt

- Commits groupés par nature : versions, liens, chemins de modèles, prose, actifs, nouvelle page.
- `git add -u <chemins>` ou `git add <chemins>` — **jamais** `git add -A` (`tmp/` doit rester hors
  suivi ; il est exclu via `.git/info/exclude`).
- Avant de pousser, la série de validateurs (section B.6) doit être à zéro.

---

## B. Captures d'écran

### B.1 Critères de qualité (les 4 règles)

1. **Clair** : l'élément dont parle le texte est l'objet de l'image ; pas de panneau parasite,
   pas de sélection aléatoire, pas de texte d'erreur ou de résidu de manipulation dans le champ
   visible. Une erreur dans la console = capture jetée.
2. **Naturel** : layout de base de GAMA, cas d'usage normal. On ne redimensionne pas, ne maximise
   pas les vues, ne change pas la perspective — *sauf* si c'est précisément ce que la page explique
   (maximiser une vue, réordonner les couches, etc.).
3. **Complet** : le contenu utile entier est visible. Exemple : montrer une commande de la console
   interactive implique de voir **la commande tapée puis la réponse en entier**. Si le panneau est
   trop petit, choisir un exemple plus court (ou, en dernier recours, maximiser la vue concernée et
   le dire dans la légende).
4. **Situable** : on doit comprendre où trouver l'élément dans l'interface générale. Deux temps :
   (a) capture de la fenêtre entière avec un **cadre de couleur** (ou une flèche) autour de
   l'élément ; (b) à partir de cette même capture, un **crop** serré sur la zone utile si le détail
   compte plus que le contexte. Une image « zoom sur un bouton sans contexte » n'est acceptable que
   si le texte explique déjà où se trouve ce bouton.

Nommer le fichier d'après ce qu'il montre (`navigator_categories.png`, `user_command_inside_expe.png`),
l'alternative Markdown décrivant l'image, pas le tool.

### B.2 Environnement (postes Windows)

- GAMA installé : `C:\gama versions\Gama-2026-11` (produit Eclipse, `Gama.exe`, JDK embarqué).
- Écran de capture : le **second écran**, plus grande résolution (ici `DISPLAY2`, 2560×1440,
  d'origine x = −2560). Le primaire peut être occupé par d'autres applications.
- Workspace dédié aux captures, hors dépôt : `C:\Users\baptiste\gama-wiki-screenshots`.
- Ne pas manipuler le workspace de l'utilisateur ; décocher *Remember* dans la boîte de dialogue de
  workspace et ne pas enregistrer de modification dans les modèles de la library.

### B.3 Lancer GAMA (pièges vérifiés)

```
cd "C:\gama versions\Gama-2026-11"
start "" Gama.exe            # puis Entrée dans la boîte "GAMA Models Workspace"
```

- **Ne pas passer `-data` sur la ligne de commande.** Le `Gama.ini` contient déjà `-data @noDefault` ;
  deux arguments `-data` font planter GAMA au choix du workspace :
  `IllegalStateException: Cannot change the location once it is set`
  (`WorkspaceManager.checkWorkspace:592`). Le workspace se choisit donc **dans la boîte de dialogue**.
- Un répertoire créé à la main n'est pas un workspace GAMA valide : il lui faut le fichier sentinelle
  `.gama_application_workspace` **et** le fichier d'estampille `.built_in_models_<millis>` dont le nom
  dépend du `lastModified` de la library ; le laisser être créé par GAMA (sinon : « The workspace
  provided cannot be used. Please change it »).
- Mémoire : le `Gama.ini` demande `-Xms4G -Xmx16G`. Si le commit libre est bas, le JVM meurt en
  silence (`Java was started but returned exit code=1`). Tue les `Gama.exe`/`javaw.exe` orphelins
  du dossier d'installation, puis relance avec `-vmargs` reprenant **tous** les flags du ini en
  remplaçant l'heap (`tmp/launchgama3.ps1` le fait ; `-Xms512m -Xmx3G` suffit).
- Une fermeture propre de la fenêtre principale (`AX close`) suffit ; sinon tuer les processus.

### B.4 Piloter l'interface (accessibilité uniquement)

L'outil d'entrée pixel (`hybridcomputeruse__GUI`) peut être inutilisable selon le harnais (son
paramètre `actions` est rejeté). Tout se fait donc avec `hybridcomputeruse__AX` + clavier :

- `mode: apps` pour lister les fenêtres (`wN`) ; `mode: observe` avec `window_ref` pour l'arbre (`rN`).
- **Les refs sont périmés dès que l'UI change** : après chaque clic/frappe qui modifie l'affichage,
  réobserver avant de réutiliser un `rN`.
- Trouver un modèle rapidement : `set_value` sur la zone `Search...` du navigateur filtre l'arbre et,
  effet utile, **donne des refs aux nœuds** qui étaient `addressable=false`. `set_value` avec `""`
  rétablit l'arbre complet (à faire avant toute capture du navigateur).
- Ouvrir un modèle : cliquer le nœud `.gaml` puis `RETURN` (le double-clic n'est pas nécessaire).
- **Menu contextuel sans clic droit : `SHIFT`+`F10`** sur l'élément focus. C'est la bonne alternative
  au clic droit (le menu apparaît comme une fenêtre `#32768`, navigable aux flèches + `RETURN`).
- Changer de partie active : `F6` (utile pour sortir d'un champ de saisie avant `CTRL+3`, sinon le
  texte tapé atterrit dans l'éditeur — et une fausse manœuvre peut modifier un modèle de la library :
  fermer l'éditeur sans enregistrer, puis vérifier le fichier sur disque).
- Menus de la barre : `click` sur le `menuitem` (File/Edit/…) ouvre le menu ; cliquer le `menuitem`
  voisin fait glisser d'un menu à l'autre ; `ESCAPE` ferme.
- Les boutons d'outils **icônes seules** (ex. lecture d'une expérience dans l'éditeur) ne sont pas
  exposés par l'accessibilité (`addressable=false`) et GAMA n'enregistre **aucun raccourci clavier**
  pour lancer une expérience (aucun `keyBinding` dans les `plugin.xml`).
- **Lancer une expérience** : déplier le fichier `.gaml` dans le navigateur — il expose des nœuds
  enfants `Tags` et `Experiment <nom> | Double-click to run`. C'est le double-clic sur ce nœud qui
  démarre l'expérience (l'indication est écrite dans le libellé même). Deux `click` AX dans le même
  lot ne simulent pas un double-clic (les clics sont trop espacés) et `RETURN` sur le nœud ne suffit
  pas : faire faire le double-clic une fois, ou attendre un outil de clic au pixel fonctionnel.
- Les refs AX périment très vite dans GAMA (l'arbre est recalculé en continu) : réobserver **juste
  avant** chaque action, et ne pas mettre un `click` suivi d'un `type` dans le même lot — le `type`
  échoue si le focus n'a pas été confirmé par une observation séparée.

Consigner systématiquement dans la page les éléments d'interface vérifiés (nom exact des menus,
ordre des entrées, noms des vues, compteurs affichés) : c'est ce qui permet de repérer le texte faux.

### B.5 Prendre les images

Trois scripts (dans `tmp/`, hors dépôt) :

```
# fenêtre entière, zone cliente (sans bordures de fenêtre) -> à utiliser par défaut
powershell -File tmp/cap.ps1 -Title "<titre ou fragment>" -Out <sortie.png> -ClientOnly
# options : -Maximize, -Bx -2550 -By 0 -Bw 2540 -Bh 1400 (déplace/redimensionne), -Top <px>, -FullScreen
# (sans -ClientOnly, la bordure de fenêtre est incluse : à éviter)

# menu déroulant ouvert : capture la fenêtre #32768 à sa taille exacte
powershell -File tmp/capmenu.ps1 -Out tmp/menu-file.png
powershell -File tmp/capmenu.ps1 -Out tmp/menu-file.png -List # géométrie de tous les menus ouverts

# recadrage + annotation (cadre / flèche) d'une capture
powershell -File tmp/imgops.ps1 -In src.png -Out dst.png -X 120 -Y 80 -W 900 -H 500
powershell -File tmp/imgops.ps1 -In src.png -Out dst.png -RectX 120 -RectY 80 -RectW 900 -RectH 500 -Thickness 6 -Color Red
powershell -File tmp/imgops.ps1 -In src.png -Out dst.png -ArrowFromX 200 -ArrowFromY 700 -ArrowToX 900 -ArrowToY 120
```

Règles pratiques :

- Toujours capturer la **zone cliente** (`-ClientOnly`) : les bordures de fenêtre rendent mal.
- Toujours déplacer/agrandir la fenêtre sur le second écran avant de capturer
  (`-Bx -2550 -By 0 -Bw 2540 -Bh 1440`) : résolution utile ≈ 2524×1341.
- Pour une capture locale (menu, panneau), s'appuyer sur la géométrie renvoyée par `capmenu.ps1`
  plutôt que de deviner des coordonnées.
- Vérifier ce qui est réellement affiché **avec l'arbre d'accessibilité**, pas à l'œil : le contenu
  d'une vue se lit dans les `treeitem`/`textbox /value`. Un `scrollbar /value` à 0 avec du contenu
  additionnel signifie que la réponse est coupée → réduire l'exemple ou agrandir la zone.
- Vérifier le PNG (dimensions, poids) après coup :

  ```
  powershell -Command "Add-Type -AssemblyName System.Drawing; $i=[System.Drawing.Image]::FromFile('<abs.png>'); $i.Width.ToString()+'x'+$i.Height; $i.Dispose()"
  ```

### B.6 Contrôles avant commit

```
powershell -File tmp/fence2.ps1      # blocs de code fermés            -> problems: 0
powershell -File tmp/pagelinks.ps1   # liens internes vers des pages    -> BROKEN PAGE LINKS: 0
powershell -File tmp/imgs.ps1        # images référencées présentes     -> MISSING_IMAGE_REFS: 0
powershell -File tmp/validatelinks.ps1  # liens blob/tree contre tmp/gama
powershell -File tmp/audit.ps1       # annonces, « upcoming », versions, TOC, emojis
powershell -File tmp/sweep2.ps1      # labels en gras, mots marketing
powershell -File tmp/emoji.ps1       # emojis / caractères hors BMP
git status --short                   # propre ; tmp/ jamais suivi (git ls-files tmp -> rien)
```

### B.7 Défauts connus à ne pas reproduire

- Capturer avec le filtre de recherche du navigateur encore actif (l'arbre n'affiche qu'une branche).
- Capturer une vue maximisée par hasard (bouton de dépliage de vue resté cliqué).
- Capturer une console contenant une ligne d'erreur ou de commande ratée.
- Compter sur un élément d'interface « visible » sans l'avoir retrouvé dans l'arbre d'accessibilité.
- Éditer un fichier généré ; coller du texte dans l'éditeur en croyant parler à la palette de
  commandes.



## C. État vérifié de l'interface (GAMA 2026-11)

Relevé dans l'application lancée (workspace de capture, layout par défaut, second écran en haute
résolution). À revérifier à chaque release : c'est la référence pour corriger les pages qui décrivent
l'interface.

- Barre de menus : **File, Edit, Search, Views, Support** (aucun menu Run / Project / Window / Help).
- File : New (Alt+Shift+N), Open File…, Import…, Close Editor, Close All Editors, Save, Save As…,
  Save All, Move…, Rename…, Refresh, Clean and Validate All, Print…, Switch Workspace…, Restart GAMA,
  Play model…, Export as playable model…, Properties, Exit.
- Views : Reset Perspective (restart required)…, Show View…, Hide Toolbar, Show Status Bar,
  Hide/Show Editor Area.
- Navigateur : Data (12), Demos (31), Recipes (33), Tests (37, « not yet run »), Tutorials (5),
  User (0). Pas de nœud *Library* quand il est vide. Un fichier `.gaml` déplié expose `Tags` et
  `Experiment <nom> | Double-click to run`.
- Vues ouvertes par défaut : Models, Interactive console (`gaml>`), Validation (« 0 errors,
  42 warnings, 2 190 others »), Outline, Navigation, plus l'accueil « Select a model in the
  navigator… », qui annonce les raccourcis New Ctrl+N, Documentation Ctrl+Shift+D et
  Show Key Assist Ctrl+Shift+L.
- Barre d'état : bouton `MEM <n>%` (mémoire).
- Console interactive : sans expérience lancée elle répond « No active experiment. Start an experiment
  before evaluating a command. » ; `?distance_to` affiche la documentation de l'opérateur avec ses
  signatures.
