# Preference documentation from Java source

Use a source catalogue to audit preference keys, labels, panes, groups and visibility before editing
the Preferences page. Select the source checkout/ref matching the documented release first.

From the wiki root, with a full JDK 17 or newer (new enough to parse the target source):

```sh
java skills/gama-documentation/scripts/PreferencesFromSource.java ../gama/gama.api/src/gama/api/utils/prefs/GamaPreferences.java tmp/preferences.json
```

Pass an explicit source path; there is no assumed installation or user workspace. Java source-file
mode compiles the helper transiently. No GAMA build, dependency downloads or application startup is
required. Annotation processing is disabled and only parsing is performed. The tool never loads
GAMA classes, evaluates default providers, reads stored settings or changes preferences.

## What the catalogue means

The UTF-8 JSON contains source path, SHA-256, declaration field/line, key, label, pane, group,
type expression, default expression and flags (`hidden`, `in_player`, `in_gaml`,
`restart_required`, `disabled`). Flags and line numbers are encoded as strings. The file hash records
the exact source examined; record the Git ref separately when reporting release evidence.
Declaration order is retained; it is not necessarily the UI display order.

The helper uses the JDK syntax tree, not regular expressions. It resolves local/enclosing class
constants, qualified references, forward declarations and string concatenations. It follows only
the initializer's receiver chain; commented calls and calls inside callback lambdas do not contribute
flags to another preference. The last explicit pane/group assignment wins.

Source conventions checked against the current GAMA implementation: preference fields use
`Pref`, creation uses five-argument `create(key, label, default, type, inGaml)`, and the factory's
default location is `Interface.NAME` with an empty group. Visibility initially defaults to
non-hidden, available in player mode, enabled, with no restart required. Reverify these assumptions
in `GamaPreferences.create` and `Pref` when those implementations change.

Exit 0 means declarations were found without reported unresolved fields; exit 1 writes a catalogue
with warnings requiring review (including duplicate keys); exit 2 reports an input, parse or I/O
failure. Read warnings before using the catalogue. Unknown expressions are marked `UNRESOLVED(...)`,
never replaced with a nearby constant of the same name.

## Limits and follow-up

This is a catalogue of declarations in the supplied file, not a dump of an initialized registry.
It does not include preferences registered by plugins/other files or constructed in loops/methods,
nor later assignments or platform-dependent mutation of preference metadata. It does not evaluate
suppliers, compute numeric expressions, infer runtime default values or validate GAML accessibility
against the actual platform species. Nested labels and UI rendering need application inspection.
Other initializer modifiers (ranges, choice lists, callbacks and dependencies) are not exported.

For the actual visible registry, inspect `GamaPreferences.organizePrefs(playerMode)` after normal
GAMA initialization in an isolated application environment. Hidden preferences are excluded there;
the source catalogue deliberately retains them. Do not initialize GAMA inside the standalone helper
just to obtain labels: that requires the application's dependency/lifecycle setup and can involve
the user's preference store. Confirm UI-specific claims in the target build and platform.

## Preference import and export formats

**Export to preferences** writes a Java Properties text file, despite using the `.prefs` extension. In the [current source implementation](https://github.com/gama-platform/gama/blob/c4502bcaba8201e84211514bfda248447cd9e76d/gama.ui.shared/src/gama/ui/shared/views/GamaPreferencesView.java), **Import...** passes the selected file to a preferences importer: [Java Preferences](https://github.com/gama-platform/gama/blob/c4502bcaba8201e84211514bfda248447cd9e76d/gama.api/src/gama/api/utils/prefs/JREPreferenceStore.java) when the default user-wide store is active, or [Eclipse's preferences service](https://github.com/gama-platform/gama/blob/c4502bcaba8201e84211514bfda248447cd9e76d/gama.api/src/gama/api/utils/prefs/ConfigurationPreferenceStore.java) when the installation-scoped store is active. Both importers expect their corresponding preferences export format ([Java API](https://docs.oracle.com/en/java/javase/26/docs/api/java.prefs/java/util/prefs/Preferences.html#importPreferences(java.io.InputStream)), [Eclipse API](https://help.eclipse.org/latest/topic/org.eclipse.platform.doc.isv/reference/api/org/eclipse/core/runtime/preferences/IPreferencesService.html#importPreferences(java.io.InputStream))), not the Properties text produced by **Export to preferences**. The two commands therefore do not form a matching export/import pair. Changing `use_global_preference_store` changes the backing store but not these file formats.

Keep importer classes, catalogue commands and source investigation procedures in this reference. The public Preferences page describes the controls, their effects and user-visible limitations. Exclude skills and agent tracking directories from site generation before flattening Markdown filenames; internal reference basenames can collide with public page names.
