# VS Code

VS Code provides a file explorer, integrated terminal, editor, and Git tools in one workspace. The workshop devcontainer supplies the dependencies used by the exercises.

1. Open **Explorer** and locate `fundamentals/samplefiles/leaf1.cfg`.
2. Open a second configuration beside it with **Split Editor**. Compare the device names and interface descriptions.
3. Open a terminal with **Terminal → New Terminal**. Check your location with `pwd`; the devcontainer workspace is `/avd-ws`.
4. Open `fundamentals/yaml/group_vars/SITE1_FABRIC.yml`. Observe indentation, syntax highlighting, and the nested mappings.
5. Open the Command Palette with **Ctrl+Shift+P** on Linux/Windows or **Cmd+Shift+P** on macOS. Search for **Markdown: Open Preview to the Side** while viewing this guide.

## Review changes with Source Control

If you completed the Git exercise, select its `samplefiles` repository in **Source Control**. Edit a description in `leaf1.cfg`, save the file, and select it under **Changes**. Review the diff, stage that file with **+**, enter a commit message, and commit it.

Use the branch selector in the status bar to inspect the current branch. Compare this workflow with the `git status`, `git diff`, `git add`, and `git commit` commands from the previous exercise.

## Work inside the devcontainer

Use **Dev Containers: Reopen in Container** and the `avd-ws` configuration when opening the full acLabs repository. An integrated terminal inside the container runs Ansible and ANTA in the workshop environment. The lab workspace is mounted into the container, so saved files persist in the checkout.

See the [upstream VS Code guide](https://github.com/aristanetworks/atd-docs/blob/main/2026.3.0/docs/automation/fundamentals/vscode.md) for installation and interface details.

Continue to [YAML](yaml.md).
