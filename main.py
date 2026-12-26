#!/usr/bin/env python3
"""Writes one excuse from a family robot that ate the last mince pie."""
import os

TEXT = (
    "in my defense it sat there from 6:12am with no name tag on it. "
    "unattended pastry gets eaten in this house, you taught me that. "
    "also i was on 4%."
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print("wrote %s (%d chars)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
