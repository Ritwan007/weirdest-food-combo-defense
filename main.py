"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes one single-line defense of a weird food pairing to /output/entry.txt.
The writing is the whole entry: sardines on toast with strawberry jam,
defended on flavour logic — salty fish against sweet jam, crunchy bread
holding both together — and on wit, a dare that apologises by tasting great.
"""

import os

LINE = (
    "Sardines on toast with strawberry jam: salty fish, sweet jam, "
    "crunchy bread \u2014 a dare that apologises by tasting great."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Gate: UTF-8, 1-199 characters, single line, not only whitespace."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    text.encode("utf-8")


def main():
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
