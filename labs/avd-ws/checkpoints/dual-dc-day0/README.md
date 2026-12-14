# Completed dual-DC Day 0 checkpoint

These are the AVD input files at the end of [Day 0](../../day0.md), immediately before [Day 2 operations](../../day2.md). They are used by `make prepare-validation` and `make validation-ready` from the workshop root.

The checkpoint enables:

- Both eight-switch fabrics, including the existing spine/leaf interface mappings.
- VLANs 10 and 20, their SVIs, and the `OVERLAY` VRF.
- Both hosts' port-channel attachments in each site.
- The two inter-site routed DCI links and border EVPN L2/L3 gateways.
- Custom leaf-to-host reachability tests in both sites.

It excludes the Day 2 service additions and new leaf pair. The existing topology already provisions the four DCI cores and four hosts; the shortcut does not need to reconfigure them separately.

`prepare-validation` copies nine YAML files into the working `global_vars/` and `sites/` directories. Before replacing them, it backs up existing copies under `.workshop-backups/<UTC timestamp>/`, preserving their relative paths. It does not run a build or connect to switches.

`validation-ready` then builds both sites before deploying either site and generates both ANTA inventories. If a step fails, the workflow stops. Inspect the failed step and any affected live devices before retrying. Device deployment requires the running workshop lab.

To recover previous input files, copy the contents of the desired timestamp directory back into the workshop root. For example, replace `<timestamp>` below with the backup you want:

```bash
cp -R .workshop-backups/<timestamp>/. .
```

Review the restored inputs, rebuild, and deploy the appropriate sites if you also want to restore device state. The backup contains the replaced input files; it is not a snapshot of running device configuration or extra files you created elsewhere.
