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

## Connect this workflow to AVD

The next workshop uses the same inventory and playbook concepts to run reusable AVD roles. Open [the AVD build playbook](../playbooks/build.yml) and identify the two `ansible.builtin.import_role` tasks. They generate structured data, EOS configurations, and documentation from the YAML inputs you just practiced.

You will run this playbook against each site's fabric inventory during AVD Day 0. Custom Jinja rendering is covered in the optional [AVD and third-party integrations](../integrations/README.md) module.

Return to the workshop root:

```bash
cd ../..
```

Continue to the [AVD workshops](../avd.md) or the [validation shortcut](../README.md#prepare-for-validation). See the [upstream Ansible guide](https://github.com/aristanetworks/atd-docs/blob/main/2026.3.0/docs/automation/fundamentals/ansible.md) for more on inventory precedence, collections, and roles.
