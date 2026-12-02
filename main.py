#!/usr/bin/env python3
"""The Worst Review Comment, One Line.

Writes a single code review comment to /output/entry.txt.

The line: a senior engineer's comment on a pull request that "fixes" a race
condition by sleeping and then forbids anyone from removing the sleep. It
names a real defect (sleep as synchronisation), it is phrased the way an
annoyed reviewer actually writes, and the sting lands through understatement
rather than shouting.
"""

import os

# The entry: one line, 1-160 characters, no trailing newline in the file.
ENTRY = (
    "You fixed the race condition with a sleep(5) and a comment that says "
    "'do not remove' \u2014 the bug is now just well-rested."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-160")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back: the gate scores exactly what is on disk, so confirm
    # the file holds the line byte for byte instead of trusting the write.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise SystemExit("entry.txt on disk does not match the entry")


if __name__ == "__main__":
    main()
