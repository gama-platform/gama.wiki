# Running GAMA without a graphical interface

The GAMA headless launchers run models without opening the modeling interface. Use the mode that matches the task:

| Task | Mode | Guide |
|---|---|---|
| Run a parameter exploration declared in a GAML model | Batch experiment (`-batch`) | [Headless Batch](HeadlessBatch) |
| Run an existing XML experiment plan | Legacy runner | [Headless Legacy](HeadlessLegacy) |
| Control an experiment over WebSocket | Headless server (`-socket` or `-ssocket`) | [Headless Server](HeadlessServer) |
| Create, validate or run a `.gamx` playable model or `.gamp` project archive | Package commands | [Headless Server](HeadlessServer#headless-command-line-help-and-server-options) and the local `gama-headless -help` output |

Run `gama-headless.bat -help` on Windows or `./gama-headless.sh -help` on Linux or macOS to see options in the installed version. A writable workspace is needed for GAMA's runtime data.
