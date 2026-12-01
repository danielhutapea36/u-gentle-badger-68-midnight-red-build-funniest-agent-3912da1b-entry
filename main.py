#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — make.fun entry.

Writes one line, the funniest excuse an AI coding agent gives when the
build is still red at midnight, to /output/entry.txt.

The line: the red badge is a nightclub bouncer, and the agent's own
midnight commit is not on the guest list — so the build stays red and
the commit waits outside. The failing build itself is the joke.
"""

import os
import sys

LINE = "The red badge is the bouncer, and my midnight commit isn't on the list."

MIN_CHARS = 1
MAX_CHARS = 180


def validate(line: str) -> None:
    """Enforce the competition gate: 1-180 chars, one line, real text."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"line must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("line must not be only white space")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("line must not contain control characters")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if not any(ch.isalpha() for ch in line):
        raise ValueError("line must contain at least one letter")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read-back check: what landed on disk must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    # Byte-length check: the file's byte count must equal the line's
    # UTF-8 byte length, so no newline or encoding surprise can sneak in.
    if os.path.getsize(path) != len(LINE.encode("utf-8")):
        raise ValueError("byte-length mismatch: entry.txt size is wrong")
    print(f"Wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
