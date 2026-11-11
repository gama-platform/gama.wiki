# Portable equivalents for PowerShell helpers

Run these commands from the wiki root. Python 3.10+ suffices for text and Git checks.
Install Pillow in the Python environment for image commands. OCR also needs Tesseract
on PATH with the requested language data. Desktop commands use the native HCU CLI
and its operating-system permissions.

| Previous helper | Portable route |
| --- | --- |
| fence2.ps1, pagelinks.ps1, imgs.ps1 | `docs.py check --tracked` |
| validatelinks.ps1 | `wiki_tools.py source-links --clone ../gama` |
| eol.ps1 | `wiki_tools.py eol FILE` with explicit `--to lf` or `--to crlf` to write |
| mdedit.ps1 | `wiki_tools.py replace FILE PATTERN REPLACEMENT_FILE --expected 1 --dry-run` |
| crop.ps1, imgops.ps1 | `wiki_tools.py image INPUT OUTPUT --crop X Y W H` with optional boxes, arrows and scaling |
| imgsize.ps1 | `wiki_tools.py size FILE_OR_FOLDER` |
| ocr.ps1, grid.ps1 | `wiki_tools.py ocr FILE --boxes` or `--tile 420 --scale 3` |
| oscheck.ps1 | `wiki_tools.py ocr resources/images --band 72 --scale 3 --pattern 'GamaRel_1[.]8|/Applications/'` |
| launchgama3.ps1 | `wiki_tools.py launch EXECUTABLE` with optional `--ini`, `--xms` and `--xmx` |
| cap.ps1, capmenu.ps1 | HCU screenshot, followed by Python crop if needed |
| ptr.ps1, key.ps1 | HCU GUI click, move, key, type or JSON batch |
| uirect2.ps1 | HCU AX observe or find, using the current window ref |
| winst.ps1 | HCU activate or close, or the native window controls for size and placement. Refresh/repaint diagnostics remain OS-specific. |

Source link validation reads Git objects at the named ref. It reports unavailable refs separately
from missing paths and performs no fetch. OCR results are clues for visual review, including when
they contain an older release label or OS path. OCR coordinates are local to each scaled tile and
the report includes the tile origin and scale.

```sh
python3 skills/gama-documentation/scripts/wiki_tools.py image raw.png shot.png --crop 144 27 672 1112 --box 20 50 150 40
python3 skills/gama-documentation/scripts/wiki_tools.py launch /Applications/Gama.app/Contents/MacOS/Gama
python3 skills/gama-documentation/scripts/wiki_tools.py desktop apps
python3 skills/gama-documentation/scripts/wiki_tools.py desktop observe w1
python3 skills/gama-documentation/scripts/wiki_tools.py desktop gui screenshot
```

Use the actual launcher path inside the installed app bundle. For heap overrides, pass the actual
Eclipse ini with `--ini` if it is elsewhere in the bundle. The wrapper preserves the other VM
arguments. Run `desktop help cli` for the native HCU options. Use `desktop --hcu /path/to/computer-use`
if the binary is outside PATH. An agent with the HCU MCP can call its tools directly. On macOS,
grant Accessibility and Screen Recording access to the process hosting HCU according to its
native platform setup. Capture from the current HCU frame, and use its coordinates for GUI input.
Window or menu crops use the screenshot file produced by HCU. Review the capture resolution before
using it as a published illustration.

The table maps former script names to the current commands.
