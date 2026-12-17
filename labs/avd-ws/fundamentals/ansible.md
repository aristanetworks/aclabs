# Ansible

![Ansible overview: open source, flexible, and agentless](../assets/ansible_overview.png)

## What is Ansible?

Ansible is an open-source automation framework. You describe tasks in YAML playbooks, and Ansible runs those tasks against an inventory of managed systems. You can use it to configure networks, servers, cloud services, and other infrastructure.

This workshop focuses on **ansible-core**, the engine that runs playbooks, and **Ansible Galaxy**, a service for distributing reusable automation content. Red Hat Ansible Automation Platform adds enterprise capabilities around Ansible; it is not required for these exercises.

## Why use Ansible?

Ansible is agentless: you do not install an Ansible agent on the switches. For the EOS exercises, Ansible runs the automation code on the control node and connects to the switches through eAPI over HTTPS.

The YAML structures you practiced in the previous guide appear throughout Ansible inventories, variables, and playbooks. Modules perform individual operations, such as gathering switch facts or configuring a banner. Roles combine tasks and supporting files into reusable workflows, such as the AVD configuration build.

## Start in the workshop environment

The workshop environment already provides Ansible and the required collections. From the workshop root (`/avd-ws` in the lab container), enter the exercise directory:

```bash
cd fundamentals/ansible
ansible --version
ansible-galaxy collection list
```

Keep this directory open in the terminal until the end of the guide. It contains its own `ansible.cfg` and inventory, separate from the AVD build exercises.

In the version output, confirm that the active configuration file is `fundamentals/ansible/ansible.cfg`. The Python and installation paths depend on your environment. Inspect the installed versions instead of comparing them with an old example output.

