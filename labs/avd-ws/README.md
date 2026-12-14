# AVD Automation Workshop

Learn network automation on a dual data center EVPN/VXLAN fabric. Choose your starting point below; all workshops use the same lab.

| Start here | What you will do | Prerequisites |
| --- | --- | --- |
| [Automation fundamentals](fundamentals/README.md) | Practice Git, VS Code, YAML, Jinja, and Ansible with the included exercises. | No automation experience required. |
| [AVD workshops](avd.md) | Explore the AVD data models, [deploy the dual-DC fabric](day0.md), then practice [Day 2 operations](day2.md). | Familiarity with YAML and Ansible, or the fundamentals workshop. |
| [ANTA validation workshop](validation/README.md) | Build inventories and catalogs, run ANTA, and generate tests with AVD. | A completed Day 0 fabric; use the shortcut below if you are starting here. |

The full learning path is **Fundamentals → AVD Day 0 → Validation → AVD Day 2**. Each workshop also works as a separate starting point. Complete Validation before Day 2 if you want your fabric to match its examples exactly.

## Open the lab

From the acLabs repository in VS Code, select **Dev Containers: Reopen in Container**, then choose the configuration under `.devcontainer/avd-ws`. The workspace inside the container is `/avd-ws`. For environment setup, see the [acLabs quickstart](../../docs/quickstart.md).

The workshop uses the same versions as the source dual-DC lab: **AVD 6.4.0**, **Containerlab 0.81.1**, and **cEOS-lab 4.36.2F**. The container supplies the automation tools and installs the **ANTA 1.10.0 CLI** extra from `requirements.txt`. An Arista download token is needed if the cEOS image is not already available.

Run all root-level `make` commands from the workshop directory (`/avd-ws` in the container, or `labs/avd-ws` in a repository checkout).

```bash
make inspect
```

Wait for the lab startup to finish. If you are running in an existing compatible Linux environment rather than the workshop devcontainer, install `requirements.txt` into that environment and start the topology with `make start` first. Use a separate lab instance from the original dual-DC workshop because they share device names and the management network.

Device credentials are **arista / arista**. Connect with `ssh arista@s1-leaf1` or the supplied `s1-leaf1` alias. See the [device inventory and topology](avd.md#lab-inventory) for addresses.

## Skip directly to validation

To skip the AVD deployment exercises and install the **completed Day 0 state, before Day 2 operations**, run:

```bash
make validation-ready
```

This command backs up the current workshop inputs under `.workshop-backups/`, installs the [Day 0 checkpoint](checkpoints/dual-dc-day0/README.md), builds both sites, deploys both sites over eAPI, and creates both ANTA inventories. It requires the running lab. It enables VLANs 10 and 20, the `OVERLAY` VRF, host attachments, DCI links, and EVPN gateways. Day 2 VLANs and additional leaf switches are excluded.

Then open the [ANTA guide at Run your first tests](validation/anta.md#run-your-first-tests). Allow the routing protocols to converge before testing. Finish with the [cross-site host connectivity checks](day0.md#final-fabric-test).

For a chance to inspect the generated configurations before deployment, use the individual steps:

```bash
make prepare-validation
make build-site-1 build-site-2
# Review sites/site_1/intended/ and sites/site_2/intended/.
make deploy-site-1 deploy-site-2
make anta-inv-site-1 anta-inv-site-2
```

If you completed [AVD Day 0](day0.md), keep your work and go straight to the [validation workshop](validation/README.md#continue-from-avd-day-0). Rerunning the shortcut restores the checkpoint inputs and replaces generated ANTA inventories, including tags you added.

## Workshop files

| Location | Contents |
| --- | --- |
| `fundamentals/` | Fundamentals guides, sample configurations, Ansible roles, and Jinja/YAML exercises. |
| `avd.md`, `day0.md`, `day2.md` | AVD overview, initial deployment, and ongoing operations. |
| `validation/` | ANTA and AVD validation guides, starter tests, and example custom catalogs. |
| `sites/`, `global_vars/`, `playbooks/` | Shared AVD inventories, inputs, and build/deploy/validate playbooks. |
| `checkpoints/dual-dc-day0/` | Completed Day 0 input files for the validation shortcut. |
| `clab/` | Shared topology and startup configurations, including preconfigured cores and hosts. |

Run `make help` for available commands. The workshop adapts Arista's fundamentals and NET_TESTING material for this environment; see [sources and adaptation notes](SOURCES.md).
