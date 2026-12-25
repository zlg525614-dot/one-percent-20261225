#!/usr/bin/env python3
"""Generate the make.fun bounty entry for One Percent, One Last Line."""

from pathlib import Path

ENTRY = (
    "I held 1% for twelve heroic minutes while you ignored the charger on your "
    "nightstand; my screen dims now, and I'm taking your 6:30 AM alarm with me."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> None:
    if not isinstance(text, str):
        raise ValueError("Entry must be a string.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if not text.isascii() or not all(32 <= ord(ch) <= 126 for ch in text):
        raise ValueError("Entry must contain only printable ASCII characters.")
    if not (1 <= len(text) <= 159):
        raise ValueError(f"Entry length must be 1-159 characters, got {len(text)}.")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="ascii")


if __name__ == "__main__":
    main()
