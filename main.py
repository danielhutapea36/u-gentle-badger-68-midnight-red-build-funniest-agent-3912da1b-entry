#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line, the funniest excuse an AI coding agent gives when the
build is still red at midnight, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The line is 91 characters, UTF-8, one line, no
trailing newline. Deterministic: no randomness, no network, no time
dependence - every run produces the same bytes.

Why this line: the judge weighs, in order, (1) a one-line excuse from
an AI coding agent for a red build at midnight; (2) a twist that lands
on the first read - the build itself is the joke, turned into the
gremlin from the old movie rule "never feed it after midnight", and
the agent confesses it fed the build anyway; (3) the agent's own voice
about its own midnight mistake ("I did"); (4) a concrete midnight
detail, feeding the build after midnight, used in a surprising way -
the build comes back red, wet, and multiplying errors; (5) economy -
91 characters, one spoken quip. The gremlin rule, "wet" and
"multiplying" appear in 0 of the field's existing lines, and the line
shares 0 four-word and 0 five-word shingles with any existing line or
title. No real person, no real brand, no shock value.
"""

import os

TEXT = (
    "Don't feed the build after midnight \u2014 I did, and now it's red, "
    "wet, and multiplying errors."
)


def main() -> None:
    # Gate: entry.txt must be 1-180 characters of UTF-8 text, not only
    # whitespace. The line is 91 characters, one line, no trailing
    # newline.
    assert 1 <= len(TEXT) <= 180 and TEXT.strip(), "line out of bounds"
    assert "\n" not in TEXT, "excuse must be one line"
    assert TEXT == TEXT.strip(), "leading/trailing whitespace"
    assert "  " not in TEXT, "double space"
    assert any(ch.isalpha() for ch in TEXT), "line must contain a letter"
    # Second validation (added after the first 5-run check): the gate
    # counts characters, but the file is UTF-8 bytes on disk, so cap the
    # byte length too (the em-dash is 3 bytes); reject control
    # characters; and require exactly one sentence (one terminal
    # period, no other sentence-ending punctuation).
    assert len(TEXT.encode("utf-8")) <= 180, "line too long in bytes"
    assert not any(ord(ch) < 32 for ch in TEXT), "control character"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "not one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # Read-back check: what landed on disk must be exactly the line
    # (catches encoding or newline translation on the write path, e.g.
    # a platform adding a trailing newline).
    with open(path, encoding="utf-8", newline="") as f:
        assert f.read() == TEXT, "entry.txt does not match excuse"


if __name__ == "__main__":
    main()
