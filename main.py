#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line entry for make.fun.

Writes the entry line to /output/entry.txt.
"""

import os

ENTRY = "He reads my forty-page analysis, replies 'ok', then asks the one question page one already answered — and calls that delegation."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
