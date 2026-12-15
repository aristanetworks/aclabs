# YAML for AVD

YAML is how you describe the intended network to AVD. In this workshop, you will complete a Site 1 data model using the same switches, VRF, VLANs, and endpoint attachments used in the next workshop.

By the end, you will be able to read nested mappings and lists, choose the correct value types, spot indentation errors, and connect an AVD input to the EOS configuration it generates.

## Open the exercise

Run commands from the workshop root. Open `fundamentals/yaml/` in Explorer:

```text
fundamentals/yaml/
├── inventory.yml
├── group_vars/
│   ├── SITE1_FABRIC.yml
│   ├── SITE1_SPINES.yml
│   ├── SITE1_LEAFS.yml
│   ├── SITE1_NETWORK_SERVICES.yml
│   └── SITE1_CONNECTED_ENDPOINTS.yml
└── answers/
```

Work in the exercise's `group_vars/` files. The following AVD workshop uses the corresponding files under `sites/site_1/group_vars/`. This exercise generates configurations locally in `fundamentals/yaml/intended/`; deployment comes in the next workshop.

## 1. Read mappings and scalar values

Open [SITE1_FABRIC.yml](yaml/group_vars/SITE1_FABRIC.yml). A mapping associates a key with a value. A scalar is a single value, such as a string, number, or boolean:

```yaml
fabric_name: SITE1_FABRIC

spine:
  defaults:
    platform: cEOS
    loopback_ipv4_pool: 10.250.1.0/24
    bgp_as: 65100
```

Here, `spine` contains a `defaults` mapping. `bgp_as` belongs inside that mapping. The indentation tells AVD which settings apply to the spines.

| Field | Value type | Meaning |
| --- | --- | --- |
| `fabric_name` | String | Inventory group containing the fabric switches. |
| `platform` | String | Platform used when deriving device configuration. |
| `loopback_ipv4_pool` | String | Address pool in CIDR notation. |
| `bgp_as` | Integer | BGP autonomous system number for these spines. |

Use spaces for indentation. The examples use two spaces for each level. Keys in the same mapping align vertically, and each key appears only once in that mapping.

Find `l3leaf.defaults` in the same file. Identify its loopback pool, uplink interfaces, and MLAG interfaces. Which values describe one setting, and which contain several settings?

## 2. Complete a list of spine nodes

A dash starts an item in a YAML list. Each item can itself be a mapping. Under `spine.nodes`, the first switch is complete; the second has blank values:

```yaml
  nodes:
    - name: s1-spine1
      id: 1
      mgmt_ip: 192.168.0.10/24
    - name: ''
      id: null
      mgmt_ip: ''
```

Complete the second item with these values:

| Field | s1-spine1 | s1-spine2 |
| --- | --- | --- |
| `name` | `s1-spine1` | `s1-spine2` |
| `id` | `1` | `2` |
| `mgmt_ip` | `192.168.0.10/24` | `192.168.0.11/24` |

The `name`, `id`, and `mgmt_ip` keys describe the same switch, so they belong in the same list item. Keep the `id` as an integer. A `null` value means no value was supplied; it marks the unfinished node in this exercise.

Compare the completed names with [inventory.yml](yaml/inventory.yml). An inventory entry and its AVD node definition must use the same hostname.

## 3. Read nested lists in the leaf model

Find `l3leaf.node_groups`. A group contains a `nodes` list, which contains each member switch:

```yaml
  node_groups:
    - group: S1_RACK1
      bgp_as: 65101
      nodes:
        - name: s1-leaf1
          id: 1
          mgmt_ip: 192.168.0.12/24
          uplink_switch_interfaces: [Ethernet2, Ethernet2]
        - name: s1-leaf2
          id: 2
          mgmt_ip: 192.168.0.13/24
          uplink_switch_interfaces: [Ethernet3, Ethernet3]
```

The group provides one ASN for its two members. The leaf defaults define their two uplink switches. Each node lists the interfaces used on those switches.

Square brackets express a list on one line. These two forms contain the same values:

```yaml
uplink_switches: [s1-spine1, s1-spine2]
```

```yaml
uplink_switches:
  - s1-spine1
  - s1-spine2
```

Explain why `uplink_switch_interfaces: [Ethernet2, Ethernet2]` contains two entries even though both strings match. The first refers to the first uplink switch; the second refers to the second switch. List order matters for these paired fields.

## 4. Add VLANs and SVIs to the service model

Open [SITE1_NETWORK_SERVICES.yml](yaml/group_vars/SITE1_NETWORK_SERVICES.yml). It already contains a tenant named `S1_FABRIC` and a VRF named `OVERLAY`. Its `svis: []` value is an empty list.

Replace the empty list with two SVI items:

```yaml
tenants:
  - name: S1_FABRIC
    mac_vrf_vni_base: 10000
    vrfs:
      - name: OVERLAY
        vrf_vni: 10
        svis:
          - id: 10
            name: Ten
            enabled: true
            ip_address_virtual: 10.10.10.1/24
          - id: 20
            name: Twenty
            enabled: true
            ip_address_virtual: 10.20.20.1/24
```

Keep the existing document marker `---` if present. Replace the existing tenant block rather than adding a second `tenants` key.

Trace the hierarchy from `tenants` through `vrfs` to `svis`. The three collections are lists; each list item contains a mapping of that object's settings.

