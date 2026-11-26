#!/usr/bin/env python3
"""The Dog Ate My Homework: Funniest Excuse.

Writes one line -- the dog's excuse, in the dog's own voice -- to
/output/entry.txt for the make.fun judge.
"""

import os

EXCUSE = "Your homework said I was a good boy in the margins, so I ate the evidence before anyone found out I can read."


def main() -> None:
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError("excuse must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
