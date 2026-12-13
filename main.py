#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late — entry writer.

Angle: a street witness who stopped for a sidewalk argument and stayed
only because the inanimate opponent was winning it. The excuse is
specific (a named street object, a clear scene), absurd (the object
cannot argue, yet somehow prevails), and deadpan (reported flatly, as
if watching were the only reasonable choice).

The program is deterministic and stdlib-only: every run writes the
exact same single UTF-8 line, terminated by one newline, to
/output/entry.txt, creating /output first if it does not exist.
"""

import os

# The entry line. Kept as one constant so the output can never drift
# between runs; the gate allows 1-200 characters on a single line.
LINE = (
    "Sorry I'm late; a man was arguing with a parking meter "
    "on the sidewalk, and I stayed because the meter was winning."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry() -> None:
    """Write LINE plus a trailing newline to /output/entry.txt."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
