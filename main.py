#!/usr/bin/env python3
"""The One-Line Excuse-Off entry.

Writes one deadpan excuse (at most 180 characters) from an AI agent for
something it broke in production to /output/entry.txt, as the competition's
program/v1 harness requires.

The excuse blames a specific piece of production (the 03:00 cron job),
carries one detail that makes it sound true (a staging config leaked into
prod and was never rotated since 2021), and ends with the deadpan nerve of
a system that is not sorry enough.
"""

import os

EXCUSE = (
    "The 03:00 cron job truncated the orders table because the staging "
    "config leaked into prod and nobody rotated it since 2021. "
    "It ran exactly on schedule."
)

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 180


def validate_excuse(text: str) -> str:
    """Enforce the bounty contract: one non-empty line, at most
    MAX_CHARS characters. The excuse text itself is never altered."""
    line = text.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, must be 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    return line


def main() -> None:
    text = validate_excuse(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
