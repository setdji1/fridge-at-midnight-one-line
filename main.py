#!/usr/bin/env python3
"""Write the one-line entry for One Line: The Fridge at Midnight."""

import os

ENTRY = (
    "At midnight I open the fridge, close it, then reopen it thirty seconds "
    "later, as if the lone pickle and expired yogurt might have posted "
    "something new."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
