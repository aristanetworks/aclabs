# ANTA validation workshop

Validate the shared dual-DC fabric with Arista Network Test Automation (ANTA), then use AVD to generate device-specific test catalogs from your intended configuration.

This workshop adapts [NET_TESTING](https://github.com/aristanetworks/ci-workshops-avd/tree/main/labs/NET_TESTING) and the [ATD 2026.3.0 validation guides](https://github.com/aristanetworks/atd-docs/tree/main/2026.3.0/docs/automation/validation) for the existing Containerlab environment and AVD 6.4.0.

## Start with validation

Open the [workshop lab](../README.md#open-the-lab) and wait for its devices to start. From the workshop root, run:

```bash
make validation-ready
```

This backs up the current AVD inputs and installs, builds, and deploys the completed dual-DC Day 0 checkpoint. It also generates the ANTA inventories. It stops before the AVD Day 2 exercises. See the [shortcut details](../README.md#skip-directly-to-validation) for individual preparation steps and backup information.

Continue to [Run your first tests](anta.md#run-your-first-tests).

## Continue from AVD Day 0

Keep the fabric you just deployed. From the workshop root, create your ANTA inventories:

```bash
make anta-inv-site-1 anta-inv-site-2
```

Proceed to the [ANTA guide](anta.md). You can repeat these commands to regenerate an inventory, but they replace any tags you added to that file.

## Workshop sequence

| Guide | What you will practice |
| --- | --- |
| [ANTA inventories, catalogs, and NRFU](anta.md) | Run tests, interpret success/failure/error/skipped results, add tests, and target device roles with tags. |
| [AVD-generated validation](avd.md) | Generate tests from the intended configuration, diagnose a topology mismatch, validate a VLAN change, and add custom logging and spine health tests. |

A newly deployed lab can fail an uptime threshold or have unsettled BGP sessions. Hardware tests may skip on cEOS. Review each result and its message; an empty inventory or a skipped test does not prove the network is healthy.

The guides explicitly introduce and repair faults during the troubleshooting exercises. The shortcut starts with the correct Day 0 inputs.

After completing validation, return to [AVD Day 2 operations](../day2.md). Remove the validation exercise VLAN and custom logging settings as directed in the [cleanup steps](avd.md#restore-the-day-0-baseline) if you want the Day 2 examples to start from their original baseline.
