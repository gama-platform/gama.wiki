# Portable tools

Run these commands from the wiki root. Python 3.10+ suffices for text and Git checks.
Install Pillow in the Python environment for image commands. OCR also needs Tesseract
on PATH with the requested language data. Desktop commands use the native HCU CLI
and its operating-system permissions; they work the same on any platform once those
permissions are granted.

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
| Drive or observe the desktop | `wiki_tools.py desktop ...` (forwards to the native HCU CLI) |

```sh
python3 skills/gama-documentation/scripts/wiki_tools.py image raw.png shot.png --crop 144 27 672 1112 --box 20 50 150 40
python3 skills/gama-documentation/scripts/wiki_tools.py launch <GAMA_LAUNCHER>
python3 skills/gama-documentation/scripts/wiki_tools.py desktop apps
python3 skills/gama-documentation/scripts/wiki_tools.py desktop observe w1
python3 skills/gama-documentation/scripts/wiki_tools.py desktop gui screenshot
```

`<GAMA_LAUNCHER>` is the executable that starts the installed release on your machine (inside an
application bundle on macOS, the product executable on Windows, the launcher script on Linux); see the
[placeholder table](capture-notes.md#placeholders-fill-these-in-for-your-own-machine) in the capture notes.
For heap overrides, pass the actual Eclipse ini with `--ini` if it is elsewhere in the installation. The
wrapper preserves the other VM arguments. Run `desktop help cli` for the native HCU options, and
`desktop --hcu /path/to/computer-use` if the binary is outside PATH. An agent with the HCU MCP can call
its tools directly. Grant the accessibility and screen-capture permissions the platform requires to the
process hosting HCU, then restart it before the first frame. Capture from the current HCU frame, and use
its coordinates for GUI input. Window or menu crops use the screenshot file produced by HCU. Review the
capture resolution before using it as a published illustration.

Source link validation reads Git objects at the named ref. It reports unavailable refs separately
from missing paths and performs no fetch. OCR results are clues for visual review, including when
they contain an older release label or a path from another machine; OCR coordinates are local to
each scaled tile and the report includes the tile origin and scale.

## Retired shell helpers

Earlier campaigns drove the same tasks with per-platform shell scripts that no longer exist. They are
listed here only so that older notes and session logs stay readable; do not look for them on disk and do
not rewrite them.

| Retired helper | Portable route |
| --- | --- |
| fence2, pagelinks, imgs | `docs.py check --tracked` |
| validatelinks | `wiki_tools.py source-links --clone <checkout>` |
| eol | `wiki_tools.py eol FILE` |
| mdedit | `wiki_tools.py replace FILE PATTERN REPLACEMENT_FILE --expected 1 --dry-run` |
| crop, imgops | `wiki_tools.py image INPUT OUTPUT --crop X Y W H` with boxes and arrows |
| imgsize | `wiki_tools.py size FILE_OR_FOLDER` |
| ocr, grid | `wiki_tools.py ocr FILE --boxes` or `--tile 420 --scale 3` |
| oscheck | `wiki_tools.py ocr resources/images --band 72 --scale 3 --pattern '<stale marker>'` |
| launchgama3 | `wiki_tools.py launch <GAMA_LAUNCHER>` |
| cap, capmenu | HCU screenshot, followed by a Python crop if needed |
| ptr, key | HCU GUI click, move, key, type or JSON batch |
| uirect2 | HCU AX observe or find, using the current window ref |
| winst | HCU activate or close, or the native window controls for size and placement. Refresh and repaint diagnostics remain platform-specific. |
