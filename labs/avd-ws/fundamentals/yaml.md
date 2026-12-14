# YAML

YAML stores the data that Ansible and AVD use to describe your intended network. Indentation defines nesting. A mapping associates keys with values; a list contains ordered items.

```yaml
hostname: leaf1
ip_routing: true
dns_servers:
  - 1.1.1.1
  - 8.8.8.8
interfaces:
  Ethernet10:
    mode: access
    vlan: 10
```

Use spaces for indentation. Quote values that must remain strings, such as interface descriptions or VLAN ranges. Each key should appear once within its mapping.

## Complete the shared data model

Open [jinjayaml/group_vars/all.yml](jinjayaml/group_vars/all.yml). This upstream exercise includes working examples and commented placeholders. Add the following data without removing the existing keys:

```yaml
aaa_authorization:
  exec:
    default: group radius local

ip_radius_source_interfaces:
  - name: Management1
    vrf: MGMT

dns_servers:
  - 1.1.1.1
  - 4.4.4.4
  - 8.8.8.8

clock:
  timezone: EST5EDT
```

Append a second entry to the existing `radius_servers` list:

```yaml
  - host: 192.168.1.11
    vrf: MGMT
    key: radiusserverkey
```

Notice the difference between a list of scalar DNS addresses and a list of mappings for RADIUS servers.

## Add device-specific values

Open [jinjayaml/host_vars/leaf1.yml](jinjayaml/host_vars/leaf1.yml). Add VLAN and SVI data:

```yaml
vlans:
  - id: 10
    name: Ten
  - id: 20
    name: Twenty

svis:
  - id: 10
    description: VLAN_Ten
    ip_address: 10.10.10.11/24
    virtual_ip: 10.10.10.1
```

From the workshop root, inspect what Ansible loads:

```bash
cd fundamentals/jinjayaml
ansible-inventory --graph
ansible-inventory --host leaf1 --yaml
```

The shared values and `leaf1` values should appear together. These are sample data structures for the template exercise; later, AVD supplies a defined schema for its own data models.

Continue to [Jinja](jinja.md) from this directory. For additional examples, see the upstream [YAML reference](https://github.com/aristanetworks/atd-docs/blob/main/2026.3.0/docs/automation/fundamentals/jnjayml/yaml.md) and [YAML lab](https://github.com/aristanetworks/atd-docs/blob/main/2026.3.0/docs/automation/fundamentals/jnjayml/yaml_lab.md).
