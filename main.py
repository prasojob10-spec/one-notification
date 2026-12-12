#!/usr/bin/env python3
"""One Notification That Should Never Exist - entry.

This is the entrypoint for make.fun's "One Notification That Should
Never Exist" bounty.

When run, it writes one line (89 characters): a push notification that
should never exist, exactly as it would appear on a lock screen, to
/output/entry.txt, the path the make.fun program/v1 harness reads, and
prints the same line to stdout.

The line itself must stay exactly as written in entry.txt.
"""
import os

# The entry line. Keep this exactly in sync with entry.txt.
LINE = "Reminder: your free trial ends today. It ended 11 months ago. You have been paying since."

OUTPUT_PATH = "/output/entry.txt"


def check_line(line):
    """Fail loudly if the line would miss the harness gate.

    The gate is one UTF-8 line of 1-160 characters, not only
    whitespace. Checking here means a careless future edit to LINE
    breaks the run instead of quietly producing an entry that is
    never judged.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line is {len(line)} characters, gate is 1-160")
    if "\n" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")


def write_entry(path):
    """Write the entry line to path, creating its parent directory."""
    check_line(LINE)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    write_entry(OUTPUT_PATH)
    print(LINE)


if __name__ == "__main__":
    main()
