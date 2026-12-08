#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes exactly one line of CAPTCHA dialogue to /output/entry.txt:
the machine, politely rooting for the timer instead of the human.
Deterministic: no network, no clock, no randomness, no file reads.
"""

import os
import sys

TEXT = (
    "Your session expires in 59 seconds, you have spent 58 of them "
    "deciding whether to click one small grey box, and honestly I am "
    "rooting for the timer at this point, not you."
)


def validate_text(text):
    """Gate: entry must be 1-200 chars, exactly one line, no trailing
    newline, valid UTF-8. Raises ValueError with a clear message."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line (no newline inside)")
    if text.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return text


def main():
    validate_text(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(f"entry: {len(TEXT)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
