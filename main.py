#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.
Pure Python standard library, no dependencies.
"""

import os

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps because "
    "they rewrite the app after every user tap, while humans are still "
    "waiting for Monday's roadmap meeting."
)
# Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
# This sentence is 169 characters plus a trailing newline: 170 in total.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
