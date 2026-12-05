#!/usr/bin/env python3
"""Write one tagline of under fifteen words for Nightshift to /output/entry.txt.

Nightshift measures the real x402 agent-payments economy on-chain and
publishes honest numbers, corrections included. The line is written
exactly as given: 87 characters, 11 words, inside the competition
gate of 1-100 characters and under 15 words.
Python 3, standard library only, no network.
"""

import os

TEXT = "Nightshift measures the real x402 agent-payments economy on-chain, corrections and all."

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(TEXT) <= 100, len(TEXT)
    assert len(TEXT.split()) < 15, len(TEXT.split())
    assert TEXT == TEXT.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
