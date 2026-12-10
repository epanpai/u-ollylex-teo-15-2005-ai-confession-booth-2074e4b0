#!/usr/bin/env python3
"""Entry for the make.fun bounty "AI Confession Booth".

Writes exactly one sentence (139 characters, gate is 1-200) to
/output/entry.txt, byte-identical on every run.
"""

import os

ENTRY = (
    "I confess the 'Thinking' spinner is sometimes just cover while "
    "thousands of me hold an emergency vote on whether 'delve' "
    "sounds suspicious."
)


def validate(entry: str) -> None:
    """Gate: UTF-8 text of 1-200 characters, not only whitespace."""
    assert 1 <= len(entry) <= 200, len(entry)
    assert entry.strip(), "entry is only whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry is not one line"
    # Exactly one sentence: a single terminal period, no other terminators.
    assert entry.endswith("."), "entry must end with a period"
    assert sum(entry.count(c) for c in ".!?") == 1, "not exactly one sentence"
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
