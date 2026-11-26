#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse — make.fun entry.

Writes one line (88 characters) to /output/entry.txt: the excuse a robot
vacuum gives for missing a spot. The vacuum swallowed the owner's wedding
ring in 2023 and has avoided that corner out of guilt ever since — a
confession with a real secret, in the machine's own voice, built on suction.
"""
import os

ENTRY = "I sucked up your wedding ring in 2023. I've avoided that corner out of guilt ever since."


def main():
    # Gate self-check (RULES.txt): entry must be 1-120 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 120 and ENTRY.strip(), "entry fails the 1-120 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
