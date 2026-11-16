# Installing Plugins

Besides the plugins delivered by the developers of the GAMA platform, additional plugins add new functionalities to GAMA or enhance the existing ones. GAMA being based on Eclipse, plugins developed for Eclipse are also available, subject to the restrictions listed at the end of this page.

## Installing GAMA extensions

Open **Support > Install GAMA extensions...** to browse extensions published through the GAMA update sites. The menu groups available extensions by category. Its contents depend on the configured sites and the GAMA release; **Refresh extension list** requests an updated catalogue.

![The Support menu with extension categories and the AI, LLMs, ML submenu.](resources/images/installationAndLaunching/install_gama_extensions_menu.png)

Choose **Choose plugins to install...** to open the plugin chooser, or select an extension directly from a category. The chooser shows available plugins and the selected items. Review the selection before completing the installation; **Cancel** closes the chooser without installing it.

The menu and chooser provide the current availability list. For usage instructions and requirements, consult the documentation maintained by the extension authors.

### Installing GitHub Copilot

Copilot is not part of the platform: it is maintained separately in [gama.copilot](https://github.com/gama-platform/gama.copilot), with its own dependencies, its own build and its own p2 site at `https://gama-platform.org/gama.copilot/`. It is offered directly by **Support > Install GAMA extensions... > AI, LLMs, ML > Install GitHub Copilot for GAMA extension...**. GAMA adds the upstream Copilot repository to the resolution on its own, so nothing has to be typed.

A GitHub account with an active Copilot subscription is required, together with the Java and Eclipse baseline the plugin declares on its site; signing in to GitHub is asked for by Copilot itself, the first time the editor needs it. Its completion proposals then appear in the GAML editor like any other content assistant.

### The models provided by a plugin

Plugins that extend GAMA usually ship example models. They appear in the [navigator](NavigatingWorkspace) under the category they are shipped in (`models/<Category>` inside the plugin, `Library` otherwise); there is no separate `Plugin models` node any more. If they do not show up, use **Clean and update workspace...** from the contextual menu of a category to relink the library to the current installation.

## Installing an extension from another update site

Open **Support > Install third-party extensions...** to use the standard Eclipse *Available Software* dialog. Enter an update-site address in **Work with**, or choose a saved site with **Add...** or **Manage...**. Select the features you want, then choose **Next >** to review the selection.

![The Available Software dialog with an update site entered in the Work with field.](resources/images/installationAndLaunching/install_thirdparty_dialog.png)

The community site uses the Eclipse release that GAMA is built on. For GAMA 2026-11, the address is `https://updates.gama-platform.org/plugin/2026-06`. The GAMA version number is not used in this URL.

Review the features and dependencies before completing an installation. Accept the licences required by the selected features, then follow the prompts to restart GAMA. The extension is available after the restart.

<!-- SCREENSHOT NEEDED: resources/images/installationAndLaunching/installPlugin_details.png
     Shows: the feature review page for an extension available on the target release, with its dependency details expanded.
     Capture: select a community extension, advance to the review page, expand its details, and cancel before installation.
-->

<!-- SCREENSHOT NEEDED: resources/images/installationAndLaunching/installPlugin_licences_current.png
     Shows: the licence review page for the same extension, with a licence selected and its text readable.
     Capture: advance from the feature review page and cancel before installation.
-->

If the update site cannot provide a required dependency, or the extension requires a different Java environment, the wizard reports that the selection cannot be installed. Close the wizard and consult the extension's documentation for compatible versions.

### Removing or updating a plugin

**Support > Manage extensions...** opens the *Gama Installation Details* window. Its **Installed Software** tab lists everything the current installation contains, with the version and the identifier p2 knows it by, and gives four buttons at the bottom:

* **Uninstall...** removes the selected feature. Select a row to enable the command. The confirmation page lists the feature and any dependent features before removal; GAMA then offers to restart.
* **Update...** does the same in the other direction for a selected feature whose site publishes a newer version.
* **Properties** shows, for the selection, the properties p2 recorded at install time.
* **Close** leaves everything untouched.

The other tabs help when an installation went wrong: **Installation History** keeps a record of the states the installation has gone through, **Features** and **Plug-ins** list the same content at the two levels of granularity (a feature being the unit you install, the plug-ins being the bundles it contains), and **Configuration** shows how the platform is currently assembled.

![The Gama Installation Details window on the Installed Software tab; Uninstall... stays greyed until a row is selected.](resources/images/installationAndLaunching/manage_extensions_dialog.png)

Uninstalling does not clean the workspace: the models a plugin shipped stay visible in the navigator until the library is relinked, so finish with **Clean and update workspace...** from the contextual menu of the category, as described above. **Support > Check for updates...** concerns the platform itself and is described in [Updating GAMA](Updating).

## Restrictions

A plugin that targets a different version of Eclipse, or that relies on components GAMA does not ship, refuses to install:

1. Only the plugins built for the Eclipse release underlying the current version of GAMA can be installed. The others refuse to install anyway.
2. The Eclipse foundations in GAMA are a subset of the complete platform: a number of libraries or frameworks, the Java Development Toolkit among them, are not (and will never be) installed. Plugins relying on their existence will be refused as well.
3. A plugin that would require changing the Java execution environment of the platform is rejected with an explicit message, rather than left to break the installation.

With these restrictions in mind, it is possible to install interesting additional plugins. This page lists the ones published by the community, but plugins not listed here are welcome: if you have tested one, [create an issue](Troubleshooting) to let us know what its requirements are and how (or whether) they can be satisfied by GAMA.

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
