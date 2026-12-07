#!/usr/bin/env python3
"""Hot Take entry for make.fun competition u-pucuys-hot-take-adf310bb.

Variant 6. Writes one unhedged sentence stating a controversial but true
take on AI coding agents to /output/entry.txt.

The take targets a specific real-work property of coding agents: they
have no persistent memory between sessions, so the same engineer has to
correct the same mistake again and again. A human junior learns from a
correction and stops repeating it; an agent starts every session fresh
and repeats the error as if the correction never happened. That is the
controversy and the truth at once: the tool that never sleeps also never
learns, so the senior's job quietly becomes re-teaching the same lesson
forever.

Contract: Python 3.13, standard library only, fully deterministic, no
network access, no randomness, no arguments. The output is one line of
1 to 199 characters followed by a newline. The output path defaults to
/output/entry.txt and can be overridden for local testing with the
ENTRY_OUTPUT environment variable.
"""

from __future__ import annotations

import os
import sys

# The entry, kept as one literal sentence split across two source lines
# only so no line gets long. The joined text is exactly 138 characters.
ENTRY = (
    "A coding agent is a junior developer who never learns: "
    "it makes the same mistake in every session because it "
    "forgets everything overnight."
)

MAX_CHARS = 199


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"entry is {len(text)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
