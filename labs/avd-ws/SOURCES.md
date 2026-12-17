# Workshop sources

This workshop combines the existing acLabs `atd-automation-l3ls-dual-dc` lab with the following Arista workshop material. External workshop sources were retrieved on December 14, 2026; the FRR-based acLabs revision was reviewed locally on December 15, 2026.

| Source | Revision | Local material |
| --- | --- | --- |
| [acLabs dual-DC lab with FRR](https://github.com/JulioPDX/aclabs/tree/767a1909e7bca2cf44a87cd13b6ae2f6a1d92c88/labs/atd-automation-l3ls-dual-dc) | `767a1909e7bca2cf44a87cd13b6ae2f6a1d92c88` | Restored central FRR topology, DCI link model, custom node type, FRR template, and build/deploy workflow. |
| [ci-workshops-fundamentals](https://github.com/aristanetworks/ci-workshops-fundamentals) | `bc6c2232eef0502e8f6bc83d355311652851aa36` | Sample Git configurations and the basis for the Ansible inventory, local playbook, and banner deployment. |
| [ci-workshops-avd / NET_TESTING](https://github.com/aristanetworks/ci-workshops-avd/tree/main/labs/NET_TESTING) | `f3237a8180e29c1e6ce9decbbde2d815b4866987` | Starter ANTA catalog, custom logging and spine health test examples, and the validation exercise sequence. |
| [atd-docs / 2026.3.0 fundamentals](https://github.com/aristanetworks/atd-docs/tree/main/2026.3.0/docs/automation/fundamentals) | `820210523db9f2625b1c28d8f0c94084a17c9bf0` | Basis for local Git, VS Code, YAML, and Ansible guides and the retained conceptual images in `assets/`; YAML exercises use this workshop's AVD inputs. |
| [atd-docs / 2026.3.0 validation](https://github.com/aristanetworks/atd-docs/tree/main/2026.3.0/docs/automation/validation) | `820210523db9f2625b1c28d8f0c94084a17c9bf0` | ANTA inventories/catalogs/tags, AVD-generated tests, troubleshooting, service changes, custom tests, and filtering. |

## Adaptations for acLabs

The local guides use plain Markdown, local exercise files, the `/avd-ws` workspace, and the existing AVD 6.4.0 environment. ATD-specific password extraction, package reinstalls, remote sample downloads, and separate NET_TESTING lab preparation are replaced by the acLabs environment and the local checkpoint.

The AVD overview is retained as `avd.md`; `README.md` is the workshop entry point. The full sequence is Fundamentals, AVD Day 0, AVD Day 2, then Validation. Students can take the optional AVD and third-party integrations module after Day 2 and before validation. Before validation, the Day 0 checkpoint replaces the working inputs and inventories and is redeployed to both sites. This resets the Day 2 changes without creating backups in the temporary lab.

The generic Jinja/YAML workbook, standalone VLAN example, and fundamentals MLAG template role were removed. The new YAML workshop uses an isolated copy of the Site 1 AVD inventory and models. Students complete spine nodes, VLANs/SVIs, and endpoint attachments, inspect merged variables, and build EOS configurations locally. Completed answers use the same models as the following AVD workshop.

The FRR node from the source dual-DC lab replaces the four bridging core nodes. Its checked-in startup configuration is rendered from the restored AVD model and Jinja template. The main AVD workflow treats the DCI as supplied infrastructure; shared `global_vars/dci.yml` inputs configure the EOS border handoffs automatically. The optional integrations module teaches the custom node type, structured configuration, Jinja rendering, Docker deployment, and FRR verification. The EOS rendering role is not used to render the FRR configuration.

Fundamentals Ansible configuration uses the standard callback and lab environment credentials. The exercises cover variable precedence and a banner deployment. Integration template paths are based on the playbook location. The devcontainer installs the ANTA 1.10.0 CLI extra for the standalone exercises; this release was validated with AVD 6.4.0.

The expanded Git, VS Code, and Ansible guides retain the upstream learning topics while using local paths, supplied exercise files, and installed tool versions. The editor guide reuses the Git exercise repository and limits sample replacements to that directory. The Ansible examples match the current 16-switch inventory and banner playbooks. New SVG diagrams show the workshop directories, inventory groups, and banner variable precedence; they replace references to ATD screens and retired core nodes. MkDocs-specific annotations and attributes that open new browser tabs are removed for the current lab platform.

ANTA inventory conversion needs literal `ansible_host` entries, so the shared inventories include their management addresses. The completed routing catalog accounts for the DCI BGP peer and remote EVPN gateway on each border. The topology-mismatch exercise introduces the upstream fault explicitly, allowing preparation to begin with correct interface mappings.

Logging examples use this topology's Management1 interface and MGMT VRF. AVD 6.4 merges user catalog files without using their filenames to select groups, so the spine health tests use explicit filters and `anta_tags` in the spine group variables. Report filtering uses the AVD 6.4 variable `anta_report_exclude_statuses`. The build/deploy/validate workflow and topology serve all workshop paths.

See the repository [license](../../LICENSE) and the linked upstream projects for source licensing information.
