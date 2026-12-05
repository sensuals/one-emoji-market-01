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

# Revision after the first judge duels and the live rival
# snapshot: the unlocked padlock is out (four rival copies
# arrived first, and an identical later emoji is excluded).
# The working champion is the broken chain: a federal warning
# that frontier AI has cracked math with implications for
# cryptographic systems sent bitcoin under $50k and liquidated
# $3.6B of leveraged longs, so the chain broke twice at once,
# the security story and the price. Three judges put it first
# or second on merit and it held zero copies in the 565-entry
# snapshot. Final lock still waits on the last duel round and
# a fresh duplicate recheck right before submit.
EMOJI = "⛓️‍💥"


def grapheme_clusters(text):
    # Extended grapheme clusters, emoji-relevant subset: a new
    # cluster starts at each codepoint unless it joins the
    # previous one (ZWJ sequence, variation selector, skin
    # tone modifier, combining mark).
    clusters = 0
    prev = ""
    for ch in text:
        joins = (
            ch == "\u200d"
            or prev == "\u200d"
            or ch == "\ufe0f"
            or "\U0001f3fb" <= ch <= "\U0001f3ff"
            or unicodedata.category(ch) in ("Mn", "Me")
        )
        if not joins:
            clusters += 1
        prev = ch
    return clusters


def check_gate(text):
    # House gate: UTF-8 text of 1 to 280 characters, not only
    # white space. Contest literal: exactly one emoji, nothing
    # else. One grapheme cluster, no newline, no other text.
    assert 1 <= len(text) <= 280, "entry outside 1-280 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must not carry a newline"
    assert grapheme_clusters(text) == 1, "entry must be one emoji"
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
