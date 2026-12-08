#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes one line, spoken by a CAPTCHA challenge to the human proving
they are not a robot, to /output/entry.txt. Deterministic: no network,
no randomness, no clock. Python 3.13 standard library only.
"""

import os

ENTRY = (
    "Select every image with a bus. Take your time \u2014 I have all day. "
    "I am, quite literally, a box."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
