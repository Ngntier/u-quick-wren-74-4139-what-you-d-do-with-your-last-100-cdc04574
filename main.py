"""Write the entrant's last-$100 line to entry.txt.

The line is a fixed, hand-written sentence (no randomness, no network),
so every run produces byte-identical output.
"""

import os
import re
import sys

# The line itself: one sentence, what the last $100 buys and why.
LAST_HUNDRED_LINE = (
    "I'd spend my last $100 on a pot of chicken soup, fresh bread, and a "
    "bottle of wine, and cook dinner for the six friends who fed me when I "
    "had nothing \u2014 because the last $100 should taste like the people "
    "who kept me alive."
)

MAX_CHARS = 280


def entry_text() -> str:
    """Return the validated line, ending with a single newline."""
    line = LAST_HUNDRED_LINE.strip()
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", line):
        raise ValueError("entry contains control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    return line + "\n"


def destination() -> str:
    """Resolve the output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    out_dir = destination()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
