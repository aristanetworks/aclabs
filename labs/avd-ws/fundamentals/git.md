# Getting started with Git

![Git Logo Light](../assets/git_logo_lightbg.png#only-light)

## Introduction

In this section, we will explore a brief introduction of Git. We will cover the installation and basic commands used with Git. Git is the most commonly used version control system. Git tracks changes to files allowing you to revert to specific versions. File changes are tracked by storing snapshots (commits) of the files over time. In the image below, the content of files A, B, and C change over time. Git allows you to roll back to any previous commit.

![Git Snapshots](../assets/git_snapshots.png)

Git makes collaboration effortless by allowing multiple people to merge their changes into one source. Whether you work solo or as part of a team, Git will be useful for you.

Basic Git commands we will be working with:

- git config
- git status
- git init
- git add
- git commit
- git log
- git branch
- git clone
- git merge
- git switch
- git diff
- git restore

## Installation & Setup

### Installation

> Git has been pre-installed in your Lab environment. If you need to install and configure Git on another system, follow the instructions at the links below.

Download Git - [https://git-scm.com/downloads](https://git-scm.com/downloads)

Configuration - [https://git-scm.com/book/en/v2/Getting-Started-Installing-Git](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git)

### Setup

When setting up Git for the first time, you must configure your Identity with a name and email address. This is used to add your signature to commits. Additionally, set the default branch name to `main`.

Run the following commands from the Terminal in your ATD Lab Programmability IDE.

Set your name:

``` bash
git config --global user.name "FirstName LastName"
```

Set your email address:

```bash
git config --global user.email "name@example.com"
```

Set default branch name to `main`:

```bash
git config --global init.defaultbranch main
```

#### Programmability IDE (VS Code)

![Programmability IDE](../assets/git_programmability_ide.png)

Verify your configuration:

``` bash
git config --global --list
```

> Press `q` to quit viewing the log.


## Git

### Git - Command Line Basics

#### Initialize the Directory as a Git Repository

Next, we initialize the `samplefiles` directory as a repository.

``` bash
cd fundamentals/samplefiles
git init
```

Notice your CLI prompt changed.

The directory is now initialized as a Git repository, and the following hidden sub-directory `.git/` was created. It holds version control information for your repository.

**Congratulations!!!** You have created your first repository.

#### Git Repository Status

Check the current status of your repo.

``` bash
git status
```

Since this is a brand new repo, you should see output similar to the following, indicating there are untracked files.

``` bash
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        leaf1.cfg
        leaf2.cfg
        leaf3.cfg
        leaf4.cfg
        spine1.cfg
        spine2.cfg

nothing added to commit but untracked files present (use "git add" to track)
```

### Stage Your Changes

When you want to track files, you first need to stage them. The above output gives you a clue about the command needed to stage the changes. You can specify individual files or add all files with a wildcard period `.`

To stage all file changes:

``` bash
git add .
```

Then recheck the status to see what is staged and ready to be committed.

``` bash
git status
```

Output:

``` bash
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   leaf1.cfg
        new file:   leaf2.cfg
        new file:   leaf3.cfg
        new file:   leaf4.cfg
        new file:   spine1.cfg
        new file:   spine2.cfg
```

All the files are staged and ready to be committed to the `main` branch.

### Commit Your Changes

Now you can commit your staged changes with a comment:

> Use a comment reflecting the changes made so you can reference this commit in the future. Commit messages will show up in the log.

``` bash
git commit -m "Initial Commit"
```

Output:

``` bash
[main (root-commit) 45eeb6d] Initial Commit
 6 files changed, 832 insertions(+)
 create mode 100644 leaf1.cfg
 create mode 100644 leaf2.cfg
 create mode 100644 leaf3.cfg
 create mode 100644 leaf4.cfg
 create mode 100644 spine1.cfg
 create mode 100644 spine2.cfg
```

Now these files are committed to your local repository.

Check the status one more time.

``` bash
On branch main
nothing to commit, working tree clean
```

You have successfully stamped history in your repo. Check the log to see what is there.

``` bash
git log
```

> Press `q` to quit viewing the log.

### Create a Branch

Creating a branch allows you to make a new copy of your files without affecting the files in the `main` branch. For example, if you wanted to update the hostnames on your switches, you might create a new branch called `update-hostnames`.

![Branch](../assets/git_branch.png)

Verify the current branch:

``` bash
git branch
```

Create a new branch:

``` bash
git branch update-hostnames
```

Switch to this new branch:

``` bash
git switch update-hostnames
```

Using the IDE, open each switch config file and update the hostname by removing the prefix `s1-`. Changes are auto-saved.

**Example: spine1.cfg** - change hostname from `s1-spine1` to `spine1`.

Let's verify the changes (diffs) we are about to commit to ensure they are correct.

``` bash
git diff
```

Stage and commit the changes to the new branch `update-hostnames`.

``` bash
git add .
git commit -m "updated hostname on each switch"
```

### Merge Branch

Now that we are satisfied with our hostname changes, we can merge the `update-hostnames` branch into `main`.

![Merge](../assets/git_branch_merge.png)

First, switch back to the `main` branch and notice the hostnames return to the original name. Why did that happen? Remember, we never modified the original copy `main` branch. This is a different version of the file. Once we merge the `update-hostnames` branch into `main`, both copies will be identical.

``` bash
git switch main
```

Execute the merge operation:

``` bash
git merge update-hostnames
```

Verify the updated hostnames in each file.

Now that your changes are merged, you can safely delete the `update-hostnames` branch.

``` bash
git branch -d update-hostnames
```

Continue to [VS Code](vscode.md).
