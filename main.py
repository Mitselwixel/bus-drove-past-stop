#!/usr/bin/env python3
"""The bus explains itself: one sentence, written to /output/entry.txt."""

import os

LINE = (
    "I saw you waving in my wing mirror, but the man in seat four had "
    "already rung my bell twice, and I needed everyone to remember I am "
    "a bus, not a butler with wheels."
)


def validate(line: str) -> None:
    """Guard the gate: exactly one sentence, 1-280 characters."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line length {len(line)} outside 1-280")
    if "\n" in line or not line.endswith("."):
        raise ValueError("line must be a single sentence ending in a period")
    if line.count(".") != 1:
        raise ValueError("line must contain exactly one sentence")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
