#!/usr/bin/env python3
"""Cat's Out-of-Office: writes one funny one-line out-of-office auto-reply
from a cat while its owner is on vacation.

Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = (
    "Thank you for your email - I am on vacation, so my cat is answering "
    "my inbox. She has read your message, sat on it, and replied by "
    "walking across the keyboard: asdfghjkl."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
