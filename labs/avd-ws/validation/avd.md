# AVD-generated validation

AVD generates device-specific ANTA inputs from the structured configurations produced by a build. This removes much of the manual work needed to maintain peer, interface, and service tests as the intended network changes.

Complete the [ANTA exercises](anta.md) first. Run all commands from the workshop root against the completed Day 0 fabric.

## Generate tests and review reports

Open [playbooks/validate.yml](../playbooks/validate.yml). It imports `arista.avd.anta_runner`, runs locally, enables custom catalogs, and expands individual results in the Markdown report.

```bash
make validate-site-1
make validate-site-2
```

Review each site's `anta/avd_catalogs/` and `anta/reports/anta_report.md`. CSV and JSON reports are written beside the Markdown report. Check the device list and detailed failures as well as the summary.

AVD validation uses the current `intended/structured_configs/` as its expected state. A build changes those expectations; a deployment changes the devices. Validation compares the two. Inspect any environmental failures such as NTP reachability or resource thresholds before deciding how to address them.

To inspect generated catalogs without connecting to devices:

```bash
ansible-playbook playbooks/validate.yml -i sites/site_1/inventory.yml \
  -e target_hosts=SITE1_FABRIC -e anta_runner_dry_run=true
```

A dry run proves catalog generation only. It does not validate the running network.

## Diagnose a topology mismatch

The upstream lab starts with an incorrect border uplink mapping. Here we introduce that error explicitly after establishing a healthy baseline.

1. In `sites/site_1/group_vars/SITE1_FABRIC.yml`, find **s1-brdr1**. Change its `uplink_switch_interfaces` from `[Ethernet7, Ethernet7]` to `[Ethernet6, Ethernet6]`. Leave s1-brdr2 unchanged.
2. Build and deploy Site 1, then validate. Run validation separately so you can inspect any deployment failure first.

```bash
make build-site-1 deploy-site-1
make validate-site-1
```

Review failed LLDP, reachability, and BGP checks. The topology connects s1-brdr1 to Ethernet7 on each spine, but the model now expects Ethernet6. Use the report messages and `clab/topology.clab.yml` to identify the mismatch.

Restore s1-brdr1's `uplink_switch_interfaces: [Ethernet7, Ethernet7]`, then rebuild, deploy, and validate:

```bash
make build-site-1 deploy-site-1
make validate-site-1
```

Keep the corrected mapping before proceeding.

## Validate a service change before and after deployment

Open `sites/site_1/group_vars/SITE1_NETWORK_SERVICES.yml`. Append this item to the existing `svis` list under the `OVERLAY` VRF:

```yaml
          - id: 30
            name: Thirty
            enabled: true
            ip_address_virtual: 10.30.30.1/24
```

First, validate without building. The expected structured configurations still describe the previous state. Then rebuild and validate again:

```bash
make validate-site-1
make build-site-1
make validate-site-1
```

Inspect the new VLAN/SVI expectations and failures: the intended state now includes VLAN 30, while the devices still run the previous configuration. Deploy and repeat validation:

```bash
make deploy-site-1
make validate-site-1
```

Confirm the new service checks succeed. Keep VLAN 30 local to Site 1 for this exercise.

## Add custom logging tests

AVD-generated tests cover many aspects of the fabric. Use a user catalog to state an additional requirement explicitly, such as the logging destination and source interface.

Add this top-level model to `global_vars/global_dc_vars.yml`:

```yaml
logging_settings:
  hosts:
    - name: 10.100.100.100
      vrf: MGMT
  vrfs:
    - name: MGMT
      source_interface: Management1
```

Build both sites, then install the example custom catalog for each fabric group:

```bash
make build-site-1 build-site-2
cp validation/catalogs/logging.yml sites/site_1/anta/user_catalogs/SITE1_FABRIC.yml
cp validation/catalogs/logging.yml sites/site_2/anta/user_catalogs/SITE2_FABRIC.yml
make validate-site-1
make validate-site-2
```

If you already created catalogs with these names, merge the `anta.tests.logging` entries into them instead of replacing your tests. Leave the existing `reachability.yml` files in place.

AVD 6.4 merges the files in a site's `anta/user_catalogs/` directory. The filename is descriptive; it does not select an Ansible group. These unfiltered logging tests run on every device selected by the fabric play. They should fail before deployment. Deploy both sites and rerun validation:

```bash
make deploy-site-1 deploy-site-2
make validate-site-1
make validate-site-2
```

These tests check configuration of the logging host and source interface; they do not prove a collector received messages. No collector is supplied at `10.100.100.100`.

This lab maps its cEOS management port to **Management1** and uses the **MGMT** VRF, so both the model and custom tests use those values.

## Add tests for spines

```bash
cp validation/catalogs/spine-health.yml sites/site_1/anta/user_catalogs/SITE1_SPINES.yml
cp validation/catalogs/spine-health.yml sites/site_2/anta/user_catalogs/SITE2_SPINES.yml
make validate-site-1
make validate-site-2
```

Check that the CPU, memory, and filesystem tests run on both spines in each site. Each custom test filters on the `spine` tag, supplied by `anta_tags: [spine]` in each site's spine group variables. Those filters restrict these tests to the spines. If a catalog with that name already exists, merge its entries.

The role's `anta_tags` and the tags you edited in the standalone ANTA inventory serve their respective workflows. The AVD role builds its device inventory from Ansible variables; it does not read `anta_inventory.yml`.

A resource threshold can fail in a constrained lab. Inspect the result and available resources before changing a test policy.

## Filter generated tests and reports

In the role's `vars` in `playbooks/validate.yml`, you can skip selected generated tests:

```yaml
        avd_catalogs_filters:
          - skip_tests: [VerifyMemoryUtilization, VerifyLoggingErrors]
```

This affects AVD-generated catalogs. It does not suppress tests explicitly added to a user catalog. Remove a custom test from that catalog if it should no longer run.

To omit successful and skipped rows from the report with AVD 6.4, use:

```yaml
        anta_report_exclude_statuses: [success, skipped]
```

This changes report visibility, not which tests execute. Restore full reporting after troubleshooting. Older workshop examples use a different report-filter variable; use the one above for this lab.

## Restore the Day 0 baseline

Before continuing to [AVD Day 2 operations](../day2.md), remove the VLAN 30 SVI you added, remove the `logging_settings` block, and remove only the exercise logging and spine-health entries from your user catalogs. Keep the original reachability tests. Restore any validation filters you changed.

```bash
make build-site-1 build-site-2
make deploy-site-1 deploy-site-2
make validate-site-1
make validate-site-2
```

Alternatively, `make validation-ready` reinstalls the checkpoint inputs and deploys them again. It preserves additional custom catalog files, so remove the exercise tests from those files before using that shortcut to return to the baseline.

You have now practiced standalone ANTA tests, role-based targeting, generated tests, custom catalogs, and validation before and after a change. Continue to [AVD Day 2 operations](../day2.md) or return to the [workshop menu](../README.md).
