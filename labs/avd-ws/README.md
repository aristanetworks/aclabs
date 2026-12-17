# AVD Automation Workshop

Learn network automation on a dual data center EVPN/VXLAN fabric. Choose your starting point below; all workshops use the same lab.

| Start here | What you will do | Prerequisites |
| --- | --- | --- |
| [Automation fundamentals](fundamentals/README.md) | Learn YAML through AVD spine, leaf, VLAN/SVI, and endpoint models; practice Git, VS Code, and Ansible. | No automation experience required. |
| [AVD workshops](avd.md) | Explore the AVD data models, [deploy the dual-DC fabric](day0.md), then practice [Day 2 operations](day2.md). | Familiarity with YAML and Ansible, or the fundamentals workshop. |
| [AVD and third-party integrations](integrations/README.md) (optional) | Explore the supplied transit router and render its configuration with AVD structured data and Jinja. | Complete AVD Day 0 and Day 2 first. |
| [ANTA validation workshop](validation/README.md) | Build inventories and catalogs, run ANTA, and generate tests with AVD. | Restore the Day 0 starting point with the command below after Day 2, or use it to start here directly. |

The full learning path is **Fundamentals → AVD Day 0 → AVD Day 2 → Validation**. After completing Day 2, reset the fabric to the completed Day 0 state so everyone begins validation from the same known starting point. Each workshop also works as a separate starting point.

Take the optional integrations module between Day 2 and validation. The main AVD workshops use the preconfigured DCI transport without requiring students to configure it or learn its implementation.

## Open the lab

From the acLabs repository in VS Code, select **Dev Containers: Reopen in Container**, then choose the configuration under `.devcontainer/avd-ws`. The workspace inside the container is `/avd-ws`. For environment setup, see the [acLabs quickstart](../../docs/quickstart.md).

The workshop uses the same versions as the source dual-DC lab: **AVD 6.4.0**, **Containerlab 0.81.1**, and **cEOS-lab 4.36.2F**. The container supplies the automation tools and installs the **ANTA 1.10.0 CLI** extra from `requirements.txt`. An Arista download token is needed if the cEOS image is not already available.

Run all root-level `make` commands from the workshop directory (`/avd-ws` in the container, or `labs/avd-ws` in a repository checkout).

```bash
make inspect
```

Wait for the lab startup to finish. If you are running in an existing compatible Linux environment rather than the workshop devcontainer, install `requirements.txt` into that environment and start the topology with `make start` first. Use a separate lab instance from the original dual-DC workshop because they share device names and the management network.

Device credentials are **arista / arista**. Connect with `ssh arista@s1-leaf1` or the supplied `s1-leaf1` alias. See the [device inventory and topology](avd.md#lab-inventory) for addresses.

## Follow the workshop guides

The [fundamentals guide](fundamentals/README.md) takes you through Git, VS Code, YAML, and Ansible in that order. Git and VS Code use the supplied configuration samples. YAML uses the Site 1 AVD models, and Ansible introduces inventories, variable precedence, playbooks, modules, collections, and roles before applying a banner to the fabric switches.

![Workshop exercise directories and the commands run from the workshop root](assets/workshop_workspace.svg)

Each guide states where to run its commands. Git and VS Code work in `fundamentals/samplefiles/`; the Ansible guide works in `fundamentals/ansible/`. Return to the workshop root before beginning the next guide. Run `make check-yaml`, `make build-yaml`, and other workshop `make` commands from that root.

After fundamentals, continue through [AVD Day 0](day0.md) and [Day 2](day2.md). The optional [integrations module](integrations/README.md) follows Day 2. Finish with validation using the reset below.

## Prepare for validation

After completing [AVD Day 2](day2.md), run the following command to restore the **completed Day 0 state** for validation. Use the same command if you want to skip the AVD workshops and start directly with validation:

```bash
make validation-ready
```

This command replaces the current workshop inputs and inventories with the [Day 0 checkpoint](checkpoints/dual-dc-day0/README.md), builds both sites, deploys both sites over eAPI, and creates both ANTA inventories. It requires the running lab. It restores VLANs 10 and 20, the `OVERLAY` VRF, host attachments, DCI links, and EVPN gateways, replacing the Day 2 changes. This temporary lab does not create file backups.

Then open the [ANTA guide at Run your first tests](validation/anta.md#run-your-first-tests). Allow the routing protocols to converge before testing. Finish with the [cross-site host connectivity checks](day0.md#final-fabric-test).

For a chance to inspect the generated configurations before deployment, use the individual steps:

```bash
make prepare-validation
make build-site-1 build-site-2
# Review sites/site_1/intended/ and sites/site_2/intended/.
make deploy-site-1 deploy-site-2
make anta-inv-site-1 anta-inv-site-2
```

After the reset, continue to the [validation workshop](validation/README.md). Rerunning the command restores the checkpoint inputs and replaces generated ANTA inventories, including tags you added.

## Workshop files

| Location | Contents |
| --- | --- |
| `fundamentals/` | Git and editor guides, YAML exercises using AVD inputs, completed answers, and Ansible playbooks. |
| `avd.md`, `day0.md`, `day2.md` | AVD overview, initial deployment, and ongoing operations. |
| `integrations/`, `sites/core/` | Optional third-party integration guide, custom node model, Jinja template, and build/deploy playbooks. |
| `validation/` | ANTA and AVD validation guides, starter tests, and example custom catalogs. |
| `sites/`, `global_vars/`, `playbooks/` | Shared AVD inventories, inputs, and build/deploy/validate playbooks. |
| `checkpoints/dual-dc-day0/` | Completed Day 0 input files for the validation shortcut. |
| `clab/` | Shared topology and startup configurations, including the preconfigured DCI transport and hosts. |

Run `make help` for available commands. The workshop adapts Arista's fundamentals and NET_TESTING material for this environment; see [sources and adaptation notes](SOURCES.md).
