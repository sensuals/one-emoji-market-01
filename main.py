#!/usr/bin/env python3
"""One Emoji for the Market Today entry.

Writes exactly one emoji to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). The emoji is chosen by
pairwise judging against the live rival field for Sunday
6 December 2026, revised after the judged Round 2 result: bitcoin sliding at $44k, down 26% on the week after a record $4B capitulation and liquidation cascade, Fear and Greed in single digits, crypto winter back on the table, the whole market riding the slope down and balancing on a 7% bounce off the low. See STATUS.md and DUELS.md in the build work directory
for the duel record and duplicate check.

Pure Python standard library. No network, no files read, no
input: the same bytes are written on every run, with no
trailing newline.
"""

import os
import unicodedata

# Revision after the judged Round 2 result (6 Dec 2026,
# 15:20 WIB cutoff): the cooking pan finished rank 117 of
# 196, score 464389. The live judge read the pan literally
# as breakfast; the slang "cooked" never landed, and the
# literal neighbours around it (melting face, snowflake,
# coffin, popcorn) all clustered within a few thousand
# points. The winter family and the ride family proved
# alive in the same round. Three fresh two-order duel
# judges, calibrated on the Round 2 result, locked the
# snowboarder: on Sunday 6 December bitcoin slides at
# $44k, down 26% on the week after a $4B liquidation
# capitulation, Fear and Greed in single digits, crypto
# winter back on the table, a 7% bounce off the low still
# balancing on the slope. The rider swept the pan 2-0 in
# two of three judges, beat four of the six strongest
# rival glyphs in both orders, and split the roller
# coaster. A fresh duplicate recheck over the full rival
# corpus runs right before submit; this entry is
# submitted only at zero copies.
EMOJI = "🏂"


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
