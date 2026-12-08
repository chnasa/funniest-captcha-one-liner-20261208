#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes exactly one line of CAPTCHA dialogue to /output/entry.txt:
the machine, politely rooting for the timer instead of the human.
Deterministic: no network, no clock, no randomness, no file reads.
"""

import os

TEXT = (
    "Your session expires in 59 seconds, you have spent 58 of them "
    "deciding whether to click one small grey box, and honestly I am "
    "rooting for the timer at this point, not you."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
