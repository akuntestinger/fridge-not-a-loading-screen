#!/usr/bin/env python3
"""Write the fridge's one-line complaint to /output/entry.txt."""

import os

ENTRY = (
    "You open me at 11:47, stare at the same three pickles like they'll "
    "assemble into dinner if you wait, then shut me, disappointed — "
    "I'm a fridge, not a loading screen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
