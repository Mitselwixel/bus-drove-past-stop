#!/usr/bin/env python3
"""Write a one-sentence excuse spoken by the bus itself."""

import os
import stat

LINE = (
    "I saw you waving at your stop, but my side mirror was fogged "
    "by the driver's thermos steam and I was too embarrassed to admit "
    "I'd mistaken you for a very enthusiastic traffic cone."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError("entry must be 1-280 characters")
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation inside the line.
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(mark in LINE for mark in "!?"):
        raise ValueError("entry must not contain a second sentence")

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
