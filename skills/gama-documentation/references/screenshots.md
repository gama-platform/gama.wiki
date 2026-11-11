# Capture and review illustrations

Use the application's intended release, a dedicated capture workspace and the tools available on
the current system. Do not assume a monitor number, installation path, automation provider or model
capability. Preserve the user's workspace and avoid saving accidental edits to shipped models.

## Plan and capture

Identify what the image must demonstrate and reproduce that state in the application. Use an
ordinary layout and readable resolution. Keep useful context so the reader can locate the control;
use a detail crop when needed. Remove distracting tooltips, search filters, stale errors and unrelated
windows unless they are the subject. Capture the command and its relevant result completely.

Use the available screenshot and accessibility tools. Accessibility helps identify controls and
verify exact text; it does not prove that a panel is visible, unclipped or correctly framed.
If no suitable capture tool/application is available, leave a precise screenshot-needed marker and
report the missing capability instead of fabricating an image.

For recurring captures, follow the [UI scenario workflow](ui-scenarios.md) to reproduce
the interaction and compare raw screenshots before applying publication crops or annotations.

## Inspect the final asset

Open the actual saved image when visual inspection is available. Check readability, clipping,
context, accidental overlays, private information, and agreement with the surrounding explanation.
OCR may supplement this inspection, especially for locating text; it is fallible and optional.
If visual inspection is unavailable, record what was verified and leave visual approval unresolved.
A different operating system alone is not a reason to reject a screenshot.

For annotations or crops, preserve an original where useful and never alter the behavior or result
being documented. Save under a descriptive name, write meaningful alt text and update the caption.
Do not overwrite a shared illustration without inspecting all referring pages.

## Capture with the default settings

Unless the maintainer asks for something else, every screenshot shows GAMA **as a fresh install looks**:
default theme, default colours, default layout, no filters, no leftover editors. A capture taken under
personal settings documents that person's configuration, not the product, and the prose checked against
it will be wrong for the reader. When the image must stay comparable from one build to the next, record the interaction as a [UI scenario](ui-scenarios.md): its `context` block is where this state (theme, locale, window size, display scale, fixture) is declared and held fixed.

### Put the application back to its defaults

1. `Support > Preferences` (there is no `Window` or `Help` menu entry).
2. Press **Revert to defaults** in the bottom bar. The view asks
   "Do you want to revert all preferences to their default values ? A restart of the platform will be
   performed immediately" — confirm; GAMA restarts and reopens the workspace selector.
