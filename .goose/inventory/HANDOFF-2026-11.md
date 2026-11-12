# Prompt de passation — revue du wiki GAMA (2026-11-11)

> **Complété par `HANDOFF-2026-11-12.md`** (état du chantier, captures à reprendre et leur faisabilité, leçons
> de pilotage de l'application). Les valeurs d'environnement et la liste des blocages de ce fichier sont
> périmées ; l'énoncé de la mission et le protocole restent valables.


Fichier de travail. Le bloc `~~~~text` ci-dessous est le prompt à coller tel quel à l'agent qui reprend la
tâche. Il a été rédigé à 15:27,HEAD = `f695502`, arbre de travail propre hors le lot d'un autre agent
(`SKILL.md`, `references/screenshots.md`, `references/tools.md` modifiés ; `references/portable-tools.md` et
`scripts/wiki_tools.py` non suivis) — ne pas committer ce lot à sa place.

~~~~text
# Mission : revue exhaustive du wiki GAMA (gama-platform/gama.wiki), page par page

Tu travailles sur le wiki de GAMA 2026-11. Le travail à achever est une **revue systématique, page par
page**, de toute la documentation : qualité et uniformité de la prose, complétude, actualité des faits
(méthodes, syntaxe, chemins de modèles, menus, préférences), et **reprise des captures d'écran** pour
qu'elles montrent l'interface courante et qu'elles disent ce que le texte affirme. **Un commit par page
examinée, poussé à chaque étape.**

## Point de départ

- Dépôt : le clone de `gama-platform/gama.wiki` sur ta machine (appelons-le `<WIKI_CHECKOUT>`), branche
  `new-version-cleanup`, suivie par `origin/new-version-cleanup`. Arbre de travail à toi de vérifier
  (`git status`) : d'autres agents travaillent sur la même branche (le lot d'outils a été publié par
  `88b18b8`, la neutralisation des notes de captures par `00e7711`). Ne committe jamais un fichier que tu
  n'as pas modifié : `git add` avec des chemins explicites, et relis `git diff --cached` avant chaque commit.
- **Lis ces quatre fichiers avant toute édition.** Ils portent l'état du chantier, les décisions déjà prises
  et les conventions, et sont ta source de vérité opérationnelle :
  - `skills/gama-documentation/SKILL.md` puis `skills/gama-documentation/references/`
    (`screenshots.md`, `interface-state.md`, `ui-scenarios.md`, `capture-notes.md`,
    `repository.md`, `writing.md`, `external-links.md`). C'est le workflow canonique.
  - `.goose/inventory/DOC-REVIEW-CHECKLIST.md` : les 236 lignes de revue, le protocole en 6 étapes, et le
    statut de chaque page. **C'est là que tu avances**, en mettant à jour la colonne `statut` à chaque page.
  - `.goose/inventory/SCREENSHOT-AUDIT-2026-11.md` : journal des désaccords texte/image, des anomalies
    applicatives et des décisions D9-D16.
  - `.goose/inventory/TODO-2026-11.md` et `image-verdicts.md` : lots de captures restants, verdicts
    ok/reshoot/delete/new par image.

## Ordre d'autorité pour vérifier un fait

1. **L'application lancée** (Hybrid Computer Use) : c'est elle qui tranche pour les menus, libellés,
   accélérateurs, contenus de vues, cases cochées.
