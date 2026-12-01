#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one line (at most 120 characters): the funniest excuse a human
gives for missing a deadline, to /output/entry.txt.
"""

import os

LINE = "My dog didn't eat my homework - he sat on my laptop and emailed my draft to my ex instead."

def main():
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
