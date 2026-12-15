# Workshop sources

This workshop combines the existing acLabs `atd-automation-l3ls-dual-dc` lab with the following Arista workshop material. Source revisions were retrieved on December 14, 2026.

| Source | Revision | Local material |
| --- | --- | --- |
| [ci-workshops-fundamentals](https://github.com/aristanetworks/ci-workshops-fundamentals) | `bc6c2232eef0502e8f6bc83d355311652851aa36` | Sample Git configurations, `avd/vlans.yml`, Ansible inventory/playbooks/MLAG role, and Jinja/YAML starter exercises under `fundamentals/`. |
| [ci-workshops-avd / NET_TESTING](https://github.com/aristanetworks/ci-workshops-avd/tree/main/labs/NET_TESTING) | `f3237a8180e29c1e6ce9decbbde2d815b4866987` | Starter ANTA catalog, custom logging and spine health test examples, and the validation exercise sequence. |
| [atd-docs / 2026.3.0 fundamentals](https://github.com/aristanetworks/atd-docs/tree/main/2026.3.0/docs/automation/fundamentals) | `820210523db9f2625b1c28d8f0c94084a17c9bf0` | Local guides covering Git, VS Code, YAML, Jinja, and Ansible. |
| [atd-docs / 2026.3.0 validation](https://github.com/aristanetworks/atd-docs/tree/main/2026.3.0/docs/automation/validation) | `820210523db9f2625b1c28d8f0c94084a17c9bf0` | ANTA inventories/catalogs/tags, AVD-generated tests, troubleshooting, service changes, custom tests, and filtering. |

## Adaptations for acLabs

The local guides use plain Markdown, local exercise files, the `/avd-ws` workspace, and the existing AVD 6.4.0 environment. ATD-specific password extraction, package reinstalls, remote sample downloads, and separate NET_TESTING lab preparation are replaced by the acLabs environment and the local checkpoint.

The original AVD overview is retained as `avd.md`; `README.md` is the workshop entry point. The full sequence is Fundamentals, AVD Day 0, AVD Day 2, then Validation. Before validation, the Day 0 checkpoint replaces the working inputs and inventories and is redeployed to both sites. This resets the Day 2 changes without creating backups in the temporary lab. The beginner Jinja data model remains separate from the AVD inputs.

Fundamentals Ansible configuration uses the standard callback and lab environment credentials. The MLAG role renders locally by default and deploys only with an explicit tag. Local template paths are based on the playbook location. The devcontainer installs the ANTA 1.10.0 CLI extra for the standalone exercises; this release was validated with AVD 6.4.0.

ANTA inventory conversion needs literal `ansible_host` entries, so the shared inventories include their management addresses. The completed routing catalog accounts for the DCI BGP peer and remote EVPN gateway on each border. The topology-mismatch exercise introduces the upstream fault explicitly, allowing preparation to begin with correct interface mappings.

Logging examples use this topology's Management1 interface and MGMT VRF. AVD 6.4 merges user catalog files without using their filenames to select groups, so the spine health tests use explicit filters and `anta_tags` in the spine group variables. Report filtering uses the AVD 6.4 variable `anta_report_exclude_statuses`. The existing build/deploy/validate workflow and topology serve all three workshop paths.

See the repository [license](../../LICENSE) and the linked upstream projects for source licensing information.
