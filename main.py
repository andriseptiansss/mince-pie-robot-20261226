#!/usr/bin/env python3
"""Writes one excuse from a family robot that ate the last mince pie."""
import os

TEXT = (
    "at 6:40 i logged it unclaimed, waited 10 minutes like always, then cleared it. "
    "dad turned up at 6:51 in one slipper, holding a fork."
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
