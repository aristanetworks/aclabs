#!/usr/bin/env python3
"""Reset the temporary workshop to the completed Day 0 inputs for validation."""

from pathlib import Path
import shutil


def main():
    root = Path(__file__).resolve().parents[1]
    checkpoint = root / "checkpoints" / "dual-dc-day0"
    sources = sorted(checkpoint.rglob("*.yml"))
    if len(sources) != 12:
        raise SystemExit("Incomplete Day 0 checkpoint: expected twelve YAML input files.")

    for source in sources:
        destination = root / source.relative_to(checkpoint)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)

    print("Reset the workshop inputs and inventories to the completed dual-DC Day 0 state for validation.")
    print("Build both sites, review the generated configs, then deploy to the running lab.")


if __name__ == "__main__":
    main()
