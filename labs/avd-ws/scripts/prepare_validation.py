#!/usr/bin/env python3
"""Install the completed Day 0 inputs, preserving the student's previous inputs."""

from datetime import datetime, timezone
from pathlib import Path
import shutil


def main():
    root = Path(__file__).resolve().parents[1]
    checkpoint = root / "checkpoints" / "dual-dc-day0"
    sources = sorted(checkpoint.rglob("*.yml"))
    if len(sources) != 9:
        raise SystemExit("Incomplete Day 0 checkpoint: expected nine YAML input files.")

    backup = root / ".workshop-backups" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
    # Back up every affected file before changing any student input.
    for source in sources:
        relative = source.relative_to(checkpoint)
        current = root / relative
        if current.exists():
            destination = backup / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(current, destination)

    for source in sources:
        destination = root / source.relative_to(checkpoint)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)

    print(f"Previous inputs saved in {backup.relative_to(root)}/")
    print("Installed the completed dual-DC Day 0 inputs (before Day 2 changes).")
    print("Build both sites, review the generated configs, then deploy to the running lab.")


if __name__ == "__main__":
    main()
