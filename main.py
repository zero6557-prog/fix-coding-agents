#!/usr/bin/env python3
"""Writes the system-prompt line entry to /output/entry.txt.

Entry for make.fun bounty "One Sentence That Fixes Coding Agents":
one system prompt line for AI coding agents, under 200 characters,
targeting the hallucinated-API failure mode.
"""

import os

LINE = "Never invent an API: check the real signature in the installed package before calling it, and quote the source line you checked."


def validate_line(line):
    """Check the entry line against the gate: 1-200 chars, one sentence."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty")
    if len(line) > 200:
        raise ValueError("entry line must be at most 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line.count(".") > 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return line


def main():
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Re-read verification: confirm what landed on disk is exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError(
            "re-read check failed: entry.txt does not match the entry line"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
