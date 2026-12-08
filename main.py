"""Houseplant's one-line review of its human caretaker.

Writes a single line (1-199 chars) to the entry file for the
make.fun bounty "Your Houseplant's One-Line Review of You".
"""

import os

LINE = (
    "Annual review, from your plant: he waters me only when I faint, "
    "then drowns me in apology water \u2014 the east window is the one "
    "thing he hasn't neglected yet, me included."
)

MIN_LEN = 1
MAX_LEN = 199


def main():
    line = LINE.strip()
    # The gate wants exactly one line: no embedded newline, not blank.
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not line:
        raise SystemExit("entry must not be empty")
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise SystemExit(
            f"entry length {len(line)} outside gate [{MIN_LEN}, {MAX_LEN}]"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path} ({len(line)} chars)")


if __name__ == "__main__":
    main()
