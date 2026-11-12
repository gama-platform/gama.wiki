# Updating GAMA

Unless you are running a version of GAMA built from the sources of the project (see [Installing a development version](InstallingDevVersion)), you are running a **release**, identified by a version number (2025.06.4, 2026-11, ...), which installs a fixed set of plugins on your machine. GAMA supports updating itself from the project's update site: it can fetch newer versions of the plugins that constitute the platform, and add plugins that were not installed at first.

New plugins from the community or from third-party developers are covered by the page dedicated to [the installation of new plugins](InstallingPlugins); this one deals with keeping the platform itself up to date.

## Manual Update

The two commands that matter are entries of the **Support** menu, the last one on the right of the menu bar:

* **Check for updates...** looks only for newer versions of the plugins your installation already contains, on the update sites it already knows.
* **Install third-party extensions...** opens the install dialog, which in addition scans a site of your choosing for plugins that are not installed yet. Removing an extension is done elsewhere, from **Support > Manage extensions...**, as [the plugins page](InstallingPlugins) describes.

<!-- SCREENSHOT NEEDED: resources/images/installationAndLaunching/support_menu_updates.png
     Shows: the Support menu open on the release, with "Check for updates..." and "Manage extensions..." framed; all seven entries readable and none clipped by the frame.
     Why: the two commands this page is about had no illustration; the picture that stood here showed the GAMA 1.8 Help menu.
     How: set the display to its largest scaled resolution first (see the capture notes), open Support without selecting anything, capture the open menu, crop around it with a margin of at least 8 px and place the frame strictly inside the crop.
-->

In general it is preferable to use the second command, as more options (including that of _uninstalling_ some plugins) are provided. Once invoked, it makes the following dialog appear:

![The first page of the install dialog: the "Work with" field waiting for the address of a site, Add..., Manage..., and the options that govern the list below.](resources/images/installationAndLaunching/up2.dialog_install.png)

GAMA expects the user to enter a so-called _update site_: the address of the folder that publishes the release you are on. The sites of the project all live under `https://updates.gama-platform.org`, one folder per release line:

```
https://updates.gama-platform.org/2026-06/
```

The root of the server is not itself a site: it holds no `artifacts.xml` and simply lists the folders that do (`1.9.3/`, `2025-06/`, `2025.6.4/`, `2026-06/`, `experimental/`, `graphical_modeling/`, and the community `plugin/` tree), so typing the bare domain finds nothing. A build that carries `SNAPSHOT` in its version numbers itself against `0.0.0/`, which is the address its own features name. The community plugins sit under `https://updates.gama-platform.org/plugin/<baseline>` and do not belong here: they are installed from the **Install GAMA extensions...** submenu, as [the plugins page](InstallingPlugins) explains.

GAMA then scans the site, looking both for new plugins of the GAMA kernel and updates to existing plugins. The list available in your installation will, of course, be different from the one displayed here.

**In order to make the plugins appear, you need to uncheck the option "Group items by category".** Choose the ones you want to update (or install) and click "Next >".

![The same dialog after a site has been entered: the features of the platform with their version, and "Group items by category" unchecked, which is what makes the list appear.](resources/images/installationAndLaunching/up3.dialog_install_2.png)

A summary page appears, titled "Install Details", listing the features that will actually be installed, since some of them require additional ones. When a feature is already present it is not installed twice: the details read "..."X" is already installed, so an update will be performed instead". Click on the "Next >" button.

![The Install Details page, with the features, their versions and identifiers, and the note that an already installed feature will be updated rather than installed.](resources/images/installationAndLaunching/up3.dialog_install_3.png)

A "Review Licenses" page follows, asking that each licence be read and accepted before anything is installed. Select the licence, choose "I accept the terms of the license agreements", and repeat for the remaining ones until all are accepted; then click "Finish".

![The Review Licenses page, with the radio button "I accept the terms of the license agreements" selected.](resources/images/installationAndLaunching/up4.dialog_install_4_licence.png)

GAMA then proceeds to the installation, which can be canceled at any time.

During the course of the installation, you might receive a "Security Warning" telling you that the software contains unsigned content whose authenticity cannot be established. Click "Install anyway" to proceed, or "Cancel" to stop; the "Details >>" button names the plugins whose content is unsigned.

![The Security Warning dialog, with its Install anyway, Details >> and Cancel buttons.](resources/images/installationAndLaunching/up5.warning_install.png)

Once the plugins are installed, GAMA asks whether it should restart. It is always safer to do so, so select "Restart Now" and let it close by itself, register the new plugins and restart. Nothing you installed is loaded before that restart.

![The Software Updates dialog asking whether to restart Gama to apply the changes, with No and Restart Now.](resources/images/installationAndLaunching/up6.install_restart.png)

## Automatic Update
GAMA can watch the update sites for you and tell you when something newer is available. To set this up, [open the preferences of GAMA](Preferences) and press the "Advanced..." button at the bottom of the panel. It opens the preferences of [Eclipse](https://www.eclipse.org), the development environment GAMA is built on, whose **Install/Update** pages are the ones that manage software and update sites. They concern GAMA itself rather than your models, and are mostly of use when developing the platform or one of its plugins.

![The bottom bar of the preferences panel, with the "Advanced..." button circled.](resources/images/installationAndLaunching/up7.open_advanced.png)

In the dialog that appears, navigate to "Install/Update > Automatic Updates". Tick "Automatically find new updates and notify me" at the top of the page, then choose the settings that suit your workflow: whether to look for updates each time Gama is started or on a schedule, whether an update found should be downloaded at once or only announced, and how often to be reminded. Clicking "Apply and Close" saves these preferences and dismisses the dialog.

![The Automatic Updates page of the preferences: "Automatically find new updates and notify me" ticked, with the update schedule, the download options and the reminder settings below it, and Apply and Close at the bottom right.](resources/images/installationAndLaunching/up8.prefs_update.png)

From now on, when a newer version of an installed plugin is found, GAMA posts a notification saying "Updates are available" and inviting you to review and install them; clicking it opens the same wizard as the manual update.
