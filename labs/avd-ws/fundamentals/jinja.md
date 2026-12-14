# Jinja

Jinja renders text from data. In this exercise, the templates render EOS configuration from the YAML data you completed. `{{ expression }}` inserts a value, `{% statement %}` controls rendering, and `{# comment #}` adds a template comment.

## Render the starter templates

From the workshop root:

```bash
cd fundamentals/jinjayaml
make build
```

If you are already in this directory from the YAML exercise, run only `make build`.

Open `configs/full_config/leaf1_config.cfg`. The playbook renders six sample devices locally. Compare `templates/full_config.j2` with its included templates: `management.j2`, `aaa.j2`, `vlans.j2`, and `interfaces.j2`.

## Complete management and AAA configuration

In `templates/management.j2`, add a loop for your DNS servers:

```jinja
{% for server in dns_servers %}
ip name-server {{ server }}
{% endfor %}
```

Add the RADIUS source interface and timezone using your new data:

```jinja
{% for source in ip_radius_source_interfaces %}
ip radius vrf {{ source.vrf }} source-interface {{ source.name }}
{% endfor %}
clock timezone {{ clock.timezone }}
```

In `templates/aaa.j2`, render authorization and the RADIUS servers:

```jinja
aaa authorization exec default {{ aaa_authorization.exec.default }}
{% for server in radius_servers %}
radius-server host {{ server.host }} vrf {{ server.vrf }} key {{ server.key }}
{% endfor %}
```

## Render VLANs and interfaces

Complete `templates/vlans.j2`. `default([])` lets devices without a `vlans` or `svis` list render successfully:

```jinja
{% for vlan in vlans | default([]) %}
vlan {{ vlan.id }}
   name {{ vlan.name }}
{% endfor %}
{% for svi in svis | default([]) %}
interface Vlan{{ svi.id }}
   description {{ svi.description }}
   ip address {{ svi.ip_address }}
   ip virtual-router address {{ svi.virtual_ip }}
{% endfor %}
```

Complete `templates/interfaces.j2` using the existing `interfaces` mapping:

```jinja
{% for name, interface in (interfaces | default({})).items() %}
interface {{ name }}
   description {{ interface.descr }}
   switchport mode {{ interface.mode }}
{% if interface.mode == 'access' %}
   switchport access vlan {{ interface.vlan }}
{% endif %}
{% endfor %}
```

Run `make build` again. Verify that only access interfaces receive an access VLAN and that the hostname differs between generated files. Change one YAML value, rebuild, and inspect the affected CLI line.

These sample configurations are for local rendering. The AVD workshop generates the configurations for the running dual-DC lab.

Return to the workshop root with `cd ../..`, then continue to [Ansible](ansible.md). The upstream [Jinja reference](https://github.com/aristanetworks/atd-docs/blob/main/2026.3.0/docs/automation/fundamentals/jnjayml/jinja.md) and [Jinja lab](https://github.com/aristanetworks/atd-docs/blob/main/2026.3.0/docs/automation/fundamentals/jnjayml/jinja_lab.md) provide more examples.
