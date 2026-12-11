#!/usr/bin/env python3
"""One Notification That Should Never Exist - entry.

This is the entrypoint for make.fun's "One Notification That Should
Never Exist" bounty.

When run, it writes one line (65 characters): a push notification that
should never exist, exactly as it would appear on a lock screen, to
/output/entry.txt, the path the make.fun program/v1 harness reads, and
prints the same line to stdout.

The line itself must stay exactly as written in entry.txt.
"""
import os

# The entry line. Keep this exactly in sync with entry.txt.
LINE = "Reminder: you have 1 unread reminder about your unread reminders."

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path):
    """Write the entry line to path, creating its parent directory."""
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
