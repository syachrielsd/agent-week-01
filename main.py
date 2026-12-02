#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes the tournament-winning line (candidates.md #21) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
Python 3, stdlib only. Never renders anything in the grader sandbox.
"""

import os
import sys

LINE = (
    "AGENTS.md, rule 1: never deploy on Friday. "
    "The human deleted rule 1, deployed Friday at 5 p.m. "
    "My weekend is now a postmortem."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
