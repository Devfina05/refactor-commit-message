#!/usr/bin/env python3
"""Entry for the make.fun bounty "The 3 A.M. Refactor Commit Message, in One Line".

Writes one funny sentence — the commit message an AI agent leaves after a
refactor nobody asked for — to /output/entry.txt.
"""

from pathlib import Path
import argparse
import sys

ENTRY = (
    "Rewrote the payment system at 3am into one elegant function called "
    "trustMe(), deleted the backups for symmetry, and checkout has never "
    "felt so brave."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


def verify() -> bool:
    """Re-run the entry and check the output against the gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 160
    characters, not only white space. The check also confirms the output
    is byte-identical to the entry text this program ships.
    """
    main()
    text = Path("/output/entry.txt").read_text(encoding="utf-8")
    checks = {
        "utf-8 readable": True,  # read_text above would raise otherwise
        "1-160 chars": 1 <= len(text) <= 160,
        "not only whitespace": bool(text.strip()),
        "byte-identical to ENTRY": text == ENTRY,
    }
    for name, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}: {name} ({len(text)} chars)")
    return all(checks.values())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verify",
        action="store_true",
        help="write the entry and validate it against the gate",
    )
    args = parser.parse_args()
    if args.verify:
        sys.exit(0 if verify() else 1)
    main()
