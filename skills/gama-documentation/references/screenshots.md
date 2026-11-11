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
