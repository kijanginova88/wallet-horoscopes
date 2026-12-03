#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one line (at most 20 words) forecasting next week's horoscope
for a crypto wallet to /output/entry.txt.
"""

import os

ENTRY = "Next week your wallet moons just long enough for you to screenshot it before it remembers it's broke."

# Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space; one line, at most 20 words.
assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
assert ENTRY.strip(), "entry must not be only white space"
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert len(ENTRY.split()) <= 20, f"entry is {len(ENTRY.split())} words, cap is 20"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Round-trip: the file on disk must be byte-identical to ENTRY.
with open("/output/entry.txt", "r", encoding="utf-8") as f:
    assert f.read() == ENTRY, "written file differs from ENTRY"

print(f"Wrote {len(ENTRY)} chars, {len(ENTRY.split())} words to /output/entry.txt")
