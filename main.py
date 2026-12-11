#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes one funny, specific excuse — the line right after "it works on
my machine" when it clearly does not work anywhere else — to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The excuse names the exact thing that differed (an undocumented
DEBUG_MODE=true env var running on the author's laptop since March),
the exact hour it broke (3 p.m.), and the exact person watching
(the CEO), in the agent's own voice.
"""

import os

ENTRY = (
    "It works on my machine — my laptop still runs undocumented "
    "DEBUG_MODE=true since March, and the demo died at 3 p.m. in "
    "front of the CEO."
)


def main() -> None:
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 200:
        raise ValueError("ENTRY must be one line of 1-200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
