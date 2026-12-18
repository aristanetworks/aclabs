# Automation fundamentals

Learn the tools used in the AVD workshops, using the same device names and data models you will work with during deployment.

| Order | Guide | Exercise files |
| --- | --- | --- |
| 1 | [Git](git.md) | Initialize the sample repository, stage and commit changes, and create and merge a branch. |
| 2 | [VS Code](vscode.md) | Use Source Control with the same sample repository and practice editing, reviewing, and merging changes. |
| 3 | [YAML for AVD](yaml.md) | The Site 1 inventory and AVD inputs in `yaml/`. |
| 4 | [Ansible](ansible.md) | Explore configuration, inventory, variable precedence, playbooks, modules, collections, and AVD roles; deploy a banner. |

Begin from the [workshop workspace](../README.md#open-the-lab). The YAML workshop teaches mappings, lists, strings, integers, booleans, and indentation through spine definitions, VLANs, SVIs, and connected endpoints. Its local build prepares you to read the data models used in AVD Day 0.

![Workshop directories for the four fundamentals guides](../assets/workshop_workspace.svg)

Start each guide from the workshop root (`/avd-ws` in the lab container, or `labs/avd-ws` in a repository checkout). Git and VS Code use `fundamentals/samplefiles/`. Return to the root before the YAML exercises, where `make check-yaml` checks syntax and `make build-yaml` renders the completed inputs locally. The Ansible guide then takes you into `fundamentals/ansible/` to use its own configuration and inventory.

The banner deployment in the Ansible guide uses the running lab and targets its 16 fabric switches. The Git, editor, YAML, and local Ansible message exercises do not connect to devices.

Continue to [AVD Day 0](../avd.md), then [AVD Day 2](../day2.md), and finally [validation](../validation/README.md). The optional [AVD and third-party integrations](../integrations/README.md) module introduces Jinja and the DCI implementation after you understand the fabric workflow.
