## Install GAMA source code with Eclipse plugin

The source code for Gama is downloaded from GitHub using Eclipse by following these steps:

1. Open the Git perspective:
  * Windows > Perspective > Open Perspective > Other...
  * Choose `Git`
![Open GIT perspective](resources/images/developpingExtension/GIT_open_perspective.png)
2. Click on "Clone a Git repository"
![Clone Repository](resources/images/developpingExtension/GIT_Clone_Repository.png)
  * In **Source Git repository** window: 
    * Fill in the URI label with: `https://github.com/gama-platform/gama.git`
    * Other fields will be automatically filled in.
![Source GIT repository](resources/images/developpingExtension/GIT_source_git_repository.png)    
  * In **Branch Selection** windows, 
    * check the `2024-06` branch
    * Next

![gama_import](https://user-images.githubusercontent.com/55246822/167071984-130df447-fa3b-490e-acdb-32831cf1f970.PNG)  
* In **Local Destination** windows,
    * Choose a Directory (where the source files will be downloaded).
    * Everything else should be unchecked 
    * Finish

![Local destination](resources/images/developpingExtension/GIT_local_destination.png)

This can take a while...

You can now return to the development version [setup page](https://gama-platform.org/wiki/InstallingDevVersion) to continue the installation with the "Import projects into workspace" section. 