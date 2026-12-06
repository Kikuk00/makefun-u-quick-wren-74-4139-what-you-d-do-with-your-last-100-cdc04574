#!/usr/bin/env python3
"""What You'd Do With Your Last $100.

Writes exactly one line to entry.txt in the output directory:
the output directory is resolved in this order --
MAKEFUN_OUTPUT_DIR, then /output, then ./output.

Standard library only.
"""

import os

# Gate: the entry line must be 1-280 characters (see RULES.txt).
MAX_LINE_CHARS = 280
MIN_LINE_CHARS = 1

ENTRY_LINE = (
    "My last $100: $40 gas, $30 groceries for Mom, $30 scratch-offs "
    "\u2014 because if I\u2019m going broke, I\u2019m doing it fed, "
    "mobile, and still holding out hope."
)


def resolve_output_dir():
    """Resolve the output directory in the required order."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "./output"


def main():
    # Enforce the gate before writing: exactly one line, within the
    # 1-280 character limit, and not only whitespace.
    assert MIN_LINE_CHARS <= len(ENTRY_LINE) <= MAX_LINE_CHARS
    assert ENTRY_LINE.strip() and "\n" not in ENTRY_LINE
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
