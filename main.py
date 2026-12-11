#!/usr/bin/env python3
"""One-line 'session expired' notice, as funny and painful as possible.

Writes a single line to /output/entry.txt.
Gate: UTF-8 text, 1-199 characters, not only whitespace.
"""
import os

LINE = (
    "For your security, we've logged you out and discarded the unsaved "
    "form you spent 20 minutes writing; please log in again and treat "
    "those 20 minutes as a rehearsal."
)


def main():
    # Gate: 1-199 characters, not only whitespace.
    assert 1 <= len(LINE) <= 199 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
