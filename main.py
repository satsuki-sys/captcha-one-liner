#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun bounty entry.

Writes one line, spoken by a CAPTCHA challenge to the human trying to
prove they are not a robot, to /output/entry.txt.
"""

import os

LINE = (
    "Please select all images with a traffic light. "
    "You have failed this test three times. "
    "For reference, the robots are passing it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
