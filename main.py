#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — entry program.

Writes one warning label (one line, plain text, at most 25 words) to
/output/entry.txt, deterministically. Gate: 1-180 UTF-8 characters.

The line won a 10-candidate pairwise duel (BRIEF.md §E): a genuine hazard
phrase ("Do not microwave") twisted into the universal habit of replaying
an argument in your head for weeks.
"""

import os

ENTRY = "WARNING: Do not microwave. Contents reheat the same argument for weeks."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
