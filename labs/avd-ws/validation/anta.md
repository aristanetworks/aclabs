# ANTA inventories, catalogs, and NRFU

Run commands in this guide from the workshop root. ANTA connects to EOS eAPI to compare observed device state with the expectations in a test catalog. NRFU means **Network Ready For Use**.

## Review your inventories

If you have not generated them yet:

```bash
make anta-inv-site-1 anta-inv-site-2
```

Open `sites/site_1/anta_inventory.yml`. There should be eight devices: two spines, four leafs, and two borders. Site 2 should also contain eight devices. Cores and hosts are preconfigured and are outside these fabric inventories.

The Make targets use the upstream conversion command:

```bash
anta get from-ansible \
  --ansible-inventory sites/site_1/inventory.yml \
  --ansible-group SITE1_FABRIC \
  --output sites/site_1/anta_inventory.yml \
  --overwrite
```

Each source inventory host has an explicit `ansible_host` management address. ANTA's converter reads that YAML directly; it does not derive addresses from the AVD node model or resolve Ansible group variables.

## Run your first tests

Set the CLI credentials in the current terminal:

```bash
export ANTA_USERNAME="${LABUSERNAME:-arista}"
export ANTA_PASSWORD="${LABPASSPHRASE:-arista}"
```

Open [tests/all.yml](tests/all.yml). This is the NET_TESTING starter catalog, which checks uptime, cooling, and the TerminAttr version. Run it against both sites:

```bash
make anta-site-1
make anta-site-2
```

The equivalent Site 1 command is:

```bash
anta nrfu -i sites/site_1/anta_inventory.yml -c validation/tests/all.yml table
```

Read the result and message for each test:

| Result | Interpretation |
| --- | --- |
| `success` | The observed result matched the test inputs. |
| `failure` | The device responded, but its state did not match the expected value. |
| `error` | The test could not complete; inspect connectivity, authentication, command support, and the error message. |
| `skipped` | The check did not run, for example a physical fan check on cEOS. |

`VerifyUptime` requires 600 seconds. On a fresh lab, wait for that threshold or intentionally change the requirement and explain why. For `VerifyTerminAttrVersion`, inspect the detected version in the result and decide which version this workshop should allow. Update the `versions` list to the actual accepted version, then rerun. The upstream catalog's `v1.32.0` is a teaching example, not the version required by this cEOS image.

Explore output options:

```bash
anta nrfu -i sites/site_1/anta_inventory.yml -c validation/tests/all.yml --hide skipped table
anta nrfu -i sites/site_1/anta_inventory.yml -c validation/tests/all.yml table --group-by device
mkdir -p validation/reports
anta nrfu -i sites/site_1/anta_inventory.yml -c validation/tests/all.yml md-report --md-output validation/reports/site_1.md
```

A failing run can return a nonzero exit code. Review its output before continuing. Re-run Site 2 separately if the first `make` target stops on a failed test.

## Add a routing test

Append this new category to `validation/tests/all.yml`:

```yaml
anta.tests.routing:
  generic:
    - VerifyRoutingProtocolModel:
        model: multi-agent
```

Run the catalog again against both sites. This checks the configured routing protocol model. Next, add `bgp` under the **same** `anta.tests.routing` key:

```yaml
  bgp:
    - VerifyBGPPeerCount:
        address_families:
          - afi: evpn
            num_peers: 2
          - afi: ipv4
            safi: unicast
            vrf: OVERLAY
            num_peers: 1
          - afi: ipv4
            safi: unicast
            vrf: default
            num_peers: 3
```

These counts describe the access leafs. Run the tests again. Why do the spines and borders fail? Inspect their BGP state:

```text
show ip bgp summary
show ip bgp summary vrf OVERLAY
show bgp evpn summary
```

A test can fail because its expectations are wrong for a device's role. The spines have no `OVERLAY` VRF. The borders also have DCI and remote EVPN gateway peers.

## Tag devices and tests

Add a role tag to **every** host in both ANTA inventories:

```yaml
anta_inventory:
  hosts:
    - host: 192.168.0.10
      name: s1-spine1
      tags: [spine]
    - host: 192.168.0.12
      name: s1-leaf1
      tags: [leaf]
    - host: 192.168.0.100
      name: s1-brdr1
      tags: [border]
```

This is an excerpt: keep all eight hosts per site. Assign `spine` to both spines, `leaf` to leaf1–leaf4, and `border` to both borders.

In the catalog, add a filter to your leaf peer-count test:

```yaml
        filters:
          tags: [leaf]
```

Add separate peer-count tests for spines and borders with the appropriate filters. The completed Day 0 fabric has these established peer counts:

| Role | IPv4/default | IPv4/OVERLAY | EVPN |
| --- | --- | --- | --- |
| Access leaf | 3: two spines and its MLAG peer | 1: MLAG peer | 2: spines |
| Spine | 6: all local leafs and borders | No VRF | 6: all local leafs and borders |
| Border | 4: two spines, MLAG peer, and DCI peer | 1: MLAG peer | 3: two spines and the remote border |

Compare your work with [tests/role-checks.yml](tests/role-checks.yml), which contains the completed routing tests. Run that catalog independently:

```bash
make anta-site-1 ANTA_CATALOG=validation/tests/role-checks.yml
make anta-site-2 ANTA_CATALOG=validation/tests/role-checks.yml
```

Confirm that the peer-count tests actually appear for all device roles. Missing or misspelled tags can leave intended tests unselected. Regenerating an inventory overwrites the tags you added.

For cross-site forwarding verification, perform the [host-to-host pings](../day0.md#final-fabric-test). A BGP peer-count check alone does not test forwarding.

Continue to [AVD-generated validation](avd.md). See the [ANTA documentation](https://anta.arista.com/stable/) for more tests and instructions for writing custom Python tests.
