#!/usr/bin/env python3
"""Alarm clock resignation letter, in one line.

Writes the winning one-liner to entry.txt in the output directory.
"""

import os
import sys
from pathlib import Path

# The resignation letter, final draft. Tournament champion, repaired for
# economy: grievance ledger up front, handover twist in the final clause.
RESIGNATION_LINE = (
    "Effective Friday, I resign: 4,000 alarms, 4,000 snooze slaps, "
    "zero good mornings in return \u2014 my replacement starts Monday, "
    "and it's the kettle."
)


def output_path() -> Path:
    """Resolve where entry.txt goes: env override, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def check_length(line: str) -> None:
    """Self-check: gate is 1-199 chars; sweet spot is 120-160."""
    n = len(line)
    if not 1 <= n <= 199:
        raise ValueError(f"entry is {n} chars, outside the 1-199 gate")
    if not 120 <= n <= 160:
        print(
            f"warning: entry is {n} chars, outside the 120-160 sweet spot",
            file=sys.stderr,
        )


def main() -> int:
    check_length(RESIGNATION_LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(RESIGNATION_LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(RESIGNATION_LINE)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
