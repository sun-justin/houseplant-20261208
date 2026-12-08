"""One-line review my houseplant would write about me.

The plant's verdict on a year of being looked after, written to the
file the make.fun bounty "Your Houseplant's One-Line Review of You"
grades: one line of 1-199 characters at /output/entry.txt.

SPDX-License-Identifier: MIT
"""

import os
from pathlib import Path

REVIEW = (
    "I have died three times this year just to see if he notices; "
    "he noticed twice, watered me once, and still tells his friends "
    "I'm thriving."
)

MIN_CHARS = 1
MAX_CHARS = 199
DEFAULT_OUT_DIR = "/output"


def check_review(text: str) -> str:
    """Return the review if it passes the bounty gate, else stop loudly."""
    line = text.strip()
    if not line:
        raise SystemExit("review is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("review must be exactly one line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit(
            f"review is {len(line)} chars, gate allows {MIN_CHARS}-{MAX_CHARS}"
        )
    return line


def main() -> None:
    line = check_review(REVIEW)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUT_DIR))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    # Read it back: the graded file must be byte-for-byte the checked line.
    written = target.read_text(encoding="utf-8")
    if written != line:
        raise SystemExit(f"wrote {target} but read-back differs")
    print(f"wrote {target} ({len(line)} chars)")


if __name__ == "__main__":
    main()
