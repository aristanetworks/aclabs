# Completed dual-DC Day 0 checkpoint

These are the AVD inputs and inventories at the end of [Day 0](../../day0.md). After completing [Day 2 operations](../../day2.md), use this checkpoint to restore the known starting point for the final validation workshop. It also supports students who start directly with validation.

The checkpoint enables:

- Both eight-switch fabrics, including the existing spine/leaf interface mappings.
- VLANs 10 and 20, their SVIs, and the `OVERLAY` VRF.
- Both hosts' port-channel attachments in each site.
- Four routed border handoffs to the supplied DCI transport and border EVPN L2/L3 gateways.
- Custom leaf-to-host reachability tests in both sites.

It excludes the Day 2 service additions and new leaf pair. The topology provisions the DCI transport and four hosts at lab startup; the shortcut does not need to reconfigure them separately.

`make prepare-validation` replaces twelve YAML files in the working `global_vars/` and `sites/` directories, including both Ansible inventories and the supplied DCI handoff inputs. It overwrites the Day 2 changes without creating backups. It does not run a build or connect to switches.

`validation-ready` then builds both sites before deploying either site and generates both ANTA inventories. If a step fails, the workflow stops. Inspect the failed step and any affected live devices before retrying. Device deployment requires the running workshop lab.

The lab is temporary and intended for one or two days of workshop use. No file recovery step is needed between the AVD and validation workshops.
