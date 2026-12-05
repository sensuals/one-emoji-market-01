#!/usr/bin/env python3
"""One Emoji for the Market Today entry.

Writes exactly one emoji to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). The emoji is chosen by
pairwise judging against the live rival field for Sunday
6 December 2026: bitcoin under $50k after a $3.6B liquidation
cascade, with a quantum-cryptography scare as the named driver
of the selloff. See STATUS.md and DUELS.md in the build work
directory for the duel record and duplicate check.

Pure Python standard library. No network, no files read, no
input: the same bytes are written on every run, with no
trailing newline.
"""

import os
import unicodedata

# Provisional pick, pending the judge duels and the live
# duplicate check: the padlock came off today. A federal
# warning that frontier AI has cracked math with implications
# for cryptographic systems sent bitcoin under $50k and
# liquidated $3.6B of leveraged longs; the market's read is
# that the lock itself is broken. This line is revised once
# the duels and the fresh rival corpus lock the final emoji.
EMOJI = "\U0001F513"


def check_gate(text):
    # House gate: UTF-8 text of 1 to 280 characters, not only
    # white space. Contest literal: exactly one emoji, nothing
    # else. One codepoint, no joiners, no modifiers, no newline.
    assert 1 <= len(text) <= 280, "entry outside 1-280 gate"
    assert text.strip(), "entry is only white space"
    assert len(text) == 1, "entry must be one codepoint"
    assert "\n" not in text, "entry must not carry a newline"
    assert unicodedata.category(text) == "So", "entry must be a symbol"
    text.encode("utf-8")


def main():
    check_gate(EMOJI)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
