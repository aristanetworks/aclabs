# Git

Git records changes to files as commits. A branch lets you develop a change separately; a merge brings that change back into another branch. We will practice with the supplied switch configurations.

## Create an exercise repository

From the workshop root, enter the sample directory. Create the exercise repository here so the commands below operate on these sample files.

```bash
cd fundamentals/samplefiles
git init -b main
git config user.name "FirstName LastName"
git config user.email "name@example.com"
git status
git add .
git commit -m "Record baseline switch configurations"
```

Inspect the files in VS Code. Add a description or comment to `leaf1.cfg`, save it, and compare your working copy with the last commit:

```bash
git diff
git status
git add leaf1.cfg
git diff --staged
git commit -m "Describe a leaf interface"
git log --oneline
```

The working copy contains your current edits. `git add` stages the version you want to record, and `git commit` saves the staged changes.

## Work on a branch

```bash
git switch -c add-vlan-40
```

Add these lines to the sample `leaf1.cfg`:

```text
vlan 40
   name Forty
```

```bash
git diff
git add leaf1.cfg
git commit -m "Add VLAN 40 to the sample configuration"
git switch main
git diff main..add-vlan-40
git merge add-vlan-40
git branch -d add-vlan-40
```

Check that VLAN 40 is present after the merge. No switch configuration has been deployed by these Git commands.

## Optional: collaborate through GitHub

The upstream workshop also practices forking, cloning, pushing a branch, and opening a pull request. To do that exercise, fork [ci-workshops-avd](https://github.com/aristanetworks/ci-workshops-avd) into your own account, clone your fork into a separate directory, and create an `add-vlan-40` branch. Add VLAN 40 to `labs/L3LS_EVPN/sites/site_1/group_vars/SITE1_NETWORK_SERVICES.yml`, commit it, push that branch to your fork, and open a pull request there. Review the diff before merging.

The included [Site 1 service-model answer](yaml/answers/SITE1_NETWORK_SERVICES.yml) introduces the AVD service data used in the YAML workshop. The [upstream Git guide](https://github.com/aristanetworks/atd-docs/blob/main/2026.3.0/docs/automation/fundamentals/git.md) covers the GitHub workflow in detail.

Return to the workshop root:

```bash
cd ../..
```

Continue to [VS Code](vscode.md).
