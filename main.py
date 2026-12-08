#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line (v2).

Writes the diary entry to /output/entry.txt (or $OUTPUT_PATH).
Standard library only. Deterministic. No network calls.

v2 evolves the v1 champion (password = dead dog's name + year):
the secret is kept, the second beat is now a nightly ritual
(one slow finger on the keys), and the close lands on a concrete
image — him staring at the login box as if the dog might answer.
"""

import os

ENTRY = "His password for everything is his dog's name plus the year the dog died, and every night he still types Biscuit2011 with one slow finger, staring at the login box as if the dog might answer."

DEFAULT_PATH = "/output/entry.txt"


def entry_text():
    """Return the single diary line, guarding the one-sentence shape."""
    text = ENTRY.strip()
    assert text.endswith(".") and text.count(".") >= 1
    # Anti-collision guard: the named detail that makes this line
    # distinct from every other entry must survive any future edit.
    assert "Biscuit2011" in text, "named detail missing from entry"
    return text


def write_entry(path=None):
    """Write the diary entry to path, creating its directory if needed."""
    target = path or os.environ.get("OUTPUT_PATH", DEFAULT_PATH)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(entry_text())


def main():
    write_entry()


if __name__ == "__main__":
    main()