For installation on another system, see the [Ansible installation guide](https://docs.ansible.com/ansible/latest/installation_guide/intro_installation.html).

## Control node and managed nodes

![Ansible control node connecting to managed systems through SSH or an API](../assets/ansible_control_node.png)

The **control node** runs Ansible. In this lab, it is the workshop development container where you run terminal commands. Ansible can also run on other supported control-node platforms, including Linux and macOS.

The **managed nodes** are the systems selected by the inventory and playbook. Here, they are the 16 EOS fabric switches across Site 1 and Site 2. The preconfigured host and DCI transport nodes are outside this exercise inventory.

For these network tasks, Python runs on the control node and the switches expose eAPI. Other connection types work differently; for example, many modules for Linux servers execute Python on the managed server.

## Ansible components

![Ansible components: inventory, modules, tasks, playbooks, roles, Galaxy, configuration, and variables](../assets/ansible_components.png)

We will explore the configuration file, inventory, variables, playbooks, modules, collections, and roles using the files included in this workshop.

### Configuration file

Ansible configuration settings control behavior such as the default inventory, connection timeouts, and parallel execution. Ansible searches for a configuration file in this order and uses the first one it finds:

1. The path in the `ANSIBLE_CONFIG` environment variable, if set.
2. `ansible.cfg` in the current directory.
3. `~/.ansible.cfg` in your home directory.
4. `/etc/ansible/ansible.cfg`.

It does not merge multiple configuration files. Environment variables and command-line options can override applicable settings from the selected file. See the [Ansible configuration reference](https://docs.ansible.com/ansible/latest/reference_appendices/config.html).

Open the local [ansible.cfg](ansible/ansible.cfg):

```ini
[defaults]
inventory = ./inventory/inventory.yml
roles_path = ./roles
host_key_checking = False
gathering = explicit
retry_files_enabled = False
forks = 15

[persistent_connection]
command_timeout = 60
connect_timeout = 60
```

The `inventory` path selects the exercise inventory. `gathering = explicit` means plays gather facts only when requested. `forks = 15` limits the number of hosts Ansible can work on concurrently. The persistent-connection settings control network connection timeouts.

Inspect the effective settings:

```bash
ansible-config dump --only-changed
```

### Inventory

An inventory defines hosts and groups. This exercise uses YAML, with `children` for nested groups and `hosts` for devices.

Open [inventory/inventory.yml](ansible/inventory/inventory.yml):

```yaml
WORKSHOP_FABRIC:
  children:
    S1:
      children:
        S1_SPINES:
          hosts:
            s1-spine1:
            s1-spine2:
        S1_LEAFS:
          hosts:
            s1-leaf1:
            s1-leaf2:
            s1-leaf3:
            s1-leaf4:
            s1-brdr1:
            s1-brdr2:
    S2:
      children:
        S2_SPINES:
          hosts:
            s2-spine1:
            s2-spine2:
        S2_LEAFS:
          hosts:
            s2-leaf1:
            s2-leaf2:
            s2-leaf3:
            s2-leaf4:
            s2-brdr1:
            s2-brdr2:
```

![Exercise inventory: WORKSHOP_FABRIC contains the S1 and S2 groups and their 16 switches](../assets/ansible_inventory.svg)

The hierarchy groups devices by site and role. Each site has two spines and six leaf switches, including the two borders. This inventory uses hostnames that the running lab resolves to management addresses.

Run these commands:

```bash
ansible-inventory --graph
ansible-inventory --list --yaml
ansible-inventory --host s1-leaf1 --yaml
```

The graph shows group membership. The list shows all hosts and their merged variables. The final command narrows the output to one host. These commands inspect inventory data without connecting to switches.

### Variables and precedence

Variables supply values to tasks and roles. This exercise uses three files to demonstrate how a more specific inventory value overrides a parent-group value:

```text
inventory/
├── inventory.yml
├── group_vars/
│   ├── WORKSHOP_FABRIC.yml
│   └── S1.yml
└── host_vars/
    ├── s1-leaf1.yml
    └── s1-leaf2.yml
```

`host_vars/s1-leaf2.yml` is an empty mapping; it does not override any settings.

The shared [WORKSHOP_FABRIC.yml](ansible/inventory/group_vars/WORKSHOP_FABRIC.yml) supplies the EOS connection settings and default banner:

```yaml
# eAPI connectivity via HTTPS (as opposed to CLI via SSH)
ansible_connection: ansible.netcommon.httpapi

# Specifies that we are using Arista EOS
ansible_network_os: arista.eos.eos

# Use SSL (HTTPS)
ansible_httpapi_use_ssl: true

# Disable SSL certificate validation
ansible_httpapi_validate_certs: false

# Credentials
ansible_user: "{{ lookup('ansible.builtin.env', 'LABUSERNAME') | default('arista', true) }}"
ansible_password: "{{ lookup('ansible.builtin.env', 'LABPASSPHRASE') | default('arista', true) }}"
ansible_become: true
ansible_become_method: enable

# Global login banner for all switches in topology
banner_text: "This banner came from group_vars/WORKSHOP_FABRIC.yml"
```

The provided credential expressions read `LABUSERNAME` and `LABPASSPHRASE`, using `arista` when either variable is unset or empty. The lab credentials are already configured; no password edits are required.

The Site 1 group overrides only the banner in [S1.yml](ansible/inventory/group_vars/S1.yml):

```yaml
---
banner_text: "This banner came from group_vars/S1.yml"
```

The host file [s1-leaf1.yml](ansible/inventory/host_vars/s1-leaf1.yml) overrides it again for one switch:

```yaml
---
banner_text: "This banner came from host_vars/s1-leaf1.yml"
```

![Banner precedence: shared group, Site 1 group, host override, then command-line extra variables](../assets/ansible_variable_precedence.svg)

Inspect the effective variables for three hosts:

```bash
ansible-inventory --host s2-spine1 --yaml
ansible-inventory --host s1-leaf3 --yaml
ansible-inventory --host s1-leaf1 --yaml
```

Find `banner_text` in each output:

| Host | Effective `banner_text` | Source |
| --- | --- | --- |
| `s2-spine1` | `This banner came from group_vars/WORKSHOP_FABRIC.yml` | Shared parent group. |
| `s1-leaf3` | `This banner came from group_vars/S1.yml` | Site 1 child group. |
| `s1-leaf1` | `This banner came from host_vars/s1-leaf1.yml` | Host override. |

The connection settings still come from `WORKSHOP_FABRIC.yml` for all three hosts. The diagram describes the precedence used in this exercise; Ansible supports additional variable sources. See the [variable precedence reference](https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_variables.html#understanding-variable-precedence).

### Run a local playbook

Open [playbooks/hello_world.yml](ansible/playbooks/hello_world.yml):

```yaml
---

- name: A simple playbook
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    student: Mr.T

  tasks:

    - name: Say Hello
      debug:
        msg: "Hello {{ student | default('you!') }}"
```

Run it twice:

```bash
ansible-playbook playbooks/hello_world.yml
ansible-playbook playbooks/hello_world.yml -e 'student=Arista'
```

The first run uses `student: Mr.T` from the play and prints `Hello Mr.T`. The second uses the command-line extra variable and prints `Hello Arista`. The `-e` option, also called `--extra-vars`, takes precedence over the play variable in this example.

The play targets `localhost`, uses a local connection, and prints a message with the `debug` module. It does not connect to the switches.

### Playbooks, tasks, modules, and parameters

A playbook is a YAML list of **plays**. Each play selects hosts and defines the tasks or roles to run. Each **task** calls a **module** or another supported task action. Module **parameters** describe what that operation should do.

Open [playbooks/deploy_banner.yml](ansible/playbooks/deploy_banner.yml):

```yaml
---

- name: Deploy New Banner to EOS Switches
  hosts: WORKSHOP_FABRIC
  gather_facts: false

  tasks:

    - name: Gather EOS Facts
      arista.eos.eos_facts:
        gather_subset: all
      register: facts

    - name: Debugging - Check Facts Output
      debug:
        msg: "{{ facts }}"

    - name: configure the login banner
      arista.eos.eos_banner:
        banner: motd
        text: |
          "{{ banner_text }}"
        state: present
```

Follow the structure:

1. The play selects `WORKSHOP_FABRIC`, so it targets all 16 fabric switches.
2. `arista.eos.eos_facts` gathers EOS facts. `register: facts` stores the result.
3. The `debug` task displays that result.
4. `arista.eos.eos_banner` configures the message-of-the-day banner using `banner_text`.

The play sets `gather_facts: false` because it explicitly gathers network facts in a task. The banner module's parameters include `banner`, `text`, and `state`. The supplied expression in `text` inserts each host's effective banner value.

### Deploy a banner

This exercise requires the running workshop topology. If needed, check it from a second terminal at the workshop root with `make inspect`.

First, check the playbook syntax. Then preview and apply the change:

```bash
ansible-playbook playbooks/deploy_banner.yml --syntax-check
ansible-playbook playbooks/deploy_banner.yml --check --diff
ansible-playbook playbooks/deploy_banner.yml
```

Syntax checking reads the playbook without contacting devices. The preview uses check mode and connects to the switches. The final command applies the banners.

From another terminal, connect to `s2-spine1`, `s1-leaf3`, and `s1-leaf1` with `ssh arista@<hostname>` and the lab password `arista`. Their banners should match the table above. The playbook surrounds each banner with double quotes, so those quotes also appear when you connect.

Run the deployment again. Inspect the `changed` result for the banner task: once the intended banner is present, the task should report no change. This illustrates **idempotence**: repeating an operation with the same intended state should not create an additional configuration change.

### Modules

Modules perform specific operations. `arista.eos.eos_banner` manages an EOS banner; `arista.eos.eos_facts` retrieves EOS facts. The fully qualified names identify the collection and module: `arista.eos` is the collection, and `eos_banner` is the module.

Read the [eos_banner module documentation](https://docs.ansible.com/ansible/latest/collections/arista/eos/eos_banner_module.html) and locate its parameters and examples. Compare those examples with the task in the local playbook.

You can also read the documentation installed with the workshop:

```bash
ansible-doc arista.eos.eos_banner
```

Press `q` to leave the documentation pager. Modules package the code needed to interact with a system, so playbook authors can work with documented operations and parameters.

### Collections and Ansible Galaxy

A **collection** packages related modules, roles, plugins, and documentation. [Ansible Galaxy](https://galaxy.ansible.com/) distributes community collections.

Inspect the collections already installed in the workshop:

```bash
ansible-galaxy collection list arista.eos
ansible-galaxy collection list arista.avd
```

The workshop pins AVD to **6.4.0**. The other collection versions come from the supplied environment. Use the installed versions when comparing behavior with documentation.

On a separate system, collections can be installed with `ansible-galaxy collection install <namespace.collection>`. The workshop environment already contains the required collections, so continue with the installed versions.

### Roles and the AVD workflow

![Ansible roles combine tasks, handlers, files, variables, and templates into reusable automation](../assets/ansible_roles.png)

A **role** packages tasks and supporting content into a reusable workflow. A playbook can import a role instead of listing all of its tasks inline.

Open the AVD [build playbook](../playbooks/build.yml). It imports two roles:

```yaml
- name: Generate Structured Variables per Device
  ansible.builtin.import_role:
    name: arista.avd.eos_designs

- name: Generate Intended Config and Documentation
  ansible.builtin.import_role:
    name: arista.avd.eos_cli_config_gen
```

These roles turn AVD input data into structured configurations, EOS CLI configurations, and documentation. The [deployment playbook](../playbooks/deploy.yml) uses `arista.avd.eos_config_deploy_eapi` to apply the configurations. The [validation playbook](../playbooks/validate.yml) uses `arista.avd.anta_runner` to check network state.

You have already used the build roles in the YAML workshop. During AVD Day 0, you will select a site's inventory and use the same build, deploy, and validate workflow against the fabric switches. Custom Jinja templates and third-party configuration rendering are covered in the optional [AVD and third-party integrations module](../integrations/README.md).

## Continue to AVD

Return to the workshop root:

```bash
cd ../..
```

Continue to the [AVD workshop overview](../avd.md), then [Day 0 deployment](../day0.md) and [Day 2 operations](../day2.md). The [validation workshop](../validation/README.md) comes last, after restoring the completed Day 0 baseline. You can also choose a different starting point from the [workshop menu](../README.md).
