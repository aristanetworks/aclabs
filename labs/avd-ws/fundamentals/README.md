# Automation fundamentals

Start here to learn the tools used throughout the AVD and validation workshops. The exercise files are included locally from [ci-workshops-fundamentals](https://github.com/aristanetworks/ci-workshops-fundamentals), with guides adapted from the [ATD 2026.3.0 fundamentals workshop](https://github.com/aristanetworks/atd-docs/tree/main/2026.3.0/docs/automation/fundamentals).

| Order | Guide | Exercise files |
| --- | --- | --- |
| 1 | [Git](git.md) | `samplefiles/`, `avd/vlans.yml` |
| 2 | [VS Code](vscode.md) | Open and compare the Git exercise files. |
| 3 | [YAML](yaml.md) | `jinjayaml/group_vars/`, `jinjayaml/host_vars/` |
| 4 | [Jinja](jinja.md) | `jinjayaml/templates/`, `jinjayaml/playbooks/` |
| 5 | [Ansible](ansible.md) | `ansible/inventory/`, `ansible/playbooks/`, `ansible/roles/` |

Begin from the [workshop workspace](../README.md#open-the-lab). Git, VS Code, YAML, and Jinja exercises run locally. The banner and optional MLAG deployment exercises use the running Containerlab devices.

The Jinja exercises use the upstream sample names `spine1`, `leaf1`, and so on. They render example configuration files locally; the AVD fabric uses `s1-*` and `s2-*` device names. Keep the sample configurations in the fundamentals output directories.

The Ansible MLAG exercise changes `s1-leaf1` and `s1-leaf2` if you choose its deployment step. Complete it before AVD Day 0. If you return to it later, rebuild and redeploy your AVD configurations afterward to restore the intended fabric.

When you finish, continue to the [AVD workshops](../avd.md), or use the [validation shortcut](../README.md#skip-directly-to-validation) and start [ANTA validation](../validation/README.md).
