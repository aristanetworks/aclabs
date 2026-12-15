# ANTA validation workshop

Validate the shared dual-DC fabric with Arista Network Test Automation (ANTA), then use AVD to generate device-specific test catalogs from your intended configuration.

This workshop adapts [NET_TESTING](https://github.com/aristanetworks/ci-workshops-avd/tree/main/labs/NET_TESTING) and the [ATD 2026.3.0 validation guides](https://github.com/aristanetworks/atd-docs/tree/main/2026.3.0/docs/automation/validation) for the existing Containerlab environment and AVD 6.4.0.

## Prepare the validation starting point

Validation is the final workshop, after [AVD Day 0](../day0.md) and [AVD Day 2](../day2.md). To give everyone the same starting point, restore the completed Day 0 state before beginning. You can also use this command to skip directly to validation in a fresh lab.

Open the [workshop lab](../README.md#open-the-lab) and wait for its devices to start. From the workshop root, run:

```bash
make validation-ready
```

This replaces the current AVD inputs and inventories with the completed dual-DC Day 0 checkpoint, builds and deploys both sites, and generates the ANTA inventories. The reset replaces the Day 2 changes without creating backups. See the [preparation details](../README.md#prepare-for-validation) for the individual steps.

Continue to [Run your first tests](anta.md#run-your-first-tests).

## Workshop sequence

| Guide | What you will practice |
| --- | --- |
| [ANTA inventories, catalogs, and NRFU](anta.md) | Run tests, interpret success/failure/error/skipped results, add tests, and target device roles with tags. |
| [AVD-generated validation](avd.md) | Generate tests from the intended configuration, diagnose a topology mismatch, validate a VLAN change, and add custom logging and spine health tests. |

A newly deployed lab can fail an uptime threshold or have unsettled BGP sessions. Hardware tests may skip on cEOS. Review each result and its message; an empty inventory or a skipped test does not prove the network is healthy.

The guides explicitly introduce and repair faults during the troubleshooting exercises. The shortcut starts with the correct Day 0 inputs.

After completing validation, you have finished the full workshop. Return to the [workshop menu](../README.md) to revisit a topic.
