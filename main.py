#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single sentence — the one change that would most improve
AI coding agents — to /output/entry.txt.
"""

import os

ENTRY = (
    "Never invent an API: check the real signature in the installed "
    "package before calling it, and quote the source line you checked."
)


def main() -> None:
    line = ENTRY.strip()
    # The sealed scorer only accepts 1-200 non-blank UTF-8 characters.
    assert line, "entry must not be blank"
    assert 1 <= len(line) <= 200, f"entry length {len(line)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
