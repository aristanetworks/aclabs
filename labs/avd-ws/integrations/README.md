# AVD and third-party integrations

Use AVD's structured data to configure a device outside EOS. This optional module explores the FRRouting (FRR) router that already provides DCI transport, then introduces the Jinja template that renders its configuration.

Complete the AVD Day 0 and Day 2 workshops first. You can take this extension before the final validation workshop; [reset to the validation baseline](../README.md#prepare-for-validation) when you finish.

## What the main workshop provides

The central `frr-core1` router starts with a complete transport configuration. The main AVD exercises build and deploy the EOS switches, and the DCI requires no separate student configuration.

This module exposes the implementation:

```mermaid
flowchart LR
  B11["s1-brdr1 · Ethernet4"] ---|"eth1 · /31"| F["frr-core1 · AS 65000"]
  B12["s1-brdr2 · Ethernet4"] ---|"eth2 · /31"| F
  F ---|"eth3 · /31"| B21["s2-brdr1 · Ethernet4"]
  F ---|"eth4 · /31"| B22["s2-brdr2 · Ethernet4"]
```

FRR exchanges IPv4 routes with the four border switches. The borders establish their remote EVPN gateway sessions across that transport. FRR does not participate in the tenant EVPN overlay.

| Item | Value |
| --- | --- |
| Container / hostname | `frr-core1` |
| Management address | `192.168.0.250` |
| Image | `quay.io/frrouting/frr:containerlab-10.7.1` |
| Local ASN | `65000` |
| BGP router ID | `10.251.1.1` |
| Model source | `sites/core/group_vars/CORE.yml` and `global_vars/dci.yml` |
| Jinja template | `integrations/templates/frr.conf.j2` |
| Preconfigured startup file | `clab/init-configs/frr-core1.conf` |

Run all commands from the workshop root. Docker commands require access to the Containerlab host.

## 1. Inspect the existing transport

```bash
docker exec frr-core1 vtysh -c 'show bgp ipv4 unicast summary'
docker exec frr-core1 vtysh -c 'show bfd peers'
```

After the EOS fabrics are deployed, expect these four border peerings:

| FRR port | FRR address | Border neighbor | Remote ASN |
| --- | --- | --- | --- |
| eth1 | 172.16.255.1/31 | s1-brdr1 · 172.16.255.0 | 65103 |
| eth2 | 172.16.255.3/31 | s1-brdr2 · 172.16.255.2 | 65103 |
| eth3 | 172.16.255.5/31 | s2-brdr1 · 172.16.255.4 | 65203 |
| eth4 | 172.16.255.7/31 | s2-brdr2 · 172.16.255.6 | 65203 |

A BGP session will not establish until its border is configured and running. Inspect learned routes with:

```bash
docker exec frr-core1 vtysh -c 'show bgp ipv4 unicast'
```

## 2. Build structured data for a custom node type

Open [CORE.yml](../sites/core/group_vars/CORE.yml). The `custom_node_type_keys` entry defines a `frr_core` node type with no MLAG or overlay. Its node definition supplies the hostname, management address, loopback pool, and ASN. The shared [DCI model](../global_vars/dci.yml) defines the four routed links, including interface names, ASNs, BFD, and MTU.

```bash
make build-integrations
```

Open `sites/core/intended/structured_configs/frr-core1.yml`. The build playbook runs `arista.avd.eos_designs` to derive this data from the custom node model and link inputs.

Follow the first DCI link into its structured representation:

- `ethernet_interfaces`: `eth1` with `172.16.255.1/31`.
- `router_bgp.neighbors`: `172.16.255.0` in remote AS `65103`.
- `router_bgp.peer_groups`: authentication and common BGP settings.
- `loopback_interfaces`: `Loopback0`, rendered as Linux `lo` by the template.

The EOS CLI rendering role is not used for this node. The next step renders the same structured data into FRR syntax.

## 3. Read the Jinja template

Jinja renders text from data. In [frr.conf.j2](templates/frr.conf.j2), find these three constructs:

| Construct | Syntax | Use in this template |
| --- | --- | --- |
| Expression | `{{ hostname }}` | Insert the derived hostname. |
| Loop | `{% for item in items %}` | Render each interface or BGP neighbor. |
| Conditional | `{% if condition %}` | Include a setting only when the data supplies it. |

For example, the interface loop reads mappings from the structured configuration:

```jinja
{% for ethernet_interface in ethernet_interfaces | arista.avd.natural_sort(sort_key='name') %}
interface {{ ethernet_interface.name }}
{% if ethernet_interface.description is arista.avd.defined %}
 description {{ ethernet_interface.description }}
{% endif %}
{% endfor %}
```

A filter follows `|`; here, `natural_sort` orders interface names. The full template also renders addresses, shutdown state, neighbors, BFD, and IPv4 address-family activation.

Compare the template with `sites/core/intended/configs/frr-core1.cfg`. The AVD model describes intent, and the template selects the FRR commands that implement the supported transit behavior.

## 4. Make and inspect a template change

Immediately below the generated-file comment at the top of the template, add:

```jinja
! DCI router {{ hostname }} uses AS {{ router_bgp.as }}
```

Rebuild with `make build-integrations` and find the rendered comment in the generated file. It should contain `frr-core1` and `65000`.

Next, find the conditional that renders an interface description. Add a fallback inside that conditional:

```jinja
{% if ethernet_interface.description is arista.avd.defined %}
 description {{ ethernet_interface.description }}
{% else %}
 description DCI transit
{% endif %}
```

Rebuild and inspect the result. Existing descriptions stay in place because the model provides them.

To exercise the fallback locally, temporarily change the opening condition to:

```jinja
{% if ethernet_interface.description is arista.avd.defined and ethernet_interface.name != 'eth1' %}
```

Rebuild. The `eth1` interface should now have `description DCI transit`; the other interfaces retain their original descriptions. The `and` requires both conditions to be true, so `eth1` takes the `else` branch. Inspect the generated configuration before continuing.

Restore the template to its supplied version before the deployment exercise. The checked-in startup configuration was generated from that version.

## 5. Review the vendor translation

The template supports the IPv4 BGP transit behavior needed in this lab. It deliberately selects a subset of the structured data:

- Configure Loopback0 on Linux `lo` and use its address as the BGP router ID.
- Render the Ethernet interface addresses, eBGP neighbors, authentication, and BFD.
- Disable FRR's eBGP policy requirement so the lab transit exchanges eligible learned IPv4 routes.
- Omit the EOS prefix lists, route maps, and connected redistribution settings.

The template uses `arista.avd.decrypt` to translate EOS-encrypted BGP passwords into the form FRR accepts. FRR's own loopback is configured locally and is not advertised into BGP. Review changes to the model and translation together; the generated structured configuration alone does not prove another vendor's CLI behaves correctly.

## 6. Deploy the reviewed configuration

```bash
make deploy-integrations
```

The playbook copies the rendered file to `/etc/frr/frr.conf` through Ansible's Docker connection as root. When the file changes, its handler runs:

```text
/usr/lib/frr/frr-reload.py --reload /etc/frr/frr.conf
```

Installing the file and reloading it are separate actions. The reload reconciles the running configuration, including removing obsolete settings. The file already occupies FRR's startup path.

Repeat the BGP and BFD checks from Step 1, then run the [cross-site host connectivity checks](../day0.md#final-fabric-test). These verify the transport and the overlay together.

## Continue to validation

Run `make validation-ready` and continue to the [validation workshop](../validation/README.md). The command restores the EOS Day 0 baseline. Keep the FRR model and template at their supplied settings so the transport continues to match that baseline.