2. **Le build installé**, pas le checkout : `<GAMA_INSTALL>` (voir le tableau des noms à remplir dans
   `references/capture-notes.md` : `<GAMA_INSTALL>`, `<GAMA_LAUNCHER>`, `<CAPTURE_WORKSPACE>`,
   `<CAPTURE_DISPLAY>`, `<RAW_CAPTURES>` — chaque agent les renseigne pour sa machine, personne ne doit
   recopier le chemin d'un autre). Les jar des plugins sont sous le dossier `plugins/` de l'installation
   (dézippe-les : le *constant pool* de `gaml/additions/**/GamlAdditions.class` donne la liste exacte des
   opérateurs/enoncés/skills enregistrés, et `models/` du jar donne les chemins réels des modèles fournis).
3. **Le checkout des sources** (`<GAMA_CHECKOUT>`, ici `../gama`) pour comprendre un comportement.
   **Attention : ce checkout peut être plus ancien que le build installé** — sur ce poste il accuse deux ans
   de retard. Il contient des éléments absents de la version livrée (ex. « Choose plugins to
   install... » du menu d'extension) et en ignore d'autres. Un nom absent de `<GAMA_CHECKOUT>` n'est pas un nom
   inexistant ; un nom présent n'est pas non plus garanti livré.
4. `Changelog.md` et `Migrating-from-2025-06.md` : pièges récents, disséminés. Non exhaustifs : des parties
   du wiki sont bien plus vieilles.

Ne déduis jamais un fait de ce que « GAMA devrait faire » ni de la documentation Eclipse : le produit s'en
écarte (pas de menu `Help`, pas de `Window`, `Support > Preferences` au lieu de l'éditeur Eclipse).

## Règles non négociables (le détail est dans le skill, applique-le)

- **Réglages par défaut** sur toutes les captures ; pour un seul réglage non par défaut sans rien casser,
  **l'affectation GAML** `gama.pref_x <- value;` (sans `do` : la forme prefixee par `do` est refusee a la compilation, verifie sur `pref_shapefiles_in_memory` et `pref_parallel_simulations_all`) dans l'`init` (restaurée à la fermeture de l'expérience).
- **Toute route décrite dans le texte est une illustration due** : le menu ouvert, puis la boîte de dialogue
  avec le champ cité.
- **Regarde chaque image** avant publication (tu as la vision) : crude, après rognage, après chaque passe
  d'annotation ; cadrer d'après l'image que tu viens de voir ; un rectangle par passe.
- **Ne pas éditer à la main les pages générées** (liste dans `references/repository.md`) ; leur correction se
  fait côté générateur, à noter dans l'inventaire.
- Préserve **l'encodage UTF-8 sans BOM et les fins de ligne déjà présentes dans le fichier que tu touches**.
  Attention à l'affirmation « le dépôt est en CRLF », héritée de l'ancienne machine : mesuré ici, 252 des 256
  `*.md` suivis sont en LF pur, 4 sont mixtes, **0 en CRLF**. La règle est « ne pas normaliser », pas
  « reconvertir » ; `wiki_tools.py eol <fichier>` te dit où tu en es, et n'écris que si tu le lui demandes.
  `git add` avec **chemins explicites** (jamais `tmp/`, jamais `git add -A`).
- **Valide avant de commiter** :
  - `python3 -B skills/gama-documentation/scripts/docs.py check --out tmp/documentation-check.json`
  - `python3 -B skills/gama-documentation/scripts/imageinventory.py` (et `--out
    .goose/inventory/image-register.md` quand tu régénères le registre)
  - `python3 -B skills/gama-documentation/scripts/externallinks.py --out tmp/external-links.json`
    (inventaire des URLs distantes) et, si les URLs citent le dépôt, `python3
    skills/gama-documentation/scripts/wiki_tools.py source-links --clone <GAMA_CHECKOUT>` — les anciens
    scripts d'aide, écrits pour une seule plateforme, n'existent plus : tout passe par `wiki_tools.py`
    (`references/portable-tools.md`)
  - les tests des outils : `python3 -B -m pytest -q skills/gama-documentation/scripts/tests`, ou, si pytest
    n'est pas installé sur le poste, `python3 -B -m unittest discover -s
    skills/gama-documentation/scripts/tests` — 12 tests, **aucun échec admis**
  - **les exemples GAML que tu publies se compilent et s'exécutent** : la release embarque une application
    headless, et son mode batch sur une expérience `type: test` sort 0 quand le modèle se compile et que les
    assertions passent, non-zero sinon (`references/tools.md`, « Checking a fact against the installed
    release »). C'est ce qui a servi à `VariablesAndAttributes.md` (`357aebb`) : les trois blocs de la page,
    extraits tels quels du Markdown, et les affirmations négatives, vérifiées en plaçant l'expression fautive
    dans une action jamais appelée
  - **Erreurs de référence préexistantes, à ne pas corriger et à ne pas confondre avec tes régressions** :
    `ambiguous-wiki-page` sur `References/GAMLReferences/Operators.md`, et `non-flat-wiki-link` ligne 9 de
    `References/Extension.md`. Toute nouvelle erreur est à toi.
- **Ne modifie rien sur la machine de l'utilisateur** : rien installer ni désinstaller (ouvre le wizard
  jusqu'à la dernière page inoffensive puis `Cancel`, sans jamais cliquer `Finish` ni `Uninstall...`/`Finish`
  sur une feature installée), pas de projet hors de l'espace de captures, pas de sauvegarde d'un modèle livré.

## Environnement

- GAMA 2026-11 installé dans `<GAMA_INSTALL>` (sur ce poste, l'application du dossier d'applications ; le
  script headless est à l'intérieur du paquet) ; l'instance de captures tourne sur un espace de travail dédié
  hors dépôt, `<CAPTURE_WORKSPACE>` (fenêtre titre
  `<CAPTURE_WORKSPACE> - ... - Gama`). Cette fenêtre contient un projet fantaisie
  `Wiki_Captures` (dossier `models/` avec `Valid Model.gaml` sans erreur et `Broken Model.gaml` à pastille
  rouge) utilisé pour les captures du navigateur : garde-le, ne le casse pas, et **remets les pastilles
  vertes** si tu dois illustrer un modèle sans avertissement. Son onglet éditeur peut porter un `*`
  « non sauvegardé » herite de la session precedente : ferme-le sans sauvegarder.
- Pour lancer GAMA, utilise `python3 skills/gama-documentation/scripts/wiki_tools.py launch <GAMA_LAUNCHER>`
  (le `-Xmx` du fichier ini du produit fait mourir le JVM silencieusement quand la mémoire commise est basse ;
  `--xms`/`--xmx` le remplacent ; ne passe jamais `-data` en ligne de commande, l'espace de travail se choisit
  dans la boîte de dialogue).
- **Les outils sont portables et déjà en place.** Un seul script, en Python :
  `python3 skills/gama-documentation/scripts/wiki_tools.py <commande>`, documenté dans
  `references/portable-tools.md` (avec la table des anciens scripts d'aide, retirés du disque, conservée
  seulement pour que les journaux de sessions restent lisibles — ne les recrée pas, et ne réécris pas les
  outils : ils marchent sur toutes les plateformes). Sous-commandes et options utiles :
  `image <in> <out> --crop X Y W H [--box X Y W H]... [--arrow X1 Y1 X2 Y2]... --color red --width 6 --scale N`
  (un seul appel peut poser plusieurs boîtes et flèches, contrairement à `imgops.ps1`), `size <dir> --glob *.png`,
  `ocr <png> [--tile N --band N --contains texte --boxes]`, `eol <fichier>` (à lancer avant d'écrire : dis-le
  franchement à toi-même, `--to crlf` ou `--to lf` n'écrit que si tu le demandes),
  `replace <fichier> <motif> <fichier-remplacement> --expected N [--dry-run]`,
  `launch <GAMA_LAUNCHER> [--ini ... --xms ... --xmx ...]` et `desktop ...` (relais vers le CLI HCU natif).
  Vérifie `ls skills/gama-documentation/scripts` au début : si un lot d'outils n'est pas encore commité, les
  fichiers sont sur le disque mais pas dans HEAD — travaille avec, sans les committer à la place de leur auteur.
- Note **tes** valeurs d'affichage au lieu de recopier celles d'un autre : dimensions du plein écran,
  origine et taille de la fenêtre GAMA, facteur d'échelle entre les pixels de l'écran et ceux de l'image
  capturée. C'est `<CAPTURE_DISPLAY>` dans `references/capture-notes.md`, et c'est ce qui rend un rognage
  mesurable plutôt que deviné.
- HCU : l'outil d'accessibilité (`AX`, selon les postes `hcu__AX` ou `hybridcomputeruse__AX`) pour tout
  (fenêtres `wN`, éléments `rN`, `observe`/`find`/`act`) ; l'outil d'image (`GUI`) pour les captures et les
  clics au pixel. **Sur macOS, ces deux outils dépendent de permissions système distinctes** (Accessibilité
  pour `AX`, Capture d'écran pour `GUI`) accordées à l'hôte, et l'hôte doit être redémarré après un accord.
  `AX` refusé = aucune capture fiable possible (aucun libellé lisible dans l'arbre) : le consigner ici et
  continuer les pages sans image plutôt que d'en publier une non regardée. Les pièges
  qui coûtent des tours sont listés dans `references/capture-notes.md` : les refs expirent dès que l'UI
  change (`activate` la fenêtre avant un `click`, sinon `point_owner_mismatch`), un `type` ne partage pas un
  batch avec un `keypress`, une fenêtre de menu fermée par toute prise de premier plan (donc : activer →
  cliquer → `wait` sur l'item → capturer, sans rien d'autre entre les deux), les boutons d'icône seuls ne sont
  pas adressables, le `set_value` sur le champ `Search...` du navigateur rend les nœuds adressables
  (remets-le vide avant une capture). **La navigation clavier des menus (`DOWN`/`RIGHT`) n'est pas fiable via
  l'accessibilité** : un lot peut partir sur la mauvaise fenêtre si le focus a bougé, et l'item attendu
  n'apparaît pas ; fais les menus au clic.
- **Raccourcis vérifiés** (gagnent un aller-retour clic/image, table dans `references/interface-state.md`) :
  `Ctrl+P` exécution/pause, `Ctrl+Shift+P` pas à pas, `Ctrl+R` recharge, `Ctrl+Shift+R` relance (les deux
  ignorés en perspective de modélisation), `Ctrl+Shift+X` ferme toutes les expériences, `Esc` plein écran,
  `Ctrl+T` barre d'outils d'un display, `Ctrl+F` recherche, `F6` vue suivante, `Shift+F10` menu contextuel,
  `Ctrl+Shift+D` Documentation, `Ctrl+Shift+L` Show Command Shortcuts. **Pas d'accélérateur** pour
  Preferences, pour lancer une expérience (nœud `Experiment <nom> | Double-click to run` du navigateur), ni
  pour le champ `Search...` (`Ctrl+Shift+H` affiché mais handler commenté). `Ctrl+3` ne s'ouvre pas quand un
  champ de texte a le focus.

## Avancement

Check-list : 236 lignes — **17 pages faites**, **7 partielles**, **20 générées** (hors édition manuelle),
**183 pages éditables restantes**, **22 marqueurs `SCREENSHOT NEEDED`** (dont 10 dans
`InstallingDevVersion.md` et 2 nouveaux dans `InstallingPlugins.md`).

- Faites : `References/ExtensionBDI.md`, `ExtensionSound.md`, `ExtensionStats.md`, `GamlReference.md`,
  `EditingModels.md`, `InstallingPlugins.md`, `PlatformAgent.md`, `Preferences.md`, `RunningExperiments.md`,
  `WorkspaceProjectsAndModels.md`, `Home.md`, `UsingGamaFlags.md`, `Ensure-model-reproducibility.md`,
  `References/GAMLReferences/Expressions.md`, `Literals.md`, `PseudoVariables.md`,
  `VariablesAndAttributes.md`.
- Partielles (à finir en priorité, le texte est corrigé mais les captures manquent ou sont inachevées) :
  `GamlEditorGeneralities.md` (21 images), `GamlEditorToolbar.md` (15), `ValidationOfModels.md` (16),
  `MenusAndCommands.md` (12 ; infobulles et états de chargement restants), `ParametersView.md`,
  `NavigatingWorkspace.md` (18), `InteractiveConsole.md`.
- Prochaines pages éditables dans l'ordre de la check-list : `References/GAMLReferences/Expressions.md`,
  `Literals.md`, `PseudoVariables.md`, `VariablesAndAttributes.md`, `References/PlatformDocumentation.md`,
  `InstallationAndLaunching.md`, `InstallationAndLaunching/Installation.md`, `Launching.md`,
  `Troubleshooting.md`, `Updating.md`, `RunningExperiments/BatchSpecific.md`, `Displays.md`… puis les
  `Tutorials/**`.
- Dettes de captures ouvertes, marques dans la page et dans l'audit : les deux pages du wizard
  d'installation (liste des fonctions avec `Show details`, page des licences) a reprendre sur un plugin
  courant via `Install GAMA extensions... > Onnx` en annulant avant `Finish` ; les images
  `installPlugin_Summary.png` et `installPlugin_Licences.png` restent referencees mais viennent de la marche
  RJava et n'ont jamais ete relues.
- Grouper par coût : chaque changement d'espace de travail redémarre GAMA ; les captures
  `changews_*`/`import_*`, `Installation/*`, splash screen et Eclipse sont à batcher.

## Ce que le mainteneur attend en retour

À la fin (ou à chaque interruption) : ce qui a été fait (avec les hashes), ce qui n'a pas pu être fait et
pourquoi, les **anomalies applicatives** découvertes en distinguant la doc du produit (ne les « corrige » pas
dans le wiki : note-les dans `SCREENSHOT-AUDIT-2026-11.md`), et les **décisions éditoriales** qui ne t'appartiennent
pas — celles-ci se posent au mainteneur (exemples déjà tranchés dans l'inventaire : D14 la page PlatformAgent
est acceptée telle quelle ; D15 l'installation de plugins passe par `Install third-party extensions...`, le
menu `Install GAMA extensions...` et Copilot, l'exemple R est retiré car classé `Legacy`, et le site
communautaire suit la baseline Eclipse `2026-06` et non la version de GAMA ; D16 la mécanique des préférences
est centralisée dans `Preferences.md`).

Travaille en autonomie, commit par page, push à chaque étape, et ne pose de question que si tu es réellement
bloqué : consigne alors ce blocage dans l'inventaire et enchaîne sur la page suivante.
~~~~

## Notes de mise à jour de ce fichier

- 2026-11-11 15:27 : première version, après `be8479e` (wizard + suppression de plugin), `871f0a8` (règle de
  mise en ligne) et `f695502` (dewrap de mes six pages). Compteurs de la check-list actualisés.
- 2026-11-11 15:35 : section outils réécrite après constat que les aides PowerShell viennent d'être supprimées
  du disque au profit de `scripts/wiki_tools.py` (lot non commité d'un autre agent) ; fautes corrigées.
- 2026-11-11 15:38 : retire la puce sur la mise en ligne des paragraphes, que le mainteneur juge superflue puisque
  l'agent applique le skill (`writing.md#line-style`).

- 2026-11-11 17:25 : ce prompt a été écrit sur un poste Windows ; un second agent travaille sur macOS. Les
  chemins, le nom de l'exécutable, la géométrie d'écran et les scripts d'aide deviennent des noms à remplir
  (`<GAMA_INSTALL>`, `<GAMA_LAUNCHER>`, `<CAPTURE_WORKSPACE>`, `<CAPTURE_DISPLAY>`, `<RAW_CAPTURES>`,
  `<GAMA_CHECKOUT>`, `<WIKI_CHECKOUT>`), définis dans `references/capture-notes.md` (qui remplace
  `windows-capture-notes.md`, `00e7711`). L'affirmation « le dépôt est en CRLF » est fausse sur ce dépôt (LF
  partout) : la règle est de préserver les fins de ligne de chaque fichier. Ajouts : l'oracle headless pour les
  exemples GAML (`references/tools.md`), la commande de tests sans pytest, et le blocage `AX` par manque de
  permission d'accessibilité sur le poste macOS.
