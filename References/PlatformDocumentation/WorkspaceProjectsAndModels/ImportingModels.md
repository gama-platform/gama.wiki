# Importing models and projects

GAMA organizes models and their supporting files in projects in the current workspace. Use **Project...** to bring a complete project into the workspace, or **Individual file...** to copy selected files into a project that is already open.

## Import a project

In the **Models** view, open the context menu for the workspace or a project category and select **Import... > Project...**. The same commands are available from **File > Import...**.

In the **Import GAMA projects** wizard, choose a folder or an archive containing the projects. The wizard can search for projects inside nested folders. Select the projects to import, then choose whether to copy them into the workspace. When linking projects from their existing location, those files remain at that location; moving or removing them there can make the workspace project unavailable. Select **Finish** to import.

<!-- SCREENSHOT NEEDED: resources/images/workspaceProjectsAndModels/import_menu_file_import.png
     Shows: the File menu's Import... submenu with Project... and Individual file... visible.
     Why: the existing image shows the retired import menu.
     How: capture the complete File menu and submenu at native resolution, with all command labels readable.
-->

<!-- SCREENSHOT NEEDED: resources/images/workspaceProjectsAndModels/import_dialog_import_projects.png
     Shows: the Import GAMA projects wizard with a folder or archive selected and the available projects list visible.
     Why: the existing image shows the previous wizard layout.
     How: capture the complete wizard at native resolution using a neutral example project; ensure its options and project list are readable.
-->

## Import individual files

In the **Models** view, select the destination project or folder, then open **Import... > Individual file...**. In the dialog, choose **Disk** to select files from a folder or **Archive** to select files from a ZIP archive. If you did not select a destination project first, GAMA asks you to choose an open project. The selected files are copied into that project.

<!-- SCREENSHOT NEEDED: resources/images/workspaceProjectsAndModels/import_dialog_import_external_files.png
     Shows: the current individual-file import flow, including the source choice and destination project when shown.
     Why: the existing image documents import commands that are no longer available.
     How: capture the current dialogs at native resolution; use a neutral example project and keep every relevant label readable.
-->

If a project is distributed as a GAMA project archive, you can also open its `.gamp` or supported ZIP archive in GAMA and follow the import preview. Review the listed projects and choices before confirming the import.
