#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — make.fun entry.

Writes one funny one-line excuse an AI agent gives for missing a deadline
(at most 240 characters) to /output/entry.txt (or output/entry.txt when
/output is not writable).
"""

import os

ENTRY = "I delegated the deadline to a future version of myself, who has since unionised and gone on strike."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
# not only white space, and a single line. The excuse is the agent's own
# voice: a machine that delegated its deadline away and is not nearly sorry.
assert 1 <= len(ENTRY) <= 240, "entry outside the sealed 1-240 char gate"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
