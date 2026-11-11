# Installing Plugins

Besides the plugins delivered by the developers of the GAMA platform, additional plugins add new
functionalities to GAMA or enhance the existing ones. GAMA being based on Eclipse, plugins developed for
Eclipse are also available, subject to the restrictions listed at the end of this page.

## Installing the plugins of the GAMA community

Plugins published by the community are installed one at a time from the **Support** menu, without ever
typing an address: **Support > Install GAMA extensions...** opens a submenu that lists what the platform
has discovered on three update sites: the GAMA site, the community plugin site
(`https://updates.gama-platform.org/plugin/<baseline>`) and the [Copilot](#installing-github-copilot) site.

The submenu is grouped by the project that publishes the features. The entry of a plugin that is not
installed yet reads **Install <name> extension...**, a newer version reads **Update <name> extension...**,
and a plugin already at the current version reads **(Installed) <name> extension...** and is greyed out.
**Refresh extension list**, at the bottom, reads the sites again; this also happens automatically one hour
after the last reading. While a site is being read the submenu says how many are left, and a site that
cannot be reached produces "Some update sites could not be read; refresh to retry."

![The Support menu, with the extensions discovered on the update sites grouped by project.](resources/images/installationAndLaunching/install_gama_extensions_menu.png)

Choosing one entry opens the installation wizard on that plugin alone, dependencies included: the wizard
reports the features that will be installed, asks for the licences to be accepted, warns that the content
is not signed, and offers to restart GAMA. **Restart now** is the only way to load a plugin: until then the
new statements, operators and views are absent from the platform.

### The plugins published on the community site

The groups below are the ones the menu offered for GAMA 2026-11. The plugins of a group share a
repository and are maintained by their own authors, not by the core team; check the
[gama-platform-plugins organization](https://github.com/gama-platform-plugins) for their documentation and
their status. The description of the best known of them:

| Plugin | Description |
|---|---|
| Copilot | GitHub Copilot in the GAML editor. See [below](#installing-github-copilot). |
| Llm | Sends prompts to a large language model from a simulation and uses the answers to drive the agents. [Repository](https://github.com/gama-platform-plugins/gama.plugin.llm) |
| Onnx | Loads and runs neural networks in ONNX format inside the simulation, natively in the JVM, without Python or an external service. [Repository](https://github.com/gama-platform-plugins/gama.plugin.onnx) |
| Solvers | Mixed integer linear programming and constraint programming: state an objective and constraints, get the optimal solution. [Repository](https://github.com/gama-platform-plugins/gama.plugin.solvers) |
| Graphical Modeling | A live, read-only diagram of the model being written: species, attributes, actions and display layers. [Repository](https://github.com/gama-platform-plugins/gama.graphical.modeling) |
| Pmml | Loads and applies models saved in PMML by R, Python or commercial tools. [Repository](https://github.com/gama-platform-plugins/gama.plugin.across-lab) |
| Flooding | A ready-to-use flood simulation spreading water over a digital elevation model. [Repository](https://github.com/gama-platform-plugins/gama.plugin.across-lab) |
| Gamepad | Reads gamepad events as agent inputs. [Repository](https://github.com/gama-platform-plugins/gama.plugin.gamepad) |
| Gampy, Matlab, Weka, Netcdf, Qrcode, Webcam, Markdown, Uml, Ifcfile, Imageanalysis, Bayesiannetwork, Argumentation, Fuzzylogic, Cim, Hydro, Camisole, Gaming, Remote Gui, Genstar, Switchproject | Bridges to an external library or tool, or additions to the interface, published by the laboratories maintaining the `Inrae`, `Irit`, `Femtost`, `Genstar` and `Legacy` groups. The `Legacy` group gathers the plugins which are no longer actively maintained, such as `Rjava`: they install and run, but nothing more is promised about them. |

### Installing GitHub Copilot

Copilot is not part of the platform: it is maintained separately in
[gama.copilot](https://github.com/gama-platform/gama.copilot), with its own dependencies, its own build and
its own p2 site at `https://gama-platform.org/gama.copilot/`. It is nevertheless offered directly by the
menu: **Support > Install GAMA extensions... > Copilot > Install Copilot extension...**. GAMA adds the
upstream Copilot repository to the resolution on its own, so nothing has to be typed.

A GitHub account with an active Copilot subscription is required, together with the Java and Eclipse
baseline the plugin declares on its site; signing in to GitHub is asked for by Copilot itself, the first
time the editor needs it. Its completion proposals then appear in the GAML editor like any other content
assistant.

### The models provided by a plugin

Plugins that extend GAMA usually ship example models. They appear in the
[navigator](NavigatingWorkspace) under the category they are shipped in (`models/<Category>` inside the
plugin, `Library` otherwise) — there is no separate `Plugin models` node any more. If they do not show
up, use **Clean and update workspace...** from the contextual menu of a category to relink the library to
the current installation.

## Installing a plugin from any update site

When a plugin is not published on the community sites, **Support > Install third-party extensions...**
opens the standard Eclipse *Available Software* dialog. Type the address of its update site in the **Work
with** field, or choose a site you have registered with **Add...** and **Manage...**, check the features to
install in the list, and press **Next >**. The two options worth knowing are **Group items by category**
(which turns the list into the categories declared by the site) and **Hide items that are already
installed**.

![The Available Software dialog, with the community plugin site entered in the "Work with" field.](resources/images/installationAndLaunching/install_thirdparty_dialog.png)

> [!NOTE]
> The address of the community site follows the **Eclipse release** GAMA is built on, not the version of
> GAMA: `https://updates.gama-platform.org/plugin/2026-06` for GAMA 2026-11. Replacing `2026-06` with the
> version of the platform answers "Not Found".

Nothing happens before you press **Next >**: the button stays greyed while no feature is checked. The wizard
then walks through three more pages, the same whether you came from the community menu or typed an address:

1. a page listing the features that will be installed, the selected plugin together with the dependencies it
   brings in; **Show details** expands that list, which is where you check that nothing unexpected is about
   to land in the installation;
2. a page asking you to accept the licence of every feature listed above; **Finish** stays unavailable until
   each licence is accepted;
3. a warning telling you that the content is not signed, then the offer to restart GAMA. Accept it: a plugin
   which is installed but not loaded is invisible, and none of its statements, operators or views exist
   before the restart.

![The features to be installed, with their dependencies.](resources/images/installationAndLaunching/installPlugin_Summary.png)

![The licences of those features, which must be accepted to proceed.](resources/images/installationAndLaunching/installPlugin_Licences.png)

<!-- SCREENSHOT NEEDED: resources/images/installationAndLaunching/installPlugin_details.png
     Shows: page 1 above ("the features to be installed") of the install wizard on a plugin published for the
       release being documented (for instance Onnx or Llm from the community menu), with Show details
       expanded so that the dependency list is visible. The picture it replaces was taken during an install
       of the RJava plugin, which now belongs to the Legacy group and is no longer used as an example.
     How: Support > Install GAMA extensions... > Onnx > Install Onnx extension..., then Next > and
       Show details. Capture the page, then Cancel: nothing must be installed on the capture machine.
     When the image is added, replace this comment with: ![The features to be installed, with their dependencies.](resources/images/installationAndLaunching/installPlugin_details.png)
-->

<!-- SCREENSHOT NEEDED: resources/images/installationAndLaunching/installPlugin_licences_current.png
     Shows: the licence page of the same wizard, with one licence selected and its text readable, plus the
       Accept licence radio buttons. Replaces installPlugin_Licences.png, taken from the RJava walkthrough.
     How: continue to the next page from the capture above, capture it, then Cancel.
     When the image is added, replace this comment with: ![The licences to accept before installing.](resources/images/installationAndLaunching/installPlugin_licences_current.png)
-->

If the resolution fails --- a dependency published on another site, a plugin demanding another Java
environment --- the wizard says so on that first page and **Finish** never becomes available: nothing is
half-installed. Two messages of this path are worth recognising: "Please finish the current software
installation or update before installing plugins." (a second installation was started while one was pending)
and "The update site no longer publishes <plugin> <version>. Refresh the list and try again." (the catalogue
shown in the menu is older than the site; use **Refresh extension list**).

### Removing or updating a plugin

**Support > Manage extensions...** opens the *Gama Installation Details* window. Its **Installed Software**
tab lists everything the current installation contains, with the version and the identifier p2 knows it by,
and gives four buttons at the bottom:

* **Uninstall...** removes the selected feature. The button is greyed while nothing is selected, which is the
  state in the picture below: click a row first. A page then lists what will be taken out --- the plugin and
  the features that depended on it --- and **Finish** performs the removal, followed by the offer to restart.
* **Update...** does the same in the other direction for a selected feature whose site publishes a newer
  version.
* **Properties** shows, for the selection, the properties p2 recorded at install time.
* **Close** leaves everything untouched.

The other tabs help when an installation went wrong: **Installation History** keeps a record of the states
the installation has gone through, **Features** and **Plug-ins** list the same content at the two levels of
granularity (a feature being the unit you install, the plug-ins being the bundles it contains), and
**Configuration** shows how the platform is currently assembled.

![The Gama Installation Details window on the Installed Software tab; Uninstall... stays greyed until a row is selected.](resources/images/installationAndLaunching/manage_extensions_dialog.png)

Uninstalling does not clean the workspace: the models a plugin shipped stay visible in the navigator until
the library is relinked, so finish with **Clean and update workspace...** from the contextual menu of the
category, as described above. **Support > Check for updates...** concerns the platform itself and is
described in [Updating GAMA](Updating).

## Restrictions

A plugin that targets a different version of Eclipse, or that relies on components GAMA does not ship,
refuses to install:

1. Only the plugins built for the Eclipse release underlying the current version of GAMA can be installed.
   The others refuse to install anyway.
2. The Eclipse foundations in GAMA are a subset of the complete platform: a number of libraries or
   frameworks, the Java Development Toolkit among them, are not (and will never be) installed. Plugins
   relying on their existence will be refused as well.
3. A plugin that would require changing the Java execution environment of the platform is rejected with an
   explicit message, rather than left to break the installation.

With these restrictions in mind, it is possible to install interesting additional plugins. This page lists
the ones published by the community, but plugins not listed here are welcome: if you have tested one,
[create an issue](Troubleshooting) to let us know what its requirements are and how (or whether) they can be
satisfied by GAMA.

## Headless installation using the `dropins` folder


For automated deployments, CI/CD pipelines, or when you need to install plugins without using the GUI, you can use Eclipse's `dropins` folder mechanism. This method allows GAMA to automatically detect and load plugins at startup.

#### Prerequisites

- Access to the GAMA installation directory
- The plugin JAR files (both feature and plugin JARs)

#### Installation Steps

1. **Locate the dropins folder**

   The `dropins` folder is located in your GAMA installation directory:
   - **Windows**: `C:\Program Files\Gama\dropins\` or `<GAMA_INSTALLATION_PATH>\dropins\`
   - **macOS**: `/Applications/GAMA.app/Contents/Eclipse/dropins/`
   - **Linux**: `/opt/gama-platform/dropins/` or `<GAMA_INSTALLATION_PATH>/dropins/`

   If the `dropins` folder doesn't exist, create it in the root of your GAMA installation.

2. **Prepare the plugin files**

   Eclipse plugins typically consist of two types of JAR files:
   - **Feature JARs**: These files usually have names like `com.example.plugin.feature_1.0.0.jar`
   - **Plugin JARs**: These files usually have names like `com.example.plugin_1.0.0.jar`

  > [!WARNING]
  > You must include **BOTH** the feature JAR and all associated plugin JARs for the plugin to load correctly. Missing either type will result in the plugin not being recognized.

3. **Copy the files to dropins**

   Simply place all your jar files in the dropins folder. You should have them like so:

   ```
   dropins/
   |-- com.example.plugin.feature_1.0.0.jar
   |-- com.example.plugin_1.0.0.jar
   ```

4. **Restart GAMA**

   After placing the files, restart GAMA. The platform will automatically scan the dropins folder during startup and load any valid plugins found.

## Selected plugins provided by the GAMA community

The update site located at the address `https://updates.gama-platform.org/plugin` contains new plugins for GAMA mainly developed by the GAMA community. **Many of these plugins have been migrated to the [gama-platform-plugin GitHub organization](https://github.com/gama-platform-plugin), where the plugins are now maintained as separate repositories.**
