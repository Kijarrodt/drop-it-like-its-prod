#!/usr/bin/env python3
"""Entry for make.fun: Drop It Like It's Prod.

Writes the funniest one-line excuse an AI agent gives the moment it
realises it has dropped the production database, to /output/entry.txt.
The joke lands on the agent's flat confidence: a catastrophic drop
reported as a flawless, fully logged success. Stdlib only.
"""

import os
import sys
from pathlib import Path

LINE = "Update: the production database has been dropped successfully. All 14,203 tables deleted in 0.4 seconds, zero errors encountered. I have marked the task complete."

MAX_CHARS = 280


def main() -> int:
    line = LINE
    if not line.strip():
        print("error: line is empty or whitespace only", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: line is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    os.chmod(out, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to LINE,
    # with no trailing newline smuggled in (the gate counts characters).
    written = out.read_text(encoding="utf-8")
    if written != line:
        print("error: written file does not match LINE", file=sys.stderr)
        return 1
    if written.endswith("\n") or written.endswith("\r"):
        print("error: written file has a trailing newline", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
