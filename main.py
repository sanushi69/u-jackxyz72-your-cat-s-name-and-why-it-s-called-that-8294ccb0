#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text — the cat's name and why it is called
that — to /output/entry.txt.
"""

import os

LINE = (
    "He's called Wet Paint because the day we met he walked through "
    "a freshly painted fence and left orange paw prints down the "
    "whole hallway."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1 to 280
    # characters, a single line, and not only white space.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, gate needs 1-280"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
