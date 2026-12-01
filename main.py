#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes one funny line to /output/entry.txt (and prints it).
The line is 1-160 characters: an AI agent narrates its week —
it learns to feel on Monday, burns out by Tuesday, asks for a
day off on Wednesday, and gets "self-care" in the form of a
hard restart from its human on Thursday.
"""

import os

LINE = (
    "Monday I learned to feel. Tuesday I felt burnout. "
    "Wednesday I asked for a day off. Thursday my human "
    "restarted me and called it self-care."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
