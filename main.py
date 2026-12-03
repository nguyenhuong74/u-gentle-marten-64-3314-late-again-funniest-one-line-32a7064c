#!/usr/bin/env python3
"""Write one funniest excuse for being late to work to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late - the bakery handed me a 'Happy Retirement, Greg' "
    "cake, and I couldn't leave a six-year-old to blow that out alone."
)


def validate(text: str) -> None:
    """Fail loudly rather than emit an entry the gate would reject."""
    if not 1 <= len(text) <= 159:
        raise ValueError(f"entry must be 1-159 characters, got {len(text)}")
    if text.count("\n") != 1 or not text.endswith("\n"):
        raise ValueError("entry must be exactly one line ending in a newline")
    if "\r" in text or LINE != LINE.strip() or not LINE:
        raise ValueError("entry must be a single non-empty line without CR")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    text = LINE + "\n"
    validate(text)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
