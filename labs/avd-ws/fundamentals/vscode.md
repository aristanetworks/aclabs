# Welcome to VS Code

![VS Code Logo](../assets/vscode_logo.png)

## What is VS Code?

Visual Studio Code (VS Code), written by Microsoft, is a lightweight but powerful source code editor which runs on your desktop and is available for Windows, macOS and Linux. It comes with built-in support for JavaScript, TypeScript and Node.js and has a rich ecosystem of extensions for other languages and runtime environments (such as C++, C#, Java, Python, PHP, Go, .NET).

VS Code integrates directly with Git and allows Network Engineers to efficiently perform the following tasks:

- Edit Files
- Drag and Drop Files into the Explorer
- Visually Compare File Diffs
- Write & Test Scripts
- Open Terminals for various shells
- Execute various Git commands (such as: status, init, log, commit, switch, add, etc...)
- Connect to Remote Hosts

VS Code is your personal Git Genie making automation workflows effortless. Once you learn to use VS Code, you will wonder why it took so long to get on the bandwagon.

## System Requirements

The workshop provides a VS Code environment with the lab tools already available. Open that environment using the [workshop setup instructions](../README.md#open-the-lab).

If you install VS Code on your own computer, check the current [system requirements](https://code.visualstudio.com/docs/supporting/requirements). The full network lab has additional resource requirements defined by its devcontainer configuration.

## Download & Installation

VS Code downloads for Windows, Linux and Mac can be found [here](https://code.visualstudio.com/download).

## VS Code GUI Walk-through

The four main areas of the VS Code GUI are:

- Activity Bar
- Status Bar
- Editor
- Terminal Window

![VS Code Screenshot](../assets/vscode_screenshot.png)

This interface overview uses an example project. Your workshop files are under `/avd-ws` in the lab container. The Activity Bar icons and their positions depend on your extensions and layout settings.

## Extensions

There are tons of extensions to enhance your experience with VS Code. Below is a list of recommended extensions that are commonly used. For a full list of available extensions visit the [VS Code Marketplace](https://marketplace.visualstudio.com/vscode).

- Markdown All-in-One (Yu Zhang)
- YAML (Red Hat)
- Better Jinja (Samuel Colvin; optional for the later integrations module)
- Peacock (John Papa)
- Remote - SSH (Microsoft)
- Development Containers (Microsoft)

## Using Git source control in VS Code

Visual Studio Code has integrated source control management (SCM) and includes Git support out-of-the-box. In the previous section we ran all Git commands from the command-line. Now we will use VS Code to perform the same operations.

## Prepare the sample repository

The Git guide used the supplied files in `fundamentals/samplefiles/`. Reuse that repository for the editor exercises. From the workshop root, enter the sample directory and inspect its status:

```bash
cd fundamentals/samplefiles
git status
```

## The Basics

### Select or initialize the repository

Locate `fundamentals/samplefiles/` in the VS Code Explorer. The diagram below shows its location relative to the other exercise directories:

![Workshop directories, including fundamentals/samplefiles](../assets/workshop_workspace.svg)

In **Source Control**, select the `samplefiles` repository. If Git does not detect this nested repository automatically, open `fundamentals/samplefiles/` in a separate editor window using **File → Open Folder**. Its full path in the lab container is `/avd-ws/fundamentals/samplefiles`.

If you skipped the Git guide, select **Initialize Repository** in the Source Control view. This is equivalent to running `git init` in the sample directory. Use the [Git setup commands](git.md#setup) to configure your name, email address, and default branch if needed.

For a new repository, Source Control lists the six sample files as untracked, with a `U` beside each file. If you completed the Git guide, the committed files may leave the Changes list empty. The status bar shows the current branch; select it to see the available Git actions.

![Example Git branch indicator in the VS Code status bar](../assets/vscode_status_bar.png)

## VS Code Workflow

Use the `samplefiles` repository for the following actions. Git commands in the Command Palette work with the selected repository; the menus can vary by VS Code version and installed extensions.

1. If you initialized a new repository, stage its files using the **+** icon in Source Control and commit them with a message such as `Record baseline switch configurations`.
2. Select a file in Explorer and inspect its **Timeline**. This shows that file's history. Use `git log --oneline` in the sample directory to inspect the repository's commit history.
3. Open the [Command Palette](https://code.visualstudio.com/docs/getstarted/userinterface#_command-palette) and run **Git: Create Branch**. Name the branch `change-usernames`.
4. Replace `username arista` with `username admin` in the six sample configuration files. Restrict **Search → Replace in Files** to `fundamentals/samplefiles/*.cfg`, or `*.cfg` if the sample directory is open in its own window. Save the files.
5. Open each changed file from Source Control to review its diff. Stage and commit the changes to `change-usernames`.
6. Run **Git: Checkout to...** and select `main`. Confirm that the sample usernames return to their previous values.
7. Run **Git: Merge Branch...** and select `change-usernames`. Verify that the updated usernames are now present on `main`.
8. Run **Git: Delete Branch...** and select `change-usernames`.

These edits affect sample files. You will deploy configurations to the running switches in later exercises.

## Dev Containers

![devcontainer](../assets/vscode_devcontainer.png)

The [Dev Container extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) allows you to use containers as a development environment. It lets you use a [Docker container](https://www.docker.com/) as a full-featured development environment. Whether you deploy to containers or not, containers make a great development environment because you can:

- Develop with a consistent, easily reproducible toolchain on the same operating system you deploy to.
- Quickly swap between different, separate development environments and safely make updates without worrying about impacting your local machine.
- Make it easy for new team members / contributors to get up and running in a consistent development environment.
- Try out new technologies or clone a copy of a code base without impacting your local setup.

The extension starts (or attaches to) a development container running a well defined tool and runtime stack. Workspace files can be mounted into the container from the local file system, or copied or cloned into it once the container is running. Extensions are installed and run inside the container where they have full access to the tools, platform, and file system.

### Dev Container System Requirements

For a local setup, follow the current [Dev Containers system requirements](https://code.visualstudio.com/docs/devcontainers/containers#_system-requirements) and the [acLabs quickstart](../../../docs/quickstart.md). Select the `avd-ws` devcontainer configuration; it mounts this workshop at `/avd-ws` and supplies the automation tools. If you use the hosted workshop environment, the lab platform supplies the container runtime.

Before continuing, delete the `.git` folder and return to the workshop root in the terminal. If you are still in `fundamentals/samplefiles/`, run:

```bash
rm -rf .git
cd ../..
```

Continue to [YAML](yaml.md).
