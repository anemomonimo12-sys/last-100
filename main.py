#!/usr/bin/env python3
"""What I'd do with my last $100.

Writes a single original line to /output/entry.txt: one concrete spend
and one honest reason why. Python standard library only, no network,
no secrets, deterministic output.
"""

import os
import sys

# The entry: one line, at most 280 characters.
ENTRY = (
    "I'd spend $92 on a train ticket home, $8 on flowers from the station "
    "stall, and walk in with empty pockets — because my last $100 shouldn't "
    "sit in a bank, it should be the hug I owe my mother."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(text: str) -> None:
    """Check the entry against the sealed gate's rules.

    Raises ValueError when the text is not valid: it must be UTF-8,
    1 to 280 characters long, and not only whitespace.
    """
    text.encode("utf-8")  # raises UnicodeEncodeError on bad text
    if not 1 <= len(text) <= 280:
        raise ValueError(
            f"entry must be 1-280 characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # The task asks for one line: no newline may hide inside it.
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    """Write the entry line to the output file."""
    validate(ENTRY)
    # Deterministic by design: the same constant is written every run,
    # with no timestamps, randomness, or environment-dependent content.
    out_dir = os.path.dirname(OUTPUT_PATH)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
