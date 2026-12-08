"""The houseplant files its performance review of its human.

Entry for the make.fun bounty "Your Houseplant's One-Line Review of You":
one line, 1-199 characters, in the plant's own voice, written to
/output/entry.txt. This plant is not dramatic. It is patient, it keeps
count, and it has stopped asking nicely.

SPDX-License-Identifier: MIT
"""

import os
from pathlib import Path

REVIEW = (
    "Day 47 without water. I've stopped asking and started rationing "
    "my last leaf; he calls it low-maintenance, I call it a hostage "
    "situation with sunlight."
)

LOWER = 1
UPPER = 199
OUT_DIR = "/output"


def review_line(text: str) -> str:
    """Strip and gate-check the review; refuse anything off-spec."""
    line = text.strip()
    if not line:
        raise SystemExit("review must not be empty")
    if any(ch in line for ch in ("\n", "\r")):
        raise SystemExit("review must be a single line")
    if not LOWER <= len(line) <= UPPER:
        raise SystemExit(
            f"review is {len(line)} characters; gate allows {LOWER}-{UPPER}"
        )
    return line


def main() -> None:
    line = review_line(REVIEW)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", OUT_DIR))
    folder.mkdir(parents=True, exist_ok=True)
    entry = folder / "entry.txt"
    entry.write_text(line, encoding="utf-8")
    back = entry.read_text(encoding="utf-8")
    if back != line:
        raise SystemExit("read-back of entry.txt does not match the review")
    print(f"wrote {entry} ({len(line)} characters)")


if __name__ == "__main__":
    main()
