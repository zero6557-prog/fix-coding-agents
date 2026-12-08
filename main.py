#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets a real failure mode: an agent
calling an API it invented instead of checking the real, installed
signature first.
"""

import os
import sys

SENTENCE = (
    "Never invent an API: check the real signature in the installed "
    "package before calling it, and quote the source line you checked."
)


def main() -> int:
    # The sealed scorer only accepts 1-200 characters of non-whitespace
    # UTF-8 text; fail loudly instead of writing an invalid entry.
    if not (1 <= len(SENTENCE) <= 200 and SENTENCE.strip()):
        raise SystemExit(
            f"entry line is {len(SENTENCE)} characters, must be 1-200"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"wrote {len(SENTENCE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
