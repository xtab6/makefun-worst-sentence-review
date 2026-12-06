#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — entry program.

Writes one line, the single worst sentence someone could hear in a code
review, to /output/entry.txt. No network, no input, no randomness:
the same bytes on every run, so both grader runs agree.
"""
import os

LINE = "I approved your PR because the diff was 900 lines long and the function called `doStuff` looked too confident to question."


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 280 or "\n" in line or "\r" in line:
        raise SystemExit("entry line violates the 1-280 char single-line gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
