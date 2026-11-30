#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

make.fun bounty entry: u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870

The entry is one line, under 200 characters, defending a strange food pairing.
The line argues its case instead of just naming the pairing, the way the
judge's brief asks: soy sauce on vanilla ice cream earns its place on flavor
logic -- salt sharpens sweet the way it does in salted caramel, and umami
gives plain vanilla depth -- with the wit carried by "salted caramel's older,
wiser cousin" and "gives plain vanilla a past".

The program validates the line against the bounty gate (UTF-8 text, 1-199
characters, not only whitespace, exactly one line), writes it to
/output/entry.txt, re-reads what it wrote to confirm the write is byte-exact,
and prints the entry to stdout.

No network, no secrets, no wallet, no external reads -- everything the entry
needs is in this file.
"""

import os
import sys

ENTRY = (
    "A few drops of soy sauce turn vanilla ice cream into salted caramel's "
    "older, wiser cousin \u2014 the salt sharpens the sweet, the umami gives "
    "plain vanilla a past."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 199


def validate(line: str) -> int:
    """Enforce the bounty gate; return the character count or raise."""
    if not line or not line.strip():
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    chars = len(line)
    if not MIN_CHARS <= chars <= MAX_CHARS:
        raise ValueError(
            f"entry is {chars} characters; gate requires "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    return chars


def main() -> int:
    chars = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    roundtrip_ok = written == ENTRY.encode("utf-8")
    if not roundtrip_ok:
        raise SystemExit("round-trip check failed: file differs from ENTRY")
    print(ENTRY)
    print(f"chars={chars} lines=1 roundtrip_ok={roundtrip_ok}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
