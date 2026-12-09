#!/usr/bin/env python3
"""One-line excuse entry: writes the line to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: at 8:03 I answered a calendar invite from 2019, "
    "attended the meeting, and got promoted to a job that no longer exists."
)


def validate(line: str) -> None:
    """Guard: exactly one line, 1-140 characters, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry length {len(line)} outside 1-140")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
