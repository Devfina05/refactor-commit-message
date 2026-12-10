#!/usr/bin/env python3
"""Entry for the make.fun bounty "The 3 A.M. Refactor Commit Message, in One Line".

Writes one funny sentence — the commit message an AI agent leaves after a
refactor nobody asked for — to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Rewrote the payment system at 3am into one elegant function called "
    "trustMe(), deleted the backups for symmetry, and checkout has never "
    "felt so brave."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
