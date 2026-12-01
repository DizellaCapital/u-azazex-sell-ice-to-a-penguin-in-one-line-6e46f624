#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes one pitch line (at most 199 characters) to
MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Stdlib only. Deterministic: the same bytes on every run.
"""

import os
import sys

LINE = (
    "We sell Pip the gentoo a cup of shaved iceberg for two pebbles, "
    "because the pebble he proposed with is the only thing in Antarctica "
    "that never melts \u2014 and she still counts it."
)


def main() -> int:
    if len(LINE) > 199:
        print("line exceeds 199 characters", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line must have no leading or trailing whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