3. Re-enter the capture workspace in the "GAMA Models Workspace" dialog (leave **Remember** unchecked so
   the user's own last workspace is not disturbed) and confirm any "the workspace appears to be
   corrupted" prompt: cleaning touches only the workspace metadata.

The view's bottom bar also holds **Advanced...** (the preferences inherited from Eclipse),
**Import...** and **Export to GAML / Export to preferences** — the last one is a cheap way to leave a
readable trace of the exact set of values a campaign of captures was made with.

Before clicking through a menu to reach a state, check the [table of verified shortcuts](interface-state.md#keyboard-shortcuts-worth-using-instead-of-clicking):
a key press is one call, a menu is a click, an observation and an image to read.

Know where those values live before touching them: GAMA keeps its preferences in the **user node of the
Java runtime** (`JREPreferenceStore`), i.e. `HKCU\Software\JavaSoft\Prefs\gama` on Windows, and they
are therefore shared by every workspace *and every installed version* of GAMA of that account. A
revert is not local to the capture workspace, so save the current state first and restore it when the
campaign ends:

```
reg export "HKCU\Software\JavaSoft\Prefs\gama" gama-prefs-backup.reg /y
reg import gama-prefs-backup.reg
```

(Other platforms: the same node lives under `~/.java/.userPrefs`.)

### Change one setting for a given capture

Some illustrations legitimately require a non-default state (a preference that hides a panel by default,
the dark theme, a visible seed, monitors in the parameters view). Reach it through the least invasive route
that produces it, and say in the caption which state is shown.

1. **From GAML**, when the state concerns a running experiment. Every preference of the store is published as
   a variable of the `gama` species, so a model can write:

   ```gaml
   experiment Demo target: sim {
      init {
         do gama.pref_monitors_in_parameters <- true;
      }
   }
   ```

   The assignment snapshots the value the preference had beforehand and applies the new one in memory only
   (`Pref.set`, no call to the store, which would need `Pref.save`); closing the experiment restores the
   snapshot (`ExperimentSpecies.dispose` to `PlatformAgent.restorePrefs`). It is therefore the recommended
   way to show what a parameter does to the interface: the capture gets its state, the machine keeps its
   owner's settings, and no restart is involved. Two limits: a preference whose effect is applied at launch
   (marked "requires restart") will not react, and a view already open may need a refresh to show the
   restored value. Use the contextual menu of a line in the preference view to read the exact GAML name.
2. **The preference view**, when the state must be visible *in* the view itself (a capture of a pane, a ticked
   box). Open `Support > Preferences`, pick the tab and the group, and use the control of the line (a Yes/No
   pair, a field, a slider, a combo). The cross at the right of a line only removes it from the view; it does
   not reset it. This route persists: the value lands in the user node and survives the session, so restore it
   when the campaign ends.
3. **A JVM system property**, when the value must exist *before* the platform starts: a system property has the
   highest priority when a preference is read (`GamaPreferenceStore`), so `-Dpref_<name>=<value>` in the VM
   arguments (or in `Gama.ini`) produces the state for that launch only, without touching the store. Costs an
   edit and a restart.
4. **The view's own `...` menu**, for what the preference view does not expose at all: the navigator
   toggles `Metadata`, `Hidden files`, `Model elements`, `Plugin`, `Modification date` and `Only titles`
   are hidden preferences (`.hidden()` in the source) reachable only there — `Model elements` is the one
   that adds the `Contents` node to a model, so a capture of that node needs it, and the caption must
   then say the box was ticked. That control is icon-only and invisible to accessibility, so it takes a
   measured pixel click.

Whatever the route, remember that settings marked **"(requires restart)"** (the theme and its
backgrounds, among others) only take effect after GAMA is restarted, and that a restart costs the whole
navigation state: plan the captures that need the same state together.

### Check the state immediately before shooting

Theme light; the capture workspace open and its library re-linked; the Validation view reporting no
error and no warning on the library (a single warning turns a circle orange); the navigator's filter
field empty; only the editors and views the page talks about; the pointer parked away from the subject
so no tooltip falls into the frame.

## Inventory and review memory

```sh
python skills/gama-documentation/scripts/docs.py images --out tmp/images.json
python skills/gama-documentation/scripts/externallinks.py --out tmp/external-links.json
```

The first report lists local resources and their referring pages/lines, missing files and potential
orphans. The second includes remote images alongside external links. Neither determines visual
quality or automatically deletes or downloads assets.

The existing `.goose/inventory/image-verdicts.md` stores previous manual decisions. Preserve it as
review evidence. Recheck decisions after changing an image or target release: a path alone does not
identify immutable content. Record build/platform, reason and an image hash when maintaining new
review evidence. Do not treat OCR guesses as manual approval.

[Legacy Windows capture notes](windows-capture-notes.md) retain troubleshooting from an earlier
session. They describe optional platform-specific fallbacks, not the standard workflow.


## Annotate, and measure before you crop

A screenshot is an argument, not a view. Three rules decide whether it is usable.

1. **Subject first.** The element the sentence talks about occupies the image. A panel shown as a
   strip, a view whose content is empty, or a crop that mostly shows the neighbouring pane does not
   illustrate anything: discard it and change the state instead.
2. **Measure the crop on the screenshot you have just looked at.** Never reuse an offset remembered
   from a previous crop or taken from another capture: the panes move, the selection changes the row
   heights, and the result is silently wrong. Capture, inspect the capture, then crop with those
   coordinates, then inspect the cropped file before publishing it.
3. **Annotate what the text claims.** Put a coloured box around the element the sentence names, and
   when the claim is a *relationship* (a node in the navigator corresponds to a button in the editor,
   a menu entry opens that dialog), draw an arrow between the two regions. One rectangle per tool
   pass: apply the second box to the output of the first. Keep the box on the subject, not on the
   whole column that happens to contain it.

Name the file after what it shows, and make the caption say what the image proves. If the annotation
would have to be invented because the interface does not show the claimed link, the text is the
thing to fix — record it in the audit document rather than staging a misleading picture.
