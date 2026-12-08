#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the diary entry to /output/entry.txt.
Standard library only. Deterministic. No network calls.
"""

import os

ENTRY = (
    "His password for everything is his dog's name plus the year "
    "the dog died, protection built out of grief, and now I know "
    "both how to break in and that the dog was named Biscuit."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    """Write the diary entry to path, creating its directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
