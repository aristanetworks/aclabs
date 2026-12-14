# Ansible

Ansible runs tasks from a control node against an inventory of managed devices. Playbooks select hosts and tasks; modules perform individual operations; roles package reusable tasks, templates, and variables.

## Inspect the inventory and variables

From the workshop root:

```bash
cd fundamentals/ansible
ansible-inventory --graph
ansible-inventory --host s1-leaf1 --yaml
ansible-inventory --host s1-leaf3 --yaml
ansible-inventory --host s2-spine1 --yaml
```

Open `ansible.cfg` and `inventory/inventory.yml`. The `WORKSHOP_FABRIC` group contains both sites. Its connection variables use the lab credentials from `LABUSERNAME` and `LABPASSPHRASE`, with `arista` as the default for each.

Compare the `banner_text` values defined in:

- `inventory/group_vars/WORKSHOP_FABRIC.yml`: default for the workshop devices.
- `inventory/group_vars/S1.yml`: override for Site 1.
- `inventory/host_vars/s1-leaf1.yml`: override for that device.

More specific host variables override the parent group values in this example. A value passed using `-e` overrides these inventory values.

## Run a local playbook

```bash
ansible-playbook playbooks/hello_world.yml
ansible-playbook playbooks/hello_world.yml -e 'name=Arista'
```

Open the playbook and identify its hosts, variables, module, and task. It runs locally and prints a message.

## Deploy a banner

The following commands connect to the running lab:

```bash
ansible-playbook playbooks/deploy_banner.yml --check --diff
ansible-playbook playbooks/deploy_banner.yml
```

This playbook gathers EOS facts, prints them, and sets the message-of-the-day banner. Inspect the task output and connect to `s1-leaf1`, `s1-leaf3`, and `s2-spine1` to compare the banners. Run the playbook a second time and examine which tasks report a change.

## Render a reusable MLAG role

```bash
ansible-playbook playbooks/deploy_mlag.yml
```

The default run renders local files for `s1-leaf1` and `s1-leaf2` under `configs/mlag/`. Open `roles/mlag/tasks/main.yml` and `roles/mlag/templates/mlag.j2`. Compare the peer addresses produced from the two host variable files.

If you are taking Fundamentals **before** AVD Day 0, preview and deploy the exercise MLAG configuration:

```bash
ansible-playbook playbooks/deploy_mlag.yml --tags deploy --check --diff
ansible-playbook playbooks/deploy_mlag.yml --tags deploy
```

The explicit `deploy` tag includes the device configuration task. Check MLAG on `s1-leaf1`:

```text
show mlag
show port-channel summary
```

This is a separate introductory MLAG design. If you already deployed the AVD fabric, use the rendering step only. The AVD deployment or the validation shortcut installs the intended dual-DC configuration afterward.

Return to the workshop root:

```bash
cd ../..
```

Continue to the [AVD workshops](../avd.md) or the [validation shortcut](../README.md#skip-directly-to-validation). See the [upstream Ansible guide](https://github.com/aristanetworks/atd-docs/blob/main/2026.3.0/docs/automation/fundamentals/ansible.md) for more on inventory precedence, collections, and roles.
