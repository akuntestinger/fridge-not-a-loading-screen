#!/usr/bin/env python3
"""Write the fridge's one-line complaint to /output/entry.txt."""

import os

ENTRY = (
    "You open me at 11:47, stare at the same three pickles like they'll "
    "assemble into dinner if you wait, then shut me, disappointed — "
    "I'm a fridge, not a loading screen."
)


def validate_entry(entry: str) -> str:
    """Return the entry unchanged, or raise if it breaks the one-line rules."""
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # Deterministic write: same validated entry, UTF-8, single trailing LF.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    # Only the output file is chmodded; never chmod the directory.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