| Field | Type | What to check |
| --- | --- | --- |
| `id` | Integer | VLAN ID, such as `10`. |
| `name` | String | VLAN/SVI name, such as `Ten`. |
| `enabled` | Boolean | Use `true` or `false` without quotes. |
| `ip_address_virtual` | String | Shared default-gateway address and prefix. |

Change VLAN 20's name to `Application_Servers`, then change it back to `Twenty`. Notice that the model's structure stays the same while a value changes. Adding VLAN 30 later will require another list item.

## 5. Connect hosts with lists and quoted strings

Open [SITE1_CONNECTED_ENDPOINTS.yml](yaml/group_vars/SITE1_CONNECTED_ENDPOINTS.yml). The `port_profiles` list provides two access-port profiles. Their `vlans` values are quoted strings:

```yaml
port_profiles:
  - profile: PP-VLAN10
    mode: access
    vlans: '10'
    spanning_tree_portfast: edge
  - profile: PP-VLAN20
    mode: access
    vlans: '20'
    spanning_tree_portfast: edge
```

The SVI `id` is an integer, while the port-profile `vlans` field is a string that can describe VLAN sets or ranges. The AVD data model determines the required type of each field.

Replace `servers: []` with the first host attachment:

```yaml
servers:
  - name: s1-host1
    rack: RACK1
    adapters:
      - endpoint_ports: [eth1, eth2]
        switch_ports: [Ethernet4, Ethernet4]
        switches: [s1-leaf1, s1-leaf2]
        profile: PP-VLAN10
        port_channel:
          mode: active
```

Add a second server using this table:

| Field | First host | Second host |
| --- | --- | --- |
| Server name | `s1-host1` | `s1-host2` |
| Rack | `RACK1` | `RACK2` |
| Endpoint ports | `[eth1, eth2]` | `[eth1, eth2]` |
| Switch ports | `[Ethernet4, Ethernet4]` | `[Ethernet4, Ethernet4]` |
| Switches | `[s1-leaf1, s1-leaf2]` | `[s1-leaf3, s1-leaf4]` |
| Profile | `PP-VLAN10` | `PP-VLAN20` |
| Port-channel mode | `active` | `active` |

The second `- name` aligns with the first server's `- name`. Each adapter's port, switch-port, and switch lists pair by position. Explain which switch and port connect to `s1-host2`'s `eth2`.

## 6. Check syntax, then inspect the merged data

YAML parsing checks indentation and document structure. From the workshop root:

```bash
python3 -c 'from pathlib import Path; import yaml; [yaml.safe_load(p.read_text()) for p in Path("fundamentals/yaml/group_vars").glob("*.yml")]; print("YAML syntax is valid")'
```

YAML syntax alone does not check whether a field is supported by AVD. A document with `enabled: perhaps` is valid YAML, but its value does not meet the boolean requirement for an AVD SVI. This parser can also silently keep the last value of a duplicate key, so check that each key appears only once in its mapping.

Use these provided Ansible commands to see how the inventory and group variable files combine. The next fundamentals guide explains Ansible in more detail:

```bash
ansible-inventory -i fundamentals/yaml/inventory.yml --graph SITE1_FABRIC
ansible-inventory -i fundamentals/yaml/inventory.yml --host s1-leaf1 --yaml
```

Confirm that the fabric contains eight switches. Find `type: l3leaf`, both SVIs, and both server definitions in the merged host data. A spine receives `type: spine` from its own group-variable file.

## 7. Build and follow a value into EOS

```bash
make build-yaml
```

This runs AVD's `eos_designs` and `eos_cli_config_gen` roles against the exercise inventory. AVD checks the inputs and creates the Site 1 structured configurations, EOS configuration files, and documentation locally.

Open `fundamentals/yaml/intended/configs/s1-leaf1.cfg`. Find the configuration for VLAN 10, `interface Vlan10`, the `OVERLAY` VRF, and the host-facing Ethernet4 attachment. Compare it with `s1-spine1.cfg`: the spine provides transport and does not host the tenant SVIs.

Change VLAN 20's name to `Application_Servers`, rebuild, and inspect the changed name in the leaf configuration. Restore `Twenty` and rebuild once more. This is the data-to-configuration workflow you will use throughout the AVD workshop.

## 8. Troubleshoot structure and meaning

Use the line number and message from a failed parse or AVD build to find the relevant input. Check these common mistakes:

| Symptom | Check |
| --- | --- |
| YAML parser reports an indentation error. | Align sibling keys and use spaces. |
| The second host becomes part of the first host's adapter. | Align each server's `- name` at the `servers` list level. |
| AVD reports that a list was expected. | Keep the dash before each SVI or server item; use `[]` only for an empty list. |
| AVD cannot match a spine definition to its inventory host. | Compare `name` with the inventory hostname. |
| AVD rejects a boolean or integer value. | Check the field type and replace unfinished values such as `null`. |

The completed versions of the three edited files are in [yaml/answers/](yaml/answers/). Compare them with your work. To load the completed exercise, use:

```bash
cp fundamentals/yaml/answers/*.yml fundamentals/yaml/group_vars/
make build-yaml
```

## Continue to the AVD workshop

You have worked with the same node, service, and endpoint data structures used in AVD Day 0. Continue to [Ansible fundamentals](ansible.md), then the [AVD workshop overview](../avd.md). The deployment exercises use `sites/site_1/` and `sites/site_2/` and guide you through enabling these services on the running fabric.
