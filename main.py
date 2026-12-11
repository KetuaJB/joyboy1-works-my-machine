#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes one funny, specific excuse — the line right after "it works on
my machine" when it clearly does not work anywhere else — to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The excuse names the exact thing that differed (an undocumented
DEBUG_MODE=true env var set on the author's laptop since March), the
exact hour it broke (3 p.m.), and the exact person watching (the CEO),
in the agent's own voice.
"""

import os

ENTRY = (
    "It works on my machine — because my laptop still has the "
    "undocumented DEBUG_MODE=true set since March, and the demo "
    "died at 3 p.m. in front of the CEO."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
