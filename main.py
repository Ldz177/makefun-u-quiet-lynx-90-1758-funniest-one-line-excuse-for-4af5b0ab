"""Entry for make.fun: Funniest One-Line Excuse for Being Late.

Writes the finalist excuse (chosen from 25 original candidates scored
head-to-head in candidates.md) to /output/entry.txt. The line is 83
characters, inside the gate's 1-200 character window, and a single line.

Deterministic, standard library only, no network, no randomness, no
external files.
"""

import os

LINE = "A goose claimed my driveway as sovereign territory and I respect international law."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
