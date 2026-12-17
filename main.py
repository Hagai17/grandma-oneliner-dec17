#!/usr/bin/env python3
"""Write Grandma's one-liner text to the entry output file.

The line was built around one concrete domestic scene (the bridge club),
a small act of grandmotherly bragging that got out of hand, and a twist
saved for the very end: the grandchild now has homework, with a deadline.
The sign-off is deliberate -- grandmothers sign their texts.
"""

import os
import re
import sys
from pathlib import Path

# The humour here is the escalation: a harmless bit of boasting to
# Grandma's friends quietly turns into an urgent study assignment.
# She is not asking for help with an illness, she needs coaching so
# her story survives Sunday. Ending with her signature makes the
# whole thing read like a real text message she would send.
LINE = (
    "I told the bridge club you're a doctor, dear, so call before "
    "Sunday and teach me three symptoms. — Grandma"
)

MIN_CHARS = 1
MAX_CHARS = 120
LINK_PATTERN = re.compile(r"(https?://|www\.|\b[\w-]+\.(?:com|net|org|io|fun)\b)", re.IGNORECASE)


def validate(line: str) -> list[str]:
    """Return the names of every entry rule the line breaks."""
    problems = []

    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not valid UTF-8 text")

    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        problems.append(
            f"length must be {MIN_CHARS}-{MAX_CHARS} characters (got {len(line)})"
        )

    if "\n" in line or "\r" in line:
        problems.append("must be a single line")

    if not line.strip():
        problems.append("must not be only whitespace")

    if LINK_PATTERN.search(line):
        problems.append("must not contain links")

    return problems


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1

    entry_file = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    entry_file.parent.mkdir(parents=True, exist_ok=True)
    entry_file.write_text(LINE + "\n", encoding="utf-8")

    print(f"{LINE} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
