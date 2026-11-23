# Portable tools

Run these commands from the wiki root. Python 3.10+ suffices for text and Git checks.
Install Pillow for image commands and window capture. macOS window capture also needs
PyObjC; Linux X11 capture needs `wmctrl` and `mss`. OCR also needs Tesseract on PATH with
the requested language data. Desktop commands use the native HCU CLI and its
operating-system permissions.

| Task | Command |
| --- | --- |
| Structural checks, links, fences, images | `docs.py check --tracked` (see [tools](tools.md)) |
| Image inventory | `docs.py images --out tmp/images.json` |
| External URLs | `externallinks.py --out tmp/external-links.json` |
| Links into the source repository | `wiki_tools.py source-links --clone <checkout>` |
| Line endings of one file | `wiki_tools.py eol FILE`, with `--to lf` or `--to crlf` to write |
| Safe replacement in a file | `wiki_tools.py replace FILE PATTERN REPLACEMENT_FILE --expected 1 --dry-run` |
| Crop, box, arrow, scale | `wiki_tools.py image INPUT OUTPUT --crop X Y W H` plus any number of `--box` and `--arrow` |
| Pixel size of a file or folder | `wiki_tools.py size FILE_OR_FOLDER` |
| Read text out of an image | `wiki_tools.py ocr FILE --boxes`, or `--tile 420 --scale 3` to locate it |
| Screen a folder of images for stale title bars | `wiki_tools.py ocr resources/images --band 72 --scale 3 --pattern '<a stale marker you expect>'` |
| Start the installed build | `wiki_tools.py launch <GAMA_LAUNCHER>` with optional `--ini`, `--xms` and `--xmx` |
| Capture an application window | `wiki_tools.py capture-window --title <part-of-title> --out tmp/window.png` |
| Capture visible menus and overlays | Add `--visible-window` to capture screen pixels in the window bounds |
| Drive or observe the desktop | `wiki_tools.py desktop ...` (forwards to the native HCU CLI) |

```sh
python3 skills/gama-documentation/scripts/wiki_tools.py image raw.png shot.png --crop 144 27 672 1112 --box 20 50 150 40
python3 skills/gama-documentation/scripts/wiki_tools.py capture-window --title 'GAMA' --out tmp/gama-window.png
python3 skills/gama-documentation/scripts/wiki_tools.py capture-window --title 'GAMA' --visible-window --out tmp/gama-visible-window.png
python3 skills/gama-documentation/scripts/wiki_tools.py launch <GAMA_LAUNCHER>
python3 skills/gama-documentation/scripts/wiki_tools.py desktop apps
python3 skills/gama-documentation/scripts/wiki_tools.py desktop observe w1
python3 skills/gama-documentation/scripts/wiki_tools.py desktop gui screenshot
```

`<GAMA_LAUNCHER>` is the executable that starts the installed release on the current system (inside an
application bundle on macOS, the product executable on Windows, or the launcher script on Linux). For
heap overrides, pass the actual Eclipse ini with `--ini` if it is elsewhere in the installation. The
wrapper preserves the other VM arguments. `capture-window` uses a native window capture on Windows and
macOS. `--visible-window` captures screen pixels in the selected window's bounds, which can include menus
and overlays omitted by native window capture; overlapping windows and colored display outlines can also
appear inside that rectangle. Crop them from the saved image after inspecting its edges. Linux X11 already
captures the matching window's screen rectangle. Wayland window capture is not implemented, so use HCU
and crop its full-desktop frame.
Refine `--title` when multiple windows match; `--first` explicitly selects the first match.
The command reports the saved image dimensions. Run `desktop help cli` for the native HCU options, and
`desktop --hcu /path/to/computer-use` if the binary is outside PATH. An agent with the HCU MCP can call
its tools directly. Grant the accessibility and screen-capture permissions the platform requires to the
process hosting HCU, then restart it before the first frame. Capture from the current HCU frame, and use
its coordinates for GUI input. HCU zoom enlarges a region for inspection; it does not add detail to a
low-resolution frame. Review the capture resolution before using it as a published illustration.

Source link validation reads Git objects at the named ref. It reports unavailable refs separately
from missing paths and performs no fetch. OCR results are clues for visual review, including when
they contain an older release label or a path from another machine; OCR coordinates are local to
each scaled tile and the report includes the tile origin and scale.
