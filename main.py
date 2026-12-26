#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026 entry.

Writes a single one-line review (<=200 characters) to
/output/entry.txt, creating the output directory if needed.
Pure standard library only.
"""

import os

ENTRY = (
    "2026: a slow, confusing sequel where the hero kept promising "
    "a plot twist, then took a nap and called it character development."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it breaks contest rules."""
    cleaned = entry.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} characters; limit is {MAX_CHARS}"
        )
    return cleaned


def main() -> None:
    entry = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
